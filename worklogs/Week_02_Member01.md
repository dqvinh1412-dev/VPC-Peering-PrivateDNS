# Worklog tuần 2 – Thành viên 1

- **Đề tài:** Connecting Two VPCs with VPC Peering and Route 53 Private Hosted Zone Internal DNS
- **Tuần:** 02 (12/12/2026 – 18/12/2026, giờ Việt Nam)
- **Thành viên:** Member 01 – Networking & Infrastructure (GitHub: `dqvinh1412-dev`)
- **Phạm vi:** AWS Academy Learner Lab, VPC East (`us-east-1`), phối hợp với VPC West (`us-west-2`), kiểm thử nội bộ và cập nhật repository.
- **Trạng thái thời lượng:** đã xác nhận 8 giờ 10 phút

## 1. Nhật ký công việc

| Ngày | Thời gian (ICT) | Công việc thực hiện | Thời lượng | Minh chứng / kết quả |
| --- | --- | --- | ---: | --- |
| 17/12/2026 | 14:00–19:00 | Rà soát mạng East; tạo yêu cầu VPC Peering cross-account, cross-region; phối hợp TV2 chấp nhận, cập nhật tuyến đến CIDR đối diện; cấu hình Security Group và triển khai EC2 East; xử lý lỗi EICE và SSH bằng CloudShell VPC Environment; triển khai Python HTTP Server tạm thời; phối hợp liên kết Private Hosted Zone và kiểm thử DNS, ICMP, HTTP hai chiều. Dừng EC2 East sau khi hoàn tất kiểm thử. | 5 giờ | 03–07, 10, 13, 19–23, 24B, 25, 37–46 (mã ảnh trong DANH_MUC_ANH.csv). |
| 17/12/2026 | 22:00–23:30 | Rà soát, phân loại 36 ảnh minh chứng; đối chiếu kết quả thực hành; làm việc với Codex để cập nhật Architecture V2, README, tài liệu triển khai, script tái hiện và kiểm thử; review, yêu cầu chỉnh sửa, kiểm tra kết quả test cục bộ và push các sản phẩm kỹ thuật. | 1 giờ 30 phút | Commit `577120c`; 10 tệp được cập nhật; Codex báo 10/10 test cục bộ đạt. |
| 18/12/2026 | 11:00–11:30 | Rà soát báo cáo TV2, mẫu báo cáo tuần 1, chuẩn bị worklog và đối chiếu Architecture V2. | 30 phút | Báo cáo và sơ đồ, thời lượng do thành viên xác nhận. |
| 18/12/2026 | 12:50–14:00 | Đối chiếu ảnh bổ sung của TV2, xây dựng báo cáo Word, nội dung nộp Markdown và khai báo AI theo form giảng viên, kiểm tra định dạng và chuẩn bị duyệt. | 1 giờ 10 phút | Báo cáo Word và các tệp Markdown Week 02. |

**Tổng thời lượng đã xác nhận:** 8 giờ 10 phút

## 2. Kết quả thực hành đã ghi nhận

- VPC East `10.0.0.0/16`, subnet `10.0.1.0/24`; VPC West `10.1.0.0/16`, subnet `10.1.1.0/24`.
- VPC Peering ở trạng thái Active tại thời điểm kiểm thử, hai Route Table có tuyến tới CIDR của VPC đối diện.
- EC2 East: Amazon Linux 2023, t3.micro, private IP `10.0.1.10`, không có Public IP; EC2 West: private IP `10.1.1.194`, có Public IP lúc kiểm thử.
- Private Hosted Zone `app.internal` thuộc tài khoản West, liên kết với cả hai VPC.
- Hai bản ghi A: `a.app.internal → 10.0.1.10` và `b.app.internal → 10.1.1.194`, TTL 60 giây.
- Ping bằng Private IP và Private DNS hai chiều: 4/4 gói, 0% packet loss; HTTP bằng IP và DNS hai chiều trả 200 OK. East dùng Python HTTP Server tạm thời, West dùng Apache.
- Chưa thực hiện thử nghiệm thiếu route; dự kiến tuần 4. Chưa chạy các script mới trên AWS; chỉ kiểm thử cục bộ.

## 3. Khó khăn và cách xử lý

| Vấn đề | Cách xử lý / kết quả |
| --- | --- |
| EICE Available nhưng không mở được tunnel do thiếu quyền `ec2-instance-connect:OpenTunnel` | Dùng CloudShell VPC Environment và phương thức SSH được cấp quyền; xác nhận truy cập đúng EC2 East qua private IP. |
| Không cài được Apache trên EC2 East trong phiên thực hành | Dùng Python HTTP Server tạm thời trên TCP 80 cho thử nghiệm. Kiểm tra LISTEN, HTTP 200 OK cục bộ và từ West. |
| `route53 GetChange` bị AccessDenied | Phối hợp TV2 đối chiếu association bằng CLI và Console; kiểm tra phân giải DNS và HTTP bằng tên miền từ hai EC2 để xác nhận chức năng thực tế. |
| Private IP West khác thiết kế ban đầu | Sử dụng địa chỉ thực tế `10.1.1.194`, đồng bộ A record, tài liệu và sơ đồ. |
| Cần đảm bảo code mới không suy diễn kết quả AWS | Review script, thêm xác minh đúng máy nguồn/đúng tài khoản, xác minh HTTP đúng nội dung và test cục bộ; không thực thi script thay đổi AWS trong phiên review. |

## 4. Sản phẩm và đóng góp Git

- Repository: [VPC-Peering-PrivateDNS](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS)
- Commit Week 02: [577120c – feat: complete Week 02 VPC peering and private DNS](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/577120c09562ac6bb837fc901b4466dec85f019b)
- Tệp cập nhật: README, .gitignore, Architecture V2 (.drawio, .svg), tài liệu triển khai và kết quả kiểm thử, Evidence Index, configure.py, verify.py, test_week02.py.
- Bộ minh chứng 36 ảnh gốc giữ trong kho cục bộ; repository Public chỉ có danh mục minh chứng tuần 2. Không upload credentials, private keys hoặc các ảnh chứa thông tin định danh cá nhân lên repository Public.

## 5. Khai báo sử dụng AI

- **ChatGPT:** Hướng dẫn thao tác AWS, giải thích lỗi quyền IAM, hỗ trợ tổ chức bằng chứng, kiểm tra kết quả thực tế, review tài liệu và script; đã trực tiếp hỗ trợ kiểm tra và thao tác một số bước trong console/CloudShell của phiên Lab theo yêu cầu người dùng.
- **Kiểm chứng:** Đối chiếu ảnh và terminal AWS thực tế, kiểm tra CIDR/IP/route/DNS, chạy thử cục bộ 10 bài test theo kết quả Codex báo, kiểm tra Git diff và xác nhận commit. Không đồng nhất kết quả đo trực tiếp trên AWS với kết quả test cục bộ hoặc nội dung AI đề xuất.
- Thành viên chịu trách nhiệm xác nhận nội dung, thời lượng thực tế và hiểu các thao tác đã thực hiện.

## 6. Kế hoạch tiếp theo

- Đã duyệt báo cáo tiến độ tuần 2 và chốt thời lượng. Chuẩn bị cập nhật worklog lên GitHub.
- Tuần 3: tích hợp, bảo mật, giám sát và tự động hóa; kiểm tra lại dịch vụ HTTP East khi khởi động Lab.
- Tuần 4: kiểm thử thiếu route có kiểm soát và khôi phục cấu hình, phân tích kết quả, chi phí, cleanup và sản phẩm cuối kỳ.
