"""Offline tests: all service clients are mocks. No credentials, SDK or network required."""

from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
from unittest.mock import Mock, call, patch
import sys
import unittest

import network_audit as audit


class Denied(Exception):
    response = {"Error": {"Code": "AccessDenied", "Message": "PRIVATE_MESSAGE"}}


def rule(protocol, port, cidr=audit.WEST_CIDR):
    return {"IpProtocol": protocol, "FromPort": port, "ToPort": -1 if protocol == "icmp" else port,
            "IpRanges": [{"CidrIp": cidr}]}


def entry(number, egress, protocol="-1", action="allow", cidr=audit.WEST_CIDR):
    return {"RuleNumber": number, "Egress": egress, "Protocol": protocol,
            "RuleAction": action, "CidrBlock": cidr}


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.ec2 = Mock(spec_set=[
            "describe_instances", "describe_instance_status", "describe_vpcs", "describe_subnets",
            "describe_vpc_peering_connections", "describe_route_tables", "describe_security_groups",
            "describe_network_acls", "describe_vpc_attribute",
        ])
        self.iam = Mock(spec_set=["get_instance_profile"])
        self.dns = Mock(spec_set=["list_hosted_zones_by_vpc"])
        self.session = Mock()
        self.session.client.side_effect = {"ec2": self.ec2, "iam": self.iam, "route53": self.dns}.__getitem__
        self.instance = {
            "InstanceId": "i-east", "VpcId": "vpc-east", "SubnetId": "subnet-east",
            "State": {"Name": "running"}, "PrivateIpAddress": audit.EAST_IP,
            "SecurityGroups": [{"GroupId": "sg-east"}],
            "MetadataOptions": {"HttpTokens": "required", "HttpEndpoint": "enabled", "State": "applied"},
            "IamInstanceProfile": {"Arn": "arn:aws:iam::example:instance-profile/lab/EastProfile"},
        }
        self.ec2.describe_instances.return_value = {"Reservations": [{"Instances": [self.instance]}]}
        self.ec2.describe_instance_status.return_value = {"InstanceStatuses": [
            {"InstanceId": "i-east", "SystemStatus": {"Status": "ok"}, "InstanceStatus": {"Status": "ok"}}
        ]}
        self.iam.get_instance_profile.return_value = {"InstanceProfile": {"Roles": [{"RoleName": "LabRole"}]}}
        self.ec2.describe_vpcs.return_value = {"Vpcs": [{"CidrBlock": audit.EAST_CIDR, "State": "available"}]}
        self.ec2.describe_subnets.return_value = {"Subnets": [
            {"CidrBlock": "10.0.1.0/24", "VpcId": "vpc-east", "State": "available"}
        ]}
        self.peer = {
            "RequesterVpcInfo": {"VpcId": "vpc-east", "CidrBlock": audit.EAST_CIDR, "Region": "us-east-1"},
            "AccepterVpcInfo": {"VpcId": "vpc-west", "CidrBlock": audit.WEST_CIDR, "Region": "us-west-2"},
            "Status": {"Code": "active"}, "VpcPeeringConnectionId": "pcx-current",
        }
        self.ec2.describe_vpc_peering_connections.return_value = {"VpcPeeringConnections": [self.peer]}
        self.table = {
            "Associations": [{"SubnetId": "subnet-east", "Main": False}],
            "Routes": [{"DestinationCidrBlock": audit.EAST_CIDR, "GatewayId": "local", "State": "active"},
                       {"DestinationCidrBlock": audit.WEST_CIDR, "VpcPeeringConnectionId": "pcx-current",
                        "State": "active"}],
        }
        self.ec2.describe_route_tables.return_value = {"RouteTables": [self.table]}
        self.group = {"GroupId": "sg-east", "IpPermissions": [rule("tcp", 80), rule("icmp", 8)],
                      "IpPermissionsEgress": [rule("tcp", 80), rule("icmp", 8)]}
        self.ec2.describe_security_groups.return_value = {"SecurityGroups": [self.group]}
        self.acl = {"VpcId": "vpc-east", "Associations": [{"SubnetId": "subnet-east"}],
                    "Entries": [entry(100, False), entry(100, True)]}
        self.ec2.describe_network_acls.return_value = {"NetworkAcls": [self.acl]}
        self.ec2.describe_vpc_attribute.return_value = {
            "EnableDnsSupport": {"Value": True}, "EnableDnsHostnames": {"Value": True}}
        self.dns.list_hosted_zones_by_vpc.return_value = {"HostedZoneSummaries": [{"Name": "app.internal."}]}

    def results(self, vpc_id=None):
        rows = audit.EastAudit(self.session).run(vpc_id)
        self.assertEqual(len(rows), len({r.check for r in rows}), rows)
        return {r.check: r.status for r in rows}

    def cli(self):
        output = StringIO()
        sdk = Mock()
        sdk.Session.return_value = self.session
        with patch.dict(sys.modules, {"boto3": sdk}), redirect_stdout(output), redirect_stderr(output):
            rc = audit.main([])
        sdk.Session.assert_called_once_with(region_name="us-east-1")
        return rc, output.getvalue()

    def test_correct_configuration_and_scoped_lookups(self):
        result = self.results()
        self.assertEqual(set(result.values()), {"PASS"}, result)
        self.assertIn("NACL outbound HTTP return", result)
        self.assertIn("SG inbound echo request", result)
        self.assertIn("IAM", result)
        self.ec2.describe_instances.assert_called_once_with(
            Filters=[{"Name": "private-ip-address", "Values": ["10.0.1.10"]}])
        self.iam.get_instance_profile.assert_called_once_with(InstanceProfileName="EastProfile")
        self.ec2.describe_network_acls.assert_called_once_with(
            Filters=[{"Name": "association.subnet-id", "Values": ["subnet-east"]}])
        self.dns.list_hosted_zones_by_vpc.assert_called_once_with(VPCId="vpc-east", VPCRegion="us-east-1")
        self.ec2.describe_vpc_attribute.assert_has_calls([
            call(VpcId="vpc-east", Attribute="enableDnsSupport"),
            call(VpcId="vpc-east", Attribute="enableDnsHostnames")])

    def test_wrong_source_ip_and_ambiguous_instance_stop_discovery(self):
        instances = self.ec2.describe_instances.return_value["Reservations"][0]["Instances"]
        instances.append(dict(self.instance, InstanceId="i-other", VpcId="vpc-other"))
        self.assertEqual(self.results(), {"EC2": "ERROR"})
        self.ec2.describe_route_tables.assert_not_called()
        self.assertEqual(self.results("vpc-east")["EC2"], "PASS")
        self.instance["PrivateIpAddress"] = audit.WEST_IP
        self.assertEqual(self.results("vpc-east"), {"EC2": "FAIL"})

    def test_stopped_instance_still_audits_network(self):
        self.instance["State"]["Name"] = "stopped"
        result = self.results()
        self.assertEqual(result["EC2"], "FAIL")
        self.ec2.describe_instance_status.assert_not_called()
        self.assertEqual(result["Private Hosted Zone"], "PASS")

    def test_ec2_health_and_exposure(self):
        self.ec2.describe_instance_status.return_value["InstanceStatuses"][0]["SystemStatus"]["Status"] = "impaired"
        self.instance["PublicIpAddress"] = "192.0.2.25"
        self.instance["MetadataOptions"]["HttpTokens"] = "optional"
        result = self.results()
        self.assertEqual(result["EC2 checks"], "FAIL")
        self.assertEqual(result["IPv4"], "WARN")
        self.assertEqual(result["IMDSv2"], "WARN")

    def test_missing_profile_and_custom_role(self):
        self.iam.get_instance_profile.return_value["InstanceProfile"]["Roles"][0]["RoleName"] = "Custom"
        self.assertEqual(self.results()["IAM"], "WARN")
        del self.instance["IamInstanceProfile"]
        self.iam.reset_mock()
        self.assertEqual(self.results()["IAM"], "WARN")
        self.iam.get_instance_profile.assert_not_called()

    def test_wrong_cidr_and_wrong_subnet(self):
        self.ec2.describe_vpcs.return_value["Vpcs"][0]["CidrBlock"] = "10.2.0.0/16"
        self.ec2.describe_subnets.return_value["Subnets"][0]["CidrBlock"] = "10.0.2.0/24"
        result = self.results()
        self.assertEqual(result["VPC"], "FAIL")
        self.assertEqual(result["Subnet"], "FAIL")

    def test_unrelated_or_inactive_peering_is_not_accepted(self):
        for field, value in (("Region", "us-east-2"), ("CidrBlock", "10.2.0.0/16")):
            with self.subTest(field=field), patch.dict(self.peer["AccepterVpcInfo"], {field: value}):
                self.assertEqual(self.results()["Peering"], "FAIL")
        self.peer["Status"]["Code"] = "pending-acceptance"
        self.assertEqual(self.results()["Peering"], "FAIL")

    def test_reversed_peering_and_pagination(self):
        self.peer["RequesterVpcInfo"], self.peer["AccepterVpcInfo"] = (
            self.peer["AccepterVpcInfo"], self.peer["RequesterVpcInfo"])
        self.ec2.describe_vpc_peering_connections.side_effect = [
            {"VpcPeeringConnections": []}, {"VpcPeeringConnections": [], "NextToken": "more"},
            {"VpcPeeringConnections": [self.peer]}]
        self.assertEqual(self.results()["West route"], "PASS")
        self.assertEqual(self.ec2.describe_vpc_peering_connections.call_args.kwargs["NextToken"], "more")

    def test_effective_table_explicit_before_main_and_implicit_fallback(self):
        main = dict(self.table, Associations=[{"Main": True}])
        self.ec2.describe_route_tables.return_value["RouteTables"].insert(0, main)
        self.assertEqual(self.results()["Route table"], "PASS")
        self.table["Associations"] = [{"SubnetId": "subnet-other"}]
        result = self.results()
        self.assertEqual(result["Route table"], "WARN")
        self.assertEqual(result["West route"], "PASS")

    def test_wrong_target_blackhole_and_longest_prefix(self):
        route = self.table["Routes"][1]
        with patch.dict(route, VpcPeeringConnectionId="pcx-unrelated"):
            self.assertEqual(self.results()["West route"], "FAIL")
        with patch.dict(route, State="blackhole"):
            self.assertEqual(self.results()["West route"], "FAIL")
        self.table["Routes"].append({"DestinationCidrBlock": audit.WEST_IP + "/32",
                                     "GatewayId": "local", "State": "active"})
        self.assertEqual(self.results()["West route"], "FAIL")

    def test_permissive_rules_warn_without_failing_flow_checks(self):
        self.group["IpPermissions"] = [{"IpProtocol": "-1", "IpRanges": [{"CidrIp": "0.0.0.0/0"}]}]
        self.acl["Entries"][1]["CidrBlock"] = "0.0.0.0/0"
        code, output = self.cli()
        self.assertEqual(code, 0)
        self.assertIn("WARN   SG inbound scope", output)
        self.assertIn("WARN   NACL outbound scope", output)
        self.assertIn("PASS   SG inbound HTTP", output)
        self.assertIn("FAIL=0", output)

    def test_groups_are_aggregated_and_references_are_inconclusive(self):
        extra = {"GroupId": "sg-extra", "IpPermissions": [self.group["IpPermissions"].pop()],
                 "IpPermissionsEgress": []}
        self.instance["SecurityGroups"].append({"GroupId": "sg-extra"})
        self.ec2.describe_security_groups.return_value["SecurityGroups"].append(extra)
        self.group["IpPermissionsEgress"] = [dict(rule("tcp", 80), IpRanges=[],
                                                  PrefixListIds=[{"PrefixListId": "pl-test"}])]
        result = self.results()
        self.assertEqual(result["SG inbound echo request"], "PASS")
        self.assertEqual(result["SG outbound HTTP"], "WARN")
        self.assertEqual(result["SG outbound echo request"], "FAIL")

    def test_acl_first_match_and_stateless_return_traffic(self):
        self.acl["Entries"].extend([
            dict(entry(80, True, "1", "deny"), IcmpTypeCode={"Type": 0, "Code": 0}),
            dict(entry(90, False, "6", "deny"), PortRange={"From": 1024, "To": 65535}),
            entry(110, False, "-1", "deny")])
        result = self.results()
        self.assertEqual(result["NACL outbound echo reply"], "FAIL")
        self.assertEqual(result["NACL outbound echo request"], "PASS")
        self.assertEqual(result["NACL inbound HTTP return"], "FAIL")
        self.assertEqual(result["NACL inbound HTTP"], "PASS")

    def test_acl_partial_port_range_warns(self):
        self.acl["Entries"].append(dict(entry(1, True, "6", "deny"), PortRange={"From": 2000, "To": 2000}))
        self.assertEqual(self.results()["NACL outbound HTTP return"], "WARN")

    def test_dns_flags_and_zone_exact_match(self):
        self.ec2.describe_vpc_attribute.return_value["EnableDnsHostnames"]["Value"] = False
        self.dns.list_hosted_zones_by_vpc.return_value = {"HostedZoneSummaries": [{"Name": "other.app.internal."}]}
        result = self.results()
        self.assertEqual(result["enableDnsSupport"], "PASS")
        self.assertEqual(result["enableDnsHostnames"], "FAIL")
        self.assertEqual(result["Private Hosted Zone"], "FAIL")

    def test_cross_account_zone_on_second_page(self):
        self.dns.list_hosted_zones_by_vpc.side_effect = [
            {"HostedZoneSummaries": [], "NextToken": "next"},
            {"HostedZoneSummaries": [{"Name": "App.INTERNAL.", "Owner": {"OwningAccount": "private"}}]}]
        self.assertEqual(self.results()["Private Hosted Zone"], "PASS")
        self.dns.list_hosted_zones_by_vpc.assert_called_with(VPCId="vpc-east", VPCRegion="us-east-1",
                                                             NextToken="next")

    def test_denied_calls_are_isolated_and_messages_stay_private(self):
        self.iam.get_instance_profile.side_effect = Denied("PRIVATE_MESSAGE")
        self.dns.list_hosted_zones_by_vpc.side_effect = Denied("PRIVATE_MESSAGE")
        self.ec2.describe_vpc_attribute.side_effect = [Denied(), {"EnableDnsHostnames": {"Value": True}}]
        code, output = self.cli()
        self.assertEqual(code, 2)
        self.assertEqual(output.count("AccessDenied"), 3)
        self.assertNotIn("PRIVATE_MESSAGE", output)
        self.assertIn("PASS   enableDnsHostnames", output)
        self.assertIn("PASS   West route", output)
        self.assertIn("FAIL=0", output)

    def test_denied_peering_is_not_inferred_from_route(self):
        self.ec2.describe_vpc_peering_connections.side_effect = Denied()
        results = self.results()
        self.assertEqual(results["Peering"], "ERROR")
        self.assertEqual(results["West route"], "ERROR")
        self.assertEqual(results["Local route"], "PASS")

    def test_discovery_denied_and_client_failure_hide_exception_details(self):
        self.ec2.describe_instances.side_effect = Denied()
        self.assertEqual(self.results(), {"EC2": "ERROR"})
        self.session.client.side_effect = RuntimeError("PRIVATE_MESSAGE")
        code, output = self.cli()
        self.assertEqual(code, 2)
        self.assertNotIn("PRIVATE_MESSAGE", output)

    def test_only_primary_interface_groups_apply(self):
        self.instance["NetworkInterfaces"] = [
            {"Attachment": {"DeviceIndex": 1}, "Groups": [{"GroupId": "sg-secondary"}],
             "Association": {"PublicIp": "192.0.2.5"}},
            {"Attachment": {"DeviceIndex": 0}, "Groups": [{"GroupId": "sg-east"}]}]
        self.instance["SecurityGroups"] = [{"GroupId": "sg-secondary"}]
        findings = self.results()
        self.assertEqual(findings["IPv4"], "WARN")
        self.assertEqual(findings["SG inbound HTTP"], "PASS")
        self.ec2.describe_security_groups.assert_called_once_with(GroupIds=["sg-east"])

    def test_management_rule_and_broad_cidr_do_not_mask_http_result(self):
        self.group["IpPermissions"].extend([
            dict(rule("tcp", 22), IpRanges=[], UserIdGroupPairs=[{"GroupId": "sg-admin"}]),
            rule("tcp", 80, "10.0.0.0/8")])
        result = self.results()
        self.assertEqual(result["SG inbound scope"], "WARN")
        self.assertEqual(result["SG inbound HTTP"], "PASS")

    def test_subnet_permission_denied_does_not_change_vpc_result(self):
        self.ec2.describe_subnets.side_effect = Denied()
        result = self.results()
        self.assertEqual(result["VPC"], "PASS")
        self.assertEqual(result["Subnet"], "ERROR")
        self.assertEqual(result["NACL inbound HTTP"], "PASS")

    def test_deny_by_default_and_unrelated_acl_are_distinct(self):
        self.acl["Entries"] = [entry(100, True), entry(90, False, cidr="10.0.0.0/16")]
        self.assertEqual(self.results()["NACL inbound HTTP"], "FAIL")
        self.acl["Associations"][0]["SubnetId"] = "subnet-other"
        self.assertEqual(self.results()["NACL"], "ERROR")

    def test_exit_code_for_config_failure(self):
        self.group["IpPermissions"] = [rule("tcp", 80, "10.0.0.0/16")]
        self.assertEqual(self.cli()[0], 1)


if __name__ == "__main__":
    unittest.main()
