# Tải video lên kênh qua Chrome

Dùng khi chủ kênh bảo đăng thêm. Tập 1–100 đã xong, xem `kenh/lich-dang.csv`.

1. `nen.sh <đầu> <cuối>`: nén bản gốc sang AV1 khoảng 11 MB mỗi tập để gửi được vào Chrome.
2. `goi.py <đầu> <cuối> <lô>`: ghép các tập, cắt gói 3.780.000 byte, kèm bảng mã kiểm.
3. Mở YouTube Studio, tạo một ô chọn tệp trên trang, nạp `trang.js`, đặt `DAXONG` = số tập đã đăng để không bị trùng, gọi `vong()`.
4. Gửi lần lượt từng gói và tệp `.man` vào ô đó. Trang tự ghép, kiểm mã, tải lên, điền SEO, bìa, thẻ, nhãn AI, "không dành cho trẻ em", danh sách phát, phụ đề, hẹn 19:30, rồi đối chiếu ngày YouTube báo lại.
5. Kẹt giữa chừng thì chạy tiếp trên hộp đang mở: `mot('NNN',2)` từ bước phụ đề, `mot('NNN',3)` từ bước hẹn giờ.

Sau khoảng 40 tập nên tải lại trang cho nhẹ. Đường dẫn trong hai tệp đầu là của máy dựng, sửa lại khi dùng chỗ khác.

**Đăng sang kênh khác** (đã làm với tập 101–120 lên Bi Đến Rồi): sửa trong `trang.js` tên danh sách phát, `ngayCua`, giờ `19:30` (4 chỗ), và thêm câu kiểm mã kênh trong `location.pathname` trước khi chạy. Trang Studio chặn `eval`, nên dán thẳng nội dung tệp vào công cụ chạy lệnh của Chrome.

Hộp thông báo của tập trước có khi còn nằm trong trang: `xongHen` chỉ nhận khi ngày giờ trùng đúng ngày cần hẹn.
