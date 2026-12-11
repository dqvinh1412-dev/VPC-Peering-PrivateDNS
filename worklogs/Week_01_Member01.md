# Worklog Week 01 · Thành viên 1

- Tài khoản GitHub — `dqvinh1412-dev`
- Vai trò — Networking & Infrastructure
- Hạn nộp báo cáo — 11/12/2026
- Số giờ — Khoảng **8 giờ**, theo ước tính hồi cứu

## Công việc đã hoàn thành · VERIFIED

- Phân tích yêu cầu, xây dựng kế hoạch và phân công nhiệm vụ.
- Nghiên cứu AWS Academy Learner Lab Student Guide, Learner Lab Readme và nội dung Compliance and Security. Hoàn thành Knowledge Check đạt **100%**.
- Nghiên cứu VPC, CIDR, Subnet, Route Table và VPC Peering. Khảo sát Default VPC.
- Triển khai `vpc-east`, bật DNS Resolution và DNS Hostnames, tạo `subnet-east` và `rt-east`, sau đó liên kết Subnet với Route Table.
- Kiểm tra tuyến `local`, Tags và Resource Map. Thu thập ảnh minh chứng trên AWS Console.
- Hoàn thiện sơ đồ Architecture V1 với sự hỗ trợ của AI.
- Khởi tạo cấu trúc repository cục bộ, thiết lập repository GitHub, tạo commit đầu tiên và push thành công lên `origin/main`.
- Cấu hình `.gitignore` và kiểm tra bảo mật các tệp dự kiến đưa lên GitHub.
- Kiểm tra và phân loại 31 ảnh chụp màn hình, chọn 6 ảnh minh chứng chính và 15 ảnh bổ sung.
- Tạo danh mục `Evidence_Index.md` và gói `Week_01_Primary_Evidence.zip`.
- Hoàn thiện bản báo cáo cá nhân `Week_01_Report_V2.docx` gồm 12 trang, có sơ đồ Architecture V1 và ảnh minh chứng.
- Đối chiếu hạ tầng West và Worklog của thành viên 2 để tổng hợp báo cáo chung Week 01. Xác nhận hai thành viên dùng hai AWS Account khác nhau.
- Kiểm tra ngân sách Learner Lab East lúc 10:44 ngày 11/12/2026. Giao diện hiển thị `Used $0 of $50` tại thời điểm kiểm tra.

Thông số AWS đã kiểm tra nằm trong [thiết kế mạng](../docs/Network_Design.md). Ảnh minh chứng đã được phân loại và lưu cục bộ. Sáu ảnh chính đã được chèn vào báo cáo V2.

[12 ảnh đối chiếu R3 của thành viên 1](../evidence/week-1/member-01/) gồm Knowledge Check, hạ tầng East và ngân sách Learner Lab. Thời gian và thông số trong [danh mục minh chứng](../evidence/week-1/Evidence_Index.md) lấy từ ảnh gốc.

### Phân bổ thời gian ước tính

| Ngày | Công việc | Giờ ước tính |
| --- | --- | ---: |
| 04–10/12 | Phân tích đề tài, phân công, nghiên cứu Learner Lab và kiến thức mạng, hoàn thành Knowledge Check | 3 |
| 10/12 | Triển khai và kiểm tra VPC, DNS, Subnet, Route Table, Subnet Association, Tags và Resource Map phía East | 2,25 |
| 10–11/12 | Thiết kế Architecture V1, quản lý GitHub, phân loại ảnh và soạn báo cáo | 2,75 |
| | **Tổng ước tính hồi cứu** | **8** |

## Các hạng mục sau Week 01

- **UNVERIFIED** — Quyền cross-account trong Learner Lab và phương thức quản trị EC2 đang chờ xác nhận.
- **PLANNED** — Triển khai EC2, VPC Peering và Route 53 Private Hosted Zone. Rà soát Security Group trước khi kiểm thử DNS, `ping` và `curl`.
- CloudWatch và IaC chưa được triển khai trong Week 01.
