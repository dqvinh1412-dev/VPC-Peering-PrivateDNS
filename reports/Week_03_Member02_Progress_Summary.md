# Tổng kết tiến độ Week 03 – Thành viên 2 (Phạm Vĩ, `24110387`)

Cập nhật lúc 21:31 ICT, 24/12/2026 · Repository: `https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS` · Nhánh `main`, sạch, HEAD = `ba41beb`

## 1. Code đã tích hợp lên GitHub chưa?

**Rồi, đã tích hợp và push đầy đủ.** Không còn phần code nào chưa đưa lên repo.

| Commit | Nội dung |
| --- | --- |
| `c0910eb` | **Commit kỹ thuật chính** – `scripts/week-03/monitoring.py` + `scripts/week-03/test_monitoring.py` (mở rộng từ 5 lên 9 unit test, thêm `dashboard_summary()` và `sanitize_error()`) |
| `406c131` | Cập nhật số lượng unit test trong tài liệu (32/32) |
| `eb3ef4a` | Sửa parser alarm widget đọc `properties.alarms`, ghi nhận kết quả live AWS `2026-12-24T13:38:12 UTC` |
| `df423fd` | 14 ảnh `*-sanitized.png` + `Evidence_Index.md` |
| `ba41beb` | Hoàn thiện worklog, khai báo AI, link commit |

**Trạng thái kiểm chứng tại thời điểm tổng kết:**
- `git status --short`: trống (working tree sạch).
- `py -3 -m unittest discover -s scripts/week-03 -p "test_*.py"`: **Ran 32 tests … OK**.
- Credentials Learner Lab vẫn còn hiệu lực; đã gọi read-only API xác nhận `ec2-west-sg`, `app.internal.` private zone và các resource khác.
- Đã mở tab AWS Console (`us-west-2`) trên Chrome để đối chiếu, nhưng trang tải nội dung bị chặn bởi firewall/proxy (`Unable to load content`), nên **không chụp thêm được ảnh Console mới** trong phiên này.

## 2. Những gì đã hoàn thành theo phân công

| STT | Nhiệm vụ | Trạng thái | Bằng chứng |
| --- | --- | --- | --- |
| 1 | Mở lab West, kiểm tra EC2 West và IP riêng | ✅ Xong | `W3-01` (`10.1.1.194`, `i-0fd741ecc4f0bf8e4`) |
| 2 | Apache + DNS nội bộ | ✅ Xong | `W3-03`, `W3-04`, `W3-05` (`a.app.internal` → `10.0.1.10`, `b.app.internal` → `10.1.1.194`) |
| 3 | Kiểm thử liên VPC West → East (IP & DNS) | ✅ Xong | `W3-06`, `W3-07`, `W3-06b` (4/4 gói, 0% loss, HTTP 200) |
| 4 | CloudWatch Metrics (4 chỉ số) | ✅ Xong | `W3-08` – `W3-11` |
| 5 | CloudWatch Alarm `ec2-west-cpu-high` | ✅ Xong | `W3-12`, `W3-13` (Average CPU > 80%, 5 phút, 2/2 datapoints, lúc chụp `OK`) |
| 6 | CloudWatch Dashboard | ✅ Xong | `W3-14` + live API: 5 widget, đủ 4 metric + alarm widget |
| 8 | Viết script monitoring (chỉ đọc, xử lý lỗi quyền) | ✅ Xong | `c0910eb`, `eb3ef4a`; `docs/Week_03_Monitoring.md` |
| 9 | Kiểm thử script (unit + live đối chiếu Console) | ✅ Xong | 32/32 unit test; live `20:38 ICT` (`errors: []`); đối chiếu Console lúc 20:42–20:55 |
| 10 | Tổng hợp ảnh, tài liệu, worklog, commit/push | ✅ Xong | `df423fd`, `ba41beb`; 14 ảnh sanitized; worklog 1 giờ 34 phút; khai báo AI |

**Tổng giờ thực tế đã ghi:** 1 giờ 34 phút (94 phút), lấy từ đồng hồ ảnh và log terminal, không tính thời gian chờ Lab.

## 3. Những việc còn thiếu / cần bổ sung của SV2 Week 03

Theo đúng mục 3 *"Minh chứng và sản phẩm cần bàn giao"* của `Week_03_Phan_cong_Thanh_vien_2.docx`:

### A. Còn thiếu ảnh minh chứng (3 nhóm)
1. **SG West + rà soát bảo mật West (nhiệm vụ 7):** chưa có ảnh chụp màn hình. Đã xác nhận cấu hình qua read-only API: `sg-05b61543a6d1e4163` (`ec2-west-sg`) — Inbound `80/tcp` từ `10.0.0.0/16` + IP lab, `22/tcp` từ IP lab, `ICMP` từ `10.0.0.0/16`; Outbound `0.0.0.0/0`; kèm liên kết DNS (`app.internal.` / `Z00632554TJ2TIKO3UJN`, PrivateZone = True, đã liên kết 2 VPC ở Week 2 `W3/43`, `W2/43–44`). **Chưa có ảnh `W3-15` cho mục này.**
2. **Route 53 Hosted Zone & 2 bản ghi A trong Week 03:** Week 02 đã có `43-route53-private-hosted-zone-associated-vpcs-sanitized.png` và `44-route53-private-dns-a-records-sanitized.png`, nhưng bộ ảnh Week 03 không có. Nếu giảng viên yêu cầu riêng ảnh Week 03 thì cần chụp lại (hoặc dẫn chứng sang Week 02).
3. **Ảnh kết quả chạy script / unit test:** `Handoff` đề xuất `W3-15_Monitoring_UnitTests.png` và `W3-16_Monitoring_LiveReport_Sanitized.png`. Hiện **chỉ ghi bằng văn bản** trong `docs/Week_03_Monitoring.md` mục 4–5 và worklog, chưa có ảnh.

> Lý do chưa chụp bổ sung: tab Console đang mở được federation thành công nhưng nội dung trang bị `Unable to load content` (firewall/proxy chặn domain tải dữ liệu AWS Console). Có thể thử lại bằng Chrome thật của bạn hoặc đợi mạng ổn định; API vẫn đọc bình thường nên số liệu đã có đủ.

### B. Điểm cần lưu ý khi nộp / tổng hợp nhóm
- **Alarm state không còn `OK`:** lúc 17:07 là `OK`; lúc 20:38 live check, `ec2-west` đang `stopped` nên alarm chuyển `INSUFFICIENT_DATA` (`2 datapoints were unknown`). Báo cáo cần ghi đúng cả hai mốc, không ghi `OK` cho thời điểm hiện tại.
- **Chưa test kích hoạt ngưỡng alarm** (>80% CPU) — không bắt buộc, nhưng nên ghi rõ là chưa thử trong báo cáo.
- **Chưa có phần tổng hợp West gửi TV1** dạng `reports/Week_03_Submission_Final.md` / `Week_03_Group_Report_Final.docx` (hiện `reports/` mới chỉ có Week 01 và Week 02). Đây là việc của TV1 khi ghép báo cáo nhóm; phần dữ liệu West đã có sẵn trong `docs/Week_03_Monitoring.md`, `evidence/week-3/member-02/Evidence_Index.md` và worklog.
- **Không có thử nghiệm xóa/khôi phục route** — đúng yêu cầu để Week 4, không phải thiếu sót.
- **Ảnh gốc có Account ID** giữ tại `C:\temp\w3_member02_originals\` (dùng cho báo cáo nộp riêng), repo chỉ chứa bản đã che.

## 4. Việc tiếp theo nếu tiếp tục ngay

1. Thử tải lại Console trên Chrome thật ( hoặc qua link federation mới ) để chụp 3 ảnh còn thiếu: SG West inbound/outbound, Route 53 Hosted Zone + records, và màn hình terminal `32/32 OK` + live monitoring output.
2. Che định danh 3 ảnh đó (Account ID `1656-3610-5040`, email, ARN, public IP), lưu thành `W3-15`–`W3-17` vào `evidence/week-3/member-02/`, cập nhật `Evidence_Index.md`, `docs/Week_03_Monitoring.md` (tick checklist mục 6) và worklog (cộng thêm thời gian thực tế nếu có), rồi commit/push.
3. Gửi link commit `c0910eb` + danh sách ảnh cho TV1 để ghép vào báo cáo nhóm Week 03.
