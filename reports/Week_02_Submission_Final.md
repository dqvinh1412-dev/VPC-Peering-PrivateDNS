# Báo cáo tiến độ tuần 2 (12/12–18/12/2026)

**Đề tài:** Connecting Two VPCs with VPC Peering and Route 53 Private Hosted Zone Internal DNS.

## 1. Công việc đã thực hiện

- Đỗ Quốc Vinh: tạo yêu cầu VPC Peering từ East sang West, cấu hình Route Table và Security Group East, triển khai EC2 East, xử lý lỗi truy cập SSH bằng CloudShell VPC Environment, cài dịch vụ HTTP tạm bằng Python, liên kết Private Hosted Zone và kiểm thử hai chiều. Tổng hợp ảnh, cập nhật Architecture V2, tài liệu và script trong repository.
- Phạm Vĩ: chấp nhận VPC Peering, cập nhật định tuyến West, kiểm tra Security Group, triển khai EC2 West và Apache HTTP Server, tạo Route 53 Private Hosted Zone, cấp quyền liên kết VPC East, tạo bản ghi DNS và phối hợp kiểm thử. Bổ sung ảnh Security Group, CloudTrail và ngân sách.

Hai VPC thuộc hai tài khoản AWS và hai Region khác nhau: East ở us-east-1 (10.0.0.0/16), West ở us-west-2 (10.1.0.0/16). VPC Peering đã Active; mỗi Route Table có tuyến tới CIDR đối diện. EC2 East có private IP 10.0.1.10, EC2 West có private IP 10.1.1.194. Hosted Zone app.internal đã liên kết cả hai VPC và có hai bản ghi A: a.app.internal → 10.0.1.10, b.app.internal → 10.1.1.194, TTL 60 giây.

## 2. Kết quả kiểm thử

| Nội dung | East → West | West → East |
| --- | --- | --- |
| Ping bằng private IP | 4/4, mất gói 0% | 4/4, mất gói 0% |
| HTTP bằng private IP | HTTP 200, Hello from EC2 West! | HTTP 200, Hello from EC2 East! |
| Phân giải DNS | b.app.internal → 10.1.1.194 | a.app.internal → 10.0.1.10 |
| Ping bằng tên miền | 4/4, mất gói 0% | 4/4, mất gói 0% |
| HTTP bằng tên miền | HTTP/1.1 200 OK | HTTP/1.0 200 OK |

Kết quả AWS ghi nhận ngày 17/12/2026. West sử dụng Apache; East sử dụng Python HTTP Server tạm thời. CloudTrail xác nhận thao tác AcceptVpcPeeringConnection phía West lúc 14:44:48 ngày 17/12. Ngân sách West hiển thị 0,1/50 USD lúc 12:37 ngày 18/12.

## 3. Khó khăn và cách xử lý

- Quyền OpenTunnel bị từ chối dù EC2 Instance Connect Endpoint Available: dùng CloudShell VPC Environment và SSH được cấp quyền.
- East không cài được Apache trong phiên Lab: dùng Python HTTP Server tạm; West cài Apache thủ công sau khi User Data không thành công.
- West nhập nhầm đích route: sửa thành 10.0.0.0/16; chọn đúng Region khi tạo/ liên kết Hosted Zone.
- Route 53 GetChange bị AccessDenied: dùng list-hosted-zones-by-vpc, get-hosted-zone và kiểm thử DNS thực tế để xác nhận.
- HTTP West → East lỗi ở lượt đầu, sau khi cấu hình và kiểm tra lại thì đạt 200 OK.

## 4. Sản phẩm và đóng góp

- Repository: https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS
- Commit tuần 2 của TV1: [577120c](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/577120c09562ac6bb837fc901b4466dec85f019b)
- Architecture V2 (.drawio, .svg), README, tài liệu deployment và test results, Evidence Index, configure.py, verify.py và test_week02.py đã được cập nhật. Codex báo 10/10 bài test cục bộ đạt; chưa chạy script mới trên AWS.
- TV2 đã cung cấp báo cáo cá nhân và minh chứng thực hành, đồng thời đóng góp báo cáo tiến độ và Worklog trên GitHub qua các commit [2d827e1](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/2d827e1) và [8369f68](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/8369f68).
- Báo cáo Word kèm theo sử dụng ảnh thực tế; ảnh gốc có thông tin định danh được lưu riêng, không đưa lên repository Public.

## 5. Worklog và sử dụng AI

- Đỗ Quốc Vinh: 8 giờ 10 phút đã xác nhận (17/12: 5 giờ thực hành và 1 giờ 30 phút GitHub, 18/12: 30 phút buổi sáng và 1 giờ 10 phút hoàn thiện báo cáo từ 12:50 đến 14:00).
- Phạm Vĩ: 8 giờ đã xác nhận.
- Có dùng AI. TV1 sử dụng ChatGPT và Codex; TV2 sử dụng ChatGPT. Nhóm đối chiếu kết quả AI với dữ liệu AWS, ảnh gốc và kết quả kiểm thử; khai báo chi tiết riêng theo form của giảng viên.

## 6. Kế hoạch tiếp theo

Tuần 3: kiểm tra lại dịch vụ khi khởi động Lab; tích hợp kiểm thử, rà soát bảo mật, tìm hiểu CloudWatch metrics, alarm, dashboard và tự động hóa nếu Learner Lab cho phép. Tiếp tục theo dõi ngân sách. Thử nghiệm thiếu route và khôi phục được dự kiến thực hiện tuần 4, chưa thực hiện trong tuần 2.
