# Dịch vụ AWS trong đồ án

| Dịch vụ hoặc thành phần | Vai trò trong đề tài | Trạng thái Week 01 |
| --- | --- | --- |
| Amazon VPC · East | VPC, Subnet, Route Table và DNS settings cho phía East | **VERIFIED** · Thành viên 1 đã triển khai và kiểm tra |
| Amazon VPC · West | `vpc-west`, `subnet-west`, DNS settings và định tuyến | **VERIFIED** · Subnet liên kết trực tiếp với `rtb-02b5a6bd160eaed27`. Các tuyến `local` và mặc định đều `Active` |
| Internet Gateway · West | Đích cho tuyến mặc định `0.0.0.0/0` | **VERIFIED** · `igw-west` đã `Attached`. Subnet và IGW có đủ `Name`, `Project`, `Owner` |
| Amazon EC2 | Hai máy kiểm thử kết nối qua private IP và phân giải tên nội bộ | **PLANNED** |
| Security Group | Kiểm soát lưu lượng cho các EC2 dùng trong kiểm thử | West đã tạo `ec2-west-sg`. Tags chưa được đối chiếu lại bằng ảnh mới và kiểm thử lưu lượng vẫn **PLANNED** |
| VPC Peering | Kết nối hai VPC ở hai Region, trên hai AWS Account | **PLANNED** · Cần kiểm tra quyền cross-account và cấu hình tuyến hai chiều |
| Amazon Route 53 | Private Hosted Zone `app.internal`, hai A Record và liên kết với cả hai VPC | **PLANNED** · Cần xác nhận quyền liên kết cross-account |
| Amazon CloudWatch | Theo dõi nếu được đưa vào phạm vi các tuần sau | **UNVERIFIED** về phạm vi sau Week 01 · Chưa triển khai |

Mỗi thành viên dùng một AWS Account trong Learner Lab. Ngày 11/12/2026, East lúc 10:44 và West lúc 12:29 đều hiển thị `Used $0 of $50`. Đây là số liệu tại thời điểm kiểm tra và có thể cập nhật chậm.

IaC chưa được triển khai trong Week 01 và công cụ IaC chưa được xác nhận. Xem [thiết kế mạng](Network_Design.md) để tra cứu CIDR, tuyến và thông số DNS.
