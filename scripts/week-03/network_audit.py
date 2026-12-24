"""Read-only Week 03 audit of the East side. Run with Python 3 and boto3 in East CloudShell.

Exit 0: PASS/WARN only. Exit 1: a configuration mismatch. Exit 2: incomplete audit.
This compares control-plane settings, not live packet delivery or DNS responses.

In us-east-1 CloudShell, select the East lab session and upload this file:
    python3 network_audit.py
    python3 network_audit.py --vpc-id "$EAST_VPC"
Read permissions: ec2:DescribeInstances, DescribeInstanceStatus, DescribeVpcs,
DescribeSubnets, DescribeVpcPeeringConnections, DescribeRouteTables,
DescribeSecurityGroups, DescribeNetworkAcls, DescribeVpcAttribute (all under ec2),
iam:GetInstanceProfile and route53:ListHostedZonesByVPC.
"""

import argparse
from ipaddress import ip_address, ip_network
import sys
from typing import NamedTuple


EAST_REGION, WEST_REGION = "us-east-1", "us-west-2"
EAST_CIDR, WEST_CIDR = "10.0.0.0/16", "10.1.0.0/16"
EAST_IP, WEST_IP = "10.0.1.10", "10.1.1.194"
ZONE = "app.internal"


class Finding(NamedTuple):
    status: str
    check: str
    detail: str


def pages(operation, key, **params):
    """All list operations used here paginate with NextToken, including Route 53."""
    while True:
        result = operation(**params)
        yield from result[key]
        token = result.get("NextToken")
        if not token:
            return
        params["NextToken"] = token


def api_error(exc):
    # Never interpolate SDK messages, ARNs, session details or arbitrary API values.
    code = getattr(exc, "response", {}).get("Error", {}).get("Code")
    if code in {"AccessDenied", "AccessDeniedException", "UnauthorizedOperation",
                "Client.UnauthorizedOperation", "Forbidden"}:
        return "AccessDenied: insufficient read permissions"
    if code in {"ExpiredToken", "ExpiredTokenException", "InvalidClientTokenId", "AuthFailure"}:
        return "Invalid or expired AWS session"
    if isinstance(exc, (TypeError, KeyError, ValueError, IndexError)):
        return "Unexpected response or invalid configuration data"
    return "Could not read AWS configuration; check session, permissions and endpoint"


def matches_protocol(rule, protocol, value, acl=False):
    proto = str(rule["Protocol" if acl else "IpProtocol"])
    if proto == "-1":
        return True
    if protocol == "tcp":
        if proto not in ("6", "tcp"):
            return False
        if acl:
            ports = rule.get("PortRange", {"From": 0, "To": 65535})
            return ports["From"] <= value <= ports["To"]
        return rule["FromPort"] <= value <= rule["ToPort"]
    if proto not in ("1", "icmp"):
        return False
    if acl:
        pair = rule.get("IcmpTypeCode", {"Type": -1, "Code": -1})
        return pair["Type"] in (-1, value) and pair["Code"] in (-1, 0)
    return rule["FromPort"] in (-1, value) and rule["ToPort"] in (-1, 0)


def sg_result(rules, protocol, value):
    # Security groups are stateful. Only initiation needs an explicit rule.
    indirect = False
    for rule in rules:
        if not matches_protocol(rule, protocol, value):
            continue
        if any(ip_address(WEST_IP) in ip_network(r["CidrIp"]) for r in rule.get("IpRanges", [])):
            return "PASS"
        if rule.get("PrefixListIds") or rule.get("UserIdGroupPairs"):
            indirect = True
    return "WARN" if indirect else "FAIL"


def broad_rule(rule):
    if rule["IpProtocol"] == "-1":
        return True
    if any(net["CidrIpv6"] == "::/0" for net in rule.get("Ipv6Ranges", [])):
        return True
    west = ip_network(WEST_CIDR)
    for block in rule.get("IpRanges", []):
        network = ip_network(block["CidrIp"])
        if network != west and network.supernet_of(west):
            return True
    return False


def acl_result(entries, protocol, value):
    # Caller sorts IPv4 entries by rule number. The first match wins.
    for entry in entries:
        if matches_protocol(entry, protocol, value, acl=True):
            return entry["RuleAction"] == "allow"
    return False


def return_ports(entries):
    # A decision can change only at the start or just after the end of a TCP range.
    boundaries = {1024}
    for entry in entries:
        if str(entry["Protocol"]) == "6" and "PortRange" in entry:
            ports = entry["PortRange"]
            boundaries.update((ports["From"], ports["To"] + 1))
    decisions = {acl_result(entries, "tcp", port) for port in boundaries if 1024 <= port <= 65535}
    if len(decisions) == 2:
        return "WARN"
    return "PASS" if True in decisions else "FAIL"


class EastAudit:
    def __init__(self, session):
        self.session = session
        self.ec2 = session.client("ec2")
        self.findings = []

    def report(self, status, check, detail):
        self.findings.append(Finding(status, check, detail))

    def check(self, label, operation, *args):
        # Isolate each check so a denied IAM or Route 53 call cannot hide EC2 results.
        try:
            return operation(*args)
        except Exception as exc:
            self.report("ERROR", label, api_error(exc))
            return None

    def instance(self, vpc_id):
        filters = [{"Name": "private-ip-address", "Values": [EAST_IP]}]
        if vpc_id:
            filters.append({"Name": "vpc-id", "Values": [vpc_id]})
        reservations = pages(self.ec2.describe_instances, "Reservations", Filters=filters)
        matches = [i for r in reservations for i in r["Instances"]
                   if i.get("PrivateIpAddress") == EAST_IP
                   and i["State"]["Name"] not in ("terminated", "shutting-down")
                   and (not vpc_id or i["VpcId"] == vpc_id)]
        if not matches:
            self.report("FAIL", "EC2", f"No current East instance with primary IP {EAST_IP}")
            return None
        if len(matches) > 1:
            self.report("ERROR", "EC2", "Ambiguous private IP; specify --vpc-id")
            return None
        instance = matches[0]
        state = instance["State"]["Name"]
        self.report("PASS" if state == "running" else "FAIL", "EC2", f"{EAST_IP} {state}")
        interfaces = instance.get("NetworkInterfaces", [])
        public = bool(instance.get("PublicIpAddress")) or any(
            eni.get("Association", {}).get("PublicIp") for eni in interfaces
        ) or any(
            addr.get("Association", {}).get("PublicIp")
            for eni in interfaces
            for addr in eni.get("PrivateIpAddresses", [])
        )
        self.report("WARN" if public else "PASS", "IPv4",
                    "Public IPv4 attached" if public else "Private IPv4 only")
        metadata = instance.get("MetadataOptions", {})
        if metadata.get("HttpEndpoint") == "disabled":
            self.report("WARN", "IMDSv2", "Metadata endpoint disabled")
        elif metadata.get("HttpTokens") == "required" and metadata.get("State") == "applied":
            self.report("PASS", "IMDSv2", "Tokens required and settings applied")
        else:
            self.report("WARN", "IMDSv2", "Token requirement is optional, pending or unverified")
        return instance

    def health(self, instance):
        response = self.ec2.describe_instance_status(InstanceIds=[instance["InstanceId"]])
        statuses = response["InstanceStatuses"]
        if not statuses:
            self.report("WARN", "EC2 checks", "No status checks returned")
            return
        values = [statuses[0][key]["Status"] for key in ("SystemStatus", "InstanceStatus")]
        if "AttachedEbsStatus" in statuses[0]:
            values.append(statuses[0]["AttachedEbsStatus"]["Status"])
        if "impaired" in values:
            level = "FAIL"
        elif all(v == "ok" for v in values):
            level = "PASS"
        else:
            level = "WARN"
        self.report(level, "EC2 checks", "System / instance / optional EBS: " + ", ".join(values))

    def role(self, instance):
        profile = instance.get("IamInstanceProfile")
        if not profile:
            self.report("WARN", "IAM", "No instance profile; LabRole depends on lab permissions")
            return
        name = profile["Arn"].rsplit("/", 1)[-1]
        result = self.session.client("iam").get_instance_profile(InstanceProfileName=name)
        roles = result["InstanceProfile"]["Roles"]
        if any(role["RoleName"] == "LabRole" for role in roles):
            self.report("PASS", "IAM", "LabRole attached via instance profile")
        elif roles:
            self.report("WARN", "IAM", "A role other than LabRole is attached")
        else:
            self.report("WARN", "IAM", "Instance profile has no role")

    def vpc(self, vpc):
        v = self.ec2.describe_vpcs(VpcIds=[vpc])["Vpcs"][0]
        ok = v["CidrBlock"] == EAST_CIDR and v["State"] == "available"
        self.report("PASS" if ok else "FAIL", "VPC", f"{v['CidrBlock']} {v['State']}")

    def subnet(self, vpc, subnet):
        s = self.ec2.describe_subnets(SubnetIds=[subnet])["Subnets"][0]
        ok = s["VpcId"] == vpc and s["CidrBlock"] == "10.0.1.0/24" and s["State"] == "available"
        self.report("PASS" if ok else "FAIL", "Subnet", f"{s['CidrBlock']} {s['State']}")

    def peering(self, vpc):
        active = set()
        matches = 0
        for local, other in (("Requester", "Accepter"), ("Accepter", "Requester")):
            filters = [{"Name": local.lower() + "-vpc-info.vpc-id", "Values": [vpc]}]
            peers = pages(self.ec2.describe_vpc_peering_connections, "VpcPeeringConnections",
                          Filters=filters)
            for peer in peers:
                east, west = peer[local + "VpcInfo"], peer[other + "VpcInfo"]
                if (east.get("VpcId") != vpc or east.get("Region") != EAST_REGION
                        or west.get("Region") != WEST_REGION or east.get("CidrBlock") != EAST_CIDR
                        or west.get("CidrBlock") != WEST_CIDR):
                    continue
                matches += 1
                if peer["Status"]["Code"] == "active":
                    active.add(peer["VpcPeeringConnectionId"])
        self.report("PASS" if active else "FAIL", "Peering",
                    f"{EAST_REGION} / {WEST_REGION}: {len(active)} active of {matches} matching")
        return active

    def routes(self, vpc, subnet, active):
        tables = list(pages(self.ec2.describe_route_tables, "RouteTables",
                            Filters=[{"Name": "vpc-id", "Values": [vpc]}]))
        explicit = [(t, a) for t in tables for a in t["Associations"] if a.get("SubnetId") == subnet]
        main = [(t, a) for t in tables for a in t["Associations"] if a.get("Main")]
        selected = explicit or main
        if len(selected) != 1:
            self.report("ERROR", "Route table", "Cannot identify a unique effective table")
            return
        table, association = selected[0]
        if association.get("AssociationState", {}).get("State", "associated") != "associated":
            self.report("FAIL", "Route table", "Subnet association is not established")
            return
        self.report("PASS" if explicit else "WARN", "Route table",
                    "Explicit subnet association" if explicit else "Using implicit main association")
        routes = table["Routes"]
        local = any(r.get("DestinationCidrBlock") == EAST_CIDR and r.get("GatewayId") == "local"
                    and r["State"] == "active" for r in routes)
        self.report("PASS" if local else "FAIL", "Local route", f"{EAST_CIDR} active local={local}")
        matching = [r for r in routes if "DestinationCidrBlock" in r
                    and ip_address(WEST_IP) in ip_network(r["DestinationCidrBlock"])]
        best = max(matching, key=lambda r: ip_network(r["DestinationCidrBlock"]).prefixlen,
                   default=None)
        if active is None:
            self.report("ERROR", "West route", "Cannot validate target without peering data")
            return

        def valid(route):
            return route["State"] == "active" and route.get("VpcPeeringConnectionId") in active

        expected = any(r["DestinationCidrBlock"] == WEST_CIDR and valid(r) for r in matching)
        if not expected or best is None or not valid(best):
            self.report("FAIL", "West route", "CIDR route or effective West IP target is incorrect")
        else:
            self.report("PASS", "West route", f"{WEST_CIDR} and {WEST_IP} via active peering")

    def security_groups(self, instance):
        # Use the primary ENI, not a union across unrelated interfaces.
        primary = next((e for e in instance.get("NetworkInterfaces", [])
                        if e["Attachment"]["DeviceIndex"] == 0), None)
        attached = primary["Groups"] if primary else instance["SecurityGroups"]
        ids = {s["GroupId"] for s in attached}
        if not ids:
            self.report("FAIL", "SG", "No security group on primary interface")
            return
        groups = list(pages(self.ec2.describe_security_groups, "SecurityGroups", GroupIds=sorted(ids)))
        if {g["GroupId"] for g in groups} != ids:
            self.report("ERROR", "SG", "Incomplete group data")
            return
        for direction, key in (("inbound", "IpPermissions"), ("outbound", "IpPermissionsEgress")):
            rules = [rule for g in groups for rule in g[key]]
            for protocol, value, label in (("tcp", 80, "HTTP"), ("icmp", 8, "echo request")):
                level = sg_result(rules, protocol, value)
                detail = {"PASS": "allowed by IPv4 rule", "FAIL": "no matching allow rule",
                          "WARN": "group or prefix list needs review"}[level]
                self.report(level, f"SG {direction} {label}", f"{WEST_IP}: {detail}")
            if any(broad_rule(rule) for rule in rules):
                self.report("WARN", f"SG {direction} scope",
                            "All protocols, CIDR wider than West or unrestricted IPv6")

    def acl(self, vpc, subnet):
        filters = [{"Name": "association.subnet-id", "Values": [subnet]}]
        acls = [a for a in pages(self.ec2.describe_network_acls, "NetworkAcls", Filters=filters)
                if a["VpcId"] == vpc and any(s["SubnetId"] == subnet for s in a["Associations"])]
        if len(acls) != 1:
            self.report("ERROR", "NACL", "Cannot identify the ACL associated with the subnet")
            return
        for egress, direction in ((False, "inbound"), (True, "outbound")):
            rules = sorted((r for r in acls[0]["Entries"] if r["Egress"] == egress
                            and "CidrBlock" in r and ip_address(WEST_IP) in ip_network(r["CidrBlock"])),
                           key=lambda r: r["RuleNumber"])
            for protocol, value, label in (("tcp", 80, "HTTP"), ("icmp", 8, "echo request"),
                                           ("icmp", 0, "echo reply")):
                allowed = acl_result(rules, protocol, value)
                self.report("PASS" if allowed else "FAIL", f"NACL {direction} {label}",
                            f"{WEST_IP}: " + ("allow" if allowed else "deny"))
            level = return_ports(rules)
            self.report(level, f"NACL {direction} HTTP return",
                        {"PASS": "full", "WARN": "partial", "FAIL": "blocked"}[level]
                        + " TCP 1024-65535")
            if any(r["Protocol"] == "-1" and r["CidrBlock"] == "0.0.0.0/0"
                   and r["RuleAction"] == "allow" for r in rules):
                self.report("WARN", f"NACL {direction} scope", "Contains allow-all IPv4 rule")

    def dns(self, vpc, attribute):
        response = self.ec2.describe_vpc_attribute(VpcId=vpc, Attribute=attribute)
        enabled = response[attribute[0].upper() + attribute[1:]]["Value"]
        self.report("PASS" if enabled else "FAIL", attribute, "enabled" if enabled else "disabled")

    def zone(self, vpc):
        route53 = self.session.client("route53")
        zones = pages(route53.list_hosted_zones_by_vpc, "HostedZoneSummaries",
                      VPCId=vpc, VPCRegion=EAST_REGION)
        linked = any(z["Name"].lower().rstrip(".") == ZONE for z in zones)
        self.report("PASS" if linked else "FAIL", "Private Hosted Zone",
                    ZONE + (" associated with East" if linked else " absent from East associations"))

    def run(self, vpc_id=None):
        instance = self.check("EC2", self.instance, vpc_id)
        if not instance:
            return self.findings
        vpc, subnet = instance["VpcId"], instance["SubnetId"]
        if instance["State"]["Name"] == "running":
            self.check("EC2 checks", self.health, instance)
        self.check("IAM", self.role, instance)
        self.check("VPC", self.vpc, vpc)
        self.check("Subnet", self.subnet, vpc, subnet)
        active = self.check("Peering", self.peering, vpc)
        self.check("Route table", self.routes, vpc, subnet, active)
        self.check("SG", self.security_groups, instance)
        self.check("NACL", self.acl, vpc, subnet)
        for attribute in ("enableDnsSupport", "enableDnsHostnames"):
            self.check(attribute, self.dns, vpc, attribute)
        self.check("Private Hosted Zone", self.zone, vpc)
        return self.findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vpc-id", help="Limit lookup to the current East VPC")
    args = parser.parse_args(argv)
    try:
        import boto3
    except ImportError:
        print("ERROR  Install boto3 to run this audit.", file=sys.stderr)
        return 2
    try:
        session = boto3.Session(region_name=EAST_REGION)
        findings = EastAudit(session).run(args.vpc_id)
    except Exception as exc:
        print("ERROR  AWS  " + api_error(exc), file=sys.stderr)
        return 2
    for status, label, detail in findings:
        print(f"{status:<5}  {label}: {detail}")
    levels = ("PASS", "WARN", "FAIL", "ERROR")
    counts = {level: sum(row.status == level for row in findings) for level in levels}
    print("  ".join(f"{level}={count}" for level, count in counts.items()))
    if counts["ERROR"]:
        return 2
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
