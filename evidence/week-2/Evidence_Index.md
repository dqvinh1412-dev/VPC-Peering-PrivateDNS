# Danh mục minh chứng Week 02

Ngày thực hành 17/12/2026 (ICT). Bên dưới là 18 bản sao đã che thông tin định danh, chia theo phía thực hiện như Week 01. Mã ảnh khớp với danh mục CSV trong kho cục bộ.

Các vùng định danh được phủ trực tiếp trên ảnh. Region, ngày giờ, mã tài nguyên, CIDR, private IP, DNS nội bộ, cấu hình và kết quả kiểm thử được giữ nguyên.

## Thành viên 1 · East

| Ảnh | Nội dung xác nhận |
| --- | --- |
| [05](member-01/05-route-table-east-sanitized.png) | Route Table East có tuyến đến CIDR West qua Peering. |
| [07](member-01/07-ec2-east-security-group-inbound-sanitized.png) | Security Group EC2 East với các quy tắc inbound HTTP, ICMP và SSH. |
| [10](member-01/10-ec2-east-running-3of3-sanitized.png) | EC2 East Running, 3/3 status checks, private IP và không có Public IP. |
| [13](member-01/13-eice-opentunnel-accessdenied-sanitized.png) | EC2 Instance Connect Endpoint báo AccessDenied khi gọi OpenTunnel. |
| [19](member-01/19-eice-east-available-sanitized.png) | EC2 Instance Connect Endpoint East ở trạng thái Available. |
| [24B](member-01/24b-ping-east-to-west-success-sanitized.png) | Ping từ East sang private IP West, nhận 4/4 gói. |
| [37](member-01/37-http-east-local-success-sanitized.png) | Python HTTP Server trên East lắng nghe TCP 80 và trả HTTP 200 tại máy. |
| [38](member-01/38-http-east-to-west-success-sanitized.png) | HTTP từ East đến private IP West trả 200 và nội dung từ EC2 West. |
| [45A](member-01/45a-private-dns-http-east-to-west-sanitized.png) | East phân giải hai bản ghi, ping West theo DNS và nhận HTTP 200. |
| [45B](member-01/45b-private-dns-http-east-to-west-sanitized.png) | HTTP theo tên b.app.internal trả đúng nội dung EC2 West. |

## Thành viên 2 · West

| Ảnh | Nội dung xác nhận |
| --- | --- |
| [04](member-02/04-peering-active-west-sanitized.png) | VPC Peering giữa East và West ở trạng thái Active. |
| [06](member-02/06-route-table-west-sanitized.png) | Route Table West có tuyến đến CIDR East qua Peering và tuyến mặc định qua IGW. |
| [11](member-02/11-ec2-west-running-private-ip-sanitized.png) | EC2 West Running, private IP 10.1.1.194 và có Public IP lúc kiểm thử. |
| [12](member-02/12-ec2-west-status-checks-sanitized.png) | EC2 West vượt qua kiểm tra System, Instance và EBS. |
| [39](member-02/39-http-west-to-east-success-sanitized.png) | West ping private IP East và nhận HTTP 200 khi thử lại. |
| [43](member-02/43-route53-private-hosted-zone-associated-vpcs-sanitized.png) | Private Hosted Zone app.internal đã liên kết với cả hai VPC. |
| [44](member-02/44-route53-private-dns-a-records-sanitized.png) | Hai bản ghi A trỏ về private IP East và West, TTL 60 giây. |
| [46](member-02/46-private-dns-http-west-to-east-sanitized.png) | West phân giải DNS, ping và nhận HTTP 200 từ a.app.internal. |

## Minh chứng bổ trợ

18 ảnh bổ trợ, checklist, danh mục CSV và ảnh gốc được lưu tại `Report_week2/` ngoài repository.

| Hạng mục | Mã ảnh bổ trợ |
| --- | --- |
| Peering và định tuyến | 01–02 VPC/Subnet East, 03 yêu cầu Pending |
| EC2 và kết nối quản trị | 08–09, 14–18 cấu hình chuẩn bị, 20–23 CloudShell VPC và SSH |
| ICMP và HTTP qua IP | 25 ping West → East |
| Private Hosted Zone và DNS | 40–42 CLI gửi yêu cầu và xác minh liên kết |

Ảnh 45A và 45B bổ sung cho nhau. Bộ 18 ảnh chính chưa có ảnh độc lập về cấu hình VPC, Subnet hay Security Group West, hoặc ảnh xác nhận EC2 West đã Stop. Bài kiểm thử thiếu route chưa thực hiện. Xem [kết quả kiểm thử](../../docs/Week_02_Test_Results.md).
