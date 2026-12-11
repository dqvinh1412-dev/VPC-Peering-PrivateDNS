# VPC Peering và Route 53 Private DNS

Đồ án cuối kỳ môn Điện toán đám mây trên AWS Academy Learner Lab. Hai thành viên thiết kế kết nối giữa các VPC tại `us-east-1` và `us-west-2` bằng VPC Peering và phân giải tên nội bộ bằng Route 53 Private Hosted Zone.

| Thông tin | Giá trị |
| --- | --- |
| Project | `VPC-Peering-PrivateDNS` |
| Nhóm | 2 thành viên |
| Thành viên 1 | Đỗ Quốc Vinh · MSSV `24110383` · Networking & Infrastructure |
| Thành viên 2 | Phạm Vĩ · MSSV `24110387` · Compute, DNS & Monitoring |
| Giảng viên hướng dẫn | Huỳnh Xuân Phụng |
| Giai đoạn | Week 01 |
| Hạn nộp báo cáo tuần 1 | 11/12/2026 |

## Tiến độ

- **VERIFIED** — Hai thành viên đã triển khai hạ tầng nền tảng East và West trên hai AWS Account khác nhau. `subnet-east` liên kết `rt-east`. `subnet-west` liên kết trực tiếp với Route Table riêng `rtb-02b5a6bd160eaed27`, có tuyến `local` và tuyến mặc định qua `igw-west` đều `Active`.
- **UNVERIFIED** — Tags của VPC và Security Group phía West chưa được đối chiếu lại bằng ảnh ngày 11/12. Quyền cross-account trong Learner Lab và phương thức quản trị EC2 đang chờ xác nhận.
- **PLANNED** — Triển khai EC2, thiết lập cross-account và inter-region VPC Peering, liên kết Route 53 Private Hosted Zone và kiểm thử DNS, `ping`, `curl`. CloudWatch và IaC chưa được triển khai trong Week 01.

Các trạng thái phản ánh thông tin do thành viên dự án cung cấp. `VERIFIED` ghi nhận kết quả đã được thành viên kiểm tra, `UNVERIFIED` ghi nhận thông tin còn chờ xác nhận, và `PLANNED` ghi nhận hạng mục dự kiến.

### Minh chứng và báo cáo Week 01

- Đã khởi tạo repository GitHub và push thành công 12 tệp trong commit đầu tiên.
- Thành viên 1 đã phân loại 31 ảnh chụp màn hình, chọn 6 ảnh minh chứng chính và 15 ảnh bổ sung, đồng thời hoàn thành danh mục `Evidence_Index.md`.
- Ngày 11/12/2026, cả hai Learner Lab đều hiển thị `Used $0 of $50` tại thời điểm kiểm tra.
- Nhóm đã hoàn thiện báo cáo chung và bản tóm tắt Week 01. Thành viên 1 ghi nhận khoảng **8 giờ** theo ước tính hồi cứu. Thành viên 2 ghi nhận **6 giờ** theo Worklog đã chốt. Báo cáo đang chờ sinh viên nộp trên hệ thống.

## Tài liệu

- [Sơ đồ thiết kế ban đầu Architecture V1 (Draw.io)](architecture/Architecture_V1.drawio) và [bản PNG](architecture/Architecture_V1.png)
- [Thiết kế mạng và thông số triển khai](docs/Network_Design.md)
- [Các dịch vụ AWS và trạng thái sử dụng](docs/AWS_Services.md)
- [Khai báo sử dụng AI](docs/AI_Usage.md)
- [Worklog Week 01 của thành viên 1](worklogs/Week_01_Member01.md) và [thành viên 2](worklogs/Week_01_Member02.md)
- [Báo cáo chung Week 01 (Word)](reports/Week_01_Group_Report_Final.docx) và [bản tóm tắt](reports/Week_01_Submission_Final.md)

Các thay đổi thực tế cần phản ánh trong Architecture V2 được ghi ở mục [Ghi chú cho Architecture V2](docs/Network_Design.md#ghi-chú-cho-architecture-v2).

`reports/`, `scripts/` và `iac/` dành cho báo cáo, script và Infrastructure as Code. Ảnh minh chứng và danh mục Week 01 được lưu cục bộ trong `evidence/week-01/`. Git bỏ qua `evidence/`.

Giữ AWS credentials, private keys và tài liệu AWS Academy có nhãn *Confidential – Do Not Distribute* ngoài repository.
