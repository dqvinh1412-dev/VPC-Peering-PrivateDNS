# WEEK 03 WORKLOG – MEMBER 02

**Project:** VPC Peering and Route 53 Private DNS
**Role:** Member 02 – EC2 West / Monitoring
**Ngày Worklog TV2** · 24/12/2026 (ICT). Ảnh bổ sung từ Word mang ngày 25/12/2026.
**Repository:** https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS

> Giờ ICT theo khai báo của TV2. Giữ nguyên các phiên và tổng giờ để TV2 xác nhận.

## 1. Nhật ký làm việc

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

**Chờ TV2 xác nhận.** Tổng các dòng là 94 phút. Hai phiên 16:35–16:40 và 16:38–16:41 trùng 2 phút. Nếu chỉ tính mỗi phút một lần thì có 92 phút trong các khoảng đã khai. Ảnh W3-06b lúc 16:44 nằm sau phiên DNS. Các commit sau 20:55 và ảnh bổ sung ngày 25/12 cần đối chiếu với giờ làm thực tế. Thời điểm chụp và push không tự quyết định số giờ.

## 2. Sản phẩm kỹ thuật

- `scripts/week-03/monitoring.py` – script chỉ đọc EC2, CloudWatch metrics, alarm và dashboard; che định danh trong thông báo lỗi.
- `scripts/week-03/test_monitoring.py` – 8 unit test offline (mock), tổng 32 test khi chạy chung `test_network_audit.py`.
- `docs/Week_03_Monitoring.md` – hướng dẫn cài đặt, chạy, kết quả unit test và live AWS (`20:38 ICT`).
- `evidence/week-3/member-02/` – 14 ảnh trong commit bàn giao. Sau tích hợp có 17 ảnh và [danh mục chung](../evidence/week-3/Evidence_Index.md).
- Bản gốc lưu riêng ngoài Git. [Danh mục chung](../evidence/week-3/Evidence_Index.md) bổ sung ảnh SG và Route 53 ngày 25/12 từ Word.

## 3. Sự cố và ghi chú

- Lệnh `systemctl` bị dán đôi gây `systemctl: unrecognized option '--no-pagersudo'`; đã chạy lại đúng `sudo systemctl status httpd --no-pager`.
- EC2 Instance status check từng hiện `Initializing` sau khi khởi động; TV2 ghi nhận `2/2 Passed` sau khi khởi động. W3-01 chụp tab Networking, cần ảnh status checks riêng để xác nhận.
- Alarm `ec2-west-cpu-high` ở trạng thái **OK** cập nhật lúc 17:07:27 UTC+7. Khi chạy live monitoring lúc 20:38, `ec2-west` đang `stopped` và TV2 ghi nhận alarm ở trạng thái `INSUFFICIENT_DATA` (`2 datapoints were unknown`). Không có thử nghiệm kích hoạt ngưỡng alarm.
- Đã bổ sung ảnh inbound West, bản ghi A và liên kết VPC từ bộ bàn giao. Còn thiếu ảnh outbound. Thử nghiệm thiếu route dành cho Week 04.
- Kết quả chạy script/test: 32/32 unit test pass; live AWS thành công với `errors: []` (EC2 stopped, 4 metric `Complete`, dashboard 5 widget đủ 4 metric + alarm widget). Xem chi tiết `docs/Week_03_Monitoring.md` mục 5.
- Chỉ dùng phiên đăng nhập Lab tạm thời. Tệp xác thực được lưu ngoài Git.

## 4. Khai báo sử dụng AI

Có sử dụng trợ lý AI (Cursor / Grok) để: tích hợp bundle vào repo, mở rộng `monitoring.py` và `test_monitoring.py`, đối chiếu kết quả API với AWS Console, phân loại/che định danh ảnh minh chứng và tổng hợp tài liệu/worklog. Mọi kết quả kiểm thử, thông số AWS và ảnh minh chứng đều được đối chiếu với dữ liệu thực tế trên Lab; AI không tự bịa giờ làm việc hay kết quả kiểm thử.

## 5. Đóng góp trên GitHub

**Commit kỹ thuật chính:** https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/c0910eb88c9a7f0d1830eab344e5eb25c1c0c77e
**Hash:** `c0910eb88c9a7f0d1830eab344e5eb25c1c0c77e`
**Branch:** `main`

### Đối chiếu bảy commit TV2

| Commit | Nội dung đã bàn giao trên main |
| --- | --- |
| [c0910eb](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/c0910eb88c9a7f0d1830eab344e5eb25c1c0c77e) | Monitoring EC2 West, test mock, phụ thuộc và tài liệu bàn giao ban đầu. |
| [406c131](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/406c13199ffb9f5c5641de11946ec53c34fb9731) | Điều chỉnh số test trong tài liệu. Đã đối chiếu lại qua discovery khi tích hợp. |
| [eb3ef4a](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/eb3ef4a895d176ab13a57651bc517eb940b7ab9a) | Đọc widget alarm, bổ sung test và ghi kết quả chạy Lab lúc 20:38 ICT. |
| [df423fd](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/df423fd04d917858bcc63b92452d0df2083fab27) | 14 bản ảnh công khai, danh mục TV2 và quy tắc bỏ qua tệp. |
| [ba41beb](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/ba41beb32f44fdffeae725799f11563bf78dbb24) | Worklog và khai báo AI của TV2. |
| [14a390b](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/14a390b4df545b65c2b1c9969c75df958cee5176) | Tóm tắt tiến độ và danh sách cần bổ sung ở thời điểm bàn giao. |
| [bb25956](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/bb2595608533bb881c790bd870a0ae17699c56a5) | Hướng dẫn chụp ảnh bổ sung, mã ảnh và các bước đối chiếu. |

Nhóm dùng mã nguồn trên main làm chuẩn. Bản RAR có script và test cũ, worklog mẫu, README riêng và hướng dẫn trước lần chạy API. Bản Word tổng hợp ghi tiến độ 9/10. Bản chi tiết bổ sung ping DNS tại B5, cấu hình West và DNS tại B16, B6, B7. B19 chỉ hiển thị kết quả 24 test East. Checklist hiện tại nằm trong [tài liệu giám sát](../docs/Week_03_Monitoring.md#checklist).
