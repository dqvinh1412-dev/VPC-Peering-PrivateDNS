# Week 03 Member 02 – Evidence Index

**Thành viên 2 – Phạm Vĩ (`24110387`)** · Môi trường West (`us-west-2`) · **24/12/2026**

Ảnh gốc (giữ nguyên Account ID để làm báo cáo nộp riêng) được lưu cục bộ tại `C:\temp\w3_member02_originals\`. Repo chỉ chứa bản PNG đã che Account ID, email, ARN chứa tài khoản và Public IPv4. Mã băm SHA-256 đối chiếu giữ riêng ngoài Git.

| Ảnh | Giờ ICT | Nội dung quan sát được |
| --- | --- | --- |
| [W3-01](W3-01_EC2_West_Details-sanitized.png) | 16:24 | `ec2-west` (`i-0fd741ecc4f0bf8e4`) trong `vpc-west`, `subnet-west`, `usw2-az1`; IP riêng `10.1.1.194`, `LabRole`, IMDSv2 Required. |
| [W3-03](W3-03_Apache_Active-sanitized.png) | 16:29 | `sudo systemctl status httpd --no-pager`: `httpd.service` active (running) từ `09:16:28 UTC`, PID 1773, lắng nghe cổng 80. Ảnh cũng ghi lại lỗi lệnh dán đôi `--no-pagersudo` đã sửa. |
| [W3-04](W3-04_HTTP_Localhost_200-sanitized.png) | 16:29 | `curl -i http://127.0.0.1` trả `HTTP/1.1 200 OK`, `Server: Apache/2.4.72`, nội dung `Hello from EC2 West!`. |
| [W3-05](W3-05_DNS_Resolution_West.png) | 16:34 | `getent hosts a.app.internal` → `10.0.1.10`; `getent hosts b.app.internal` → `10.1.1.194`. |
| [W3-06](W3-06_Ping_West_to_East_PrivateIP-sanitized.png) | 16:37 | `ping -c 4 10.0.1.10`: 4/4 gói, 0% packet loss, RTT trung bình 56.580 ms. |
| [W3-07](W3-07_HTTP_West_to_East-sanitized.png) | 16:37 | `curl -i --max-time 10 http://10.0.1.10`: `HTTP/1.0 200 OK`, `Hello from EC2 East!`. |
| [W3-06b](W3-06b_Ping_and_HTTP_West_to_East_DNS-sanitized.png) | 16:39 | `curl -i --max-time 10 http://a.app.internal` → `200 OK` (`Hello from EC2 East!`); `ping -c 4 a.app.internal` → 4/4 gói, 0% packet loss, RTT 55.191 ms. |
| [W3-08](W3-08_CloudWatch_CPUUtilization-sanitized.png) | 16:50 | Biểu đồ `CPUUtilization` (Average, 300s) của `ec2-west`. |
| [W3-09](W3-09_CloudWatch_NetworkIn-sanitized.png) | 16:53 | Biểu đồ `NetworkIn` (Sum, 300s). |
| [W3-10](W3-10_CloudWatch_NetworkOut-sanitized.png) | 16:55 | Biểu đồ `NetworkOut` (Sum, 300s). |
| [W3-11](W3-11_CloudWatch_StatusCheckFailed-sanitized.png) | 16:57 | Biểu đồ `StatusCheckFailed` (Maximum, 300s). |
| [W3-12](W3-12_CloudWatch_Alarm_Config-sanitized.png) | 17:03 | Màn hình tạo alarm `ec2-west-cpu-high`: `AWS/EC2`, `CPUUtilization`, Average, 5 phút, `GreaterThanThreshold`, ngưỡng 80%. |
| [W3-13](W3-13_CloudWatch_Alarm_OK-sanitized.png) | 17:07 | Chi tiết alarm `ec2-west-cpu-high`: trạng thái **OK**, `CPUUtilization > 80` cho 2/2 datapoints trong 10 phút, Missing data = missing, last state update `10:07:27 UTC`. |
| [W3-14](W3-14_CloudWatch_Dashboard-sanitized.png) | 17:23 | Dashboard `ec2-west-monitoring-dashboard` với 4 biểu đồ metric và widget alarm `ec2-west-cpu-high`. |

Ghi chú về giờ: giờ Console/ICT lấy từ đồng hồ trên ảnh; giờ UTC trong log terminal (`09:xx UTC` = `16:xx ICT`) được giữ nguyên để đối chiếu với CloudWatch. Không có ảnh minh chứng cho Route 53 Hosted Zone, bản ghi A, Security Group West hay kết quả chạy script/test trong bộ ảnh gốc; nội dung DNS được xác nhận qua `getent hosts`, và kết quả script/test được ghi trong [tài liệu giám sát](../../docs/Week_03_Monitoring.md).
