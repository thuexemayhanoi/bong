# Tải video lên kênh qua Chrome

Dùng khi chủ kênh bảo đăng thêm. Tập 1–100 và phim dài 51–110 đã xong, xem `kenh/lich-dang.csv`, `kenh/lich-dang-phim-dai.csv`.

1. `nen.sh <đầu> <cuối>`: nén bản gốc sang AV1 khoảng 11 MB mỗi tập để gửi được vào Chrome.
2. `goi.py <đầu> <cuối> <lô>`: ghép các tập, cắt gói 3.780.000 byte, kèm bảng mã kiểm.
3. Mở YouTube Studio, tạo một ô chọn tệp trên trang, nạp `trang.js`, đặt `DAXONG` = số tập đã đăng để không bị trùng, gọi `vong()`.
4. Gửi lần lượt từng gói và tệp `.man` vào ô đó. Trang tự ghép, kiểm mã, tải lên, điền SEO, bìa, thẻ, nhãn AI, "không dành cho trẻ em", danh sách phát, phụ đề, hẹn 19:30, rồi đối chiếu ngày YouTube báo lại.
5. Kẹt giữa chừng thì chạy tiếp trên hộp đang mở: `mot('NNN',2)` từ bước phụ đề, `mot('NNN',3)` từ bước hẹn giờ.

Sau khoảng 40 tập nên tải lại trang cho nhẹ. Đường dẫn trong hai tệp đầu là của máy dựng, sửa lại khi dùng chỗ khác.

**Đăng sang kênh khác** (đã làm với tập 101–120 lên Bi Đến Rồi): sửa trong `trang.js` tên danh sách phát, `ngayCua`, giờ `19:30` (4 chỗ), và thêm câu kiểm mã kênh trong `location.pathname` trước khi chạy. Trang Studio chặn `eval`, nên dán thẳng nội dung tệp vào công cụ chạy lệnh của Chrome.

Hộp thông báo của tập trước có khi còn nằm trong trang: `xongHen` chỉ nhận khi ngày giờ trùng đúng ngày cần hẹn.

## Phim dài (đã làm 30/12/2026)

- Nén AV1 `-preset 11 -crf 51`, tiếng AAC 160k: phim 10 phút còn 45–53 MB, cắt 12–15 gói.
- Hộp thông báo của phim trước còn nằm trong trang làm bước kiểm ngày đọc nhầm. Đóng hết hộp cũ trước mỗi phim, và chỉ nhận hộp có đúng ngày giờ đang hẹn.
- Trang Studio rò bộ nhớ: quá khoảng 1,5 GB thì chậm gấp 5 lần. Xem `performance.memory`, tải lại trang rồi dán lại hàm.

## Sửa SEO hàng loạt: `trang-seo.js`

`DI(id)` mở video, `TICKDS`, `CHENMOTA`, `THEMTHE` sửa danh sách phát, mô tả, thẻ từ khóa, `LUUTRANG()` lưu, `GANTHE(id, giây, tên danh sách)` gắn Card. Mở trang danh sách thì `V` có đủ tiêu đề, mô tả, giờ đăng để so với `phim/*/seo.json`.

**Màn hình kết thúc:** làm tay một phim mẫu cho mỗi danh sách phát, các phim sau bấm "Nhập từ video" và chọn phim mẫu: vị trí, danh sách phát giữ nguyên, giờ tự dời theo cuối phim. Mẫu: Nhà Bông 81, Sân Trường 60, Phố Xá 75, Thú Cưng 66, Công Nghệ 73, Cổ Tích 79, Ăn Gì 85, Vũ Trụ 95, Phép Thuật 101. Khung thẻ cuối phim bắt đầu 12 giây trước khi hết.
