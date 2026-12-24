# WEEK 03 WORKLOG – MEMBER 02

**Project:** VPC Peering and Route 53 Private DNS  
**Role:** Member 02 – EC2 West / Monitoring  
**Student name:** Phạm Vĩ  
**Student ID:** 24110387  
**Work date recorded in the available screenshots:** 24/12/2026  
**Repository:** https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS

> Giờ thực tế lấy từ đồng hồ trên ảnh minh chứng (ICT) và log terminal/thời điểm chạy lệnh. Thời gian chờ Lab không tính vào số giờ. Ảnh gốc giữ cục bộ; repo chỉ chứa bản đã che định danh.

## 1. Worklog

| Date | Start | End | Actual time | Task | Evidence / notes |
|---|---|---|---:|---|---|
| 24/12/2026 | 16:20 | 16:25 | 5 phút | Mở Lab West, kiểm tra `ec2-west` (`i-0fd741ecc4f0bf8e4`) Running, IP riêng `10.1.1.194`, `vpc-west`/`subnet-west`, `LabRole`, IMDSv2 Required. | `W3-01` |
| 24/12/2026 | 16:25 | 16:31 | 6 phút | Kiểm tra Apache `httpd` active (running) và `curl -i http://127.0.0.1` → 200 OK (`Hello from EC2 West!`). Sửa lỗi lệnh dán đôi `--no-pagersudo`. | `W3-03`, `W3-04` |
| 24/12/2026 | 16:31 | 16:35 | 4 phút | Phân giải DNS nội bộ từ West: `a.app.internal` → `10.0.1.10`, `b.app.internal` → `10.1.1.194`. | `W3-05` |
| 24/12/2026 | 16:35 | 16:40 | 5 phút | Kiểm thử West → East qua IP riêng: `ping -c 4 10.0.1.10` (4/4, 0%) và `curl -i http://10.0.1.10` (200 OK, `Hello from EC2 East!`). | `W3-06`, `W3-07` |
| 24/12/2026 | 16:38 | 16:41 | 3 phút | Kiểm thử West → East qua DNS: `ping -c 4 a.app.internal` (4/4, 0%, 55.191 ms) và `curl -i http://a.app.internal` (200 OK, `Hello from EC2 East!`). | `W3-06b` |
| 24/12/2026 | 16:48 | 16:58 | 10 phút | Xem 4 biểu đồ CloudWatch EC2 West: `CPUUtilization`, `NetworkIn`, `NetworkOut`, `StatusCheckFailed` (5 phút). | `W3-08` – `W3-11` |
| 24/12/2026 | 17:00 | 17:08 | 8 phút | Tạo và xác minh alarm `ec2-west-cpu-high`: `CPUUtilization` Average > 80%, 5 phút, 2/2 datapoints, trạng thái **OK** lúc 17:07 (`10:07:27 UTC`). | `W3-12`, `W3-13` |
| 24/12/2026 | 17:15 | 17:24 | 9 phút | Tạo Dashboard `ec2-west-monitoring-dashboard` gồm 4 metric và widget alarm `ec2-west-cpu-high`. | `W3-14` |
| 24/12/2026 | 20:10 | 20:41 | 31 phút | Tích hợp bundle Week 03, mở rộng script đọc dashboard và cô lập lỗi quyền, chạy unit tests (32/32 pass), chạy live monitoring thật trên AWS với credentials tạm, commit/push phần kỹ thuật. | `c0910eb`, `406c131`, `eb3ef4a` |
| 24/12/2026 | 20:42 | 20:55 | 13 phút | Đăng nhập AWS Console trên Chrome, đối chiếu Dashboard/Alarms với API, chụp ảnh full màn giữ Account ID cho báo cáo, phân loại + che định danh 14 ảnh minh chứng, lập Evidence Index và commit/push. | `df423fd`; `evidence/week-3/member-02/` |

**Actual total hours:** 1 giờ 34 phút (94 phút)

## 2. Technical outputs

- `scripts/week-03/monitoring.py` – script chỉ đọc EC2, CloudWatch metrics, alarm và dashboard; che định danh trong thông báo lỗi.
- `scripts/week-03/test_monitoring.py` – 9 unit test offline (mock), tổng 32 test khi chạy chung `test_network_audit.py`.
- `docs/Week_03_Monitoring.md` – hướng dẫn cài đặt, chạy, kết quả unit test và live AWS (`20:38 ICT`).
- `evidence/week-3/member-02/` – 14 ảnh `*-sanitized.png` + `Evidence_Index.md`.
- Ảnh gốc có Account ID (dùng cho báo cáo nộp riêng): `C:\temp\w3_member02_originals\`.

## 3. Issues / notes

- Lệnh `systemctl` bị dán đôi gây `systemctl: unrecognized option '--no-pagersudo'`; đã chạy lại đúng `sudo systemctl status httpd --no-pager`.
- EC2 Instance status check từng hiện `Initializing` sau khi khởi động; sau đó đạt `2/2 Passed`.
- Alarm `ec2-west-cpu-high` ở trạng thái **OK** lúc 17:07. Khi chạy live monitoring lúc 20:38, `ec2-west` đang `stopped` nên alarm chuyển `INSUFFICIENT_DATA` (`2 datapoints were unknown`). Không có thử nghiệm kích hoạt ngưỡng alarm.
- Không có ảnh cho Route 53 Hosted Zone, bản ghi A, Security Group West, rà soát bảo mật West; DNS được xác nhận bằng `getent hosts` từ EC2 West. Không thực hiện thử nghiệm xóa/khôi phục route (để Week 4).
- Kết quả chạy script/test: 32/32 unit test pass; live AWS thành công với `errors: []` (EC2 stopped, 4 metric `Complete`, dashboard 5 widget đủ 4 metric + alarm widget). Xem chi tiết `docs/Week_03_Monitoring.md` mục 5.
- Credentials tạm của Learner Lab chỉ lưu tại `C:\Users\Asus\.aws\credentials` (ngoài repo), không commit.

## 4. Khai báo sử dụng AI

Có sử dụng trợ lý AI (Cursor / Grok) để: tích hợp bundle vào repo, mở rộng `monitoring.py` và `test_monitoring.py`, đối chiếu kết quả API với AWS Console, phân loại/che định danh ảnh minh chứng và tổng hợp tài liệu/worklog. Mọi kết quả kiểm thử, thông số AWS và ảnh minh chứng đều được đối chiếu với dữ liệu thực tế trên Lab; AI không tự bịa giờ làm việc hay kết quả kiểm thử.

## 5. GitHub contribution

**Commit kỹ thuật chính:** https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/c0910eb88c9a7f0d1830eab344e5eb25c1c0c77e  
**Hash:** `c0910eb88c9a7f0d1830eab344e5eb25c1c0c77e`  
**Các commit liên quan:** `406c131`, `eb3ef4a`, `df423fd`  
**Branch:** `main`

## 6. Evidence handling

- Ảnh gốc giữ tại `C:\temp\w3_member02_originals\` (có Account ID, dùng cho báo cáo nộp riêng).
- Chỉ các bản `*-sanitized.png` và `Evidence_Index.md` được đưa lên `evidence/week-3/member-02/`.
- Đã che: Account ID `1656-3610-5040`, email học sinh, ARN chứa Account ID, Public IPv4 `54.218.10.49`; không commit `.pem`, access key, secret key hay session token.
