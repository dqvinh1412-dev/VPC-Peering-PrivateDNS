"""Run from either Amazon Linux EC2 instance to verify the opposite peer."""

import argparse
import http.client
import ipaddress
import json
import os
import re
import socket
import subprocess
import sys

HOSTS = {"east": "a.app.internal", "west": "b.app.internal"}


def check_source(expected, opposite):
    try:
        result = subprocess.run(
            ["ip", "-j", "-4", "address", "show", "scope", "global"],
            capture_output=True, text=True, check=True, timeout=5,
        )
        addresses = {
            address["local"] for interface in json.loads(result.stdout)
            for address in interface.get("addr_info", []) if address["family"] == "inet"
        }
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as error:
        return False, f"Cannot read source IPv4 addresses: {error}"
    detected = ", ".join(sorted(addresses)) or "none"
    return expected in addresses and opposite not in addresses, (
        f"expected {expected}; detected {detected}"
    )


def resolve(name, expected):
    try:
        actual = {item[4][0] for item in socket.getaddrinfo(name, None, socket.AF_INET)}
        return actual == {expected}, f"IPv4={', '.join(sorted(actual))}; expected={expected}"
    except OSError as error:
        return False, str(error)


def ping(target):
    try:
        output = subprocess.run(
            ["ping", "-n", "-c", "4", "-W", "2", target],
            capture_output=True, text=True, timeout=15,
            env={**os.environ, "LC_ALL": "C"}, check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        return False, str(error)
    summary = next((line for line in output.stdout.splitlines()
                    if "packets transmitted" in line), "")
    passed = output.returncode == 0 and bool(re.search(
        r"\b4 packets transmitted, 4 (?:packets )?received,.*\b0% packet loss\b", summary,
    ))
    return passed, summary or output.stderr.strip() or f"exit={output.returncode}"


def check_http(target, expected_message):
    conn = http.client.HTTPConnection(target, 80, timeout=10)
    try:
        conn.request("GET", "/")
        response = conn.getresponse()
        status = f"{response.status} {response.reason}"
        if response.status != 200:
            return False, status
        body = response.read(65536)
        if expected_message.encode() not in body:
            return False, f"{status}; missing {expected_message!r}"
        return True, f"{status}; found {expected_message!r}"
    except (OSError, http.client.HTTPException) as error:
        return False, str(error)
    finally:
        conn.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("side", choices=HOSTS, help="Origin instance side")
    parser.add_argument("--east-ip", type=ipaddress.IPv4Address, default="10.0.1.10")
    parser.add_argument("--west-ip", type=ipaddress.IPv4Address, default="10.1.1.194")
    args = parser.parse_args()
    addresses = {"east": str(args.east_ip), "west": str(args.west_ip)}
    for side, subnet in (("east", "10.0.1.0/24"), ("west", "10.1.1.0/24")):
        if ipaddress.IPv4Address(addresses[side]) not in ipaddress.IPv4Network(subnet):
            parser.error(f"--{side}-ip must be in {subnet}")
    peer = "west" if args.side == "east" else "east"
    peer_name = HOSTS[peer]
    peer_ip = addresses[peer]
    expected_message = f"Hello from EC2 {peer.title()}!"
    results = []

    def report(label, result):
        ok, detail = result
        results.append(ok)
        print(f"{'PASS' if ok else 'FAIL'}  {label}  {detail}")
        return ok

    if not report(f"Source {args.side}", check_source(addresses[args.side], peer_ip)):
        return 1
    resolved = {name: report(f"DNS {name}", resolve(name, addresses[side]))
                for side, name in HOSTS.items()}
    report(f"Ping {peer_ip}", ping(peer_ip))
    report(f"HTTP {peer_ip}", check_http(peer_ip, expected_message))
    if resolved[peer_name]:
        report(f"Ping {peer_name}", ping(peer_name))
        report(f"HTTP {peer_name}", check_http(peer_name, expected_message))
    else:
        print(f"SKIP  Ping and HTTP {peer_name}  DNS did not match the expected peer")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
