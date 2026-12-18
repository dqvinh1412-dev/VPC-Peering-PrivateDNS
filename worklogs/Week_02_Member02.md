# Báo cáo tiến độ tuần 2 (12/12–18/12/2026)

**Đề tài:** Connecting Two VPCs with VPC Peering and Route 53 Private Hosted Zone Internal DNS.

**Thành viên:** Phạm Vĩ (24110387) – Account 165636105040, Region us-west-2 (Oregon).

## 1. Công việc đã thực hiện

- Mạng West và Peering: xác nhận vpc-west (vpc-04d76da1493f176c0, 10.1.0.0/16) đã bật DNS Resolution và DNS Hostnames; subnet-west (subnet-0841e6b8559b20905, 10.1.1.0/24) liên kết Route Table riêng rtb-02b5a6bd160eaed27. Chấp nhận Inter-Region VPC Peering pcx-09302162349e9c4ca từ tài khoản East (419871006643) và thêm tuyến 10.0.0.0/16 qua Peering (đã sửa lỗi nhập nhầm 0.0.0.0/16).
- EC2 và HTTP: triển khai ec2-west (i-0fd741ecc4f0bf8e4, Amazon Linux 2023, t3.micro, EBS 8 GiB gp3, LabInstanceProfile / LabRole, Key Pair key-west-member2), Private IP 10.1.1.194, Public IP ghi nhận 52.89.44.19. Security Group ec2-west-sg (sg-05b61543a6d1e4163) cho phép HTTP 80 từ 10.0.0.0/16 và My IP, SSH 22 từ IP cá nhân /32, ICMP IPv4 từ 10.0.0.0/16. User Data không cài được Apache nên cài thủ công httpd; trang EC2 WEST - SUCCESS hoạt động trên localhost và Public IPv4.
- Route 53: xử lý lỗi `The VPC ID is invalid.` (do chọn sai Region us-east-1), tạo Private Hosted Zone app.internal (Z00632554TJ2TIKO3UJN). Cấp quyền liên kết chéo tài khoản cho VPC East (vpc-056b4fdec4454d58b, us-east-1) và tạo hai bản ghi A, TTL 60 giây: a.app.internal → 10.0.1.10, b.app.internal → 10.1.1.194.

## 2. Kết quả và vấn đề cần xử lý

Kiểm thử West → East trên EC2 West qua EC2 Instance Connect ngày 17/12/2026 (11:31 UTC) đều đạt:

- `getent hosts a.app.internal` → 10.0.1.10 (PASS).
- `getent hosts b.app.internal` → 10.1.1.194 (PASS).
- `ping -c 4 a.app.internal` → 4/4 gói, 0% packet loss, RTT trung bình ~60,3–62,6 ms (PASS).
- `curl -i --max-time 10 http://a.app.internal` → HTTP/1.0 200 OK (SimpleHTTP/0.6 Python/3.9.25), nội dung Hello from EC2 East! (PASS).

Private IP thực tế của ec2-west là 10.1.1.194 thay cho .10 dự kiến, nhóm giữ nguyên. Tài khoản East gặp AccessDenied khi gọi get-change do giới hạn quyền voclabs, nhưng liên kết đã được xác nhận qua list-hosted-zones-by-vpc và get-hosted-zone. Thiếu ảnh trước Accept của VPC Peering, sử dụng ảnh sau Accept và nhật ký CloudTrail làm bằng chứng bổ sung. Tag Owner dùng MSSV 24110387. Không lưu file .pem, Access Key, Secret Key hoặc Session Token lên GitHub.

## 3. Worklog

- Phạm Vĩ: 8 giờ.

## 4. Kế hoạch tuần 3

Phối hợp kiểm thử chiều East → West; kiểm thử trường hợp thiếu route rồi khôi phục; tìm hiểu giám sát ec2-west bằng CloudWatch nếu Learner Lab cho phép; cập nhật Architecture V2, Worklog và Tags; theo dõi ngân sách.

## 5. Sản phẩm và khai báo AI

- Repository: https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS.
- Báo cáo Word tuần 2 và minh chứng trong `evidence/week-02/`: 01–09, 11–13 (01 và 13 đã xác nhận ngày 17/12/2026), ảnh CloudTrail và ảnh ngân sách.
- Có sử dụng AI: ChatGPT hỗ trợ giải thích lỗi, hướng dẫn thao tác trên CloudShell, EC2 Instance Connect và tổng hợp báo cáo. Sinh viên trực tiếp thực hành, đối chiếu kết quả và chịu trách nhiệm về nội dung.
