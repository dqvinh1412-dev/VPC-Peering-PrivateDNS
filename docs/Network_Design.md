# Thiết kế mạng

## East · VERIFIED

Thông số dưới đây do thành viên 1 ghi nhận khi kiểm tra AWS Console trong Week 01.

| Hạng mục | Giá trị đã kiểm tra |
| --- | --- |
| Region | `us-east-1` |
| Availability Zone | `us-east-1a` |
| Availability Zone ID | `use1-az1` |
| VPC | `vpc-east` (`vpc-056b4fdec4454d58b`) |
| VPC CIDR | `10.0.0.0/16` |
| VPC State | `Available` |
| DNS Resolution | `Enabled` |
| DNS Hostnames | `Enabled` |
| Subnet | `subnet-east` (`subnet-048317f1698f5f195`) |
| Subnet CIDR | `10.0.1.0/24` |
| Available IPv4 addresses | 251 tại thời điểm kiểm tra |
| Auto-assign public IPv4 | `No` |
| Route Table | `rt-east` (`rtb-0f780ff4f6edeebd7`) |
| Route | `10.0.0.0/16` → `local` (`Active`) |
| Subnet Association | `subnet-east` đã liên kết với `rt-east` |
| Project Tag | `VPC-Peering-PrivateDNS` |
| Owner Tag | `24110383` |

Thành viên 1 đã kiểm tra tuyến `local`, Tags của các tài nguyên chính và Resource Map. Ảnh minh chứng sẽ được bổ sung khi hoàn thiện báo cáo.

## West · UNVERIFIED

| Hạng mục | Giá trị thiết kế |
| --- | --- |
| Region | `us-west-2` |
| Availability Zone | `us-west-2a` (đề xuất) |
| VPC | `vpc-west` |
| VPC CIDR | `10.1.0.0/16` |
| Subnet | `subnet-west` |
| Subnet CIDR | `10.1.1.0/24` |
| Route Table | `rt-west` |
| DNS Resolution và DNS Hostnames | Yêu cầu bật cả hai |

Đang chờ thành viên 2 xác nhận thông số và kết quả triển khai thực tế. Quan hệ AWS Account giữa hai thành viên và phương thức truy cập, quản trị EC2 cũng đang chờ xác nhận.

## EC2 và Security Group · PLANNED

| Tên EC2 | Instance Type | Private IP dự kiến | Security Group |
| --- | --- | --- | --- |
| `ec2-east` | `t3.micro` | `10.0.1.10` | `sg-east` |
| `ec2-west` | `t3.micro` | `10.1.1.10` | `sg-west` |

## VPC Peering · PLANNED

Dự kiến thiết lập inter-region VPC Peering giữa `vpc-east` (`us-east-1`) và `vpc-west` (`us-west-2`).

| Route Table | Destination | Target dự kiến |
| --- | --- | --- |
| `rt-east` | `10.1.0.0/16` | Peering Connection |
| `rt-west` | `10.0.0.0/16` | Peering Connection |

## Route 53 Private Hosted Zone · PLANNED

Dự kiến tạo Private Hosted Zone `app.internal` và associate với cả hai VPC. Đề tài sử dụng DNS nội bộ và không đăng ký tên miền công khai.

| Record | Type | Giá trị dự kiến |
| --- | --- | --- |
| `a.app.internal` | `A` | `10.0.1.10` |
| `b.app.internal` | `A` | `10.1.1.10` |

Dự kiến kiểm tra kết nối qua private IP giữa hai EC2, phân giải hai tên DNS từ cả hai VPC và đối chiếu kết quả với các A Record trên. Week 01 chưa có kết quả của các phép thử này.
