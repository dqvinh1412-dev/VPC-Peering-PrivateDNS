# Worklog Week 03 – Thành viên 1

**Ngày 24/12/2026 · Giờ Việt Nam (UTC+7)**

Phạm vi của TV1 là mạng và hạ tầng East tại `us-east-1`. [Danh mục minh chứng của TV1](../evidence/week-3/Evidence_Index.md)

| Phiên | Thời gian | Nội dung công việc | Thời lượng |
| --- | --- | --- | --- |
| 1 | 13:00–14:00 | Chuẩn bị phiên Lab và công việc rà soát Week 03. | 1 giờ |
| 2 | 15:00–18:00 | Đối chiếu hạ tầng East, kiểm tra dịch vụ HTTP và DNS, phối hợp kiểm thử hai chiều, rà soát bảo mật và tổng hợp minh chứng. | 3 giờ |

**Tổng thời lượng ngày 24/12/2026: 4 giờ** (phiên 1: 1 giờ, phiên 2: 3 giờ).

## Ngày 25/12/2026 · Giờ Việt Nam (UTC+7)

| Phiên | Thời gian | Nội dung công việc | Thời lượng |
| --- | --- | --- | --- |
| 3 | 12:00–14:00 | Kiểm tra bàn giao TV2, chuẩn hóa repository, đồng bộ tài liệu nhóm, tổng hợp minh chứng và hoàn thiện báo cáo Week 03. | 2 giờ |

**Tổng Week 03: 6 giờ** (4 giờ ngày 24/12 và 2 giờ ngày 25/12).

## Kết quả phía East

- Kiểm tra EC2, VPC Peering, route tới West và liên kết subnet. Đối chiếu Security Group, Network ACL, IAM Role, IMDSv2 và DNS với [kết quả rà soát](../docs/Week_03_Security_Review.md).
- Khởi chạy HTTP tạm thời trên EC2 East và xác nhận dịch vụ qua localhost và tên nội bộ. Phát hiện lượt ping ban đầu chạy nhầm ở CloudShell. Sau khi kiểm tra lại hostname EC2 East, ping và HTTP tới West qua IP và DNS đều đạt. [Bảng kiểm thử và cách xử lý](../docs/Week_03_Test_Results.md)
- Đối chiếu [script Network Audit](../scripts/week-03/network_audit.py) với phiên CloudShell. Kết quả 26 PASS, 3 WARN, 0 FAIL, 0 ERROR, mã thoát 0. Ghi nhận ba cảnh báo và giữ nguyên cấu hình bảo mật.
- Kiểm tra 24 test Week 03 và 10 test hồi quy Week 02. Đối chiếu mã SHA-256 và chuẩn bị bản sao đã che định danh cho 18 ảnh chính và 1 ảnh phụ lục.

## Khai báo sử dụng AI của nhóm

TV1 dùng ChatGPT để hỗ trợ thao tác AWS, phân tích lỗi, đọc ảnh và kiểm thử. TV1 trực tiếp vận hành East, kiểm tra hostname, ping, HTTP, DNS và Network Audit, cung cấp ảnh và duyệt số liệu.

Báo cáo nhóm ghi TV2 dùng ChatGPT cho CloudWatch, script giám sát, kiểm thử và tài liệu. [Worklog TV2](../worklogs/Week_03_Member02.md) ghi thêm Cursor/Grok để tích hợp mã, đối chiếu kết quả API với Console và xử lý minh chứng. TV2 trực tiếp vận hành West, cấu hình dashboard và alarm, kiểm thử và tự commit.
