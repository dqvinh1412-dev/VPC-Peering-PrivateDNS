# Minh chứng Week 03

[Kiểm thử kết nối](../../docs/Week_03_Test_Results.md) · [Rà soát bảo mật East](../../docs/Week_03_Security_Audit.md) · [Worklog TV1](../../worklogs/Week_03_Member01.md)

## Thành viên 1 · East · 24/12/2026

18 ảnh chính và 1 ảnh phụ lục. Mã 08–09 dùng chung một ảnh. Giờ ghi theo ICT (UTC+7), lấy từ lệnh `date` hoặc đồng hồ trên ảnh. Dấu — biểu thị ảnh không hiển thị giờ chụp. Thời điểm tải tệp lên không được dùng làm giờ chụp.

Mỗi bản PNG đã che định danh trực tiếp trên điểm ảnh. Kho gốc, danh mục và mã SHA-256 đối chiếu được giữ riêng ngoài Git.

### Hạ tầng và dịch vụ East

| Ảnh | Giờ ICT | Nội dung quan sát được |
| --- | --- | --- |
| [01](member-01/01-learner-lab-sanitized.png) | — | Learner Lab đang hoạt động. Đồng hồ trong Lab là thời gian còn lại của phiên. |
| [02](member-01/02-east-ec2-running-sanitized.png) | 15:16 | `ec2-east` ở trạng thái Running, 3/3 kiểm tra đạt. |
| [03](member-01/03-peering-active-sanitized.png) | 15:17 | Peering `pcx-east-west` ở trạng thái Active. |
| [04](member-01/04-east-route-table-sanitized.png) | 15:20 | `rt-east` có route local `10.0.0.0/16` và route `10.1.0.0/16` qua peering, cả hai Active. |
| [05](member-01/05-east-subnet-association-sanitized.png) | 15:20 | `subnet-east` (`10.0.1.0/24`) liên kết trực tiếp với `rt-east`. |
| [06](member-01/06-east-sg-inbound-sanitized.png) | 15:22 | ICMP và HTTP từ CIDR West. SSH từ Security Group của EC2 Instance Connect Endpoint (EICE). |
| [07](member-01/07-east-ssh-sanitized.png) | 15:30:35 | Sau khi SSH, hostname và địa chỉ trên `ens5` xác nhận máy nguồn East là `10.0.1.10`. |
| [08–09](member-01/08-09-east-http-and-dns-sanitized.png) | 15:36:10 và 15:37:01 | HTTP tạm trên East hoạt động, localhost trả 200. Hai tên nội bộ phân giải đúng IP. |
| [10](member-01/10-east-own-dns-http-sanitized.png) | 15:39:24 | Trên East, `a.app.internal` trả HTTP 200 và nội dung của chính East. |

### Rà soát và kiểm thử liên VPC

| Ảnh | Giờ ICT | Nội dung quan sát được |
| --- | --- | --- |
| [11](member-01/11-east-sg-outbound-sanitized.png) | 15:40 | Security Group East cho phép mọi lưu lượng đi tới `0.0.0.0/0`. |
| [12](member-01/12-east-vpc-dns-sanitized.png) | 15:41 | VPC East bật DNS resolution và DNS hostnames. |
| [13](member-01/13-east-nacl-inbound-sanitized.png) | 15:43 | NACL mặc định của subnet East cho phép mọi lưu lượng IPv4 vào ở rule 100. |
| [14](member-01/14-east-nacl-outbound-sanitized.png) | 15:43 | Cùng NACL cho phép mọi lưu lượng IPv4 ra ở rule 100. |
| [15](member-01/15-east-to-west-ping-sanitized.png) | 16:27:09 | Từ EC2 East, ping IP và tên miền West. Mỗi lượt nhận 4/4 gói, mất 0%. |
| [16](member-01/16-east-to-west-http-sanitized.png) | 16:30:34 | Từ EC2 East, HTTP qua IP và tên miền West đều trả 200 và `Hello from EC2 West!`. |
| [17](member-01/17-east-iam-imdsv2-sanitized.png) | 17:09 | EC2 East dùng `LabRole`, IMDSv2 Required, IP riêng `10.0.1.10` và không có IPv4 công khai. |
| [18](member-01/18-east-phz-association-sanitized.png) | 17:10:43 | Route 53 liệt kê `app.internal.` trong các zone liên kết với VPC East ở `us-east-1`. |
| [19](member-01/19-east-network-audit-sanitized.png) | 17:28:08 | Network Audit trên CloudShell East trả 26 PASS, 3 WARN, 0 FAIL, 0 ERROR và mã thoát 0. |

### Phụ lục · Kiểm tra lại máy nguồn

| Ảnh | Giờ ICT | Cách diễn giải |
| --- | --- | --- |
| [P01](member-01/p01-wrong-test-source-sanitized.png) | 16:24:03 | Ping từ CloudShell mất 100% gói dù tên West phân giải đúng. Loại lượt này khỏi thống kê giữa hai EC2. Ảnh 15 ghi lại lần thử đúng nguồn. |
