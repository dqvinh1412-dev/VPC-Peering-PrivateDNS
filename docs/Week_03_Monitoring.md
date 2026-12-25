# Week 03 · Giám sát EC2 West

TV2 theo dõi `ec2-west` (`10.1.1.194`, `us-west-2`) trong Learner Lab. [Sơ đồ V3](../architecture/Architecture_V3.svg) · [Worklog TV2](../worklogs/Week_03_Member02.md) · [Danh mục ảnh](../evidence/week-3/Evidence_Index.md)

## 1. Metrics và Dashboard

Ngày 24/12/2026, EC2 West chạy Apache trên TCP 80. HTTP cục bộ trả 200. DNS, ICMP và HTTP hai chiều đạt [10/10](Week_03_Test_Results.md). Các ảnh [W3-08](../evidence/week-3/member-02/W3-08_CloudWatch_CPUUtilization-sanitized.png) đến [W3-11](../evidence/week-3/member-02/W3-11_CloudWatch_StatusCheckFailed-sanitized.png) ghi lại bốn biểu đồ `AWS/EC2`, mỗi chu kỳ 300 giây.

| Metric | Thống kê | Đơn vị | Ảnh |
| --- | --- | --- | --- |
| CPUUtilization | Average | % | [W3-08](../evidence/week-3/member-02/W3-08_CloudWatch_CPUUtilization-sanitized.png) |
| NetworkIn | Sum | byte | [W3-09](../evidence/week-3/member-02/W3-09_CloudWatch_NetworkIn-sanitized.png) |
| NetworkOut | Sum | byte | [W3-10](../evidence/week-3/member-02/W3-10_CloudWatch_NetworkOut-sanitized.png) |
| StatusCheckFailed | Maximum | 0 hoặc 1 | [W3-11](../evidence/week-3/member-02/W3-11_CloudWatch_StatusCheckFailed-sanitized.png) |

Dashboard `ec2-west-monitoring-dashboard` hiển thị bốn biểu đồ và một widget alarm. [W3-14](../evidence/week-3/member-02/W3-14_CloudWatch_Dashboard-sanitized.png) ghi lại giao diện chỉnh sửa. Mục 5 ghi lại lần TV2 đọc cấu hình đã lưu qua API.

## 2. CPU alarm theo thời điểm

Alarm `ec2-west-cpu-high` so sánh CPU trung bình **> 80%** trong **2/2 chu kỳ 300 giây** liên tiếp. Bản Word TV2 ghi `Treat missing data as missing`. Màn hình chi tiết ghi `No actions`. [W3-12](../evidence/week-3/member-02/W3-12_CloudWatch_Alarm_Config-sanitized.png) · [W3-13](../evidence/week-3/member-02/W3-13_CloudWatch_Alarm_OK-sanitized.png)

| Giờ ICT ngày 24/12 | EC2 West | Trạng thái | Căn cứ |
| --- | --- | --- | --- |
| Khoảng 17:08 | `running` theo phiên Lab | `OK`, cập nhật 17:07:27 ICT | [W3-13](../evidence/week-3/member-02/W3-13_CloudWatch_Alarm_OK-sanitized.png), dashboard [W3-14](../evidence/week-3/member-02/W3-14_CloudWatch_Dashboard-sanitized.png) |
| 20:38:12 | `stopped` | `INSUFFICIENT_DATA`, thiếu hai điểm gần nhất | TV2 ghi trong tài liệu và Worklog. Chưa có đầu ra gốc đã loại định danh để đối chiếu độc lập. |

Hai quan sát cách nhau hơn ba giờ. Khi thiếu dữ liệu, nhóm không quy CPU về 0. Chưa có thử tải vượt ngưỡng, chuyển sang `ALARM` hay gửi thông báo.

## 3. Tái hiện kiểm tra chỉ đọc

Trên CloudShell West đã có quyền Lab, chạy từ thư mục gốc. [monitoring.py](../scripts/week-03/monitoring.py) dùng boto3 theo phiên hiện có. Quyền đọc gồm `ec2:DescribeInstances`, `cloudwatch:GetMetricData`, `cloudwatch:DescribeAlarms` và `cloudwatch:GetDashboard`.

```bash
python3 -m pip install -r requirements.txt
python3 -B scripts/week-03/monitoring.py --region us-west-2 --instance-id "$WEST_INSTANCE" --alarm-name ec2-west-cpu-high --dashboard-name ec2-west-monitoring-dashboard --lookback-minutes 30
```

Đặt `WEST_INSTANCE` bằng ID EC2 West trước khi chạy. Có thể dùng `--skip-dashboard` để bỏ qua dashboard hoặc `--output monitoring-report.json` để giữ báo cáo cục bộ. Script không in nguyên văn lỗi SDK. JSON vẫn chứa định danh máy, địa chỉ nội bộ và tên tài nguyên. Kiểm tra `errors`, trạng thái từng metric và thời gian mẫu ngay cả khi mã thoát là 0. Lỗi từng phần có thể xuất hiện trong báo cáo đã đọc được trạng thái EC2.

## 4. Unit test

[Test Monitoring](../scripts/week-03/test_monitoring.py) có **8/8** test đạt. Cùng với 24 test East, Week 03 đạt **32/32**. Xem [lệnh chạy cục bộ](Week_03_Test_Results.md). Test mô phỏng dữ liệu, ngoại lệ quyền truy cập và cấu trúc dashboard.

## 5. Bản ghi phiên Lab của TV2

TV2 ghi lệnh sau trong commit `eb3ef4a`. Phần dưới giữ số liệu đã bàn giao để đối chiếu. Lần tích hợp này chỉ chạy mock.

```bash
python scripts/week-03/monitoring.py --region us-west-2 --instance-id i-0fd741ecc4f0bf8e4 --alarm-name ec2-west-cpu-high --dashboard-name ec2-west-monitoring-dashboard --lookback-minutes 30
```

Thời điểm ghi nhận: `2026-12-24T13:38:12+00:00` (20:38 ICT):

Theo bản ghi của TV2, `ec2-west` (`t3.micro`, `10.1.1.194`) đã dừng. Truy vấn 30 phút trả `Complete` cho cả bốn metric và `errors: []`. Các giá trị cuối ghi lại trong tài liệu bàn giao:

| Metric | Giá trị cuối |
| --- | ---: |
| `CPUUtilization` | 0.50% |
| `NetworkIn` | 1821 B |
| `NetworkOut` | 2279 B |
| `StatusCheckFailed` | 0 |

Các mẫu metric gần nhất trong cửa sổ 30 phút được ghi nhận quanh 20:08–20:13 ICT. CloudWatch báo `Insufficient Data: 2 datapoints were unknown.` TV2 đọc lại dashboard thấy đủ 5 widget với 4 metric và đúng tên alarm. Ảnh [W3-14](../evidence/week-3/member-02/W3-14_CloudWatch_Dashboard-sanitized.png) cho thấy bố cục. Việc truy xuất lại dashboard đã lưu dựa vào bản ghi TV2.

Các giá trị này có thể thuộc thời điểm trước khi máy dừng. `Complete` là trạng thái truy vấn. Số liệu gần nhất trong từng chuỗi có thể ở các thời điểm khác nhau. `StatusCheckFailed` bằng 0 ở một mẫu chưa chứng minh hai kiểm tra trạng thái trên màn hình EC2 đều đạt tại thời điểm chụp.

## Checklist

- [x] EC2 West, Apache và HTTP localhost. [W3-01](../evidence/week-3/member-02/W3-01_EC2_West_Details-sanitized.png) · [W3-03](../evidence/week-3/member-02/W3-03_Apache_Active-sanitized.png) · [W3-04](../evidence/week-3/member-02/W3-04_HTTP_Localhost_200-sanitized.png)
- [x] Phân giải DNS và kết nối chéo hai chiều, kể cả ping bằng tên từ West. [W3-05](../evidence/week-3/member-02/W3-05_DNS_Resolution_West-sanitized.png) · [W3-06](../evidence/week-3/member-02/W3-06_Ping_West_to_East_PrivateIP-sanitized.png) · [W3-06b](../evidence/week-3/member-02/W3-06b_Ping_and_HTTP_West_to_East_DNS-sanitized.png) · [W3-07](../evidence/week-3/member-02/W3-07_HTTP_West_to_East-sanitized.png)
- [x] Bốn biểu đồ, cấu hình ngưỡng, trạng thái OK và dashboard. [W3-08](../evidence/week-3/member-02/W3-08_CloudWatch_CPUUtilization-sanitized.png) đến [W3-14](../evidence/week-3/member-02/W3-14_CloudWatch_Dashboard-sanitized.png)
- [x] Inbound West và cấu hình Private DNS. [W3-15](../evidence/week-3/member-02/W3-15_SG_West_Inbound-sanitized.png) · [W3-18](../evidence/week-3/member-02/W3-18_Route53_A_Records-sanitized.png) · [W3-19](../evidence/week-3/member-02/W3-19_Route53_VPC_Associations-sanitized.png)
- [x] Rà soát ảnh công khai, chạy lại test mock và đối chiếu 7 commit TV2.
- [ ] TV2 cung cấp ảnh status checks 2/2 và chi tiết outbound West nếu dùng các kết luận này trong báo cáo.
- [ ] Đối chiếu JSON hoặc ảnh terminal đã che định danh lúc 20:38 và đầu ra 8 test monitoring của TV2.
- [ ] TV2 xác nhận giờ trùng, phiên sau 20:55 và ảnh ngày 25/12 trong [Worklog](../worklogs/Week_03_Member02.md).

Thử thiếu route và khôi phục thuộc Week 04. Nhóm chưa thay đổi route trong đợt rà soát.
