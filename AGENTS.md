# Hướng dẫn cho agent làm kênh Bông Đại Tỷ

Đọc file này trước khi làm bất cứ việc gì trong repo. Trả lời chủ kênh bằng tiếng Việt, ngắn gọn.

## 0. Đang ở đâu (cập nhật 27/12/2026)

- **Tài sản: đã dựng xong đủ 700/700 mã. Không làm lại từ đầu, không dựng thêm món trùng chức năng.** Trạng thái từng mã ở `tai-san/qa.csv`.
- **Có thêm ngoài 700 mã:** 60 bài nhạc riêng (`tai-san/nhac/`), 68 bộ tiếng động thu thật (`tai-san/am/thu/`), 4 cảnh phố và làng quê Việt Nam (`tai-san/kho/pho-xa.js`). Nhạc và tiếng mới chưa có người nghe duyệt.
- **Xưởng dựng tập: đã có** ở `xuong/`, cách viết kịch bản xem `xuong/README.md`. Đã chạy trọn một phim thử 15 giây (`phim/thu/`), chưa chạy tập dài.
- **Tập phim: chưa có tập nào.** `phim/thu/` và `tai-san/clip/dinh-nhau/` (giọng cũ) chỉ là bản thử.
- **Còn thiếu:** kịch bản 100 tập. Phụ đề, ảnh bìa và SEO do xưởng làm ra khi có kịch bản.
- **Kênh YouTube: chưa lập, vì chưa có video.** Đây là chủ ý, không phải thiếu sót. Chưa có tên kênh chính thức, địa chỉ kênh, logo hay ảnh bìa kênh. "Bông Đại Tỷ" là tên dự án. Không tự bịa địa chỉ kênh hay ghi là kênh đã có; chủ kênh sẽ báo khi lập.

## 1. Giọng MC chính: Trúc Ly (đã chốt 27/12/2026)

- Người kể duy nhất của kênh là **Bông, 13 tuổi, nữ**, xưng "tớ" hoặc "Bông".
- Giọng: **Trúc Ly**, mã `BGI-001` trong `tai-san/giong/giong.json`. Không đổi giọng, không pha thêm giọng khác, không đổi cao độ hay tốc độ nếu chủ kênh chưa duyệt.
- Tốc độ: `nhanh` = 1.155, `cao` = 1.02. Chủ kênh yêu cầu tăng 10% so với bản duyệt đầu (1.05) ngày 27/12/2026.
- Mẫu chuẩn để so: `tai-san/giong/mau/bong-truc-ly-chot.mp3`.
- Đọc lời: `python cong-cu/giong.py doc loi.json <thư mục ra>` với `"giong": "BGI-001"`.
- `BGI-002`, `BGI-003` là phương án cũ, không dùng cho Bông.
- Vai khác lấy ở `BGI-004` đến `BGI-010` hoặc 25 giọng trong `tai-san/giong/xalo/giong-xalo.json`. Không dùng `XALO-017` cho vai khác vì cũng là Trúc Ly.
- Không dùng giọng MC của kênh Bi. Chỉ dùng giọng dựng sẵn, không nhân bản giọng người thật.

## 2. Thời lượng và nhịp đọc

- Mỗi tập là Shorts dọc 1080×1920, dài **2:30 đến 2:55**, luôn dưới 180 giây.
- Lời đọc khoảng **740–820 chữ** một tập, tính cả quãng nghỉ. Đo lại bằng file giọng thật rồi mới dựng hình.
- Dài quá thì cắt bớt chữ, không đọc nhanh lên. Ngắn quá thì thêm tình huống, không kéo chậm giọng.
- Câu hook nằm trong 3 giây đầu.

## 3. Hình, tiếng, hiệu ứng

- Phải khác kênh Bi: được dùng chung ý, không chép 100%. Kho và cách dùng: `tai-san/README.md`.
- Nhạc: chỉ dùng nhạc riêng `NBG-001` đến `NBG-060`. Không lấy nhạc của repo hay kênh khác (chủ kênh chốt 27/12/2026). Thiếu thì soạn thêm bằng `tai-san/nhac/soan.py`.
- Mỗi tập nằm ở `phim/tap-xxx/kich-ban.txt` và dựng bằng `xuong/lam.sh`. Xem `--xem 1` trước khi quay cả tập.
- Trạng thái từng tài sản ở `tai-san/qa.csv`. Không ghi "đạt" cho âm thanh hay giọng khi chưa có người nghe.
- Nội dung 100 tập nằm trong `BONG_DAI_TY_100_Y_TUONG.xlsx`. Không tự đổi luật kỳ lạ của tập.

## 4. Khi giao việc

- Làm trên nhánh riêng, không đẩy thẳng vào `main`.
- Không tự đăng YouTube.
- Khi đăng phải bật nhãn nội dung AI, vì giọng đọc là AI.
