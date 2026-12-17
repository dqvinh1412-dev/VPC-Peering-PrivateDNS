# Kết quả kiểm thử thực tế Week 02

Kết quả AWS Academy Learner Lab ngày **17/12/2026**. Mã ảnh tham chiếu khớp [danh mục minh chứng](../evidence/week-2/Evidence_Index.md). Bảng ghi nhận lượt thử thành công trong phiên Lab. Script mới trong repository chưa chạy trên AWS.

| Kiểm thử | Hướng hoặc nơi chạy | Kết quả ghi nhận | Ảnh |
| --- | --- | --- | --- |
| Ping qua IP | East → `10.1.1.194` | PASS · 4/4, 0% loss | 24B |
| Ping qua IP | West → `10.0.1.10` | PASS · 4/4, 0% loss | 25, 39 |
| HTTP qua IP | East → `10.1.1.194` | PASS · 200 OK, Apache West | 38 |
| HTTP qua IP | West → `10.0.1.10` | PASS · 200 OK sau khi thử lại, Python HTTP Server East | 37, 39 |
| Phân giải DNS | East và West | PASS · cả hai phía nhận A record `a.app.internal` → `10.0.1.10`, `b.app.internal` → `10.1.1.194` | 44, 45A, 46 |
| Ping qua DNS | East → `b.app.internal` | PASS · 4/4, 0% loss | 45A |
| Ping qua DNS | West → `a.app.internal` | PASS · 4/4, 0% loss | 46 |
| HTTP qua DNS | East → `b.app.internal` | PASS · 200 OK và nhận HTML West | 45A, 45B |
| HTTP qua DNS | West → `a.app.internal` | PASS · 200 OK và nhận HTML East | 46 |
| Thử thiếu route | — | Chưa thực hiện · dự kiến tuần 4 | — |

## Sự cố và cách xử lý

| Sự cố | Cách xử lý trong Lab | Minh chứng |
| --- | --- | --- |
| EICE tạo được nhưng không mở được tunnel | Endpoint East ở trạng thái Available. IAM từ chối `ec2-instance-connect:OpenTunnel`. Nhóm dùng CloudShell VPC Environment trong East và SSH theo quyền được cấp. | 13, 19, 20–23 |
| East không cài được Apache trong phiên private subnet | Chạy Python HTTP Server tạm trên TCP 80. Ảnh 39 ghi một lần West không kết nối được, sau đó lần thử lại trả 200 OK. Apache là dịch vụ phía West. | 37–39 |
| Route 53 `GetChange` bị AccessDenied | Yêu cầu associate từ East trả Pending. Nhóm xác minh zone bằng `list-hosted-zones-by-vpc` ở East, `get-hosted-zone` ở West và Console liệt kê cả hai VPC. DNS thực tế được kiểm thử từ cả hai phía. | 40–46 |

## Trạng thái cuối phiên

Phiên Lab đã kết thúc. Theo checklist, thành viên 1 đã Stop EC2 East và thành viên 2 đã End Lab. Bộ ảnh chưa xác nhận EC2 West đã Stop. Public IP West chỉ được ghi nhận tại thời điểm thử. Các lượt HTTP và ping liên VPC trong bảng dùng private IP trực tiếp hoặc A record trỏ về private IP.
