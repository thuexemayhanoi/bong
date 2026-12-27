# Hồ sơ kênh Bống Đến Đây

Kênh: https://www.youtube.com/@bongdenday · ID `UCqkelIXhD2iBhVgINIIsn5Q`. Cài đặt lần đầu ngày 28/12/2026, đã mở lại trong YouTube Studio để đối chiếu.

| Mục | Đang đặt |
|---|---|
| Ảnh đại diện | `avatar.png`, Bông (BNV-001) |
| Banner | `banner.jpg` 2560×1440, chữ và Bông nằm trong vùng điện thoại nhìn thấy |
| Hình mờ trên video | `watermark.png` |
| Liên kết | để trống (chủ kênh yêu cầu gỡ hết link cũ) |
| Quốc gia | Việt Nam |
| Mặc định tải lên | Riêng tư, danh mục Phim và hoạt hình, tiếng Việt, 7 thẻ chung |
| Thẻ Trang chủ | bật |
| Khai báo dành cho trẻ em | **Không** (chủ kênh chốt 28/12/2026), đặt ở cấp kênh và từng video |
| Lịch đăng | 100 tập, mỗi ngày 1 tập lúc 19:30, từ 28/12/2026 đến 06/04/2027: [`lich-dang.csv`](lich-dang.csv) |

Tên kênh là "Bống" (dấu sắc), nhân vật là "Bông". Chủ kênh tự đặt tên, không tự đổi.

## Mô tả kênh

```
Bông Đại Tỷ là hoạt hình hài 3D Việt Nam về Bông, cô bé 13 tuổi thắt nơ đen to đùng, sống ở nơi mỗi ngày lại mọc ra một luật kỳ lạ.

Mặc áo giống nhau là dính lưng. Ông nội vừa nói là hiện phụ đề. Thang máy chỉ biết đi ngang. Sút trượt là bóng nhân đôi. Cả trường, cả nhà, cả phố cuống lên, còn Bông thì phải tìm cách gỡ.

🎀 Mỗi tập một luật mới và một cú lật bất ngờ ở cuối
🏫 Có Bi em trai, Cốm, Tèo, Duy, Mít, Thầy Nghiêm và ông bà bố mẹ
⏰ Tập mới lúc 19:30 mỗi tối

Bạn muốn ngày mai nhà Bông gặp luật gì? Viết vào bình luận, biết đâu thành phim!

Phim hoạt hình ngắn vui nhộn, hình 3D do kênh tự dựng. Giọng đọc trong phim là giọng AI.
```

## Từ khóa kênh

hoạt hình hài, hoạt hình 3D, hoạt hình hài 3D, hoạt hình Việt Nam, hoạt hình vui nhộn, hoạt hình hài hước, phim hoạt hình ngắn, shorts hoạt hình, hoạt hình học đường, chuyện hài hước, luật kỳ lạ, Bông Đại Tỷ, Bống Đến Đây, bongdenday

Căn cứ: gợi ý trong ô tìm kiếm YouTube ngày 28/12/2026 ("hoạt hình hài 3d", "hoạt hình vui nhộn", "hoạt hình hài hước vui nhộn", "hoạt hình việt nam"). Chưa có số lượng tìm kiếm.

## Danh sách phát (đã tạo, công khai, mỗi danh sách 10 tập)

| Danh sách | Tập |
|---|---|
| Tủ Đồ Phép Thuật | 1, 11, 21, 31, 41, 51, 61, 71, 81, 91 |
| Nhà Bông | 2, 12, 22, 32, 42, 52, 62, 72, 82, 92 |
| Sân Trường Lá Xanh | 3, 13, 23, 33, 43, 53, 63, 73, 83, 93 |
| Ăn Gì Hôm Nay? | 4, 14, 24, 34, 44, 54, 64, 74, 84, 94 |
| Hội Thú Cưng | 5, 15, 25, 35, 45, 55, 65, 75, 85, 95 |
| Công Nghệ Dở Khóc Dở Cười | 6, 16, 26, 36, 46, 56, 66, 76, 86, 96 |
| Phố Xá Kỳ Quặc | 7, 17, 27, 37, 47, 57, 67, 77, 87, 97 |
| Thi Đấu Mà Như Diễn Hài | 8, 18, 28, 38, 48, 58, 68, 78, 88, 98 |
| Cổ Tích Bị Lỗi | 9, 19, 29, 39, 49, 59, 69, 79, 89, 99 |
| Vũ Trụ Xàm Xí | 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 |

## Làm lại hình

```
node kenh/ve.mjs banner /tmp/banner.jpg "$(cat kenh/banner.json)"
node kenh/ve.mjs avatar /tmp/avatar.png '[1024,{"xa":3.62,"dt":"Chống nạnh","u":0.4,"mat":"Cười hết cỡ","r":0.2,"ly":0.07,"cy":0.12,"lx":-0.03}]'
```

Thêm `"moc":1` vào `banner.json` để hiện khung vùng an toàn.
