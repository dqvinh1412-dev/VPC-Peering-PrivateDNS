# Worklog Week 03 – Thành viên 1

**Ngày 24/12/2026 · Giờ Việt Nam (UTC+7)**

Phạm vi của TV1 là mạng và hạ tầng East tại `us-east-1`. [Danh mục minh chứng của TV1](../evidence/week-3/Evidence_Index.md)

| Phiên | Thời gian | Nội dung công việc | Thời lượng |
| --- | --- | --- | --- |
| 1 | 13:00–14:00 | TV1 đã xác nhận khung giờ, chưa tách nội dung chi tiết của phiên này. | 1 giờ |
| 2 | 15:00–18:00 | Đối chiếu hạ tầng East, kiểm tra dịch vụ HTTP và DNS, phối hợp kiểm thử hai chiều, rà soát bảo mật và tổng hợp minh chứng. | 3 giờ |

**Tổng thời lượng ngày 24/12/2026: 4 giờ** (phiên 1: 1 giờ, phiên 2: 3 giờ).

## Kết quả phía East

- Kiểm tra EC2, VPC Peering, route tới West và liên kết subnet. Đối chiếu Security Group, Network ACL, IAM Role, IMDSv2 và DNS với [kết quả rà soát](../docs/Week_03_Security_Review.md).
- Khởi chạy HTTP tạm thời trên EC2 East và xác nhận dịch vụ qua localhost và tên nội bộ. Phát hiện lượt ping ban đầu chạy nhầm ở CloudShell. Sau khi kiểm tra lại hostname EC2 East, ping và HTTP tới West qua IP và DNS đều đạt. [Bảng kiểm thử và cách xử lý](../docs/Week_03_Test_Results.md)
- Đối chiếu [script Network Audit](../scripts/week-03/network_audit.py) với phiên CloudShell. Kết quả 26 PASS, 3 WARN, 0 FAIL, 0 ERROR, mã thoát 0. Ghi nhận ba cảnh báo và giữ nguyên cấu hình bảo mật.
- Kiểm tra 24 test Week 03 và 10 test hồi quy Week 02. Đối chiếu mã SHA-256 và chuẩn bị bản sao đã che định danh cho 18 ảnh chính và 1 ảnh phụ lục.
