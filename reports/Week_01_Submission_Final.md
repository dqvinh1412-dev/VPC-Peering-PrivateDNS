# Báo cáo tiến độ tuần 1 (04/12–11/12/2026)

**Đề tài:** Connecting Two VPCs with VPC Peering and Route 53 Private Hosted Zone Internal DNS.

**Thành viên:** Đỗ Quốc Vinh (24110383) và Phạm Vĩ (24110387).

## 1. Công việc đã thực hiện

- Đỗ Quốc Vinh: nghiên cứu Learner Lab, VPC, CIDR, Subnet, Route Table và VPC Peering; hoàn thành Knowledge Check (100%); tạo VPC East tại us-east-1 (10.0.0.0/16), subnet-east (10.0.1.0/24), rt-east; bật DNS Resolution và DNS Hostnames, liên kết subnet với route table, kiểm tra tuyến local và Tags. Hoàn thành sơ đồ Architecture V1, chuẩn bị repository và tổng hợp minh chứng.
- Phạm Vĩ: nghiên cứu EC2, Route 53, DNS, IAM và ngân sách; tạo VPC West tại us-west-2 (10.1.0.0/16), subnet-west (10.1.1.0/24), cấu hình DNS, Internet Gateway, route mặc định và Security Group ec2-west-sg. Ảnh ngày 11/12 xác nhận subnet-west đã liên kết trực tiếp với bảng định tuyến riêng rtb-02b5a6bd160eaed27; hai tuyến local và IGW đều Active. Subnet và IGW có đủ Tags, bảng định tuyến riêng có Owner và Project nhưng chưa có Name. Tags VPC và SG chưa đối chiếu lại. Đã đóng góp Worklog trên GitHub.

## 2. Kết quả và vấn đề cần xử lý

Nhóm đã xây dựng nền tảng mạng ở hai Region và quy hoạch CIDR không chồng lấn. Hai thành viên dùng hai AWS Account khác nhau; tuần 2 cần kiểm tra quyền cross-account Peering và liên kết Private Hosted Zone. Phía West có route qua Internet Gateway, khác với phương án private subnet ban đầu, cần thống nhất lại phương thức truy cập EC2. EC2, Peering, Private Hosted Zone và kiểm thử ping/curl chưa hoàn thành. Ngày 11/12/2026, Learner Lab của cả hai hiển thị Used $0 of $50 (10:44 và 12:29); tổng chi phí hiển thị 0 USD tại thời điểm kiểm tra, có thể cập nhật chậm.

## 3. Worklog

- Đỗ Quốc Vinh: 8 giờ.
- Phạm Vĩ: 6 giờ.

## 4. Kế hoạch tuần 2

Kiểm tra quyền giữa hai tài khoản; thiết lập VPC Peering và route hai chiều; triển khai EC2, Security Group và Route 53 Private Hosted Zone app.internal; kiểm thử DNS, ping, curl và ghi nhận lỗi khi thiếu route.

## 5. Sản phẩm và khai báo AI

- Repository (Private): https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS.
- Sơ đồ kiến trúc, tài liệu thiết kế, Worklog và báo cáo Word có ảnh minh chứng.
- Có sử dụng AI: ChatGPT, Codex và Claude hỗ trợ nghiên cứu, hướng dẫn thao tác, tạo sơ đồ, tài liệu. Hai sinh viên trực tiếp thực hành trên AWS, đối chiếu kết quả và chịu trách nhiệm về nội dung.