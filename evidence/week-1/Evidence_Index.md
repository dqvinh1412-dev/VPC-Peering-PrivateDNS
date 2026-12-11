# Danh mục minh chứng R3 · Week 01

Hạ tầng nền tảng East và West được triển khai trên hai AWS Account khác nhau. Minh chứng gồm 12 ảnh East và 9 ảnh West.

Các ảnh Console giữ đầy đủ 12 số AWS Account ID ở nơi ảnh gốc có hiển thị. Region, thời gian, thông số mạng và trạng thái được giữ theo ảnh nguồn. Ô đen che thông tin cá nhân ở giao diện, giá trị tag Owner khi chứa MSSV hoặc địa chỉ mạng cá nhân của nguồn SSH. Ảnh gốc và báo cáo nộp riêng giữ đủ thông tin đối chiếu.

Ký hiệu **—** dùng cho Region hoặc ngày giờ không hiển thị trong ảnh. Giờ trên thanh tác vụ được trình bày theo định dạng 24 giờ.

## Thành viên 1 · East

| Ảnh | Thành viên | Nội dung xác nhận | Region | Ngày giờ hiển thị | Trạng thái | Che thông tin |
| --- | --- | --- | --- | --- | --- | --- |
| [01-knowledge-check.png](member-01/01-knowledge-check.png) | Thành viên 1 | Knowledge Check đạt 100% (10 điểm), ngưỡng 70%, có thông báo hoàn thành. | — | — | Đã hoàn thành | — |
| [02-learner-lab.png](member-01/02-learner-lab.png) | Thành viên 1 | Learner Lab đang hoạt động và hiển thị `Used $0 of $50`. | — | — | Đã kiểm tra | Che tên đăng nhập ở terminal |
| [03-vpc-east-details.png](member-01/03-vpc-east-details.png) | Thành viên 1 | `vpc-east`, `10.0.0.0/16`, `Available`; DNS Resolution và DNS Hostnames đều bật. | us-east-1 | 10/12/2026 15:54 | Đã triển khai | Che tên đăng nhập |
| [04-dns-settings.png](member-01/04-dns-settings.png) | Thành viên 1 | Hai tùy chọn DNS được chọn trong form. Ảnh 03 xác nhận giá trị sau khi lưu. | us-east-1 | — | Đã đối chiếu | Che tên đăng nhập |
| [05-subnet-east-details.png](member-01/05-subnet-east-details.png) | Thành viên 1 | `subnet-east`, `10.0.1.0/24`, `us-east-1a`, 251 IPv4 khả dụng, dùng `rt-east`, tự cấp public IPv4 tắt. | us-east-1 | 10/12/2026 15:54 | Đã triển khai | Che tên đăng nhập |
| [06-route-table-east-routes.png](member-01/06-route-table-east-routes.png) | Thành viên 1 | Route Table `rtb-0f780ff4f6edeebd7`, tuyến `10.0.0.0/16 → local` ở trạng thái `Active`. | us-east-1 | — | Đã triển khai | Che tên đăng nhập |
| [07-subnet-association.png](member-01/07-subnet-association.png) | Thành viên 1 | Console xác nhận cập nhật liên kết `subnet-east` với `rt-east`. | us-east-1 | — | Đã triển khai | Che tên đăng nhập |
| [08-vpc-east-tags.png](member-01/08-vpc-east-tags.png) | Thành viên 1 | VPC East có các tag `Name`, `Project` và `Owner`. | us-east-1 | — | Đã kiểm tra | Che tên đăng nhập; che giá trị tag Owner chứa MSSV |
| [09-subnet-east-tags.png](member-01/09-subnet-east-tags.png) | Thành viên 1 | Subnet East có các tag `Name`, `Project` và `Owner`. | us-east-1 | 10/12/2026 15:55 | Đã kiểm tra | Che tên đăng nhập; che giá trị tag Owner chứa MSSV |
| [10-route-table-east-tags.png](member-01/10-route-table-east-tags.png) | Thành viên 1 | Tab Tags đối chiếu tên `rt-east` với ID bảng định tuyến trong ảnh 06. | us-east-1 | — | Đã kiểm tra | Che tên đăng nhập; che giá trị tag Owner chứa MSSV |
| [11-resource-map.png](member-01/11-resource-map.png) | Thành viên 1 | Resource Map có một subnet, hai bảng định tuyến và đường nối `subnet-east` với `rt-east`. | us-east-1 | 10/12/2026 15:56 | Đã triển khai | Che tên đăng nhập |
| [12-learner-lab-budget-2026-12-11.png](member-01/12-learner-lab-budget-2026-12-11.png) | Thành viên 1 | Learner Lab hiển thị `Used $0 of $50` tại thời điểm kiểm tra. | — | 11/12/2026 10:44 | Đã kiểm tra | Che tên đăng nhập ở terminal |

## Thành viên 2 · West

| Ảnh | Thành viên | Nội dung xác nhận | Region | Ngày giờ hiển thị | Trạng thái | Che thông tin |
| --- | --- | --- | --- | --- | --- | --- |
| [01-vpc-west-details.png](member-02/01-vpc-west-details.png) | Thành viên 2 | `vpc-west`, `10.1.0.0/16`, DNS Resolution và DNS Hostnames đã bật. Resource Map còn hiển thị tên subnet trước khi đổi. | us-west-2 | 11/12/2026 12:07 | Đã triển khai | Che tên đăng nhập và thông tin hồ sơ trình duyệt |
| [02-dns-settings.png](member-02/02-dns-settings.png) | Thành viên 2 | Form DNS của `vpc-west` có hai tùy chọn được bật. Ảnh 01 thể hiện trạng thái đã lưu. | us-west-2 | 11/12/2026 06:34 | Đã đối chiếu | Che tên đăng nhập và thông tin hồ sơ trình duyệt |
| [03-subnet-west-details-and-tags.png](member-02/03-subnet-west-details-and-tags.png) | Thành viên 2 | `subnet-west`, `10.1.1.0/24`, `us-west-2a`, liên kết Route Table riêng; đủ ba tag, tự cấp public IPv4 tắt. | us-west-2 | 11/12/2026 12:21 | Đã triển khai | Che tên đăng nhập và thông tin hồ sơ trình duyệt; che giá trị tag Owner chứa MSSV |
| [04-route-table-west-routes.png](member-02/04-route-table-west-routes.png) | Thành viên 2 | Route Table `rtb-02b5a6bd160eaed27` có tuyến `10.1.0.0/16 → local` và `0.0.0.0/0 → IGW` đều `Active`. | us-west-2 | 11/12/2026 12:18 | Đã triển khai | Che tên đăng nhập và thông tin hồ sơ trình duyệt |
| [05-subnet-association.png](member-02/05-subnet-association.png) | Thành viên 2 | Liên kết trực tiếp `subnet-west` với `rtb-02b5a6bd160eaed27`. | us-west-2 | 11/12/2026 12:24 | Đã triển khai | Che tên đăng nhập và thông tin hồ sơ trình duyệt |
| [06-route-table-west-tags.png](member-02/06-route-table-west-tags.png) | Thành viên 2 | Route Table riêng có `Project`, `Owner` và chưa có `Name`. | us-west-2 | 11/12/2026 12:24 | Đã kiểm tra | Che tên đăng nhập và thông tin hồ sơ trình duyệt; che giá trị tag Owner chứa MSSV |
| [07-internet-gateway-and-tags.png](member-02/07-internet-gateway-and-tags.png) | Thành viên 2 | `igw-west` đã gắn vào `vpc-west` và có đủ ba tag. | us-west-2 | 11/12/2026 12:27 | Đã triển khai | Che tên đăng nhập và thông tin hồ sơ trình duyệt; che giá trị tag Owner chứa MSSV |
| [08-security-group-west.png](member-02/08-security-group-west.png) | Thành viên 2 | `ec2-west-sg` đã tạo với 3 inbound rules (HTTP, SSH, ICMP). Chưa kiểm thử trên EC2. | us-west-2 | 11/12/2026 06:40 | Đã tạo cấu hình | Che tên đăng nhập và thông tin hồ sơ trình duyệt; giữ độ dài tiền tố /32 của IP nguồn SSH |
| [09-learner-lab-budget-2026-12-11.png](member-02/09-learner-lab-budget-2026-12-11.png) | Thành viên 2 | Learner Lab hiển thị `Used $0 of $50` tại thời điểm kiểm tra. | — | 11/12/2026 12:29 | Đã kiểm tra | Che tên đăng nhập ở terminal và thông tin hồ sơ trình duyệt |

## Nguồn và các mục cần đối chiếu

- Ảnh East 01–11 lấy từ kho cục bộ Week 01. Ảnh ngân sách East và các ảnh West lấy từ hình nhúng trong báo cáo Word chính thức.
- VPC West lúc 12:07 vẫn hiển thị subnet và bảng định tuyến ban đầu. Ảnh West 03–06 ghi nhận cấu hình sau thay đổi, với subnet-west liên kết trực tiếp bảng rtb-02b5a6bd160eaed27.
- Chưa thấy ảnh Knowledge Check của thành viên 2. Tags của VPC và Security Group West chưa được xác minh lại bằng ảnh mới.
- EC2, VPC Peering, Private Hosted Zone, kiểm thử ping/curl và kiểm thử thiếu route thuộc kế hoạch Week 02.
