"""Unit tests for monitoring.py. These tests do not call AWS."""

import unittest
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import Mock

from monitoring import (
    build_metric_queries,
    collect_report,
    dashboard_summary,
    latest_sample,
    sanitize_error,
)


class MonitoringHelpersTests(unittest.TestCase):
    def test_build_metric_queries_contains_four_expected_metrics(self):
        queries = build_metric_queries("i-0123456789abcdef0")
        self.assertEqual([q["MetricStat"]["Metric"]["MetricName"] for q in queries], [
            "CPUUtilization", "NetworkIn", "NetworkOut", "StatusCheckFailed"
        ])
        self.assertEqual([q["MetricStat"]["Stat"] for q in queries], [
            "Average", "Sum", "Sum", "Maximum"
        ])
        self.assertTrue(all(q["MetricStat"]["Metric"]["Dimensions"][0]["Value"] == "i-0123456789abcdef0" for q in queries))

    def test_build_metric_queries_rejects_invalid_instance_id(self):
        with self.assertRaises(ValueError):
            build_metric_queries("not-an-instance")

    def test_latest_sample_returns_newest_timestamp(self):
        older = datetime(2026, 12, 24, 8, 0, tzinfo=timezone.utc)
        newer = datetime(2026, 12, 24, 8, 5, tzinfo=timezone.utc)
        sample = latest_sample({"Timestamps": [older, newer], "Values": [1.0, 2.0]})
        self.assertEqual(sample["value"], 2.0)
        self.assertEqual(sample["timestamp_utc"], newer.isoformat())

    def test_latest_sample_returns_none_when_data_missing(self):
        self.assertIsNone(latest_sample({"Timestamps": [], "Values": []}))

    def test_collect_report_summarizes_instance_metrics_and_alarm(self):
        ec2 = Mock()
        ec2.meta = SimpleNamespace(region_name="us-west-2")
        ec2.describe_instances.return_value = {
            "Reservations": [{"Instances": [{
                "InstanceId": "i-0123456789abcdef0",
                "State": {"Name": "running"},
                "PrivateIpAddress": "10.1.1.194",
                "InstanceType": "t3.micro",
            }]}]
        }

        cloudwatch = Mock()
        cloudwatch.get_metric_data.return_value = {
            "MetricDataResults": [
                {"Id": "cpu", "Timestamps": [datetime(2026, 12, 24, 8, 5, tzinfo=timezone.utc)], "Values": [12.5], "StatusCode": "Complete"},
                {"Id": "network_in", "Timestamps": [], "Values": [], "StatusCode": "PartialData"},
                {"Id": "network_out", "Timestamps": [], "Values": [], "StatusCode": "PartialData"},
                {"Id": "status_check_failed", "Timestamps": [datetime(2026, 12, 24, 8, 5, tzinfo=timezone.utc)], "Values": [0.0], "StatusCode": "Complete"},
            ]
        }
        cloudwatch.describe_alarms.return_value = {
            "MetricAlarms": [{
                "AlarmName": "ec2-west-cpu-high",
                "StateValue": "OK",
                "StateReason": "Threshold not breached",
                "Threshold": 80.0,
                "ComparisonOperator": "GreaterThanThreshold",
                "Period": 300,
                "EvaluationPeriods": 2,
                "DatapointsToAlarm": 2,
            }]
        }
        cloudwatch.get_dashboard.return_value = {
            "Status": "ACTIVE",
            "DashboardBody": '{"widgets":['
                '{"type":"metric","properties":{"metrics":[["AWS/EC2","CPUUtilization","InstanceId","i-0123456789abcdef0"]]}},'
                '{"type":"metric","properties":{"metrics":[["AWS/EC2","NetworkIn","InstanceId","i-0123456789abcdef0"]]}},'
                '{"type":"metric","properties":{"metrics":[["AWS/EC2","NetworkOut","InstanceId","i-0123456789abcdef0"]]}},'
                '{"type":"metric","properties":{"metrics":[["AWS/EC2","StatusCheckFailed","InstanceId","i-0123456789abcdef0"]]}},'
                '{"type":"alarm","properties":{"alarms":["arn:aws:cloudwatch:us-west-2:123456789012:alarm:ec2-west-cpu-high"]}}'
            ']}'
        }

        fixed_now = datetime(2026, 12, 24, 8, 10, tzinfo=timezone.utc)
        report = collect_report(
            ec2, cloudwatch, "i-0123456789abcdef0", "ec2-west-cpu-high", now=fixed_now
        )

        self.assertEqual(report["instance"]["state"], "running")
        self.assertEqual(report["instance"]["private_ip"], "10.1.1.194")
        self.assertEqual(report["metrics"]["CPUUtilization"]["latest"]["value"], 12.5)
        self.assertEqual(report["metrics"]["StatusCheckFailed"]["latest"]["value"], 0.0)
        self.assertEqual(report["alarm"]["state"], "OK")
        self.assertEqual(report["errors"], [])
        self.assertTrue(report["dashboard"]["available"])
        self.assertEqual(report["dashboard"]["expected_metrics_found"], [
            "CPUUtilization", "NetworkIn", "NetworkOut", "StatusCheckFailed"
        ])
        self.assertEqual(report["dashboard"]["expected_metrics_missing"], [])
        self.assertEqual(report["dashboard"]["referenced_alarms"], ["ec2-west-cpu-high"])
        ec2.describe_instances.assert_called_once_with(InstanceIds=["i-0123456789abcdef0"])
        cloudwatch.describe_alarms.assert_called_once_with(AlarmNames=["ec2-west-cpu-high"])
        cloudwatch.get_dashboard.assert_called_once_with(DashboardName="ec2-west-monitoring-dashboard")

    def test_dashboard_missing_metrics_and_denied_access_are_reported_safely(self):
        from botocore.exceptions import ClientError

        body = '{"widgets":[{"properties":{"metrics":[["AWS/EC2","CPUUtilization","InstanceId","i-1"]]}}]}'
        cloudwatch = Mock()
        cloudwatch.get_dashboard.side_effect = [
            {"Status": "ACTIVE", "DashboardBody": body},
            ClientError({"Error": {"Code": "AccessDenied", "Message": "Denied for 123456789012"}}, "GetDashboard"),
        ]
        ok = dashboard_summary(cloudwatch, "ec2-west-monitoring-dashboard")
        self.assertEqual(ok["expected_metrics_found"], ["CPUUtilization"])
        self.assertNotIn("CPUUtilization", ok["expected_metrics_missing"])
        self.assertEqual(len(ok["expected_metrics_missing"]), 3)

        denied = dashboard_summary(cloudwatch, "ec2-west-monitoring-dashboard")
        self.assertFalse(denied["available"])
        self.assertEqual(denied["error"]["code"], "AccessDenied")
        self.assertNotIn("123456789012", denied["error"]["message"])
        self.assertNotIn("arn:aws", denied["error"]["message"])

    def test_permission_errors_are_isolated_across_sections(self):
        from botocore.exceptions import ClientError

        denied = ClientError({"Error": {"Code": "AccessDenied", "Message": "Not authorized for 123456789012"}}, "GetMetricData")
        ec2 = Mock()
        ec2.meta = SimpleNamespace(region_name="us-west-2")
        ec2.describe_instances.return_value = {
            "Reservations": [{"Instances": [{
                "InstanceId": "i-0123456789abcdef0",
                "State": {"Name": "running"},
                "PrivateIpAddress": "10.1.1.194",
                "InstanceType": "t3.micro",
            }]}]
        }
        cloudwatch = Mock()
        cloudwatch.get_metric_data.side_effect = denied
        cloudwatch.describe_alarms.side_effect = denied
        cloudwatch.get_dashboard.return_value = {"Status": "ACTIVE", "DashboardBody": "{}"}

        report = collect_report(ec2, cloudwatch, "i-0123456789abcdef0", "ec2-west-cpu-high", dashboard_name=None)
        self.assertEqual(report["instance"]["state"], "running")
        self.assertEqual(report["metrics"], {})
        self.assertIsNone(report["alarm"])
        self.assertEqual([e["section"] for e in report["errors"]], ["metrics", "alarm"])
        self.assertTrue(all("123456789012" not in str(e) for e in report["errors"]))

    def test_sanitize_error_redacts_identifiers(self):
        from botocore.exceptions import ClientError

        err = Exception("User user@example.com failed with 123456789012 on arn:aws:iam::123456789012:role/LabRole")
        result = sanitize_error(err)
        self.assertNotIn("LabRole", result["message"])
        self.assertNotIn("local-detail", sanitize_error(OSError("local-detail"))["message"])

        sdk_error = ClientError(
            {"Error": {"Code": "AccessDenied", "Message": "private-detail"}},
            "GetMetricData",
        )
        self.assertNotIn("private-detail", str(sanitize_error(sdk_error)))
        self.assertNotIn("user@example.com", result["message"])
        self.assertNotIn("123456789012", result["message"])
        self.assertNotIn("arn:aws", result["message"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
