# Week 03 – EC2 West Monitoring

**Project:** VPC Peering and Route 53 Private DNS  
**Region:** `us-west-2` (Oregon)  
**EC2:** `ec2-west` / `i-0fd741ecc4f0bf8e4`  
**Private IPv4 expected from the project record:** `10.1.1.194`  
**CloudWatch Alarm:** `ec2-west-cpu-high`  
**Dashboard:** `ec2-west-monitoring-dashboard`

## 1. Completed console configuration

The Week 03 console work recorded by the operator includes:

- EC2 West returned to `Running`; both status checks were confirmed passed.
- Apache `httpd` was confirmed `active (running)`.
- `curl -i http://127.0.0.1` returned HTTP 200 OK.
- Private DNS names `a.app.internal` and `b.app.internal` were resolved from West.
- Cross-VPC ping and HTTP tests were performed between West and East.
- CloudWatch metrics were added to the West dashboard: `CPUUtilization`, `NetworkIn`, `NetworkOut`, and `StatusCheckFailed`.
- CPU alarm `ec2-west-cpu-high` was created with Average, 5-minute period, threshold above 80%, and 2 of 2 datapoints; state was observed as `OK` at the time of the screenshot.

Attach only sanitized evidence images under `evidence/week-3/member-02/`. Keep original screenshots locally. Do not commit AWS account identifiers, student email, public IPs unless required by the course, access keys, session tokens, or PEM files.

## 2. Monitoring script

`scripts/week-03/monitoring.py` is a read-only helper. It queries:

| Metric | Statistic | Period |
|---|---|---:|
| `CPUUtilization` | Average | 300 seconds |
| `NetworkIn` | Sum | 300 seconds |
| `NetworkOut` | Sum | 300 seconds |
| `StatusCheckFailed` | Maximum | 300 seconds |

It also reads EC2 instance state/private IP, the `ec2-west-cpu-high` alarm summary, and the `ec2-west-monitoring-dashboard` widget contents (via `cloudwatch:GetDashboard`). It verifies which of the four expected EC2 metrics and referenced alarms are present in the dashboard body. Permission or missing-resource errors on the dashboard are isolated and reported safely with identifiers redacted, without aborting the EC2/metric/alarm sections. It does not start, stop, reboot, resize, or modify AWS resources.

## 3. Requirements and execution

Python 3.10+ is recommended. Install dependencies:

```powershell
python -m pip install boto3
```

The script uses boto3's standard credential provider chain. Supply valid temporary Learner Lab credentials through an approved local AWS CLI profile or run it in an environment already authorized for the account. Do not hard-code or commit credentials. The execution identity must have read permissions for `ec2:DescribeInstances`, `cloudwatch:GetMetricData`, `cloudwatch:DescribeAlarms`, and `cloudwatch:GetDashboard`.

Run from the repository root:

```powershell
python scripts/week-03/monitoring.py --region us-west-2 --instance-id i-0fd741ecc4f0bf8e4 --alarm-name ec2-west-cpu-high --dashboard-name ec2-west-monitoring-dashboard --lookback-minutes 30 --output monitoring-report.json
```

Use `--skip-dashboard` if the execution identity lacks `cloudwatch:GetDashboard`; other sections still run.

The JSON report is a local runtime artifact. Review it before deciding whether it should be retained; do not commit reports that expose account or network details unless sanitized and approved.

## 4. Unit tests

The tests use Python `unittest` and mocks; they do not call AWS:

```powershell
python -m unittest discover -s scripts/week-03 -p "test_*.py" -v
```

Expected result: all 9 monitoring tests pass (32 tests total when discovered together with `test_network_audit.py`). A passing unit test validates local query-building/report-processing logic; it does not prove that live AWS permissions or live CloudWatch data are available.

## 5. Live AWS execution result (2026-12-24)

Executed read-only with temporary Learner Lab credentials configured locally outside the repository. Command:

```powershell
python scripts/week-03/monitoring.py --region us-west-2 --instance-id i-0fd741ecc4f0bf8e4 --alarm-name ec2-west-cpu-high --dashboard-name ec2-west-monitoring-dashboard --lookback-minutes 30
```

Observed result at `2026-12-24T13:38:12+00:00` (20:38 ICT):

- `ec2-west` (`i-0fd741ecc4f0bf8e4`, `t3.micro`, `10.1.1.194`) was **stopped** at the time of this check. Private IP matches the project record.
- Four EC2 metrics returned `Complete` for their latest datapoints in the 30-minute window: `CPUUtilization` Average `0.50%`, `NetworkIn` Sum `1821 B`, `NetworkOut` Sum `2279 B`, `StatusCheckFailed` Maximum `0`. Datapoints around `13:08–13:13 UTC` reflect the instance before/at stop, not a running-instance observation.
- Alarm `ec2-west-cpu-high` existed with `GreaterThanThreshold 80`, period `300 s`, 2 of 2 datapoints, and state `INSUFFICIENT_DATA` (`Insufficient Data: 2 datapoints were unknown.`). Earlier in the console session it was observed as `OK`; the current state reflects missing recent datapoints while the instance is stopped.
- Dashboard `ec2-west-monitoring-dashboard` was found with 5 widgets: all four expected EC2 metrics and one alarm widget referencing `ec2-west-cpu-high`. No expected metric was missing.
- `errors`: empty. No permission errors occurred.

This live run confirms the script's read access (`ec2:DescribeInstances`, `cloudwatch:GetMetricData`, `cloudwatch:DescribeAlarms`, `cloudwatch:GetDashboard`) and the persisted monitoring configuration. It does not re-verify Apache, DNS, ping, or HTTP on a running instance; those were recorded separately during the active Lab session.

## 6. Evidence checklist

- [ ] EC2 West details and 2/2 status checks.
- [ ] Apache `active (running)`.
- [ ] Local HTTP response 200 OK.
- [ ] DNS resolutions from West.
- [ ] West-to-East ping and HTTP tests.
- [ ] CloudWatch metric charts for the four EC2 metrics.
- [ ] `ec2-west-cpu-high` alarm state.
- [ ] Saved dashboard containing all four metrics and the alarm widget.
- [ ] Sanitized evidence uploaded to `evidence/week-3/member-02/`.
- [x] Unit test output (32/32 passed locally).
- [x] Monitoring script live execution output (recorded in Section 5; raw JSON kept locally).

## 7. Limitations

- Basic EC2 monitoring commonly publishes metrics at 5-minute intervals; an empty or delayed chart is not automatically an instance failure.
- Missing metric data is reported as missing, not converted to zero.
- `StatusCheckFailed = 0` means no failed status check was reported for that metric datapoint; it should be interpreted with the EC2 console status checks.
- The script requires valid AWS permissions and current temporary credentials. It intentionally does not attempt to create IAM permissions.
