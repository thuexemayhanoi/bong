# Kho tài sản của Bông: 700 mã cho Shorts, 2.302 món cho 110 phim dài

Xem nhanh: mở thư mục `bang/` (bảng ảnh có mã và tên), nghe thử ở `giong/mau/` và `am/tep/`. Trạng thái từng mã ở `qa.csv`.

| Mã | Số lượng | Là gì | Nằm ở |
|---|---|---|---|
| BNV | 38 | nhân vật | `kho/dan-vai.js` |
| BTR | 28 | trang phục | `kho/dan-vai.js` |
| BSV | 22 | con vật, sinh vật | `kho/con-vat.js` |
| BSC | 110 | đồ trong cảnh | `kho/do-vat.js` |
| BDC | 75 | đạo cụ | `kho/do-vat.js` |
| BBC | 47 | bối cảnh | `kho/boi-canh.js` |
| BFX | 36 | hiệu ứng | `kho/hieu-ung.js` |
| BLU | 100 | cơ chế "luật kỳ lạ", mỗi tập một cái | `kho/co-che.js` |
| BMD | 138 | mặt, tóc, áo, động tác, máy quay, chữ | `kho/nguoi.js`, `kho/dien.js`, `kho/hieu-ung.js` |
| BAT | 96 | âm thanh và nhạc | `am/tep/` |
| BGI | 10 | giọng nữ dựng sẵn | `giong/giong.json` |

Ngoài 700 mã còn có **25 giọng mang từ `xalo2097`** ở `giong/xalo/`: `giong-xalo.json` ghi từng giọng hợp vai nào, `mau/` là câu thử của Bông, `goc/` là 250 câu gốc. Máy đọc ở `cong-cu/giong_xalo/doc.py`.

## 1.020 món cho 50 phim dài

| Mã | Số lượng | Là gì | Nằm ở |
|---|---|---|---|
| BNV-039→167 | 129 | nhân vật, có nhóm người | `kho/dan-vai-2.js` |
| BTR-029→116 | 88 | trang phục | `kho/trang-phuc-2.js` |
| BDC-076→337 | 262 | đạo cụ | `kho/do-vat-2.js`, `-3`, `-4` |
| BBC-048→167 | 120 | bối cảnh, 12 góc nhìn thứ hai | `kho/boi-canh-2.js`, `-3` |
| BMD-139→238 | 100 | 45 động tác, 14 nét mặt, thời tiết, máy quay, chuyển cảnh, chữ và bìa ngang | `kho/dong-tac-2.js`, `kho/khung-2.js` |
| BFX-037→087 | 51 | hiệu ứng | `kho/hieu-ung-2.js` |
| BLU-101→200 | 100 | phép kỳ lạ, mỗi phim hai cái | `kho/co-che-2.js`, `-3` |
| BAT-097→216 | 120 | 20 nền chung, 100 tiếng riêng | `am/lam-am-2.py` |
| NBG-061→110 | 50 | mỗi phim một bài chủ đề | `nhac/bai_phim.py` |

Tên và phim dùng: `danh-muc-phim.json`. Điểm từng món: `qa-phim.csv` (lập lại bằng `cong-cu/qa_phim.py`). Xem nhanh: `bang/phim-*.jpg`. Điểm hình do AI tự chấm khi nhìn ảnh; điểm tiếng và nhạc là điểm máy, chưa có người nghe.

## 1.282 món cho phim dài 51–110

| Mã | Số lượng | Là gì | Nằm ở |
|---|---|---|---|
| BNV-168→358 | 191 | nhân vật, có nhóm người và đồ vật có mặt | `kho/dan-vai-3.js` |
| BSV-023→049 | 27 | con vật | `kho/con-vat-2.js` |
| BTR-117→188 | 72 | trang phục | `kho/trang-phuc-3.js` |
| BDC-555→898 | 344 | đạo cụ | `kho/do-vat-7.js`, `-8`, `-9` |
| BBC-168→349 | 182 | bối cảnh | `kho/boi-canh-4.js`, `-5` |
| BMD-239→299 | 61 | 36 động tác, 5 nét mặt, thời tiết, máy quay, chuyển cảnh, mở phim, bìa, thẻ nguồn tin | `kho/dong-tac-3.js`, `kho/khung-3.js` |
| BFX-088→177 | 90 | hiệu ứng | `kho/hieu-ung-3.js` |
| BLU-201→320 | 120 | phép kỳ lạ, mỗi phim hai cái | `kho/co-che-4.js`, `-5` |
| BAT-217→351 | 135 | 11 nền, 124 tiếng | `am/lam-am-3.py` |
| NBG-123→182 | 60 | mỗi phim một bài chủ đề | `nhac/bai_phim2.py` |

Tên và phim dùng: `danh-muc-phim-2.json`. Điểm từng món: `qa-phim-2.csv`. Xem nhanh: `bang/phim2-*.jpg`. Cách chấm giống bảng trên.

Thêm nữa, cũng ngoài 700 mã:

- **182 bài nhạc riêng** `NBG-001` đến `NBG-182` ở `nhac/`, tự soạn bằng mã, không lấy nhạc có sẵn.
- **68 bộ tiếng động thu thật** `TT-xxx` ở `am/thu/`, nguồn và giấy phép từng tiếng trong `thu.json`.
- **4 cảnh phố và làng Việt Nam** `PX-1` đến `PX-4` ở `kho/pho-xa.js`, ảnh ở `anh-mau/PX-*.webp`.

## Khác kênh Bi ở đâu

- Hình: khối gọt cạnh, tô ba bậc, bóng chấm bi, viền màu; Bi là nhựa bo tròn bóng mượt.
- Hiệu ứng: giấy cắt, ruy băng, nơ. Chuyển cảnh bằng cái nơ nở ra.
- Tiếng: đàn tranh, t'rưng, sáo, đàn môi, mõ, nhịp nhanh; Bi dùng lofi.
- Giọng: nữ. MC chính của Bông là Trúc Ly (BGI-001), đã chốt; xem `AGENTS.md`.

Kho này không chép mã, hình hay tiếng nào từ kho Bi.

## Chạy

```
cd tai-san/kho && npm install && cd ../..
node cong-cu/chup.mjs tai-san/anh-mau            # chụp và đo cả kho, thêm BLU-052,BMD để chụp riêng
python3 cong-cu/bang.py                          # ghép bảng ảnh
python3 tai-san/am/lam-am.py 87 88               # làm lại âm theo số
python3 cong-cu/giong.py doc loi.json <ra>       # đọc lời bằng giọng BGI
node cong-cu/clip.mjs dinh-nhau <thư mục khung>  # quay clip mẫu
python3 cong-cu/tron-am.py dinh-nhau clip.wav    # trộn tiếng
python3 cong-cu/qa.py                            # lập lại qa.csv
```

Gọi một cơ chế trong tập mới: `const m = BLU[1](); scene.add(m.g); m.ve(u)` với `u` từ 0 (bình thường) đến 1 (hậu quả).

## Đã kiểm và chưa kiểm

- Hình: 594 mã chụp được, không lỗi, đã xem bảng ảnh; 100 cơ chế chạy xong về đúng trạng thái đầu.
- Âm thanh và giọng: mới đo và cho máy nghe, **chưa có tai người nghe**. Các mã ghi "NÊN NGHE LẠI TRƯỚC" trong `qa.csv` là chỗ máy nghi ngờ.

## Giấy phép và khi đăng

- three.js (MIT); phông Mali và Paytone One (OFL); giọng VieNeu-TTS v3 Turbo (Apache-2.0), chỉ dùng giọng dựng sẵn pha lại, không nhân bản người thật.
- Âm thanh tổng hợp bằng mã trong `am/lam-am.py`, riêng BAT-037, 056, 068, 069, 070, 078 lấy từ tiếng thu thật trong `am/thu/`; tiếng đám đông dùng câu thoại từ các giọng trên.
- Giọng là AI: khi đăng nhớ bật nhãn nội dung AI.
