# Thiết kế mạng

East và West nằm trong hai AWS Account khác nhau. Các thông số Week 01 đã được đối chiếu với báo cáo chung và [danh mục minh chứng](../evidence/week-1/Evidence_Index.md).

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
| Owner Tag | Có tag `Owner`. Giá trị MSSV dùng để đối chiếu trong bản nộp riêng. |

Thành viên 1 đã kiểm tra tuyến `local`, Tags của các tài nguyên chính và Resource Map. East chưa có IGW hoặc tuyến mặc định ra Internet. Console báo không tải được DNS Firewall rule groups. Nguyên nhân đang chờ xác minh.

## West · VERIFIED

| Hạng mục | Giá trị đã ghi nhận |
| --- | --- |
| Region | `us-west-2` |
| Availability Zone | `us-west-2a` |
| VPC | `vpc-west` (`vpc-04d76da1493f176c0`) |
| VPC CIDR | `10.1.0.0/16` |
| Subnet | `subnet-west` (`subnet-0841e6b8559b20905`) |
| Subnet CIDR | `10.1.1.0/24` |
| DNS Resolution và DNS Hostnames | Cả hai đều `Enabled` |
| Auto-assign public IPv4 | `No` |
| Main Route Table | `rtb-0d87b3c86ce20c4be` |
| Route Table đang dùng | `rtb-02b5a6bd160eaed27` (`Main: No`) |
| Subnet Association | `subnet-west` liên kết trực tiếp với `rtb-02b5a6bd160eaed27` |
| Tuyến local | `10.1.0.0/16` → `local` (`Active`) |
| Tuyến mặc định | `0.0.0.0/0` → `igw-west` (`Active`) |
| Internet Gateway | `igw-west` (`igw-04c2bff847fc5cbc1`), `Attached` |
| Tags đã kiểm tra lại ngày 11/12 | Subnet và IGW đủ `Name`, `Project`, `Owner`. Route Table riêng có `Project` và `Owner`, chưa có `Name`. |
| Security Group | `ec2-west-sg` (`sg-05b61543a6d1e4163`) đã tạo để chuẩn bị kiểm thử |

**UNVERIFIED** — Tags của VPC và Security Group phía West chưa được đối chiếu lại bằng ảnh mới. Phương thức truy cập và quản trị EC2 còn chờ thống nhất.

## EC2 · PLANNED

| Tên EC2 | Instance Type | Private IP dự kiến | Security Group |
| --- | --- | --- | --- |
| `ec2-east` | `t3.micro` | `10.0.1.10` | `sg-east` |
| `ec2-west` | `t3.micro` | `10.1.1.10` | `ec2-west-sg` đã tạo, cấu hình dùng cho kiểm thử sẽ được rà soát |

## VPC Peering · PLANNED

Dự kiến thiết lập cross-account VPC Peering giữa `vpc-east` (`us-east-1`) và `vpc-west` (`us-west-2`). Nhóm sẽ kiểm tra quyền trên cả hai Learner Lab trước khi tạo và chấp nhận kết nối.

| Route Table | Destination | Target dự kiến |
| --- | --- | --- |
| `rt-east` | `10.1.0.0/16` | Peering Connection |
| `rtb-02b5a6bd160eaed27` | `10.0.0.0/16` | Peering Connection |

## Route 53 Private Hosted Zone · PLANNED

Dự kiến tạo Private Hosted Zone `app.internal` và kiểm tra quyền liên kết với VPC ở AWS Account còn lại. Đề tài sử dụng DNS nội bộ và không đăng ký tên miền công khai.

| Record | Type | Giá trị dự kiến |
| --- | --- | --- |
| `a.app.internal` | `A` | `10.0.1.10` |
| `b.app.internal` | `A` | `10.1.1.10` |

Dự kiến kiểm tra `ping` và `curl` giữa hai EC2 qua private IP, phân giải hai tên DNS từ cả hai VPC và đối chiếu kết quả với các A Record trên. Week 01 chưa có kết quả của các phép thử này.

## Ghi chú cho Architecture V2

Architecture V1 ghi lại thiết kế ban đầu. Trong Week 02, nhóm sẽ cập nhật Architecture V2 theo các điểm sau.

- Thể hiện ranh giới hai AWS Account và hai Region. Đánh dấu Peering và liên kết Private Hosted Zone cross-account là hạng mục dự kiến cho đến khi kiểm tra quyền Learner Lab.
- Vẽ liên kết trực tiếp của `subnet-west` với `rtb-02b5a6bd160eaed27`, tuyến mặc định qua `igw-west` và Security Group `ec2-west-sg`. Thể hiện `Auto-assign public IPv4: No` cùng với tuyến qua IGW để mô tả đúng cấu hình West.
- Thống nhất phương thức quản trị EC2 và quyết định giữ hay điều chỉnh tuyến mặc định của West trước khi chốt sơ đồ V2.
