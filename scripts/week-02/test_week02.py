"""Offline regression tests. AWS CLI, network requests and ping are mocked."""

import contextlib
import io
import json
import shlex
import subprocess
import unittest
from unittest.mock import Mock, patch

import configure
import verify


class ConfigureTests(unittest.TestCase):
    def setUp(self):
        self.runner = self.enterContext(patch.object(configure.subprocess, "run"))
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))
        self.enterContext(contextlib.redirect_stderr(io.StringIO()))

    def run_phase(self, *options):
        args = ["configure.py", "accept", "--peering", "pcx-123", "--profile", "west", *options]
        with patch.object(configure.sys, "argv", args):
            return configure.main()

    def test_preview_invokes_no_cli(self):
        self.assertEqual(self.run_phase(), 0)
        self.runner.assert_not_called()

    def test_apply_requires_account(self):
        with self.assertRaises(SystemExit) as error:
            self.run_phase("--apply")
        self.assertEqual(error.exception.code, 2)
        self.runner.assert_not_called()

    def test_account_mismatch_invokes_only_sts(self):
        self.runner.return_value = Mock(stdout="000000000002\n")
        self.assertEqual(self.run_phase("--apply", "--expected-account", "000000000001"), 1)
        self.runner.assert_called_once()
        self.assertEqual(self.runner.call_args.args[0][-6:],
                         ["sts", "get-caller-identity", "--query", "Account", "--output", "text"])

    def test_sts_failure_stops_before_mutation(self):
        self.runner.side_effect = subprocess.CalledProcessError(1, ["aws", "sts"])
        self.assertEqual(self.run_phase("--apply", "--expected-account", "000000000001"), 1)
        self.runner.assert_called_once()

    def test_match_uses_same_region_and_profile(self):
        self.runner.side_effect = [Mock(stdout="000000000001\n"), Mock(returncode=0)]
        self.assertEqual(self.run_phase("--apply", "--expected-account", "000000000001"), 0)
        first, second = (item.args[0] for item in self.runner.call_args_list)
        self.assertEqual(first[:6], ["aws", "--region", "us-west-2", "--no-cli-pager", "--profile", "west"])
        self.assertEqual(first[:6], second[:6])
        self.assertEqual(second[6:8], ["ec2", "accept-vpc-peering-connection"])

    def test_custom_ips_set_route53_records(self):
        buf = io.StringIO()
        args = ["configure.py", "records-west", "--zone", "Z123",
                "--east-ip", "10.0.1.20", "--west-ip", "10.1.1.21"]
        with patch.object(configure.sys, "argv", args), contextlib.redirect_stdout(buf):
            self.assertEqual(configure.main(), 0)
        batch = json.loads(shlex.split(buf.getvalue())[-1])
        self.assertEqual(
            [change["ResourceRecordSet"]["ResourceRecords"][0]["Value"]
             for change in batch["Changes"]],
            ["10.0.1.20", "10.1.1.21"],
        )
        self.assertTrue(all(change["ResourceRecordSet"]["TTL"] == 60 for change in batch["Changes"]))
        self.runner.assert_not_called()


class VerifyTests(unittest.TestCase):
    def test_wrong_source_fails_before_network_checks(self):
        addresses = [{"addr_info": [{"family": "inet", "local": "10.1.1.194"}]}]
        output = io.StringIO()
        with patch.object(verify.sys, "argv", ["verify.py", "east"]), \
                patch.object(verify.subprocess, "run", return_value=Mock(stdout=json.dumps(addresses))), \
                patch.object(verify, "resolve") as dns, patch.object(verify, "ping") as ping, \
                patch.object(verify, "check_http") as http, contextlib.redirect_stdout(output):
            self.assertEqual(verify.main(), 1)
        self.assertIn("FAIL  Source east", output.getvalue())
        for check in (dns, ping, http):
            check.assert_not_called()

    def test_custom_source_peer_and_dns_ips_on_both_sides(self):
        for side in ("east", "west"):
            with self.subTest(side=side):
                own, peer = (("10.0.1.20", "10.1.1.21") if side == "east"
                             else ("10.1.1.21", "10.0.1.20"))
                peer_name = "b.app.internal" if side == "east" else "a.app.internal"
                message = f"Hello from EC2 {'West' if side == 'east' else 'East'}!"
                args = ["verify.py", side, "--east-ip", "10.0.1.20", "--west-ip", "10.1.1.21"]
                with patch.object(verify.sys, "argv", args), \
                        patch.object(verify, "check_source", return_value=(True, "mock")) as source, \
                        patch.object(verify, "resolve", return_value=(True, "mock")) as dns, \
                        patch.object(verify, "ping", return_value=(True, "mock")), \
                        patch.object(verify, "check_http", return_value=(True, "mock")) as http, \
                        contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(verify.main(), 0)
                source.assert_called_once_with(own, peer)
                dns.assert_any_call("a.app.internal", "10.0.1.20")
                dns.assert_any_call("b.app.internal", "10.1.1.21")
                http.assert_any_call(peer, message)
                http.assert_any_call(peer_name, message)

    def test_packet_loss_fails(self):
        for received, loss, expected in [(4, 0, True), (3, 25, False)]:
            output = Mock(returncode=0, stdout=f"4 packets transmitted, {received} received, {loss}% packet loss")
            with patch.object(verify.subprocess, "run", return_value=output) as ping:
                self.assertEqual(verify.ping("10.1.1.194")[0], expected)
                self.assertEqual(ping.call_args.kwargs["timeout"], 15)

    def test_http_requires_status_and_expected_body(self):
        for status, body, expected in [
            (200, b"<h1>Hello from EC2 West!</h1>", True),
            (200, b"<h1>Hello from EC2 East!</h1>", False),
            (503, b"<h1>Hello from EC2 West!</h1>", False),
        ]:
            with self.subTest(status=status, expected=expected), \
                    patch.object(verify.http.client, "HTTPConnection") as connection:
                response = connection.return_value.getresponse.return_value
                response.status, response.reason, response.read.return_value = status, "mock", body
                self.assertEqual(verify.check_http("b.app.internal", "Hello from EC2 West!")[0], expected)
                connection.assert_called_once_with("b.app.internal", 80, timeout=10)
                connection.return_value.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
