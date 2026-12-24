# WEEK 03 – MEMBER 02 HANDOFF (VS CODE)

**Project:** VPC Peering and Route 53 Private DNS  
**Role:** Member 02 – EC2 West / Monitoring  
**Region:** `us-west-2` (Oregon)  
**EC2:** `ec2-west` / `i-0fd741ecc4f0bf8e4`  
**Expected private IPv4 previously verified:** `10.1.1.194`  
**Alarm:** `ec2-west-cpu-high`  
**Dashboard:** `ec2-west-monitoring-dashboard`  
**Repository:** https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS

> This handoff records what was reported or observed in the conversation and what remains to be verified. Do not mark a task complete only because it appears in this file. Update the checklist after verifying it on your own machine/AWS console.

## 1. Status snapshot

### Completed in AWS Console / EC2 terminal (reported or observed during the session)

- [x] EC2 West returned to `Running`.
- [x] Both EC2 status checks reached `Passed` (2/2).
- [x] Private IPv4 confirmed as `10.1.1.194`.
- [x] Apache service reported `active (running)`.
- [x] `curl -i http://127.0.0.1` reported HTTP `200 OK`.
- [x] From West, `a.app.internal` resolved to `10.0.1.10`.
- [x] From West, `b.app.internal` resolved to `10.1.1.194`.
- [x] Ping West → East by private IP reported 4 packets received and 0% packet loss.
- [x] HTTP West → East by private IP and by DNS was reported as successful by the operator; preserve exact output/screenshots if available.
- [x] CloudWatch EC2 metrics added to the Dashboard: `CPUUtilization`, `NetworkIn`, `NetworkOut`, `StatusCheckFailed`.
- [x] CPU alarm `ec2-west-cpu-high` created with `Average`, 5-minute period, threshold above 80%, and 2/2 datapoints; state was observed as `OK`.
- [x] Dashboard `ec2-west-monitoring-dashboard` created; operator reported adding the four metrics and the alarm widget.

### Still needs verification / evidence

- [ ] Run `ping -c 4 a.app.internal` from West and retain the real output (DNS-based ping was not clearly confirmed in the final handoff).
- [ ] Cross-check the reverse direction East → West with Member 01: ping by private IP, HTTP by private IP, DNS resolution, and HTTP by DNS. Record only tests actually run.
- [ ] Reopen the Dashboard and confirm the alarm widget is visible alongside the four metric widgets; save a final full-dashboard screenshot.
- [ ] Run the unit tests on the student's own VS Code environment.
- [ ] Run the read-only monitoring script against AWS using valid Learner Lab credentials and record the actual result. This live AWS run has not been confirmed yet.
- [ ] Capture and sanitize evidence screenshots before committing.
- [ ] Fill real worklog start/end times and actual hours; do not invent durations.
- [ ] Commit the scripts, docs, worklog, and sanitized evidence with the student's GitHub account; record the commit URL/hash.

## 2. Bundle contents

```text
scripts/week-03/
  monitoring.py          # Read-only EC2 + CloudWatch report collector
  test_monitoring.py     # Offline unit tests using mocks

docs/
  Week_03_Monitoring.md  # Setup, permissions, execution, tests, evidence notes

worklogs/
  Week_03_Member02.md    # Worklog template; fill actual times/hours

evidence/week-3/member-02/
  README.md              # Evidence naming and sanitization notes

requirements.txt         # Python dependency list
Week_03_Member02_Handoff.md  # This checklist and VS Code handoff
```

## 3. Open and integrate in VS Code

1. Download and extract this bundle.
2. Open the existing `VPC-Peering-PrivateDNS` repository folder in VS Code.
3. Copy/merge the bundle folders into the repository root. Do not create a nested `week03_monitoring_bundle` directory.
4. If the repository already has files with the same names, compare before replacing; preserve other members' changes.
5. Do not copy any `.pem`, AWS credentials, session tokens, or generated private account data into the repository.

## 4. Set up Python in VS Code (Windows PowerShell)

Run from the repository root:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, use this command for the current terminal only, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 5. Run offline unit tests

From the repository root:

```powershell
python -m unittest discover -s scripts/week-03 -p "test_*.py" -v
```

Expected: **5 tests pass**. These tests use mocks and do not call AWS. They validate query construction and report parsing, not AWS credentials, live permissions, or live metric availability.

The bundle's unit tests were run in the preparation environment and passed 5/5. Run them again locally and save the actual output as evidence before claiming local verification.

## 6. Run live, read-only monitoring

The script uses boto3's standard credential provider chain. It does not embed credentials. Use a locally configured AWS CLI profile or approved temporary credentials supplied by Learner Lab. Never paste credentials into source code, this chat, a screenshot, or GitHub.

The execution identity needs read access to:

- `ec2:DescribeInstances`
- `cloudwatch:GetMetricData`
- `cloudwatch:DescribeAlarms`

Run from the repository root:

```powershell
python scripts/week-03/monitoring.py --region us-west-2 --instance-id i-0fd741ecc4f0bf8e4 --alarm-name ec2-west-cpu-high --lookback-minutes 30 --output monitoring-report.json
```

Expected report sections: collection timestamp, region, EC2 instance state/private IP/type, latest available values for the four metrics, and the alarm summary. Recent CloudWatch datapoints can be delayed or absent; missing metric data is reported as missing, not changed to zero.

`monitoring-report.json` may contain private IP/account context. Keep it local unless reviewed and sanitized; do not commit raw output by default.

## 7. Evidence naming and safe upload

Keep original screenshots on the local computer. Make a separate sanitized copy and upload only the sanitized copy to:

```text
evidence/week-3/member-02/
```

Suggested filenames:

```text
W3-01_EC2_West_Details.png
W3-02_EC2_Status_Checks.png
W3-03_Apache_Active.png
W3-04_HTTP_Localhost_200.png
W3-05_DNS_Resolution_West.png
W3-06_Ping_West_to_East_PrivateIP.png
W3-07_HTTP_West_to_East.png
W3-08_CloudWatch_CPUUtilization.png
W3-09_CloudWatch_NetworkIn.png
W3-10_CloudWatch_NetworkOut.png
W3-11_CloudWatch_StatusCheckFailed.png
W3-12_CloudWatch_Alarm_Config.png
W3-13_CloudWatch_Alarm_OK.png
W3-14_CloudWatch_Dashboard.png
W3-15_Monitoring_UnitTests.png
W3-16_Monitoring_LiveReport_Sanitized.png
```

Before upload, redact AWS Account ID, student email/username, temporary access information, and other identifying details. Retain the date/time and relevant resource/metric names where possible. Never upload `.pem`, access keys, secret keys, session tokens, or raw credential files.

## 8. Worklog and GitHub commit

Edit `worklogs/Week_03_Member02.md`:

- Fill the student name and ID.
- Enter actual date, start time, end time, and time spent for each work session.
- Do not copy a planned duration as actual work time.
- Record actual unit-test result and live-monitoring result separately.
- Add the Git branch, commit URL, and commit hash after committing.

Suggested commit message:

```text
Add Week 03 Member 02 monitoring scripts, docs and evidence
```

Suggested commit scope:

- `scripts/week-03/monitoring.py`
- `scripts/week-03/test_monitoring.py`
- `requirements.txt`
- `docs/Week_03_Monitoring.md`
- `worklogs/Week_03_Member02.md`
- Sanitized files under `evidence/week-3/member-02/`

Do not commit `.venv/`, `__pycache__/`, `monitoring-report.json`, credentials, or unredacted screenshots.

## 9. Final completion criteria

The Week 03 Member 02 code handoff is ready for group review when:

- [ ] The student's local unit tests pass.
- [ ] Live monitoring succeeds, or any permission/error result is accurately documented.
- [ ] The dashboard and alarm state are verified and evidenced.
- [ ] Required evidence copies are sanitized and stored in the correct folder.
- [ ] Worklog is completed with actual time.
- [ ] Changes are committed using the student's GitHub account.
- [ ] The commit URL is sent to the group leader.
