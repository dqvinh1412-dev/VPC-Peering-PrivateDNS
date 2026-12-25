# VPC Peering và Route 53 Private DNS

Đồ án cuối kỳ môn Điện toán đám mây trên AWS Academy Learner Lab. Hai thành viên thiết kế kết nối giữa các VPC tại `us-east-1` và `us-west-2` bằng VPC Peering và phân giải tên nội bộ bằng Route 53 Private Hosted Zone.

| Thông tin | Giá trị |
| --- | --- |
| Project | `VPC-Peering-PrivateDNS` |
| Nhóm | 2 thành viên |
| Thành viên 1 | `dqvinh1412-dev` · Networking & Infrastructure |
| Thành viên 2 | `PViii-206` · Compute, DNS & Monitoring |
| Giai đoạn | Week 03 · Rà soát mạng và giám sát EC2 ngày 24/12/2026, hoàn thiện báo cáo ngày 25/12/2026 |
| Hạn nộp báo cáo tuần 1 | 11/12/2026 |
| Hạn nộp lại theo R3 | 12/12/2026 |

## Week 03

[Báo cáo nhóm Week 03](reports/Week_03_Group_Report_Final.docx) · [Nội dung nộp bài](reports/Week_03_Submission_Final.md)

Hai EC2 đạt **10/10** phép thử kết nối ngày 24/12/2026. Từ mỗi phía, nhóm kiểm tra DNS nội bộ, ping và HTTP qua cả IP riêng lẫn tên miền. Các lượt ping nhận 4/4 gói, HTTP trả 200 và nội dung đúng máy đích.

| Thành viên | Đóng góp và kết quả | Thời lượng khai báo |
| --- | --- | --- |
| [TV1 · East](worklogs/Week_03_Member01.md) | [Network Audit](scripts/week-03/network_audit.py), [rà soát bảo mật](docs/Week_03_Security_Review.md) và kiểm tra East → West. **26 PASS, 3 WARN, 0 FAIL, 0 ERROR**, exit 0. SG outbound và NACL hai chiều còn rộng. | 6 giờ |
| [TV2 · West](worklogs/Week_03_Member02.md) | [Monitoring](scripts/week-03/monitoring.py), kiểm tra West → East, [CloudWatch](docs/Week_03_Monitoring.md) với 4 metric, CPU alarm và dashboard 5 widget. Console ghi `OK`. TV2 ghi nhận `INSUFFICIENT_DATA` sau khi máy dừng. | 94 phút khai báo, chờ xác nhận 2 phút trùng |

Nhóm giữ nguyên cấu hình bảo mật khi rà soát. Chưa thử kích hoạt alarm. Bài thử thiếu route và khôi phục dành cho Week 04.

- [Kiến trúc V3](architecture/Architecture_V3.svg) · [Draw.io](architecture/Architecture_V3.drawio) · [Danh mục 36 ảnh](evidence/week-3/Evidence_Index.md)
- [Bảng kết quả và lệnh kiểm thử](docs/Week_03_Test_Results.md) · [Test TV1](scripts/week-03/test_network_audit.py) **24/24** · [Test TV2](scripts/week-03/test_monitoring.py) **8/8** · Hồi quy Week 02 **10/10**.

### Chạy từ thư mục gốc

Dùng Python 3.10+ và [boto3](requirements.txt). Hai lệnh unittest dùng mock, không cần tài khoản Lab.

```bash
python -m pip install -r requirements.txt
python -B -m unittest discover -s scripts/week-03 -p "test_*.py"
python -B -m unittest discover -s scripts/week-02 -p "test_*.py"
```

Khi có phiên Lab được cấp quyền, chạy [audit trong CloudShell East](docs/Week_03_Security_Review.md) hoặc [monitoring trong CloudShell West](docs/Week_03_Monitoring.md). Hai lệnh này đọc AWS, cần đúng tài khoản và tài nguyên của từng phía.

```bash
# East, us-east-1
python3 -B scripts/week-03/network_audit.py
# West, us-west-2
python3 -B scripts/week-03/monitoring.py --region us-west-2 --lookback-minutes 30
```

## Week 02

Ngày **17/12/2026**, nhóm kiểm thử thành công VPC Peering và Private DNS giữa hai AWS Account tại hai Region. Peering ở trạng thái **Active** và cả hai Route Table có tuyến tới CIDR của VPC đối diện.

| Phía | VPC / subnet | EC2 và HTTP |
| --- | --- | --- |
| East · `us-east-1` | `10.0.0.0/16` / `10.0.1.0/24` | `ec2-east` · `10.0.1.10` · private-only · Python HTTP Server tạm thời trên TCP 80 |
| West · `us-west-2` | `10.1.0.0/16` / `10.1.1.0/24` | `ec2-west` · `10.1.1.194` · có Public IP lúc thử · Apache |

Hai EC2 dùng private IP khi kết nối liên VPC. Private Hosted Zone `app.internal` thuộc tài khoản West và liên kết với cả hai VPC. `a.app.internal` trỏ đến `10.0.1.10` và `b.app.internal` trỏ đến `10.1.1.194`, TTL 60 giây.

Ping bằng IP và DNS đều nhận **4/4 gói, 0% packet loss** theo cả hai hướng. Các lượt HTTP thành công trả về **200 OK**. Bài kiểm thử thiếu route chưa chạy và dự kiến thực hiện ở tuần 4. Phiên Learner Lab đã kết thúc. Kết quả mô tả trạng thái tại thời điểm kiểm thử.

- [Architecture V2 (Draw.io)](architecture/Architecture_V2.drawio) · [Sơ đồ xem nhanh](architecture/Architecture_V2.svg)
- [Triển khai và cleanup](docs/Week_02_Deployment.md) · [Kết quả kiểm thử thực tế](docs/Week_02_Test_Results.md) · [Danh mục minh chứng](evidence/week-2/Evidence_Index.md)
- [Script tái hiện Peering và Private DNS](scripts/week-02/configure.py) · [Script kiểm thử](scripts/week-02/verify.py). Hai script mới được kiểm tra cục bộ và chưa chạy trên AWS.

- Worklog Week 02: [TV1](worklogs/Week_02_Member01.md) **8 giờ 10 phút** và [TV2](worklogs/Week_02_Member02.md) **8 giờ**. Đóng góp GitHub đã đối chiếu gồm [577120c](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/577120c), [2d827e1](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/2d827e1) và [8369f68](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/8369f68).

### Đóng góp từ Week 03

Theo phản hồi của giảng viên, mỗi thành viên dùng tài khoản GitHub của mình (TV1 `dqvinh1412-dev`, TV2 `PViii-206`) để tự review, commit và push phần kỹ thuật thực tế được phân công. Mỗi người có commit kỹ thuật riêng. Lịch sử Week 02 được giữ nguyên.

## Mốc triển khai Week 01

- **VERIFIED** — Hai thành viên đã triển khai hạ tầng nền tảng East và West trên hai AWS Account khác nhau. `subnet-east` liên kết `rt-east`. `subnet-west` liên kết trực tiếp với Route Table riêng `rtb-02b5a6bd160eaed27`, có tuyến `local` và tuyến mặc định qua `igw-west` đều `Active`.
- **UNVERIFIED** — Tags của VPC và Security Group phía West chưa được đối chiếu lại bằng ảnh ngày 11/12. Quyền cross-account trong Learner Lab và phương thức quản trị EC2 đang chờ xác nhận.
- **PLANNED** — Triển khai EC2, thiết lập cross-account và inter-region VPC Peering, liên kết Route 53 Private Hosted Zone và kiểm thử DNS, `ping`, `curl`. CloudWatch và IaC chưa được triển khai trong Week 01.

Các trạng thái phản ánh thông tin do thành viên dự án cung cấp. `VERIFIED` ghi nhận kết quả đã được thành viên kiểm tra, `UNVERIFIED` ghi nhận thông tin còn chờ xác nhận, và `PLANNED` ghi nhận hạng mục dự kiến.

## Week 01

- Đã khởi tạo repository GitHub và push thành công 12 tệp trong commit đầu tiên.
- Thành viên 1 đã phân loại 31 ảnh chụp màn hình, chọn 6 ảnh minh chứng chính và 15 ảnh bổ sung, đồng thời hoàn thành danh mục `Evidence_Index.md`.
- Ngày 11/12/2026, cả hai Learner Lab đều hiển thị `Used $0 of $50` tại thời điểm kiểm tra.
- Thành viên 1 ghi nhận khoảng **8 giờ** theo ước tính hồi cứu. Thành viên 2 ghi nhận **6 giờ** theo Worklog đã chốt.
- Giảng viên xác nhận nội dung báo cáo Week 01 đạt yêu cầu. Repository hiện công khai và đã có 21 ảnh minh chứng R3 để nộp lại.
- Week 01 triển khai qua Console và chưa phát sinh mã tự động hóa. Kết quả EC2, Peering, Private Hosted Zone, `ping` và `curl` được ghi nhận ở Week 02.

### Tài liệu và minh chứng

- [Sơ đồ thiết kế ban đầu Architecture V1 (Draw.io)](architecture/Architecture_V1.drawio) và [bản PNG](architecture/Architecture_V1.png)
- [Thiết kế mạng và thông số triển khai](docs/Network_Design.md)
- [Các dịch vụ AWS và trạng thái sử dụng](docs/AWS_Services.md)
- [Worklog Week 01 của thành viên 1](worklogs/Week_01_Member01.md) và [thành viên 2](worklogs/Week_01_Member02.md)
- [Minh chứng thành viên 1](evidence/week-1/member-01/) và [minh chứng thành viên 2](evidence/week-1/member-02/)
- [Danh mục minh chứng Week 01](evidence/week-1/Evidence_Index.md)

Thiết kế Week 01 được lưu trong [tài liệu thiết kế mạng](docs/Network_Design.md).

Bản sao minh chứng Week 01 nằm trong `evidence/week-1/`. Báo cáo chính thức dùng để nộp riêng trên hệ thống.

Kho gốc Week 01 nằm ở `evidence/week-01/` và được Git bỏ qua. Week 02 lưu danh mục và 18 ảnh minh chứng đã che thông tin định danh trong `evidence/week-2/`. Ảnh gốc và ZIP minh chứng được lưu tại `Report_week2/` ngoài repository. Thư mục minh chứng Week 03 là [week-3/](evidence/week-3/Evidence_Index.md). Các thư mục `week-02/`, `week-03/` và `week-04/` là chỗ giữ trống từ khi khởi tạo.

Giữ AWS credentials, private keys và tài liệu AWS Academy có nhãn *Confidential – Do Not Distribute* ngoài repository.
