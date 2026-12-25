# Week 03 · Kết quả kiểm thử hai chiều

Ngày 24/12/2026, hai EC2 đạt **10/10 PASS**. Mỗi phía có một phép phân giải DNS, hai lượt ping và hai lượt HTTP. Chỉ tính các lượt chạy từ đúng EC2 nguồn đến máy đối diện.

[Minh chứng nhóm](../evidence/week-3/Evidence_Index.md) · [Rà soát bảo mật](Week_03_Security_Review.md) · [CloudWatch West](Week_03_Monitoring.md) · [Worklog TV1](../worklogs/Week_03_Member01.md) · [Worklog TV2](../worklogs/Week_03_Member02.md)

## Xác nhận nguồn và dịch vụ trước khi thử

[Ảnh 07](../evidence/week-3/member-01/07-east-ssh-sanitized.png) cho thấy phiên SSH trên `ip-10-0-1-10.ec2.internal`, địa chỉ `10.0.1.10/24`. Khi kiểm tra lại, máy không tìm thấy unit HTTP tạm của tuần trước. TV1 chạy dịch vụ thử nghiệm `week3-http-test` bằng Python trên TCP 80. Dịch vụ ở trạng thái `active` và `127.0.0.1` trả HTTP 200 với nội dung East. Truy cập `a.app.internal` ngay từ East cũng trả 200. Hai lượt này xác nhận dịch vụ East ở máy nguồn, không được dùng để chứng minh chiều West → East. [Ảnh 08–09](../evidence/week-3/member-01/08-09-east-http-and-dns-sanitized.png) · [Ảnh 10](../evidence/week-3/member-01/10-east-own-dns-http-sanitized.png)

## East → West · 5/5 PASS

| Phép thử | Đích | Kết quả | Ảnh |
| --- | --- | --- | --- |
| DNS nội bộ | `a.app.internal` và `b.app.internal` | Lần lượt trả `10.0.1.10` và `10.1.1.194`. | [08–09](../evidence/week-3/member-01/08-09-east-http-and-dns-sanitized.png) |
| Ping qua IP | `10.1.1.194` | 4/4 gói, mất 0%, RTT trung bình 55,149 ms. | [15](../evidence/week-3/member-01/15-east-to-west-ping-sanitized.png) |
| Ping qua DNS | `b.app.internal` | 4/4 gói, mất 0%, RTT trung bình 59,325 ms. | [15](../evidence/week-3/member-01/15-east-to-west-ping-sanitized.png) |
| HTTP qua IP | `10.1.1.194` | 200, `Hello from EC2 West!` | [16](../evidence/week-3/member-01/16-east-to-west-http-sanitized.png) |
| HTTP qua DNS | `b.app.internal` | 200, `Hello from EC2 West!` | [16](../evidence/week-3/member-01/16-east-to-west-http-sanitized.png) |

## West → East · 5/5 PASS

Apache trên West ở trạng thái `active`. HTTP tại `127.0.0.1` trả 200 ([W3-03](../evidence/week-3/member-02/W3-03_Apache_Active-sanitized.png), [W3-04](../evidence/week-3/member-02/W3-04_HTTP_Localhost_200-sanitized.png)). Hai bước chuẩn bị này nằm ngoài 10 phép thử.

| Phép thử | Đích | Kết quả | Ảnh |
| --- | --- | --- | --- |
| DNS nội bộ | `a.app.internal` và `b.app.internal` | Lần lượt trả `10.0.1.10` và `10.1.1.194`. | [W3-05](../evidence/week-3/member-02/W3-05_DNS_Resolution_West-sanitized.png) |
| Ping qua IP | `10.0.1.10` | 4/4 gói, mất 0%. | [W3-06](../evidence/week-3/member-02/W3-06_Ping_West_to_East_PrivateIP-sanitized.png) |
| Ping qua DNS | `a.app.internal` | 4/4 gói, mất 0%. | [W3-06b](../evidence/week-3/member-02/W3-06b_Ping_and_HTTP_West_to_East_DNS-sanitized.png) |
| HTTP qua IP | `10.0.1.10` | 200, `Hello from EC2 East!` | [W3-07](../evidence/week-3/member-02/W3-07_HTTP_West_to_East-sanitized.png) |
| HTTP qua DNS | `a.app.internal` | 200, `Hello from EC2 East!` | [W3-06b](../evidence/week-3/member-02/W3-06b_Ping_and_HTTP_West_to_East_DNS-sanitized.png) |

**Vì sao có ảnh mất 100% gói?** Lúc 16:24:03, TV1 chạy ping từ dấu nhắc CloudShell. Tên West vẫn phân giải thành `10.1.1.194`, nhưng cả hai lượt ping đều mất 4/4 gói. Đây là lần chọn sai máy nguồn nên được tách riêng ở [phụ lục P01](../evidence/week-3/member-01/p01-wrong-test-source-sanitized.png). Lúc 16:27:09, TV1 kiểm tra hostname trên EC2 East rồi ping lại thành công qua IP và DNS. HTTP từ cùng máy nguồn trả đúng nội dung West lúc 16:30:34. Không có căn cứ từ P01 để kết luận Peering lỗi.

## Kiểm tra cấu hình và mã nguồn

| Nội dung | Kết quả | Căn cứ |
| --- | --- | --- |
| Network Audit thực tế phía East | **26 PASS · 3 WARN · 0 FAIL · 0 ERROR**. Mã thoát 0. | [Ảnh 19](../evidence/week-3/member-01/19-east-network-audit-sanitized.png) lúc 17:28:08 ICT. Ba cảnh báo về SG outbound và NACL hai chiều được phân tích trong [bảng rà soát](Week_03_Security_Review.md). |
| Monitoring West | Console `OK` khi EC2 hoạt động. TV2 ghi nhận `INSUFFICIENT_DATA` khi EC2 đã dừng và thiếu hai điểm dữ liệu. | [Theo dõi theo thời điểm](Week_03_Monitoring.md) |
| Unit test Week 03, TV1 | **24/24 đạt** | [Network Audit](../scripts/week-03/test_network_audit.py) |
| Unit test Week 03, TV2 | **8/8 đạt** | [Monitoring](../scripts/week-03/test_monitoring.py) |
| Hồi quy Week 02 | **10/10 đạt** | [Kiểm thử Week 02](../scripts/week-02/test_week02.py) |

### Chạy lại bằng mock

Tại thư mục gốc, dùng Python 3.10+ có boto3. Các lệnh sau chạy cục bộ với dữ liệu giả lập.

```bash
python -m pip install -r requirements.txt
python -B -m unittest discover -s scripts/week-03 -p "test_network_audit.py" -v
python -B -m unittest discover -s scripts/week-03 -p "test_monitoring.py" -v
python -B -m unittest discover -s scripts/week-02 -p "test_*.py" -v
```

Week 03 đạt **32/32**. Tính thêm hồi quy Week 02, tổng cộng **42/42**. Tệp monitoring trên main có 8 phương thức test. Bản RAR có 5 test monitoring. Handoff ghi 9, trong khi mã trên main có 8. Khi tích hợp, nhóm bổ sung kiểm tra nội dung lỗi vào test hiện có nên số test giữ nguyên. Unit test không tính vào 10 phép thử trên Lab.

### Đối chiếu bàn giao

- Bảng tiến độ cũ trong Word ghi 9/10. W3-06b bổ sung ping theo DNS từ West, đủ căn cứ cho lượt thứ 10. Phụ lục P01 giữ riêng tình huống chọn sai máy nguồn.
- Ảnh Word bổ sung cấu hình West và DNS vào ngày 25/12. Kết quả kết nối sử dụng ảnh ngày 24/12. Không suy ngược thời điểm chụp cấu hình thành thời điểm tạo tài nguyên.
- Giữ nguyên cấu hình bảo mật trong phiên rà soát. Chưa thử vượt ngưỡng alarm. Thử nghiệm thiếu route và khôi phục thuộc Week 04.
