# Bông Đại Tỷ — kế hoạch tài sản V1

> **TRẠNG THÁI: ĐÃ DỰNG XONG ĐỦ 700/700 MÃ (27/12/2026). KHÔNG LÀM LẠI TỪ ĐẦU.** Kho 1.020 món cho 50 phim dài cũng đã dựng đủ, xem `tai-san/README.md`.
> Kho nằm ở `tai-san/`, cách dùng ở `tai-san/README.md`, trạng thái từng mã ở `tai-san/qa.csv`. Chỉ sửa món nào chủ kênh chê hoặc `qa.csv` báo cần nghe lại.
> File này giữ lại để tra mã nào thuộc nhóm, đợt và tập nào.

**700 mã cho 100 tập · 47 bối cảnh · 100 cơ chế kỳ lạ riêng.** Cả 700 mã đã được dựng. Nhân vật Bông là cô bé hư cấu 13 tuổi, giữ nơ lớn, mặt khối bo tròn, trang phục kem-đen đơn giản, tính cách lanh lợi. Cả thế giới mới dùng hình khối tự xây, tỷ lệ, màu sắc và thiết kế riêng. Không chép mesh, cảnh, trang phục, hiệu ứng, nhạc hay kịch bản từ Bi.

## 1. Căn cứ

- Master Matrix `BONG_DAI_TY_100_Y_TUONG.xlsx` gồm 100 tập; đối chiếu đủ tên và luật trong Excel với `tai-san/episode-assets.json`.
- [Danh mục Bi tại commit 0185993](https://github.com/thuexemayhanoi/bi-video/blob/0185993269eb696d5c451c716fb05d35114dcc00/tai-san/danh-muc.json) có 1.013 mã gồm 79 nhân vật, 24 sinh vật, 86 bối cảnh, 199 đồ nền, 230 đạo cụ, 47 hiệu ứng hình, 180 module ghép, 168 âm thanh.
- Matrix Bông trước đây có 39 mã bối cảnh và 81 mã đạo cụ/sinh vật Bi khác nhau làm tham chiếu. Các mã đó chỉ dùng để đối chiếu chức năng. Bông có hệ ID mới.
- Phim dọc 1080×1920, 150–175 giây/tập; tham khảo quy mô 65–80 cảnh/tập của Bi, điều chỉnh theo kịch bản thật. Tổng khoảng 250–291,7 phút, 6.500–8.000 phân cảnh nếu giữ quy mô này.

## 2. Kiểm kê 700 mã

| Nhóm | Số mã | Định hướng |
|---|---:|---|
| BNV — nhân vật | 38 | 8 nhân vật chính/gia đình, 8 bạn bè, 15 người lớn, 7 vai kỳ ảo |
| BTR — trang phục | 28 | 18 diện mạo riêng Bông, 10 biến thể cho diễn viên khác |
| BSV — sinh vật | 22 | 16 thú và 6 sinh vật kỳ ảo |
| BBC — bối cảnh | 47 | Không gian trường, nhà, phố, hội diễn, cổ tích, vũ trụ; có cả cabin xe buýt |
| BSC — đồ nền/nội thất | 110 | 10 cụm x 11 đồ nền |
| BDC — đạo cụ cầm tay | 75 | 5 cụm x 15 đồ dùng |
| BLU — cơ chế riêng | 100 | Mỗi tập một gói rig/mesh biến đổi, FX và quy tắc hình ảnh; không đếm lại từng thành phần dùng chung |
| BFX — hiệu ứng dùng chung | 36 | Hiệu ứng toon, UI, phép, khói, chữ |
| BMD — module và diễn hoạt | 138 | 5 rig, 16 biểu cảm, 12 tóc, 18 đồ quần chúng, 12 phụ kiện, 40 động tác, 12 vật liệu, 6 trời, 6 ánh sáng, 8 camera, 3 đồ họa |
| BAT — âm thanh | 96 | 22 nền, 45 SFX hài/phép, 19 tiếng động/sinh vật, 10 bài nhạc nguyên bản |
| BGI — giọng nữ | 10 | Đã có đủ; Trúc Ly (BGI-001) là MC chính |
| **Tổng** | **700** | **690 mã hình, tiếng + 10 giọng nữ, đã dựng đủ** |

Không tính mỗi frame, ảnh QA, từng câu thoại, file xuất video hay soundtrack của từng tập thành asset gốc. Mỗi gói BLU có thể cần nhiều mesh hoặc animation phụ; chốt khi viết storyboard, tránh tính trùng module đã có.

## 3. Ba đợt xây dựng

| Đợt | Mã | Mục tiêu |
|---|---:|---|
| 1 | 271 | Nền tảng và 10 tập mở màn |
| 2 | 280 | Mở rộng tới 50 tập, hoàn thiện nhóm dùng chung |
| 3 | 149 | Phần còn lại đến 100 tập |
| Tổng | 700 | Đã dựng đủ cả 3 đợt |

Đây là phân đợt theo lần đầu xuất hiện và nhóm module. Các mã chưa gán tập cụ thể là thư viện hỗ trợ. Khi có phân cảnh đầy đủ, cập nhật liên kết chính xác; dùng lại chính asset Bông giữa nhiều tập. Không tự tạo thêm asset có chức năng giống mã đã có.

## 4. Tính sáng tạo và kiểm tra chất lượng

- Mỗi tập có cơ chế hình ảnh riêng, ví dụ 001 dính lưng nam châm, 002 phụ đề ông nội do bà nhập, 004 sợi phở kéo xuyên nhiều bàn, 010 huy hiệu ngoài hành tinh bị nhận nhầm chức vụ.
- Thiết kế bộ màu kem-đen-hồng đất-xanh ngọc, mô hình block bo nhẹ, khuôn mặt biểu cảm rõ. Không tạo nhân vật quá giống một trò chơi có bản quyền hoặc dùng asset trò chơi trực tiếp.
- Cơ chế BLU có trạng thái trước/sau và cách hoàn nguyên; đối chiếu storyboard, không vi phạm luật đã nêu.
- QA từng asset: mã/đường dẫn, tạo hình và nhất quán phong cách, tỉ lệ, hình động không xuyên mesh, vật liệu/ánh sáng, khả năng chạy CPU và khả năng dùng trong nhiều tập. Preview dọc 720×1280 hoặc 1080×1920; ghi điểm và lỗi có thật.
- 10 tập pilot: kiểm tra cảnh hook, chuyển động và nét mặt, tính dễ hiểu của punchline, lời thoại tự nhiên, thời lượng, đồng bộ âm thanh/hình/phụ đề. Không ghi PASS khi chưa render và xem thử.
- Âm thanh: sản xuất SFX mới, chỉ dùng nhạc/cue có quyền hoặc nhạc nguyên bản. Mốc mix phim đề xuất −14 LUFS, peak không quá −1,5 dBTP. 96 âm đã tạo xong, còn chờ người nghe duyệt.

## 5. Giọng nữ

Đã có đủ 10 giọng nữ ở `tai-san/giong/giong.json`, thêm 25 giọng cho vai phụ ở `tai-san/giong/xalo/`. MC chính là Trúc Ly (BGI-001), giọng và tốc độ đã được chủ kênh duyệt. Quy định ở `AGENTS.md`.

## 6. File giao việc

- `tai-san/asset-plan.csv` — danh mục 700 dòng, mở Excel được; ID, nhóm, tên, cách làm, đợt, trạng thái, tập liên quan.
- `tai-san/asset-plan.json` — danh mục và tổng số để agent đọc/kiểm tra.
- `tai-san/episode-assets.json` — 100 tập nối với mã bối cảnh, vai, đạo cụ/trang phục/sinh vật chính, cơ chế riêng và hướng dẫn dựng. Gợi ý từ đề cương; sẽ bổ sung đạo cụ phụ khi có storyboard.
