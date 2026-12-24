# Hướng dẫn tự chụp ảnh minh chứng còn thiếu – SV2 Week 03

Máy bạn đang có sẵn tab Chrome `us-west-2` (đang đăng nhập federation), nên chỉ cần vài thao tác. Ảnh chụp bằng **Win + Shift + S** (Snipping Tool, chọn *Full screen*) sẽ lưu tự động vào `C:\Users\Asus\OneDrive\Pictures\Screenshots\`. Giữ nguyên Account ID trên ảnh gốc — tôi sẽ che sau khi bạn gửi tên ảnh.

> Lưu ý: nếu trang báo `Unable to load content`, bấm **F5** hoặc đăng nhập lại qua tab *Launch AWS Academy Learner Lab* → *Access the AWS Management Console*.

---

## Ảnh 1 – SG West: Inbound rules (`W3-15`)

1. Trong Chrome, mở: https://us-west-2.console.aws.amazon.com/ec2/home?region=us-west-2#SecurityGroups:
2. Tích vào dòng **tên / ID `sg-05b61543a6d1e4163`** (nhóm `ec2-west-sg`) → ở panel dưới chọn tab **Inbound rules**.
3. Đợi hiện đủ 3 dòng:
   - `HTTP` / `TCP 80` / Source `10.0.0.0/16`
   - `HTTP` / `TCP 80` / Source `<IP lab>/32`
   - `SSH` / `TCP 22` / Source `<IP lab>/32`
   - `All ICMP - IPv4` / Source `10.0.0.0/16`
4. **Win + Shift + S → Full screen**. Đặt tên ví dụ `W3-15_SG_West_Inbound.png`.

## Ảnh 2 – SG West: Outbound rules (`W3-16`)

1. Ngay trên nhóm `ec2-west-sg` đang chọn, chuyển sang tab **Outbound rules**.
2. Đợi hiện dòng `All traffic` / `All protocols` / `All ports` / Destination `0.0.0.0/0`.
3. **Win + Shift + S → Full screen**. Đặt tên `W3-16_SG_West_Outbound.png`.

*(Nếu muốn gộp 1 ảnh cho cả Inbound + Outbound thì chụp mỗi tab rồi tôi ghép, hoặc chỉ nộp Inbound là đủ yêu cầu "Kiểm tra SG, nguồn SSH, HTTP/ICMP".)*

## Ảnh 3 – Route 53 Hosted Zone `app.internal` + 2 bản ghi A (`W3-17`)

1. Mở: https://console.aws.amazon.com/route53/home?region=us-east-1#hosted-zones:
   *(Route 53 là dịch vụ global, nhưng chọn `us-east-1` cho khớp Lab East).*
2. Bấm vào **Hosted zones** → chọn zone **`app.internal.`** (`Private hosted zone`).
3. Chụp **màn hình danh sách Hosted zones** trước (thấy tên `app.internal.`, type `Private`): `W3-17_Route53_HostedZone.png`.
4. Bấm vào `app.internal.` → tab **Records** → chụp khi thấy 2 bản ghi A:
   - `a.app.internal` → `10.0.1.10`
   - `b.app.internal` → `10.1.1.194`
   Đặt tên `W3-18_Route53_A_Records.png`.
5. *(Tuỳ chọn, rất nên có)* Quay lại Hosted zones → chọn tab **VPC associations** hoặc mở chi tiết zone để thấy 2 VPC (`vpc-east` `us-east-1` + `vpc-west` `us-west-2`): `W3-19_Route53_VPC_Associations.png`. Nếu Week 02 đã có `43-route53-private-hosted-zone-associated-vpcs-sanitized.png` thì có thể dẫn chứng sang đó thay vì chụp lại.

## Ảnh 4 – Kết quả unit test 32/32 + live monitoring (`W3-20`)

Mở PowerShell trong thư mục repo và chạy lần lượt:

```powershell
cd "D:\PVii Tai Lieu\Cloud\CK\VPC-Peering-PrivateDNS\VPC-Peering-PrivateDNS-1"
.\.venv\Scripts\python.exe -m unittest discover -s scripts/week-03 -p "test_*.py" -v
```

Đợi dòng cuối hiện `Ran 32 tests in ...` + `OK` → **Win + Shift + S → Full screen**, lưu `W3-20_UnitTests_32_OK.png`.

Rồi chạy live (chỉ đọc, không đổi AWS):

```powershell
.\.venv\Scripts\python.exe scripts/week-03/monitoring.py --region us-west-2 --instance-id i-0fd741ecc4f0bf8e4 --alarm-name ec2-west-cpu-high --dashboard-name ec2-west-monitoring-dashboard --lookback-minutes 30
```

Khi thấy JSON in ra với `"errors": []`, chụp **Win + Shift + S → Full screen**, lưu `W3-21_Monitoring_LiveReport.png`.

> ⚠️ Ảnh terminal này **có chứa IP riêng `10.1.1.194` và có thể chứa Account ID/ARN trong error** — đừng đăng trực tiếp lên repo, gửi tên ảnh cho tôi để che trước khi commit.

---

## Sau khi chụp
- Giữ ảnh gốc trong `C:\Users\Asus\OneDrive\Pictures\Screenshots\` (có Account ID, dùng cho báo cáo nộp riêng).
- Nhắn tôi danh sách tên file, tôi sẽ: che định danh → lưu bản `*-sanitized.png` vào `evidence/week-3/member-02/` → cập nhật `Evidence_Index.md`, `docs/Week_03_Monitoring.md` (tick checklist mục 6) và `worklogs/Week_03_Member02.md` → commit/push.

## Gợi ý tối thiểu nếu muốn nhanh
Chỉ cần **3 ảnh** để đáp ứng đúng mục *"SG West và kết quả chạy script/test"* của đề bài:
1. `W3-15_SG_West_Inbound.png` (có HTTP/SSH/ICMP + nguồn)
2. `W3-17_Route53_A_Records.png` (2 bản ghi A)
3. `W3-20_UnitTests_32_OK.png` (32/32 OK)
