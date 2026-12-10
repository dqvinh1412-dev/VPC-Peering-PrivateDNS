# VPC Peering và Route 53 Private DNS

Đồ án cuối kỳ môn Điện toán đám mây trên AWS Academy Learner Lab. Hai thành viên thiết kế kết nối giữa các VPC tại `us-east-1` và `us-west-2` bằng VPC Peering và phân giải tên nội bộ bằng Route 53 Private Hosted Zone.

| Thông tin | Giá trị |
| --- | --- |
| Project | `VPC-Peering-PrivateDNS` |
| Nhóm | 2 thành viên |
| Thành viên 1 | Đỗ Quốc Vinh · MSSV `24110383` · Networking & Infrastructure |
| Thành viên 2 | Phụ trách phía West · chờ xác nhận thông tin |
| Giảng viên hướng dẫn | Huỳnh Xuân Phụng |
| Giai đoạn | Week 01 |
| Hạn nộp báo cáo tuần 1 | 11/12/2026 |

## Tiến độ

- **VERIFIED** — Thành viên 1 đã hoàn thành hạ tầng nền tảng East và kiểm tra VPC, Subnet, Route Table, cấu hình DNS, Subnet Association, tuyến `local` và Tags. Sơ đồ Architecture V1 đã hoàn thành.
- **UNVERIFIED** — Đã có thiết kế phía West. Nhóm đang chờ thành viên 2 xác nhận kết quả triển khai. Quan hệ AWS Account giữa hai thành viên và phương thức quản trị EC2 cũng đang chờ xác nhận.
- **PLANNED** — Triển khai EC2, Security Group riêng, inter-region VPC Peering, Route 53 Private Hosted Zone và kiểm thử. CloudWatch và IaC chưa được triển khai trong Week 01.

Các trạng thái phản ánh thông tin do thành viên dự án cung cấp. `VERIFIED` ghi nhận kết quả đã được thành viên kiểm tra, `UNVERIFIED` ghi nhận thông tin còn chờ xác nhận, và `PLANNED` ghi nhận hạng mục dự kiến.

### Minh chứng và báo cáo Week 01

- Đã khởi tạo repository GitHub và push thành công 12 tệp trong commit đầu tiên.
- Đã kiểm tra và phân loại 31 ảnh chụp màn hình, chọn 6 ảnh minh chứng chính và 15 ảnh bổ sung, đồng thời hoàn thành danh mục `Evidence_Index.md`.
- Đã hoàn thành bản báo cáo cá nhân `Week_01_Report_V2.docx` gồm 12 trang, có sơ đồ Architecture V1 và 6 ảnh minh chứng chính.
- Báo cáo Week 01 đang chờ hoàn thiện Worklog và tổng hợp kết quả của thành viên 2 trước khi nộp.

## Tài liệu

- [Sơ đồ Architecture V1 (Draw.io)](architecture/Architecture_V1.drawio) và [bản PNG](architecture/Architecture_V1.png)
- [Thiết kế mạng và thông số triển khai](docs/Network_Design.md)
- [Các dịch vụ AWS và trạng thái sử dụng](docs/AWS_Services.md)
- [Khai báo sử dụng AI](docs/AI_Usage.md)
- [Worklog Week 01 của thành viên 1](worklogs/Week_01_Member01.md) và [thành viên 2](worklogs/Week_01_Member02.md)

`reports/`, `scripts/` và `iac/` dành cho báo cáo, script và Infrastructure as Code. Ảnh minh chứng và danh mục Week 01 được lưu cục bộ trong `evidence/week-01/`. Git bỏ qua `evidence/`.

Giữ AWS credentials, private keys và tài liệu AWS Academy có nhãn *Confidential – Do Not Distribute* ngoài repository.
