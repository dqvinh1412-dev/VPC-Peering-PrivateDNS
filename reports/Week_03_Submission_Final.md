# Báo cáo tiến độ tuần 3 (19/12–25/12/2026)

**Đề tài:** Connecting Two VPCs with VPC Peering and Route 53 Private Hosted Zone Internal DNS.

**Thành viên:** Đỗ Quốc Vinh (24110383) – TV1; Phạm Vĩ (24110387) – TV2.

**Tuần:** Tuần 3
**Tệp đính kèm:** Week_03_Group_Report_Final.docx

---

## 1. Công việc đã thực hiện

- **TV1 – East (us-east-1):** Kiểm tra Peering Active, Route Table, Security Group, NACL, IAM/IMDSv2, VPC DNS và Private Hosted Zone; khôi phục dịch vụ HTTP tạm trên ec2-east (10.0.1.10), kiểm thử sang West qua private IP và DNS; xây dựng network_audit.py và test_network_audit.py; rà soát, tích hợp tài liệu, ảnh minh chứng và sơ đồ V3.
- **TV2 – West (us-west-2):** Kiểm tra ec2-west (10.1.1.194), Apache, DNS và kết nối West → East; cấu hình CloudWatch bốn metrics (CPUUtilization, NetworkIn, NetworkOut, StatusCheckFailed), alarm ec2-west-cpu-high (CPU Average > 80%, 2/2 chu kỳ 5 phút) và dashboard ec2-west-monitoring-dashboard; xây dựng monitoring.py, test_monitoring.py và bàn giao minh chứng bằng commit kỹ thuật riêng.

## 2. Kết quả kiểm thử

- Hai bản ghi A: a.app.internal → 10.0.1.10, b.app.internal → 10.1.1.194; Private Hosted Zone app.internal liên kết với cả hai VPC.
- Kiểm thử kết nối: **10/10 PASS** (5/5 mỗi chiều); ping 4/4, 0% packet loss; HTTP 200 qua private IP và DNS, đúng nội dung máy đích.
- Network Audit thực tế từ East: **26 PASS, 3 WARN, 0 FAIL, 0 ERROR**, exit code 0. WARN: outbound SG rộng, NACL inbound/outbound cho phép toàn bộ IPv4. Nhóm ghi nhận và chưa thay đổi rule.
- CloudWatch West: dashboard 4 metric widgets + 1 alarm widget. Alarm OK khi EC2 hoạt động; bản ghi TV2 lúc 20:38 ICT cho biết alarm INSUFFICIENT_DATA khi EC2 đã stopped, thiếu 2 datapoints; chưa thực hiện thử nghiệm kích hoạt ALARM.
- Theo bản ghi live TV2: CPU 0,50%, NetworkIn 1.821 B, NetworkOut 2.279 B, StatusCheckFailed 0, lỗi API rỗng; đây là các điểm dữ liệu trước/tại lúc dừng, chưa có JSON gốc để kiểm chứng độc lập.
- Unit test cục bộ: **32/32 Week 03 (24/24 TV1 + 8/8 TV2)** và 10/10 hồi quy Week 02; tổng **42/42**, mock không gọi AWS thật.
- Tích hợp Architecture V3, tài liệu nhóm, README, worklog, danh mục 36 ảnh (19 TV1 + 17 TV2) đã che định danh trong repository.

## 3. Khó khăn và cách xử lý

- Ping lần đầu từ CloudShell không phải EC2 East nên loại khỏi ma trận; SSH lại và kiểm tra hostname, thử lại thành công.
- East chạy Python HTTP Server tạm; chưa chuyển sang Apache trong private subnet.
- Chưa có output JSON live monitoring đã che định danh, ảnh outbound West và ảnh riêng status checks West 2/2 trong bộ bàn giao cuối. Không tự suy diễn các kết quả thiếu. Chưa thực hiện thử nghiệm xóa và khôi phục route trong tuần 3.

## 4. Sản phẩm và đóng góp

- [Báo cáo nhóm Week 03](Week_03_Group_Report_Final.docx)
- Commit TV1: [6e01787](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/6e01787460bbb94f6ec2c79ccaee66a458b96973); TV2: [c0910eb](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/c0910eb88c9a7f0d1830eab344e5eb25c1c0c77e), eb3ef4a và các commit minh chứng/tài liệu; tích hợp: [939e2dc](https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/commit/939e2dc7d09b3403599c24292268aa6bfff92a86).
- Repository: https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS
- Minh chứng: https://github.com/dqvinh1412-dev/VPC-Peering-PrivateDNS/blob/main/evidence/week-3/Evidence_Index.md

## 5. Worklog và sử dụng AI

- [TV1](../worklogs/Week_03_Member01.md) đã chốt **6 giờ** gồm 4 giờ ngày 24/12 và 2 giờ từ 12:00–14:00 ngày 25/12.
- [TV2](../worklogs/Week_03_Member02.md) khai báo **1 giờ 34 phút**. Hai phiên trùng 2 phút, nhóm giữ nguyên thời lượng khai báo.

TV1 dùng ChatGPT để hỗ trợ thao tác AWS, phân tích lỗi, đọc ảnh và kiểm thử. TV1 trực tiếp vận hành East, kiểm tra hostname, ping, HTTP, DNS và Network Audit, cung cấp ảnh và duyệt số liệu.

Báo cáo nhóm ghi TV2 dùng ChatGPT cho CloudWatch, script giám sát, kiểm thử và tài liệu. [Worklog TV2](../worklogs/Week_03_Member02.md) ghi thêm Cursor/Grok để tích hợp mã, đối chiếu kết quả API với Console và xử lý minh chứng. TV2 trực tiếp vận hành West, cấu hình dashboard và alarm, kiểm thử và tự commit.

## 6. Kế hoạch tuần 4

Thử nghiệm thiếu route và khôi phục route trong phạm vi Lab; xác minh lại DNS/ICMP/HTTP, đánh giá ảnh hưởng, bổ sung minh chứng còn thiếu và hoàn tất báo cáo cuối. Giữ cấu hình an toàn và không tự mở rộng quyền.

---
