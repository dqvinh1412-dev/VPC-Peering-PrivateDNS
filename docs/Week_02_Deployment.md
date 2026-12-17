# Triển khai và cleanup Week 02

Trong phiên AWS Academy Learner Lab ngày **17/12/2026**, nhóm triển khai qua Console, dùng AWS CLI để liên kết Route 53 cross-account và xác minh liên kết bằng CLI và Console. Ảnh 40–42 ghi lại các lệnh CLI quan sát được. Các script và lệnh dưới đây được soạn sau phiên Lab để tái hiện cấu hình. Hai script mới chỉ được kiểm thử cục bộ. Xem [Architecture V2](../architecture/Architecture_V2.drawio) và [kết quả thực tế](Week_02_Test_Results.md).

## Cấu hình đã dùng

| Thành phần | East | West |
| --- | --- | --- |
| AWS Account / Region | Tài khoản East · `us-east-1` | Tài khoản West · `us-west-2` |
| VPC | `vpc-east` · `10.0.0.0/16` | `vpc-west` · `10.1.0.0/16` |
| Subnet | `subnet-east` · `10.0.1.0/24` | `subnet-west` · `10.1.1.0/24` |
| Route Table | `rt-east` · `rtb-0f780ff4f6edeebd7` | Bảng phía West (`rt-west` trong tài liệu) · `rtb-02b5a6bd160eaed27`. Ảnh 06 xác nhận ID. |
| Tuyến qua Peering | `10.1.0.0/16` | `10.0.0.0/16` |
| EC2 | `ec2-east` · t3.micro · Amazon Linux 2023 | `ec2-west` · t3.micro · Amazon Linux 2023 |
| Địa chỉ | `10.0.1.10` · private-only | `10.1.1.194` · có Public IP tại thời điểm thử |
| SG và truy cập | `ec2-east-sg`, TCP 80 và ICMP từ `10.1.0.0/16`. SSH TCP 22 qua CloudShell VPC Environment theo cấu hình được cấp quyền. | `ec2-west-sg`. Các lượt kiểm thử liên VPC dùng private IP. |
| Dịch vụ TCP 80 | Python HTTP Server tạm thời | Apache (`httpd`) |

Peering `pcx-09302162349e9c4ca` được ghi nhận Active. Private Hosted Zone `app.internal` thuộc tài khoản West, liên kết với cả hai VPC. Bản ghi A `a.app.internal` → `10.0.1.10` và `b.app.internal` → `10.1.1.194`, TTL 60 giây. ID của phiên Lab cũ dùng để đối chiếu ảnh, còn khi tái hiện cần lấy ID tài nguyên của phiên hiện tại.

Architecture V2 dùng biểu tượng từ bộ AWS Architecture Icons. [Bộ biểu tượng chính thức](https://aws.amazon.com/architecture/icons/)

## 1. Chuẩn bị EC2 và đường truy cập

1. Dùng VPC, subnet và bảng định tuyến riêng của từng phía. Kiểm tra subnet association, DNS resolution và DNS hostnames trên hai VPC. Giữ nguyên các tuyến hiện có phục vụ Week 01.
2. Tạo EC2 Amazon Linux 2023 loại `t3.micro`. Chọn private IP theo bảng nếu còn khả dụng. Nếu West nhận IP khác, dừng đối chiếu và điều chỉnh cùng lúc DNS, script và tài liệu trước khi tiếp tục. East tắt public IPv4 và dùng instance profile `LabRole` nếu Learner Lab cấp. West có public IPv4 trong cấu hình đã thử.
3. Kiểm tra SG cho phép HTTP và ICMP từ CIDR phía đối diện theo hướng kiểm thử. Với East, tạo CloudShell VPC Environment trong VPC East và kiểm tra TCP 22 từ SG của môi trường đó tới `ec2-east-sg`. Dùng khóa SSH đã được cấp quyền, xác minh host key từ nguồn tin cậy và giữ private key ngoài repository.
4. Phía West chạy Apache sau khi đã cài `httpd` trong môi trường có đường tới package repository. Phía East dùng dịch vụ tạm thời bên dưới trong phiên SSH. Để tiến trình chạy ở terminal riêng và dừng bằng Ctrl+C khi kết thúc kiểm thử.

Trên West, khi tái hiện và có quyền cài gói, dùng `sudo dnf install -y httpd` rồi `sudo systemctl start httpd`. Đặt trang chứa `Hello from EC2 West!` trong thư mục web của Apache và kiểm tra HTTP cục bộ trước khi thử từ East.

```bash
mkdir -p "$HOME/week02-http"
printf '%s\n' '<h1>Hello from EC2 East!</h1>' > "$HOME/week02-http/index.html"
sudo python3 -m http.server 80 --bind 10.0.1.10 --directory "$HOME/week02-http"
```

## 2. Peering và tuyến hai chiều

Script `scripts/week-02/configure.py` chạy một bước mỗi lần. Chế độ mặc định chỉ in lệnh. Để thực thi, thêm `--apply --expected-account "$ACCOUNT_ID"`, với tài khoản East hoặc West tương ứng với bước đang chạy. Script kiểm tra Account ID bằng `aws sts get-caller-identity` trước khi gửi lệnh và dừng nếu STS lỗi hoặc trả ID khác dự kiến. `--profile`, nếu dùng, áp dụng cho cả STS và lệnh thực thi. Các biến ID bên dưới lấy từ Console của phiên hiện tại. [AWS CLI get-caller-identity](https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html)

| Thứ tự | Tài khoản | Bước và đối số |
| --- | --- | --- |
| 1 | East | `request --east-vpc "$EAST_VPC" --west-vpc "$WEST_VPC" --west-account "$WEST_ACCOUNT"` |
| 2 | West | `accept --peering "$PCX"`. Gán `PCX` bằng ID trả về ở bước 1 và xác nhận Active. |
| 3 | East | `route-east --east-rt "$EAST_RT" --peering "$PCX"` |
| 4 | West | `route-west --west-rt "$WEST_RT" --peering "$PCX"` |

Xem trước bước tạo yêu cầu từ East.

```bash
python3 scripts/week-02/configure.py request \
  --east-vpc "$EAST_VPC" --west-vpc "$WEST_VPC" --west-account "$WEST_ACCOUNT"
```

Với tài nguyên sẵn có, kiểm tra Peering ID, hai đích CIDR và target rồi bỏ qua bước đã khớp. `create-route` và `CREATE` record có thể báo trùng. Kiểm tra cấu hình hiện tại trước khi chạy lại. [Tạo và chấp nhận VPC Peering](https://docs.aws.amazon.com/vpc/latest/peering/create-vpc-peering-connection.html)

## 3. Private DNS cross-account

| Thứ tự | Tài khoản | Bước và đối số |
| --- | --- | --- |
| 1 | West | `create-zone-west --west-vpc "$WEST_VPC" --caller-reference "$CALLER_REFERENCE"`. Chọn reference duy nhất và giữ lại khi chạy lại cùng yêu cầu. Lấy `ZONE` từ kết quả, bỏ tiền tố `/hostedzone/`. |
| 2 | West | `authorize-east --zone "$ZONE" --east-vpc "$EAST_VPC"` |
| 3 | East | `associate-east --zone "$ZONE" --east-vpc "$EAST_VPC"` |
| 4 | East và West | East chạy `verify-zone-east --east-vpc "$EAST_VPC"`. West chạy `verify-zone-west --zone "$ZONE"`. Console hoặc kết quả West phải liệt kê cả hai VPC. |
| 5 | West | `records-west --zone "$ZONE"` tạo hai A record TTL 60. Mặc định East là `10.0.1.10`, West là `10.1.1.194`. Nếu phiên tái hiện dùng IP khác, truyền `--east-ip "$EAST_IP" --west-ip "$WEST_IP"` cho cả hai script. Kiểm tra lại tên, IP và TTL trên Console. |
| 6 | West | Sau khi xác nhận liên kết thành công, khuyến nghị chạy `revoke-east-auth --zone "$ZONE" --east-vpc "$EAST_VPC"` để thu hồi quyền tạo liên kết. Chưa có xác nhận rằng bước này đã được thực hiện trong Lab. |

[Ủy quyền liên kết VPC](https://docs.aws.amazon.com/cli/latest/reference/route53/create-vpc-association-authorization.html) · [Thu hồi authorization](https://docs.aws.amazon.com/cli/latest/reference/route53/delete-vpc-association-authorization.html)

## 4. Kiểm thử

Đưa `verify.py` lên từng EC2 bằng phiên SSH đã được cấp quyền. Nếu máy đang giữ script có đường SSH hợp lệ, dùng SCP qua chính đường truy cập đó. Trên East, dùng CloudShell VPC Environment và SSH đã xác minh. Nếu không có đường truyền tệp trực tiếp, mở trình soạn thảo trong phiên SSH và dán nguyên nội dung script vào `~/verify.py`. Private key được giữ ở nơi khởi tạo phiên SSH.

Xác nhận HTTP server đang lắng nghe ở cả hai EC2. Script đọc địa chỉ IPv4 từ `ip -j -4 address` và dừng nếu máy nguồn không mang IP của phía đã chọn. Script kiểm tra cả hai A record, rồi ping bốn gói và gửi HTTP GET tới private IP và tên DNS của peer. HTTP cần trả 200 và đúng dòng chào của East hoặc West. Script trả mã thoát khác 0 khi có mục lỗi và bỏ qua kiểm thử bằng tên nếu DNS của peer trả IP khác dự kiến.

```bash
python3 ~/verify.py east  # trên ec2-east
python3 ~/verify.py west  # trên ec2-west
```

Khi tái hiện với IP khác, thêm `--east-ip "$EAST_IP" --west-ip "$WEST_IP"` vào cả hai lệnh kiểm thử. Dùng `python -B -m unittest discover -s scripts/week-02 -p "test_*.py"` từ thư mục gốc repository để chạy bộ kiểm thử cục bộ.

## Cleanup và kiểm tra cuối phiên

- Dừng Python HTTP Server tạm ở East. Khi chỉ tạm nghỉ, dừng các EC2 cần giữ, kiểm tra trạng thái đã thay đổi nếu phiên còn mở và kết thúc Lab ở cả hai tài khoản. Trạng thái thực tế của phiên ngày 17/12 nằm trong [bảng kết quả](Week_02_Test_Results.md).
- Khi tháo dỡ theo phân công mới, xử lý các tài nguyên Week 02 do nhóm sở hữu. Xóa các A record của đề tài, disassociate VPC East nếu cần, giữ liên kết West trong lúc chuẩn bị xóa zone. Chỉ xóa private hosted zone sau khi đã xóa record ngoài NS/SOA mặc định và xác nhận zone dành riêng cho đề tài. [Xóa Private Hosted Zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zone-private-deleting.html)
- Xóa hai tuyến tới CIDR peer rồi xóa Peering khi cả hai thành viên đã thống nhất. Nếu tháo dỡ hẳn, terminate các EC2 Week 02 và dọn EICE, CloudShell VPC Environment hoặc SG phát sinh sau khi kiểm tra tài nguyên còn phụ thuộc. Giữ hạ tầng nền Week 01 và các tuyến local/IGW hiện có.
