"""Preview or run one Week 02 AWS CLI step against existing VPCs."""

import argparse
import ipaddress
import json
import re
import shlex
import subprocess
import sys

EAST, WEST = "us-east-1", "us-west-2"
PHASES = {
    "request": (EAST, "east_vpc west_vpc west_account"),
    "accept": (WEST, "peering"),
    "route-east": (EAST, "east_rt peering"),
    "route-west": (WEST, "west_rt peering"),
    "create-zone-west": (WEST, "west_vpc caller_reference"),
    "authorize-east": (WEST, "zone east_vpc"),
    "associate-east": (EAST, "zone east_vpc"),
    "verify-zone-west": (WEST, "zone"),
    "verify-zone-east": (EAST, "east_vpc"),
    "revoke-east-auth": (WEST, "zone east_vpc"),
    "records-west": (WEST, "zone"),
}
FORMATS = {
    "east_vpc": r"vpc-[0-9a-f]+",
    "west_vpc": r"vpc-[0-9a-f]+",
    "west_account": r"[0-9]{12}",
    "east_rt": r"rtb-[0-9a-f]+",
    "west_rt": r"rtb-[0-9a-f]+",
    "peering": r"pcx-[0-9a-f]+",
    "zone": r"Z[A-Z0-9]+",
    "caller_reference": r"[A-Za-z0-9_.-]{1,128}",
}


def aws_prefix(args):
    region, _ = PHASES[args.phase]
    cmd = ["aws", "--region", region, "--no-cli-pager"]
    if args.profile:
        cmd += ["--profile", args.profile]
    return cmd


def build_command(args):
    _, fields = PHASES[args.phase]
    values = {field: getattr(args, field) for field in fields.split()}
    for field, value in values.items():
        if value is None or not re.fullmatch(FORMATS[field], value):
            raise ValueError(f"Missing or invalid --{field.replace('_', '-')}")
    cmd = aws_prefix(args)

    if args.phase == "request":
        return cmd + [
            "ec2", "create-vpc-peering-connection", "--vpc-id", values["east_vpc"],
            "--peer-vpc-id", values["west_vpc"], "--peer-owner-id", values["west_account"],
            "--peer-region", WEST, "--query", "VpcPeeringConnection.VpcPeeringConnectionId",
            "--output", "text",
        ]
    if args.phase == "accept":
        return cmd + ["ec2", "accept-vpc-peering-connection",
                      "--vpc-peering-connection-id", values["peering"]]
    if args.phase.startswith("route-"):
        east = args.phase == "route-east"
        return cmd + [
            "ec2", "create-route", "--route-table-id", values["east_rt" if east else "west_rt"],
            "--destination-cidr-block", "10.1.0.0/16" if east else "10.0.0.0/16",
            "--vpc-peering-connection-id", values["peering"],
        ]
    if args.phase == "create-zone-west":
        return cmd + [
            "route53", "create-hosted-zone", "--name", "app.internal",
            "--caller-reference", values["caller_reference"], "--hosted-zone-config",
            "PrivateZone=true", "--vpc", f"VPCRegion={WEST},VPCId={values['west_vpc']}",
        ]
    if args.phase == "verify-zone-west":
        return cmd + ["route53", "get-hosted-zone", "--id", values["zone"]]
    if args.phase == "verify-zone-east":
        return cmd + ["route53", "list-hosted-zones-by-vpc", "--vpc-id",
                      values["east_vpc"], "--vpc-region", EAST]
    if args.phase == "records-west":
        changes = [
            {"Action": "CREATE", "ResourceRecordSet": {
                "Name": name, "Type": "A", "TTL": 60,
                "ResourceRecords": [{"Value": address}],
            }}
            for name, address in (("a.app.internal.", str(args.east_ip)),
                                  ("b.app.internal.", str(args.west_ip)))
        ]
        return cmd + [
            "route53", "change-resource-record-sets", "--hosted-zone-id", values["zone"],
            "--change-batch", json.dumps({"Changes": changes}),
        ]
    operation = {
        "authorize-east": "create-vpc-association-authorization",
        "associate-east": "associate-vpc-with-hosted-zone",
        "revoke-east-auth": "delete-vpc-association-authorization",
    }[args.phase]
    return cmd + ["route53", operation, "--hosted-zone-id", values["zone"],
                  "--vpc", f"VPCRegion={EAST},VPCId={values['east_vpc']}"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=PHASES)
    for field in FORMATS:
        parser.add_argument(f"--{field.replace('_', '-')}")
    parser.add_argument("--profile", help="Use an existing AWS CLI profile")
    parser.add_argument("--east-ip", type=ipaddress.IPv4Address, default="10.0.1.10")
    parser.add_argument("--west-ip", type=ipaddress.IPv4Address, default="10.1.1.194")
    parser.add_argument("--expected-account", help="12-digit AWS Account ID required for --apply")
    parser.add_argument("--apply", action="store_true", help="Actually invoke the AWS CLI")
    args = parser.parse_args()
    for side, subnet in (("east", "10.0.1.0/24"), ("west", "10.1.1.0/24")):
        if getattr(args, f"{side}_ip") not in ipaddress.IPv4Network(subnet):
            parser.error(f"--{side}-ip must be in {subnet}")
    try:
        cmd = build_command(args)
    except ValueError as error:
        parser.error(str(error))
    if not args.apply:
        print("Preview: " + shlex.join(cmd))
        return 0
    if not args.expected_account or not re.fullmatch(r"[0-9]{12}", args.expected_account):
        parser.error("--apply requires --expected-account with 12 digits")
    identity = aws_prefix(args) + [
        "sts", "get-caller-identity", "--query", "Account", "--output", "text",
    ]
    try:
        account = subprocess.run(
            identity, check=True, capture_output=True, text=True, timeout=30,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        print("FAIL: AWS caller identity could not be verified", file=sys.stderr)
        return 1
    if account != args.expected_account:
        print(f"FAIL: Expected AWS account {args.expected_account}; STS returned {account!r}",
              file=sys.stderr)
        return 1
    try:
        return subprocess.run(cmd, check=False).returncode
    except OSError as error:
        print(f"AWS CLI could not start: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
