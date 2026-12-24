# Kết quả kiểm thử Week 03 – TV1

**Ngày thực hành 24/12/2026 (ICT).** Nhóm ghi nhận **10/10 PASS** khi kiểm thử hai chiều giữa EC2 East và EC2 West. Bộ ảnh TV1 chứng minh trực tiếp các phép thử từ East. Kết quả tổng hợp do nhóm cung cấp bao gồm cả chiều West → East. ZIP TV1 không có ảnh đầu cuối chạy trên EC2 West.

[Danh mục ảnh TV1](../evidence/week-3/Evidence_Index.md) · [Rà soát bảo mật](Week_03_Security_Audit.md) · [Worklog TV1](../worklogs/Week_03_Member01.md)

## Xác nhận nguồn và dịch vụ trước khi thử

[Ảnh 07](../evidence/week-3/member-01/07-east-ssh-sanitized.png) cho thấy phiên SSH trên `ip-10-0-1-10.ec2.internal`, địa chỉ `10.0.1.10/24`. Khi kiểm tra lại, máy không tìm thấy unit HTTP tạm của tuần trước. TV1 chạy dịch vụ thử nghiệm `week3-http-test` bằng Python trên TCP 80. Dịch vụ ở trạng thái `active` và `127.0.0.1` trả HTTP 200 với nội dung East. Truy cập `a.app.internal` ngay từ East cũng trả 200. Hai lượt này xác nhận dịch vụ East ở máy nguồn, không được dùng để chứng minh chiều West → East. [Ảnh 08–09](../evidence/week-3/member-01/08-09-east-http-and-dns-sanitized.png) · [Ảnh 10](../evidence/week-3/member-01/10-east-own-dns-http-sanitized.png)

## Kết quả trực tiếp từ EC2 East

| Phép thử | Đích | Kết quả | Ảnh |
| --- | --- | --- | --- |
| DNS nội bộ | `a.app.internal` và `b.app.internal` | Lần lượt trả `10.0.1.10` và `10.1.1.194`. | [08–09](../evidence/week-3/member-01/08-09-east-http-and-dns-sanitized.png) |
| Ping qua IP | `10.1.1.194` | 4/4 gói, mất 0%, RTT trung bình 55,149 ms. | [15](../evidence/week-3/member-01/15-east-to-west-ping-sanitized.png) |
| Ping qua DNS | `b.app.internal` | 4/4 gói, mất 0%, RTT trung bình 59,325 ms. | [15](../evidence/week-3/member-01/15-east-to-west-ping-sanitized.png) |
| HTTP qua IP | `10.1.1.194` | 200, `Hello from EC2 West!` | [16](../evidence/week-3/member-01/16-east-to-west-http-sanitized.png) |
| HTTP qua DNS | `b.app.internal` | 200, `Hello from EC2 West!` | [16](../evidence/week-3/member-01/16-east-to-west-http-sanitized.png) |

**Vì sao có ảnh mất 100% gói?** Lúc 16:24:03, TV1 chạy ping từ dấu nhắc CloudShell. Tên West vẫn phân giải thành `10.1.1.194`, nhưng cả hai lượt ping đều mất 4/4 gói. Đây là lần chọn sai máy nguồn nên được tách riêng ở [phụ lục P01](../evidence/week-3/member-01/p01-wrong-test-source-sanitized.png). Lúc 16:27:09, TV1 kiểm tra hostname trên EC2 East rồi ping lại thành công qua IP và DNS. HTTP từ cùng máy nguồn trả đúng nội dung West lúc 16:30:34. Không có căn cứ từ P01 để kết luận Peering lỗi.

## Kiểm tra cấu hình và mã nguồn

| Nội dung | Kết quả | Căn cứ |
| --- | --- | --- |
| Network Audit thực tế phía East | **26 PASS · 3 WARN · 0 FAIL · 0 ERROR**. Mã thoát 0. | [Ảnh 19](../evidence/week-3/member-01/19-east-network-audit-sanitized.png) lúc 17:28:08 ICT. Ba cảnh báo về SG outbound và NACL hai chiều được phân tích trong [bảng rà soát](Week_03_Security_Audit.md). |
| Unit test Week 03 | **24/24 đạt** | [Test Network Audit](../scripts/week-03/test_network_audit.py) với các client AWS giả lập, gồm trường hợp thiếu quyền đọc. |
| Unit test Week 02 | **10/10 đạt** | [Bộ test hồi quy](../scripts/week-02/test_week02.py) với AWS CLI và các phép thử mạng được giả lập. |

Để chạy lại hai bộ unit test từ thư mục gốc repository:

```bash
python -B -m unittest discover -s scripts/week-03 -p "test_*.py"
python -B -m unittest discover -s scripts/week-02 -p "test_*.py"
```

Unit test xác minh cách script xử lý dữ liệu. Kết quả trên Lab lấy từ ảnh và số liệu thực hành do nhóm cung cấp. Phiên rà soát giữ nguyên cấu hình bảo mật AWS. Thử nghiệm thiếu route chưa thực hiện.
