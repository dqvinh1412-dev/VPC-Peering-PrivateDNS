# Rà soát bảo mật Week 03 – East và West

Ngày 24/12/2026, TV1 đối chiếu cấu hình East tại `us-east-1` với kết quả [Network Audit trên CloudShell](../evidence/week-3/member-01/19-east-network-audit-sanitized.png). Script trả **26 PASS, 3 WARN, 0 FAIL, 0 ERROR**, mã thoát **0**. Ba cảnh báo đều liên quan đến phạm vi cho phép lưu lượng. **Nhóm không thay đổi cấu hình bảo mật AWS trong phiên rà soát.**

## Ba cảnh báo cần xem xét

| Cảnh báo | Bằng chứng East | Ảnh hưởng và việc cần cân nhắc |
| --- | --- | --- |
| SG outbound | [11](../evidence/week-3/member-01/11-east-sg-outbound-sanitized.png) · `ec2-east-sg` cho phép mọi giao thức đến `0.0.0.0/0`. | Máy có thể khởi tạo nhiều luồng hơn nhu cầu kiểm thử nếu có tuyến và các lớp khác cho phép. Đối chiếu các đích cần dùng trước khi thu hẹp HTTP và ICMP tới West. |
| NACL inbound | [13](../evidence/week-3/member-01/13-east-nacl-inbound-sanitized.png) · Rule 100 cho phép toàn bộ IPv4 từ `0.0.0.0/0`. | ACL của subnet chưa giới hạn nguồn IPv4 ở chiều vào. Nếu siết quy tắc, cần tính cả phản hồi HTTP về cổng tạm của client East và ICMP echo reply. |
| NACL outbound | [14](../evidence/week-3/member-01/14-east-nacl-outbound-sanitized.png) · Rule 100 cho phép toàn bộ IPv4 đến `0.0.0.0/0`. | ACL chưa giới hạn đích IPv4 ở chiều ra. Trước khi thay đổi, cần xác định cả lưu lượng East khởi tạo và phản hồi gửi lại máy West. |

Rule 100 khớp trước dòng `* Deny` trong cả hai ảnh NACL. Security Group tự cho phép lưu lượng trả lời của phiên đã được phép. NACL xét từng chiều riêng, theo thứ tự số rule tăng dần. Script kiểm tra TCP 80, dải cổng phản hồi TCP 1024–65535 và hai loại ICMP echo cho IP West. Các kết quả này có thể đồng thời đạt PASS và có WARN về phạm vi. Rule rộng cũng chưa đủ để kết luận EC2 East truy cập được từ Internet. [Security Group trên AWS](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html) · [Network ACL trên AWS](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html) · [Cổng phản hồi TCP](https://docs.aws.amazon.com/vpc/latest/userguide/custom-network-acl.html)

## Đối chiếu cấu hình East

| Hạng mục | Kết quả trong phiên Lab | Ảnh |
| --- | --- | --- |
| Máy chủ East | `ec2-east` Running, 3/3 checks đạt. Private IPv4 `10.0.1.10`, không có public IPv4. Instance profile gắn `LabRole` và IMDSv2 yêu cầu token. | [02](../evidence/week-3/member-01/02-east-ec2-running-sanitized.png), [17](../evidence/week-3/member-01/17-east-iam-imdsv2-sanitized.png) |
| VPC Peering và đường đi | Peering Active giữa `us-east-1` và `us-west-2`. Subnet `10.0.1.0/24` liên kết trực tiếp với `rt-east`. Route `10.0.0.0/16` đi local, `10.1.0.0/16` qua Peering. | [03](../evidence/week-3/member-01/03-peering-active-sanitized.png), [04](../evidence/week-3/member-01/04-east-route-table-sanitized.png), [05](../evidence/week-3/member-01/05-east-subnet-association-sanitized.png) |
| SG inbound | Cho phép ICMP IPv4 và HTTP TCP 80 từ `10.1.0.0/16`. SSH TCP 22 tham chiếu nhóm `eice-east-sg`. | [06](../evidence/week-3/member-01/06-east-sg-inbound-sanitized.png) |
| DNS nội bộ | DNS resolution và DNS hostnames đều bật. VPC East liên kết với `app.internal`. EC2 East phân giải được cả hai tên. | [12](../evidence/week-3/member-01/12-east-vpc-dns-sanitized.png), [18](../evidence/week-3/member-01/18-east-phz-association-sanitized.png), [08–09](../evidence/week-3/member-01/08-09-east-http-and-dns-sanitized.png) |

## Phạm vi kết luận

[network_audit.py](../scripts/week-03/network_audit.py) đọc cấu hình từ phía East. Kiểm tra IAM xác nhận vai trò gắn với máy, chưa đánh giá toàn bộ quyền hiệu lực của `LabRole`. Liên kết zone được kiểm tra từ East. Phân giải tên và lưu lượng thực tế được đối chiếu trong [kết quả kiểm thử](Week_03_Test_Results.md).

Trong 29 kết quả, `WARN` yêu cầu xem xét phạm vi quyền, `FAIL` biểu thị sai lệch cấu hình và `ERROR` biểu thị thiếu dữ liệu hoặc lỗi đọc. Mã thoát 0 vẫn cần đọc kèm ba cảnh báo. Các đề xuất trong bảng chưa được áp dụng.


## West và DNS · TV2

Ảnh bổ sung ngày 25/12/2026 cho thấy `ec2-west-sg` có 5 quy tắc vào. HTTP TCP 80 và ICMP IPv4 cho phép nguồn `10.0.0.0/16`. SSH TCP 22 tham chiếu một prefix list. SSH và HTTP còn cho phép một địa chỉ /32 đã ẩn. Cần xác nhận nhu cầu của hai quy tắc /32 sau Lab. Giao diện ghi một quy tắc ra. TV2 ghi nhận cho phép toàn bộ IPv4 qua API, còn thiếu ảnh chi tiết outbound. [W3-15](../evidence/week-3/member-02/W3-15_SG_West_Inbound-sanitized.png)

West có IP công khai trong phiên thử. Hai máy dùng IP riêng qua Peering. Ảnh [W3-01](../evidence/week-3/member-02/W3-01_EC2_West_Details-sanitized.png) xác nhận LabRole và IMDSv2 Required. Hai bản ghi A trong `app.internal` có TTL 60 giây và zone liên kết với hai VPC. [W3-18](../evidence/week-3/member-02/W3-18_Route53_A_Records-sanitized.png) · [W3-19](../evidence/week-3/member-02/W3-19_Route53_VPC_Associations-sanitized.png)

Ba WARN thuộc lần chạy Network Audit phía East. Không gộp nhận xét thủ công về West vào bộ đếm của script.

## Chạy lại trong CloudShell East

Dùng phiên Learner Lab đã đăng nhập ở `us-east-1`, mở thư mục gốc và cài [boto3](../requirements.txt) nếu môi trường chưa có. Đặt `EAST_VPC` bằng ID VPC East đang dùng trước khi chạy.

```bash
python3 -B scripts/week-03/network_audit.py --vpc-id "${EAST_VPC:?Cần ID VPC East}"
```

Script chỉ đọc EC2, IAM instance profile và liên kết Route 53. Mã 0 có thể kèm WARN, mã 1 có FAIL, mã 2 có ERROR hoặc thiếu điều kiện chạy. Đọc toàn bộ kết quả trước khi chia sẻ và loại định danh khỏi bản công khai.
