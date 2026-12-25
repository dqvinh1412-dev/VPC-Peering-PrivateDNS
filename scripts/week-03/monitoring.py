#!/usr/bin/env python3
"""Read-only EC2 and CloudWatch monitoring helper for the Week 03 project.

Credentials are loaded through boto3's standard credential provider chain.
Do not put access keys, secret keys, session tokens, or PEM files in this file.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from typing import Any

try:
    import boto3
    from botocore.exceptions import BotoCoreError, ClientError
except ImportError:  # Allows unit tests to import pure helper functions without boto3.
    boto3 = None  # type: ignore[assignment]
    BotoCoreError = Exception  # type: ignore[assignment,misc]
    ClientError = Exception  # type: ignore[assignment,misc]

DEFAULT_REGION = "us-west-2"
DEFAULT_INSTANCE_ID = "i-0fd741ecc4f0bf8e4"
DEFAULT_ALARM_NAME = "ec2-west-cpu-high"
DEFAULT_DASHBOARD_NAME = "ec2-west-monitoring-dashboard"
DEFAULT_LOOKBACK_MINUTES = 30
PERIOD_SECONDS = 300

METRIC_SPECS: tuple[dict[str, str], ...] = (
    {"id": "cpu", "name": "CPUUtilization", "stat": "Average", "unit": "Percent"},
    {"id": "network_in", "name": "NetworkIn", "stat": "Sum", "unit": "Bytes"},
    {"id": "network_out", "name": "NetworkOut", "stat": "Sum", "unit": "Bytes"},
    {"id": "status_check_failed", "name": "StatusCheckFailed", "stat": "Maximum", "unit": "Count"},
)
EXPECTED_METRIC_NAMES = frozenset(spec["name"] for spec in METRIC_SPECS)


def sanitize_error(exc: Exception) -> dict[str, str]:
    """Keep known error codes without exposing exception text or local paths."""
    response = getattr(exc, "response", None)
    error = response.get("Error") if isinstance(response, dict) else None
    code = error.get("Code") if isinstance(error, dict) else None
    if code not in (
        "AccessDenied", "AccessDeniedException", "UnauthorizedOperation",
        "ExpiredToken", "InvalidClientTokenId", "ResourceNotFound",
        "ResourceNotFoundException", "Throttling", "ThrottlingException",
    ):
        code = "ClientError"
    return {"code": code, "message": f"{code}: check session, region, resource and read permissions."}


def build_metric_queries(instance_id: str, period_seconds: int = PERIOD_SECONDS) -> list[dict[str, Any]]:
    """Build CloudWatch GetMetricData queries for the four project metrics."""
    if not instance_id or not instance_id.startswith("i-"):
        raise ValueError("instance_id must be a valid EC2 instance ID beginning with 'i-'.")
    if period_seconds < 60 or period_seconds % 60 != 0:
        raise ValueError("period_seconds must be at least 60 and a multiple of 60.")

    queries: list[dict[str, Any]] = []
    for spec in METRIC_SPECS:
        queries.append(
            {
                "Id": spec["id"],
                "Label": spec["name"],
                "MetricStat": {
                    "Metric": {
                        "Namespace": "AWS/EC2",
                        "MetricName": spec["name"],
                        "Dimensions": [{"Name": "InstanceId", "Value": instance_id}],
                    },
                    "Period": period_seconds,
                    "Stat": spec["stat"],
                    "Unit": spec["unit"],
                },
                "ReturnData": True,
            }
        )
    return queries


def latest_sample(metric_result: dict[str, Any]) -> dict[str, Any] | None:
    """Return the newest timestamp/value pair from a GetMetricData result."""
    timestamps = metric_result.get("Timestamps") or []
    values = metric_result.get("Values") or []
    if not timestamps or not values or len(timestamps) != len(values):
        return None

    newest_index = max(range(len(timestamps)), key=lambda index: timestamps[index])
    timestamp = timestamps[newest_index]
    if isinstance(timestamp, datetime):
        timestamp_text = timestamp.astimezone(timezone.utc).isoformat()
    else:
        timestamp_text = str(timestamp)
    return {"timestamp_utc": timestamp_text, "value": values[newest_index]}


def dashboard_summary(cloudwatch_client: Any, dashboard_name: str) -> dict[str, Any]:
    """Read a CloudWatch dashboard and summarize the expected EC2 metrics and alarms."""
    if not dashboard_name:
        raise ValueError("dashboard_name must not be empty.")

    try:
        response = cloudwatch_client.get_dashboard(DashboardName=dashboard_name)
    except (BotoCoreError, ClientError) as exc:
        return {
            "name": dashboard_name,
            "available": False,
            "error": sanitize_error(exc),
        }

    body_text = response.get("DashboardBody") or "{}"
    try:
        body = json.loads(body_text) if isinstance(body_text, str) else body_text
    except (TypeError, ValueError):
        body = {}

    found_metrics: set[str] = set()
    referenced_alarms: set[str] = set()
    widget_count = 0
    for widget in body.get("widgets", []) if isinstance(body, dict) else []:
        widget_count += 1
        properties = widget.get("properties", {}) if isinstance(widget, dict) else {}
        if not isinstance(properties, dict):
            continue
        for metric_entry in properties.get("metrics", []) or []:
            if isinstance(metric_entry, list) and len(metric_entry) >= 2:
                namespace, metric_name = metric_entry[0], metric_entry[1]
                if namespace == "AWS/EC2" and metric_name in EXPECTED_METRIC_NAMES:
                    found_metrics.add(metric_name)
        for annotation in properties.get("annotations", {}).get("alarms", []) or []:
            if isinstance(annotation, str):
                referenced_alarms.add(annotation.rsplit(":", 1)[-1])
        for arn in properties.get("alarms", []) or []:
            if isinstance(arn, str):
                referenced_alarms.add(arn.rsplit(":", 1)[-1])

    return {
        "name": dashboard_name,
        "available": True,
        "status": response.get("Status"),
        "widget_count": widget_count,
        "expected_metrics_found": sorted(found_metrics),
        "expected_metrics_missing": sorted(EXPECTED_METRIC_NAMES - found_metrics),
        "referenced_alarms": sorted(referenced_alarms),
    }


def collect_report(
    ec2_client: Any,
    cloudwatch_client: Any,
    instance_id: str,
    alarm_name: str,
    lookback_minutes: int = DEFAULT_LOOKBACK_MINUTES,
    now: datetime | None = None,
    dashboard_name: str | None = DEFAULT_DASHBOARD_NAME,
) -> dict[str, Any]:
    """Collect read-only EC2, CloudWatch metric, alarm, and dashboard information."""
    if lookback_minutes < 5:
        raise ValueError("lookback_minutes must be at least 5.")

    end_time = now or datetime.now(timezone.utc)
    if end_time.tzinfo is None:
        raise ValueError("now must be timezone-aware.")
    end_time = end_time.astimezone(timezone.utc)
    start_time = end_time - timedelta(minutes=lookback_minutes)

    errors: list[dict[str, str]] = []
    try:
        instance_response = ec2_client.describe_instances(InstanceIds=[instance_id])
    except (BotoCoreError, ClientError) as exc:
        return {
            "collected_at_utc": end_time.isoformat(),
            "region": getattr(ec2_client.meta, "region_name", None),
            "instance": {"instance_id": instance_id, "available": False, "error": sanitize_error(exc)},
            "metrics_window_minutes": lookback_minutes,
            "metrics": {},
            "alarm": None,
            "dashboard": None,
            "errors": [{"section": "ec2", **sanitize_error(exc)}],
        }

    reservations = instance_response.get("Reservations", [])
    instances = [instance for reservation in reservations for instance in reservation.get("Instances", [])]
    if not instances:
        raise RuntimeError(f"EC2 instance {instance_id} was not returned by DescribeInstances.")

    instance = instances[0]

    try:
        metric_response = cloudwatch_client.get_metric_data(
            MetricDataQueries=build_metric_queries(instance_id),
            StartTime=start_time,
            EndTime=end_time,
            ScanBy="TimestampDescending",
        )
        metric_results = {item.get("Id"): item for item in metric_response.get("MetricDataResults", [])}
        metrics: dict[str, Any] = {}
        for spec in METRIC_SPECS:
            result = metric_results.get(spec["id"], {})
            metrics[spec["name"]] = {
                "statistic": spec["stat"],
                "period_seconds": PERIOD_SECONDS,
                "unit": spec["unit"],
                "latest": latest_sample(result),
                "status_code": result.get("StatusCode", "Missing"),
            }
    except (BotoCoreError, ClientError) as exc:
        metrics = {}
        errors.append({"section": "metrics", **sanitize_error(exc)})

    alarm_summary = None
    try:
        alarm_response = cloudwatch_client.describe_alarms(AlarmNames=[alarm_name])
        alarms = alarm_response.get("MetricAlarms", [])
        if alarms:
            alarm = alarms[0]
            alarm_summary = {
                "name": alarm.get("AlarmName"),
                "state": alarm.get("StateValue"),
                "state_reason": alarm.get("StateReason"),
                "threshold": alarm.get("Threshold"),
                "comparison_operator": alarm.get("ComparisonOperator"),
                "period_seconds": alarm.get("Period"),
                "evaluation_periods": alarm.get("EvaluationPeriods"),
                "datapoints_to_alarm": alarm.get("DatapointsToAlarm"),
            }
        else:
            errors.append({"section": "alarm", "code": "ResourceNotFound", "message": f"Alarm {alarm_name} not found."})
    except (BotoCoreError, ClientError) as exc:
        errors.append({"section": "alarm", **sanitize_error(exc)})

    dashboard = dashboard_summary(cloudwatch_client, dashboard_name) if dashboard_name else None
    if dashboard and not dashboard.get("available"):
        errors.append({"section": "dashboard", **dashboard["error"]})

    return {
        "collected_at_utc": end_time.isoformat(),
        "region": getattr(ec2_client.meta, "region_name", None),
        "instance": {
            "instance_id": instance.get("InstanceId"),
            "state": instance.get("State", {}).get("Name"),
            "private_ip": instance.get("PrivateIpAddress"),
            "instance_type": instance.get("InstanceType"),
        },
        "metrics_window_minutes": lookback_minutes,
        "metrics": metrics,
        "alarm": alarm_summary,
        "dashboard": dashboard,
        "errors": errors,
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Read-only monitoring for EC2 West.")
    parser.add_argument("--region", default=os.getenv("AWS_REGION") or os.getenv("AWS_DEFAULT_REGION") or DEFAULT_REGION)
    parser.add_argument("--instance-id", default=os.getenv("EC2_INSTANCE_ID", DEFAULT_INSTANCE_ID))
    parser.add_argument("--alarm-name", default=os.getenv("EC2_CPU_ALARM_NAME", DEFAULT_ALARM_NAME))
    parser.add_argument("--dashboard-name", default=os.getenv("EC2_DASHBOARD_NAME", DEFAULT_DASHBOARD_NAME))
    parser.add_argument("--skip-dashboard", action="store_true", help="Do not query CloudWatch dashboards.")
    parser.add_argument("--lookback-minutes", type=int, default=DEFAULT_LOOKBACK_MINUTES)
    parser.add_argument("--output", help="Optional path to write the JSON report.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if boto3 is None:
        print("Missing dependency: install boto3 with 'python -m pip install boto3'.", file=sys.stderr)
        return 2

    try:
        session = boto3.Session(region_name=args.region)
        ec2_client = session.client("ec2")
        cloudwatch_client = session.client("cloudwatch")
        report = collect_report(
            ec2_client=ec2_client,
            cloudwatch_client=cloudwatch_client,
            instance_id=args.instance_id,
            alarm_name=args.alarm_name,
            lookback_minutes=args.lookback_minutes,
            dashboard_name=None if args.skip_dashboard else args.dashboard_name,
        )
        rendered = json.dumps(report, indent=2, ensure_ascii=False, default=str)
        if args.output:
            with open(args.output, "w", encoding="utf-8") as output_file:
                output_file.write(rendered + "\n")
            print(f"Monitoring report written to: {args.output}")
        print(rendered)
        return 0 if report.get("instance", {}).get("state") else 1
    except (BotoCoreError, ClientError, RuntimeError, ValueError, OSError) as exc:
        print(f"Monitoring failed: {sanitize_error(exc)['message']}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
