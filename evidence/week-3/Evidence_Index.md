# Minh chứng Week 03

[Kiểm thử kết nối](../../docs/Week_03_Test_Results.md) · [Rà soát bảo mật](../../docs/Week_03_Security_Review.md) · [Giám sát West](../../docs/Week_03_Monitoring.md) · [Worklog TV1](../../worklogs/Week_03_Member01.md) · [Worklog TV2](../../worklogs/Week_03_Member02.md)

36 ảnh đã rà soát. Giờ ICT (UTC+7). Bản công khai che định danh trực tiếp trên ảnh. Bản gốc lưu ngoài Git.

## Thành viên 1 · East · 24/12/2026

18 ảnh chính và 1 ảnh phụ lục. Mã 08–09 dùng chung một ảnh. Giờ ghi theo ICT (UTC+7), lấy từ lệnh `date` hoặc đồng hồ trên ảnh. Dấu — biểu thị ảnh không hiển thị giờ chụp. Thời điểm tải tệp lên không được dùng làm giờ chụp.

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

## Thành viên 2 · West và DNS

14 ảnh ngày 24/12/2026 từ GitHub và 3 ảnh ngày 25/12/2026 trích từ Word bàn giao. Mã ảnh theo danh mục của TV2. W3-02 chưa có ảnh riêng. Giờ chụp khác với giờ cập nhật trạng thái trong AWS.

| Ảnh | Ngày giờ ICT | Nội dung quan sát được |
| --- | --- | --- |
| [W3-01](member-02/W3-01_EC2_West_Details-sanitized.png) | 24/12 · 16:24 | EC2 West, `subnet-west`, `10.1.1.194`, LabRole và IMDSv2 Required. Tab Networking không hiển thị số status check. |
| [W3-03](member-02/W3-03_Apache_Active-sanitized.png) | 24/12 · 16:28 | `httpd` active, lắng nghe TCP 80 sau khi sửa lệnh dán đôi. |
| [W3-04](member-02/W3-04_HTTP_Localhost_200-sanitized.png) | 24/12 · 16:29 | Apache trả HTTP 200 trên localhost và nội dung West. |
| [W3-05](member-02/W3-05_DNS_Resolution_West-sanitized.png) | 24/12 · 16:34 | `a.app.internal` → `10.0.1.10` và `b.app.internal` → `10.1.1.194` từ West. |
| [W3-06](member-02/W3-06_Ping_West_to_East_PrivateIP-sanitized.png) | 24/12 · 16:36 | Ping `10.0.1.10` nhận 4/4 gói, mất 0%. |
| [W3-06b](member-02/W3-06b_Ping_and_HTTP_West_to_East_DNS-sanitized.png) | 24/12 · 16:44 | Ping `a.app.internal` nhận 4/4 gói. HTTP qua DNS trả 200 và nội dung East. |
| [W3-07](member-02/W3-07_HTTP_West_to_East-sanitized.png) | 24/12 · 16:37 | HTTP qua `10.0.1.10` trả 200 và nội dung East. |
| [W3-08](member-02/W3-08_CloudWatch_CPUUtilization-sanitized.png) | 24/12 · 16:50 | CPUUtilization · Average, 300 giây. |
| [W3-09](member-02/W3-09_CloudWatch_NetworkIn-sanitized.png) | 24/12 · 16:53 | NetworkIn · Sum, 300 giây. |
| [W3-10](member-02/W3-10_CloudWatch_NetworkOut-sanitized.png) | 24/12 · 16:55 | NetworkOut · Sum, 300 giây. |
| [W3-11](member-02/W3-11_CloudWatch_StatusCheckFailed-sanitized.png) | 24/12 · 16:57 | StatusCheckFailed · Maximum, 300 giây. |
| [W3-12](member-02/W3-12_CloudWatch_Alarm_Config-sanitized.png) | 24/12 · 17:03 | Cấu hình ngưỡng CPU trung bình > 80%, chu kỳ 5 phút. |
| [W3-13](member-02/W3-13_CloudWatch_Alarm_OK-sanitized.png) | 24/12 · 17:08 | `ec2-west-cpu-high` ở trạng thái OK, 2/2 điểm trong 10 phút, cập nhật 10:07:27 UTC. Không gắn action. |
| [W3-14](member-02/W3-14_CloudWatch_Dashboard-sanitized.png) | 24/12 · 17:23 | `ec2-west-monitoring-dashboard` gồm 4 biểu đồ và một widget alarm. Đối chiếu bản lưu qua ghi nhận API trong tài liệu giám sát. |
| [W3-15](member-02/W3-15_SG_West_Inbound-sanitized.png) | 25/12 · 08:50 | `ec2-west-sg` có 5 inbound rule. HTTP và ICMP từ East, SSH từ prefix list, SSH và HTTP từ nguồn /32 đã che. |
| [W3-18](member-02/W3-18_Route53_A_Records-sanitized.png) | 25/12 · 08:45 | Hai bản ghi A của `app.internal` trỏ đến `10.0.1.10` và `10.1.1.194`, TTL 60 giây. |
| [W3-19](member-02/W3-19_Route53_VPC_Associations-sanitized.png) | 25/12 · 08:46 | Private Hosted Zone liên kết VPC tại `us-east-1` và `us-west-2`. |

Đối chiếu Word TV2: W3-15 lấy từ B16, W3-18 từ B6, W3-19 từ B7. W3-16 (outbound), W3-17 (danh sách zone), W3-20 (terminal unit test) và W3-21 (monitoring) là mã đề xuất trong hướng dẫn cũ. W3-19 đã cho thấy zone và cả hai liên kết VPC. Xem [checklist](../../docs/Week_03_Monitoring.md#checklist).
