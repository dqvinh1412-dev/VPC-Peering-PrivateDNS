# WEEK 03 WORKLOG – MEMBER 02

**Project:** VPC Peering and Route 53 Private DNS  
**Role:** Member 02 – EC2 West / Monitoring  
**Student name:** Phạm Vĩ  
**Student ID:** 24110387  
**Work date recorded in the available screenshots:** 24/12/2026  
**Repository:** https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS

> Fill in only the actual start/end times and actual hours worked. Do not treat the planned duration as actual time. Keep original screenshots locally; upload only reviewed, sanitized copies to `evidence/week-3/member-02/`.

## 1. Worklog

| Date | Start | End | Actual time | Task | Evidence / notes |
|---|---|---|---:|---|---|
| 24/12/2026 | [fill] | [fill] | [fill] | Started Learner Lab; checked EC2 West Running and both status checks; verified Private IP `10.1.1.194`. | W3 EC2 details and status checks |
| 24/12/2026 | [fill] | [fill] | [fill] | Checked Apache `httpd` as `active (running)` and local HTTP response using `curl -i http://127.0.0.1` (HTTP 200 OK). | W3 Apache and localhost HTTP |
| 24/12/2026 | [fill] | [fill] | [fill] | Verified Private DNS records `a.app.internal` and `b.app.internal` from West. | W3 DNS resolution |
| 24/12/2026 | [fill] | [fill] | [fill] | Tested West-to-East ICMP using private IP; observed 4 packets received and 0% packet loss. | W3 ping West to East |
| 24/12/2026 | [fill] | [fill] | [fill] | Tested HTTP from West to East using private IP and internal DNS name. | W3 HTTP integration tests; record exact response code from saved output |
| 24/12/2026 | [fill] | [fill] | [fill] | Configured CloudWatch EC2 metrics: CPUUtilization, NetworkIn, NetworkOut, StatusCheckFailed. | W3 CloudWatch metric charts |
| 24/12/2026 | [fill] | [fill] | [fill] | Created CPU alarm `ec2-west-cpu-high` (Average, 5-minute period, threshold above 80%, 2 of 2 datapoints); alarm showed OK. | W3 CloudWatch alarm |
| 24/12/2026 | [fill] | [fill] | [fill] | Created Dashboard `ec2-west-monitoring-dashboard` with four metrics and added the alarm widget. | W3 CloudWatch dashboard |
| 24/12/2026 | [fill] | [fill] | [fill] | Prepared and locally tested the read-only monitoring script and unit tests, including dashboard verification and permission-error isolation. | `scripts/week-03/`; 9 monitoring unit tests passed locally (32 tests total with `test_network_audit.py`); live AWS run pending |
| 24/12/2026 | 20:37 | 20:39 | 2 phút | Ran live read-only monitoring against `us-west-2` with temporary Learner Lab credentials. EC2 West was `stopped`; 4 metrics `Complete`, alarm `INSUFFICIENT_DATA`, dashboard found with 5 widgets and all 4 expected metrics plus alarm widget; `errors: []`. | `docs/Week_03_Monitoring.md` section 5; raw JSON kept locally |
| 24/12/2026 | 20:39 | 20:41 | 2 phút | Committed technical code, docs, worklog and sanitized-evidence guidance; pushed to `main`. | `c0910eb`, `406c131`, and follow-up commit on `main` |

**Actual total hours:** [sum actual time entries; 2 phút for the live-monitoring session + fill console sessions]

## 2. Technical outputs

- `scripts/week-03/monitoring.py` – read-only EC2, CloudWatch metrics, alarm, and dashboard report script.
- `scripts/week-03/test_monitoring.py` – offline unit tests using mocks.
- `docs/Week_03_Monitoring.md` – setup, execution, testing, live result, and evidence instructions.

## 3. Issues / notes

- One Terminal command was initially pasted twice, causing `systemctl: unrecognized option '--no-pagersudo'`; it was corrected by running `sudo systemctl status httpd --no-pager` once.
- At one point, EC2 Instance status check showed Initializing after start; it later passed.
- The Alarm state was observed as OK after creation. At the later live monitoring check (20:38 ICT on 24/12/2026) the instance was `stopped` and the alarm state was `INSUFFICIENT_DATA` because recent datapoints were unknown. Neither observation involved a threshold-trigger test.
- The local unit tests do not prove live AWS permissions. A live run was performed with temporary Learner Lab credentials and its result is recorded in `docs/Week_03_Monitoring.md` section 5.
- Credentials were stored only in `C:\Users\Asus\.aws\credentials` (outside the repository) and were never committed.

## 4. GitHub contribution

**Commit URL:** https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/c0910eb88c9a7f0d1830eab344e5eb25c1c0c77e  
**Commit hash:** `c0910eb88c9a7f0d1830eab344e5eb25c1c0c77e`  
**Branch:** `main`

## 5. Evidence handling

- Keep original screenshots on the local machine.
- Review and redact AWS account ID, student email/user name, credentials, tokens, and other identifying information on a copy.
- Upload only sanitized copies to `evidence/week-3/member-02/`.
- Never commit `.pem` files, access keys, secret keys, session tokens, or raw credential exports.
