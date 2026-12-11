# Worklog Tuần 1 – Thành viên 2

- Tài khoản GitHub — `PViii_206`
- Repository: VPC-Peering-PrivateDNS

## 1. Nhiệm vụ và giờ làm

| STT | Nhiệm vụ | Giờ kế hoạch | Giờ thực tế |
|---|---|---|---|
| 1 | Nghiên cứu EC2, Route 53 Private Hosted Zone, DNS | 2 | 1,5 |
| 2 | Nghiên cứu AWS Learner Lab, IAM, ngân sách | 1,5 | 1 |
| 3 | Tạo/tham gia GitHub, chuẩn bị repository | 2 | 1 |
| 4 | Tạo hạ tầng VPC West | 1,5 | 1,5 |
| 5 | Thu thập minh chứng, viết báo cáo | 1 | 1 |
| | **Tổng** | **8** | **6** |

## 2. Nhật ký công việc

| Ngày | Công việc | Giờ thực tế | AWS/tài nguyên | Minh chứng | Vấn đề/cách xử lý |
|---|---|---|---|---|---|
| 9/12 | Nghiên cứu EC2, DNS, Private Hosted Zone | 1,5 | EC2, Route 53 | E18 | — |
| 9/12 | Truy cập Learner Lab, tìm hiểu quy định, IAM, ngân sách | 1 | Learner Lab, IAM | E16 | Hết phiên thì Start Lab lại, không Reset |
| 10/12 | Chuẩn bị repository và file worklog | 1 | GitHub | E17 | — |
| 10/12 | Tạo VPC, subnet, IGW, route, Security Group, bật DNS | 1,5 | VPC (us-west-2) | E10–E15 | — |
| 10/12 | Rà soát cấu hình và hoàn thiện báo cáo | 1 | VPC | E10–E18 | Xem mục 4 |

## 3. Hạ tầng VPC West (us-west-2)

| Tài nguyên | Tên | ID / giá trị |
|---|---|---|
| VPC | vpc-west | vpc-04d76da1493f176c0, 10.1.0.0/16 |
| Subnet | subnet-west | subnet-0841e6b8559b20905, 10.1.1.0/24, us-west-2a |
| Internet Gateway | igw-west | igw-04c2bff847fc5cbc1, Attached |
| Main Route Table | — | rtb-0d87b3c86ce20c4be |
| Route Table riêng đang dùng | Chưa có tag Name | rtb-02b5a6bd160eaed27, Main: No |
| Security Group | ec2-west-sg | sg-05b61543a6d1e4163. Source: SSH My IP (/32); HTTP 10.0.0.0/16; ICMP 10.0.0.0/16 |

DNS Resolution: Enabled. DNS Hostnames: Enabled.

Ảnh ngày 11/12/2026 xác nhận `subnet-west` liên kết trực tiếp với `rtb-02b5a6bd160eaed27`. Tuyến `10.1.0.0/16 → local` và `0.0.0.0/0 → igw-west` đều `Active`. Subnet và IGW có đủ `Name`, `Project`, `Owner`. Route Table riêng có `Project` và `Owner`, chưa có `Name`. Tags của VPC và Security Group chưa được đối chiếu lại bằng ảnh mới.

Learner Lab West hiển thị `Used $0 of $50` lúc 12:29 ngày 11/12/2026. East và West dùng hai AWS Account khác nhau. Nhóm sẽ kiểm tra quyền cross-account trước khi triển khai Peering và liên kết Private Hosted Zone trong Week 02.

## 4. Đối chiếu với phân công của nhóm

| Hạng mục | Ban đầu | Yêu cầu | Trạng thái |
|---|---|---|---|
| Tên subnet | subnet-west-a | subnet-west | Đã sửa |
| Route table | Main (rtb-0d87b3c86ce20c4be) | Dùng Route Table riêng | Đã chuyển sang rtb-02b5a6bd160eaed27. Tag Name còn thiếu |
| Liên kết subnet | Chưa xác minh | Explicit với Route Table riêng | Đã xác nhận ngày 11/12 |
| Tag Owner | Member-2 | MSSV | Đã sửa |
| Auto-assign Public IPv4 | Không | Không | Đã kiểm tra |

## 5. Research Notes (E18)

- **EC2:** dịch vụ máy chủ ảo của AWS. Mỗi instance chạy trong một subnet, được tạo từ AMI, có instance type và Security Group.
- **DNS:** phân giải tên miền thành địa chỉ IP. Bản ghi thường gặp: A (tên → IPv4), CNAME (tên → tên khác), PTR (IP → tên).
- **Route 53 Private Hosted Zone:** vùng DNS nội bộ, chỉ phân giải trong các VPC được liên kết. VPC phải bật DNS Resolution và DNS Hostnames.
- **VPC Peering:** kết nối riêng giữa hai VPC. CIDR không được trùng nhau, không có tính bắc cầu, cần thêm route ở cả hai phía.
- **Security Group:** tường lửa mức instance, stateful, chỉ có luật cho phép.
- **IAM:** quản lý danh tính và quyền theo nguyên tắc đặc quyền tối thiểu. Learner Lab giới hạn quyền IAM.
- **Ngân sách:** theo dõi số dư trong Learner Lab (số liệu có thể cập nhật trễ), dừng EC2 khi không dùng.

## 6. Khai báo sử dụng AI

- **ChatGPT:** giải thích kiến thức AWS, hướng dẫn thao tác Console, kiểm tra cấu hình qua ảnh, hỗ trợ soạn Worklog.
- **Claude:** soạn bản nháp Research Notes, sắp xếp thứ tự công việc còn lại.
- **Phần tự thực hiện:** [ Thao tác trên AWS Console, chụp minh chứng, kiểm tra nội dung]

## 7. Minh chứng

| Mã | Nội dung | Đã lưu |
| E10 | VPC West Details | [x] |
| E11 | DNS Settings | [x] |
| E12 | Subnet Details | [x] |
| E13 | Internet Gateway | [x] |
| E14 | Route Table | [x] |
| E15 | Security Group | [x] |
| E16 | Learner Lab Budget | [x] |
| E17 | GitHub Commit History | [x] |
| E18 | Research Notes (mục 5) | [x] |

[9 ảnh đối chiếu R3 của thành viên 2](../evidence/week-1/member-02/) xác nhận hạ tầng West và ngân sách Learner Lab. [Danh mục minh chứng](../evidence/week-1/Evidence_Index.md) ghi rõ thời điểm chụp và các tag chưa được đối chiếu lại.
