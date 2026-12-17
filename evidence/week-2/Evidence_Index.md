# Danh mục minh chứng Week 02

Ngày thực hành 17/12/2026 (ICT). Bộ cục bộ trong `Report_week2/` có 18 ảnh chính, 18 ảnh bổ trợ, checklist `00_DOC_TRUOC_CHECKLIST.txt` và `DANH_MUC_ANH.csv`. Mã dưới đây trùng tiền tố tên tệp trong danh mục CSV. Theo cấu trúc Week 01, mỗi tuần có một danh mục ở thư mục riêng. Ảnh Week 02 chứa thông tin tài khoản và được giữ ở kho cục bộ.

| Hạng mục | Ảnh chính | Ảnh bổ trợ |
| --- | --- | --- |
| Peering và định tuyến | 04 Active ở West, 05 Route Table East, 06 Route Table West | 01–02 VPC/Subnet East, 03 yêu cầu Pending |
| EC2 và kết nối quản trị | 07 inbound SG East, 10–12 trạng thái EC2, 13 OpenTunnel AccessDenied, 19 EICE Available | 08–09, 14–18 cấu hình chuẩn bị, 20–23 CloudShell VPC và SSH |
| ICMP và HTTP qua IP | 24B ping East → West, 37 HTTP cục bộ ở East, 38–39 HTTP hai chiều | 25 ping West → East |
| Private Hosted Zone và DNS | 43 liên kết hai VPC, 44 bản ghi và TTL, 45A–45B và 46 kiểm thử | 40–42 CLI gửi yêu cầu và xác minh liên kết |

Ảnh 45A và 45B bổ sung cho nhau. Week 02 chưa có ảnh cấu hình độc lập mới của VPC, Subnet hay SG West và chưa có ảnh xác nhận EC2 West đã Stop. Bài kiểm thử thiếu route chưa thực hiện. Xem [kết quả kiểm thử](../../docs/Week_02_Test_Results.md).
