# Dịch vụ AWS trong đồ án

| Dịch vụ hoặc thành phần | Vai trò trong đề tài | Trạng thái Week 01 |
| --- | --- | --- |
| Amazon VPC · East | VPC, Subnet, Route Table và DNS settings cho phía East | **VERIFIED** · Thành viên 1 đã triển khai và kiểm tra |
| Amazon VPC · West | VPC, Subnet, Route Table và DNS settings cho phía West | **UNVERIFIED** · Đang chờ thành viên 2 xác nhận |
| Amazon EC2 | Hai máy kiểm thử kết nối qua private IP và phân giải tên nội bộ | **PLANNED** |
| Security Group | Kiểm soát lưu lượng cho các EC2 dùng trong kiểm thử | **PLANNED** · Chưa tạo Security Group riêng |
| VPC Peering | Kết nối hai VPC ở hai Region và làm target cho các tuyến đến VPC đối diện | **PLANNED** |
| Amazon Route 53 | Private Hosted Zone `app.internal`, hai A Record và liên kết với cả hai VPC | **PLANNED** |
| Amazon CloudWatch | Theo dõi nếu được đưa vào phạm vi các tuần sau | **UNVERIFIED** về phạm vi sau Week 01 · Chưa triển khai |

AWS Academy Learner Lab là môi trường thực hành. IaC chưa được triển khai trong Week 01 và công cụ IaC chưa được xác nhận. Xem [thiết kế mạng](Network_Design.md) để tra cứu CIDR, tuyến và thông số DNS.
