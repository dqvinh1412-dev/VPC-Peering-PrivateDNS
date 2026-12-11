# Danh mục minh chứng R3 · Week 01

Hạ tầng nền tảng East và West được triển khai trên hai AWS Account khác nhau. Minh chứng gồm 12 ảnh East và 9 ảnh West.

Một số bản sao có che thông tin cá nhân. Thông số AWS và ngày giờ trong ảnh được giữ nguyên.

Ký hiệu — thể hiện thông tin không hiển thị trong ảnh chụp. Các ảnh minh chứng được đối chiếu thông qua Resource ID, cấu hình tài nguyên và những ảnh có ngày giờ hiển thị.

## Thành viên 1 · East

| Ảnh | Thành viên | Nội dung xác nhận | Region | Ngày giờ hiển thị | Trạng thái |
| --- | --- | --- | --- | --- | --- |
| [01-knowledge-check.png](member-01/01-knowledge-check.png) | Thành viên 1 | Knowledge Check đạt 100% (10 điểm), ngưỡng 70%, có thông báo hoàn thành. | — | — | Đã hoàn thành |
| [02-learner-lab.png](member-01/02-learner-lab.png) | Thành viên 1 | Learner Lab đang hoạt động và hiển thị `Used $0 of $50`. | — | — | Đã kiểm tra |
| [03-vpc-east-details.png](member-01/03-vpc-east-details.png) | Thành viên 1 | `vpc-east`, `10.0.0.0/16`, `Available`; DNS Resolution và DNS Hostnames đều bật. | us-east-1 | 10/12/2026 15:54 | Đã triển khai |
| [04-dns-settings.png](member-01/04-dns-settings.png) | Thành viên 1 | Hai tùy chọn DNS được chọn trong form. Ảnh 03 xác nhận giá trị sau khi lưu. | us-east-1 | — | Đã đối chiếu |
| [05-subnet-east-details.png](member-01/05-subnet-east-details.png) | Thành viên 1 | `subnet-east`, `10.0.1.0/24`, `us-east-1a`, 251 IPv4 khả dụng, dùng `rt-east`, tự cấp public IPv4 tắt. | us-east-1 | 10/12/2026 15:54 | Đã triển khai |
| [06-route-table-east-routes.png](member-01/06-route-table-east-routes.png) | Thành viên 1 | Route Table `rtb-0f780ff4f6edeebd7`, tuyến `10.0.0.0/16 → local` ở trạng thái `Active`. | us-east-1 | — | Đã triển khai |
| [07-subnet-association.png](member-01/07-subnet-association.png) | Thành viên 1 | Console xác nhận cập nhật liên kết `subnet-east` với `rt-east`. | us-east-1 | — | Đã triển khai |
| [08-vpc-east-tags.png](member-01/08-vpc-east-tags.png) | Thành viên 1 | VPC East có các tag `Name`, `Project` và `Owner`. | us-east-1 | — | Đã kiểm tra |
| [09-subnet-east-tags.png](member-01/09-subnet-east-tags.png) | Thành viên 1 | Subnet East có các tag `Name`, `Project` và `Owner`. | us-east-1 | 10/12/2026 15:55 | Đã kiểm tra |
| [10-route-table-east-tags.png](member-01/10-route-table-east-tags.png) | Thành viên 1 | Tab Tags đối chiếu tên `rt-east` với ID bảng định tuyến trong ảnh 06. | us-east-1 | — | Đã kiểm tra |
| [11-resource-map.png](member-01/11-resource-map.png) | Thành viên 1 | Resource Map có một subnet, hai bảng định tuyến và đường nối `subnet-east` với `rt-east`. | us-east-1 | 10/12/2026 15:56 | Đã triển khai |
| [12-learner-lab-budget-2026-12-11.png](member-01/12-learner-lab-budget-2026-12-11.png) | Thành viên 1 | Learner Lab hiển thị `Used $0 of $50` tại thời điểm kiểm tra. | — | 11/12/2026 10:44 | Đã kiểm tra |

## Thành viên 2 · West

| Ảnh | Thành viên | Nội dung xác nhận | Region | Ngày giờ hiển thị | Trạng thái |
| --- | --- | --- | --- | --- | --- |
| [01-vpc-west-details.png](member-02/01-vpc-west-details.png) | Thành viên 2 | `vpc-west`, `10.1.0.0/16`, DNS Resolution và DNS Hostnames đã bật. Resource Map còn hiển thị tên subnet trước khi đổi. | us-west-2 | 11/12/2026 12:07 | Đã triển khai |
| [02-dns-settings.png](member-02/02-dns-settings.png) | Thành viên 2 | Form DNS của `vpc-west` có hai tùy chọn được bật. Ảnh 01 thể hiện trạng thái đã lưu. | us-west-2 | 11/12/2026 06:34 | Đã đối chiếu |
| [03-subnet-west-details-and-tags.png](member-02/03-subnet-west-details-and-tags.png) | Thành viên 2 | `subnet-west`, `10.1.1.0/24`, `us-west-2a`, liên kết Route Table riêng; đủ ba tag, tự cấp public IPv4 tắt. | us-west-2 | 11/12/2026 12:21 | Đã triển khai |
| [04-route-table-west-routes.png](member-02/04-route-table-west-routes.png) | Thành viên 2 | Route Table `rtb-02b5a6bd160eaed27` có tuyến `10.1.0.0/16 → local` và `0.0.0.0/0 → IGW` đều `Active`. | us-west-2 | 11/12/2026 12:18 | Đã triển khai |
| [05-subnet-association.png](member-02/05-subnet-association.png) | Thành viên 2 | Liên kết trực tiếp `subnet-west` với `rtb-02b5a6bd160eaed27`. | us-west-2 | 11/12/2026 12:24 | Đã triển khai |
| [06-route-table-west-tags.png](member-02/06-route-table-west-tags.png) | Thành viên 2 | Route Table riêng có `Project`, `Owner` và chưa có `Name`. | us-west-2 | 11/12/2026 12:24 | Đã kiểm tra |
| [07-internet-gateway-and-tags.png](member-02/07-internet-gateway-and-tags.png) | Thành viên 2 | `igw-west` đã gắn vào `vpc-west` và có đủ ba tag. | us-west-2 | 11/12/2026 12:27 | Đã triển khai |
| [08-security-group-west.png](member-02/08-security-group-west.png) | Thành viên 2 | `ec2-west-sg` đã tạo với 3 inbound rules (HTTP, SSH, ICMP). Chưa kiểm thử trên EC2. | us-west-2 | 11/12/2026 06:40 | Đã tạo cấu hình |
| [09-learner-lab-budget-2026-12-11.png](member-02/09-learner-lab-budget-2026-12-11.png) | Thành viên 2 | Learner Lab hiển thị `Used $0 of $50` tại thời điểm kiểm tra. | — | 11/12/2026 12:29 | Đã kiểm tra |

## Nguồn và các mục cần đối chiếu

- Ảnh East 01–11 lấy trực tiếp từ kho ảnh chụp cục bộ Week 01. Ảnh ngân sách East và các ảnh West được trích nguyên byte từ hình nhúng trong báo cáo Word chính thức.
- Bộ ảnh gốc được lưu riêng để cung cấp cho giảng viên.
- VPC West lúc 12:07 vẫn hiển thị subnet và bảng định tuyến ban đầu. Ảnh West 04 ghi hai tuyến đang Active lúc 12:18. Ảnh West 03, 05 và 06 ghi nhận cấu hình sau thay đổi, với subnet-west liên kết trực tiếp bảng rtb-02b5a6bd160eaed27.
- Chưa thấy ảnh Knowledge Check của thành viên 2. Tags của VPC và Security Group West chưa được xác minh lại bằng ảnh mới.
- EC2, VPC Peering, Private Hosted Zone, kiểm thử ping/curl và kiểm thử thiếu route thuộc kế hoạch Week 02.
