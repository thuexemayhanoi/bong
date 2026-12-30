# Hướng dẫn cho agent làm kênh Bông Đại Tỷ

Đọc file này trước khi làm bất cứ việc gì trong repo. Trả lời chủ kênh bằng tiếng Việt, ngắn gọn.

## 0. Đang ở đâu (cập nhật 30/12/2026)

- **Tài sản: đã dựng xong đủ 700/700 mã. Không làm lại từ đầu, không dựng thêm món trùng chức năng.** Trạng thái từng mã ở `tai-san/qa.csv`.
- **Có thêm ngoài 700 mã:** 60 bài nhạc riêng (`tai-san/nhac/`), 68 bộ tiếng động thu thật (`tai-san/am/thu/`), 4 cảnh phố và làng quê Việt Nam (`tai-san/kho/pho-xa.js`). Nhạc và tiếng mới chưa có người nghe duyệt.
- **Kho cho 50 phim dài: đã dựng đủ 1.020 món mới (27/12/2026), không dựng lại.** Danh mục `tai-san/danh-muc-phim.json`, điểm và trạng thái `tai-san/qa-phim.csv`, bảng ảnh `tai-san/bang/phim-*.jpg`. Gồm BNV-039→167, BTR-029→116, BDC-076→337, BBC-048→167, BMD-139→238, BFX-037→087, BLU-101→200, BAT-097→216, NBG-061→110. Hình do AI tự chấm qua ảnh. **Tiếng và nhạc mới chỉ qua máy đo, chưa có người nghe: không ghi "đạt".** Năm tiếng nên nghe trước: BAT-127, 179, 192, 193, 215.
- **Kho cho 60 phim dài tiếp theo (phim 51–110, có nét phép thuật): đã dựng đủ 1.282 món (29/12/2026), không dựng lại.** Danh mục `tai-san/danh-muc-phim-2.json`, điểm và trạng thái `tai-san/qa-phim-2.csv`, bảng ảnh `tai-san/bang/phim2-*.jpg`. Gồm BNV-168→358, BSV-023→049, BTR-117→188, BDC-555→898, BBC-168→349, BMD-239→299, BFX-088→177, BLU-201→320, BAT-217→351, NBG-123→182. Mọi món từ 7/10 trở lên: hình do AI tự chấm khi nhìn bảng ảnh, **tiếng và nhạc là điểm máy, chưa có người nghe: không ghi "đạt".** Phép thuật là thế giới riêng (Cụ Cóc, đình làng, chiếu cói bay, quạt mo, trống đồng): không dùng tên, nhân vật hay đồ vật của truyện, phim có sẵn. 
- **Phim ngang 16:9:** ghi `khung: ngang` và `phim: <số>` ở đầu kịch bản, xem `xuong/README.md` mục "Phim dài khung ngang". Phim thử chạy được ở `phim/thu-ngang/` (kho phim 1–50) và `phim/thu-ngang-2/` (kho phim 51–110).
- **Phim dài 10–15 phút: đã làm xong theo lô 10 phim (chủ kênh chốt 29/12/2026).** Lô 1 xong: 53, 60, 62, 65, 66, 74, 76, 86, 88, 97. Lô 2 xong: 52, 54, 55, 56, 59, 61, 63, 64, 68, 69. Lô 3 xong: 70, 71, 72, 77, 78, 83, 84, 85, 87, 89. Lô 4 xong: 51, 57, 58, 67, 90, 91, 92, 96, 98, 100. Lô 5 xong: 73, 75, 79, 80, 81, 82, 93, 94, 95, 99. Lô 6 xong: 101–110. **Đủ 60/60 phim dài (51–110).** Cảnh dùng cơ chế `&NNN` có sẵn nhân vật và chữ riêng: phải soi khung xem có đúng người đang được kể không, sai thì thay bằng nhân vật đặt tay. Kịch bản ở `phim/dai-XXX/`. Giọng và nhạc chưa có người nghe duyệt. Phim nào xong xem bảng cuối `phim/README.md`. Mỗi phim xong: gửi MP4 cho chủ kênh trong chat, đưa SRT, JPG, JSON vào repo. **Đã tải đủ 60 phim lên Bống Đến Đây, hẹn giờ 30/12/2026–27/02/2027** (40 phim đầu 19:00, 20 phim sau 18:00): `kenh/lich-dang-phim-dai.csv`. Không tải lại, không đổi ngày giờ, không xóa.
- **Xưởng dựng tập: đã chạy trọn tập dài** ở `xuong/`, cách viết kịch bản xem `xuong/README.md`. Dựng cả loạt trên GitHub Actions, xem mục 5.
- **Mùa 2 (từ tập 101):** tập 101–200 đăng trên kênh **Bi Đến Rồi (@bidenroi)** theo lời chủ kênh 28/12/2026: 17:00 mỗi ngày, từ 29/12/2026 (tập 101) đến 07/04/2027 (tập 200), ngày đăng = 29/12/2026 + số tập − 101; bảng ở `kenh/lich-dang-bidenroi.csv`. Làm theo đợt 20 tập, xong đợt nào tải đợt đó. Đạo cụ mới ở `tai-san/kho/do-vat-5.js` và `do-vat-6.js`, cú pháp thêm ở `xuong/README.md`. Mỗi tập phải có đạo cụ hoặc bối cảnh mới, mở đầu và cách gỡ rối khác tập liền trước. Không tải các tập này lên Bống Đến Đây khi chủ kênh chưa bảo (trùng nội dung giữa hai kênh). Trang phục của Bông chỉ dùng mã của Bông: 019, 020, 046, 057 là của Bi.
- **Kịch bản mùa 1: đủ 100/100 tập** ở `phim/tap-xxx/kich-ban.txt`, viết theo `phim/y-tuong.json` (chép từ file Excel). **Tập nào dựng xong rồi thì xem bảng `phim/README.md`**, đừng dựng lại khi chưa cần.
- **Video MP4 không để trong repo** (nặng). Repo chỉ giữ kịch bản, phụ đề, ảnh bìa, SEO.
- **Chưa có người nghe duyệt** giọng, nhạc, tiếng của 100 tập; mới có máy đo.
- **SEO kênh: đọc `kenh/seo/CHECKPOINT.md` trước, rồi tới `kenh/seo/YOUTUBE_SEO_MASTER_MATRIX.xlsx`.** Việc đang chờ (Related Video, bình luận ghim) nằm ở sheet `12_PENDING_TASKS`. Sửa tiêu đề, mô tả, thẻ trên YouTube thì sửa luôn `seo.json` của tập đó.
- **Kênh YouTube: đã lập 28/12/2026.** Tên **Bống Đến Đây**, https://www.youtube.com/@bongdenday, ID `UCqkelIXhD2iBhVgINIIsn5Q`. Avatar, banner, mô tả, từ khóa và cách làm lại hình ở `kenh/README.md`. Không tự đổi tên kênh, địa chỉ hay khai báo "dành cho trẻ em"; chủ kênh quyết.

## 1. Giọng MC chính: Trúc Ly (đã chốt 27/12/2026)

- Người kể duy nhất của kênh là **Bông, 13 tuổi, nữ**, xưng "tớ" hoặc "Bông".
- Giọng: **Trúc Ly**, mã `BGI-001` trong `tai-san/giong/giong.json`. Không đổi giọng, không pha thêm giọng khác, không đổi cao độ hay tốc độ nếu chủ kênh chưa duyệt.
- Tốc độ: `nhanh` = 1.155, `cao` = 1.02. Chủ kênh yêu cầu tăng 10% so với bản duyệt đầu (1.05) ngày 27/12/2026.
- Mẫu chuẩn để so: `tai-san/giong/mau/bong-truc-ly-chot.mp3`.
- Đọc lời: `python cong-cu/giong.py doc loi.json <thư mục ra>` với `"giong": "BGI-001"`.
- `BGI-002`, `BGI-003` là phương án cũ, không dùng cho Bông.
- Vai khác lấy ở `BGI-004` đến `BGI-022` hoặc 25 giọng trong `tai-san/giong/xalo/giong-xalo.json`. Không dùng `XALO-017` cho vai khác vì cũng là Trúc Ly.
- Không dùng giọng MC của kênh Bi. Chỉ dùng giọng dựng sẵn, không nhân bản giọng người thật.

## 2. Thời lượng và nhịp đọc

- Mỗi tập là Shorts dọc 1080×1920, dài **2:30 đến 2:55**, luôn dưới 180 giây.
- Lời đọc khoảng **750–870 chữ** một tập, tính cả quãng nghỉ. Đo lại bằng file giọng thật rồi mới dựng hình.
- Dài quá thì cắt bớt chữ, không đọc nhanh lên. Ngắn quá thì thêm tình huống, không kéo chậm giọng.
- Câu hook nằm trong 3 giây đầu.

## 3. Hình, tiếng, hiệu ứng

- Phải khác kênh Bi: được dùng chung ý, không chép 100%. Kho và cách dùng: `tai-san/README.md`.
- Nhạc: chỉ dùng nhạc riêng `NBG-001` đến `NBG-182` (061–110 là bài chủ đề phim dài 1–50, 111–122 cho mùa 2, 123–182 là bài chủ đề phim dài 51–110). Không lấy nhạc của repo hay kênh khác (chủ kênh chốt 27/12/2026). Thiếu thì soạn thêm bằng `tai-san/nhac/soan.py`.
- Mỗi tập nằm ở `phim/tap-xxx/kich-ban.txt` và dựng bằng `xuong/lam.sh`. Xem `--xem 1` trước khi quay cả tập.
- Trạng thái từng tài sản ở `tai-san/qa.csv`. Không ghi "đạt" cho âm thanh hay giọng khi chưa có người nghe.
- Nội dung 100 tập nằm trong `BONG_DAI_TY_100_Y_TUONG.xlsx`. Không tự đổi luật kỳ lạ của tập.
- Matrix 60 phim dài 51–110 (luật kỳ lạ, chút phép thuật, tài sản từng phim) nằm trong `BONG_DAI_TY_60_PHIM_DAI.xlsx`. Matrix SEO nằm trong `kenh/seo/`.

## 4. Khi giao việc

- Làm trên nhánh riêng, không đẩy thẳng vào `main`.
- Tập 1–100 **đã tải lên và hẹn giờ** trên YouTube theo yêu cầu chủ kênh, xem `kenh/lich-dang.csv`. Không tải lại, không đổi ngày giờ, không xóa. Video mới chỉ đăng khi chủ kênh bảo; cách làm ở `cong-cu/dang-youtube/`.
- Kênh **không** dành cho trẻ em (chủ kênh chốt 28/12/2026).
- Khi đăng phải bật nhãn nội dung AI, vì giọng đọc là AI.

## 5. Dựng hoặc dựng lại tập trên GitHub

1. Sửa `phim/tap-xxx/kich-ban.txt`, chạy `python3 xuong/dich.py phim/tap-xxx /tmp/t` để bắt lỗi. Ước lượng phải từ 150 đến 170 giây.
2. Chụp thử `node xuong/quay.mjs /tmp/t --xem 1` và nhìn ảnh.
3. Ghi số tập vào `phim/hang-doi.txt` (ví dụ `7 14 20-25`), đẩy lên nhánh `dung-phim`. Mỗi tập là một việc riêng, chạy song song tối đa 20 việc trên máy ARM của GitHub (đo thử: khoảng 35 phút một tập, nhanh hơn máy thường). Các repo khác cùng tài khoản dùng chung 20 suất này, nên có lúc phải xếp hàng lâu. Tập nào ngắn hơn 2:30 thì `dich.py` tự giữ cảnh cuối cho đủ.
4. Lấy phim ở mục Artifacts của lượt chạy, giữ 5 ngày. Repo đang công khai nên artifact cũng công khai.
5. Kiểm thời lượng, độ to −14 LUFS, bảng khung hình `bang.jpg`, rồi chép phụ đề, ảnh bìa, SEO vào thư mục tập và chạy `python3 cong-cu/bang-tap.py`.

Phim dài khung ngang dựng bằng quy trình khác: ghi số vào `phim/hang-doi-dai.txt`, đẩy lên nhánh `dung-phim-dai`; xem `xuong/README.md` mục "Dựng phim dài trên GitHub".
