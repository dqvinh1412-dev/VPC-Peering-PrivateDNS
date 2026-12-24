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

## 5. Evidence checklist

- [ ] EC2 West details and 2/2 status checks.
- [ ] Apache `active (running)`.
- [ ] Local HTTP response 200 OK.
- [ ] DNS resolutions from West.
- [ ] West-to-East ping and HTTP tests.
- [ ] CloudWatch metric charts for the four EC2 metrics.
- [ ] `ec2-west-cpu-high` alarm state.
- [ ] Saved dashboard containing all four metrics and the alarm widget (if added).
- [ ] Sanitized evidence uploaded to `evidence/week-3/member-02/`.
- [ ] Unit test output and monitoring script execution output.

## 6. Limitations

- Basic EC2 monitoring commonly publishes metrics at 5-minute intervals; an empty or delayed chart is not automatically an instance failure.
- Missing metric data is reported as missing, not converted to zero.
- `StatusCheckFailed = 0` means no failed status check was reported for that metric datapoint; it should be interpreted with the EC2 console status checks.
- The script requires valid AWS permissions and current temporary credentials. It intentionally does not attempt to create IAM permissions.
