# Xưởng dựng tập phim của Bông

Viết một file kịch bản bằng chữ, máy tự đọc giọng Trúc Ly, dựng hình 3D, chạy phụ đề, trộn nhạc và tiếng, làm ảnh bìa, xuất MP4 dọc 1080×1920.

```
sh xuong/lam.sh phim/tap-001 /tmp/tap-001 tap-001.mp4
```

Trong `phim/tap-001/` chỉ cần có `kich-ban.txt`. Máy ghi thêm vào đó `phu-de.srt`, `anh-bia.jpg`, `seo.json`. Xem mẫu chạy được ở `phim/thu/` (phim thử 15 giây, không phải tập 1).

Cần: Node, Playwright và Chrome (đặt `PLAYWRIGHT`, `CHROME` nếu ở chỗ khác), ffmpeg, bộ giọng VieNeu-TTS (`VIENEU_DIR`, tự tìm nếu cài bằng skill). Bộ giọng nằm sẵn trong `cong-cu/vieneu/`. Máy 2 nhân không GPU quay khoảng 3–5 khung mỗi giây. Dựng cả loạt thì dùng GitHub Actions, xem `AGENTS.md` mục 5. Đang quay mà dừng thì chạy lại `quay.mjs`, máy quay tiếp khung còn thiếu.

**Sửa kịch bản hay sửa hình sau khi đã quay: dùng thư mục tạm mới**, vì khung cũ được giữ lại. Chép `cum/` sang thư mục mới để khỏi đọc lại giọng.

## Từng bước

| Lệnh | Làm gì |
|---|---|
| `dich.py <tập> <tạm>` | dịch kịch bản, báo lỗi theo dòng, báo độ dài. Chạy lại sau khi có giọng để canh chữ theo giọng thật |
| `doc.py <tạm>` | đọc giọng BGI-001, giữ lại cụm không đổi chữ |
| `am.py <tạm>` | nhạc theo đoạn, tiếng động, giọng; ra −14 LUFS |
| `quay.mjs <tạm> --xem 1` | chụp một khung giữa mỗi cảnh vào `xem/`. **Luôn xem trước khi quay cả tập** |
| `quay.mjs <tạm> --giay 3,10.5` | chụp đúng giây cần xem |
| `quay.mjs <tạm>` | quay cả tập |

## Viết kịch bản

Đầu file:

```
tap: 1
ten: Đụng hàng là dính nhau
nhom: Tủ đồ phép thuật        // 1 trong 10 nhóm, quyết định nhạc nền
bia: ĐỤNG HÀNG/LÀ DÍNH!       // chữ ảnh bìa, / là xuống dòng
bia_canh: 5                   // lấy hình cảnh thứ mấy
bia_luc: .6                   // ở quãng nào của cảnh, 0–1
nhac: nguy=38 ket=47          // tùy chọn: đổi bài NBG cho một đoạn
tieude: ...                   // có tieude thì máy ra seo.json; cần thêm mota, tukhoa, hashtag, ghim
```

Đoạn: `# mo`, `# vd` (tình huống), `# rac` (rắc rối), `# nguy`, `# buon`, `# nghi`, `# lat` (lật kèo), `# giai`, `# ket`, `# chao`. Đổi đoạn thì đổi nhạc; đổi đoạn kèm đổi bối cảnh thì có chuyển cảnh nơ.

Mỗi cảnh một dòng, ba phần cách nhau bằng `|`:

```
bối cảnh + máy quay | người và đồ | lời đọc
PX-1 rong> | COM@-.95^di=.5 TEO.Chạy@.2,-.7^di=-1 | Ra phố cũng phải *nhìn trước ngó sau*. !!ĐỤNG RỒI! ~TT-009@.4:-6
```

**Bối cảnh:** `BBC-001` đến `BBC-167`, `PX-1` phố nhà ống, `PX-2` phố đêm, `PX-3` phố dãy khác, `PX-4` làng quê. Bỏ trống thì giữ bối cảnh cảnh trước. Chuyển chỗ đứng: `BBC-004@x,y,z`.

**Máy quay:** `rong`, `trung`, `can`, `thap`, `cao`; thêm `+` tiến vào, `-` lùi ra, `<` `>` lia, `!` rung.

**Người:** `BONG BI ME BO ONG BA ONGN BAN COM TEO DUY MIT THAY CO HT BV`, hoặc `N` kèm số của mã BNV, ví dụ `N21`. Mặc đồ khác: `BONG:005` (mã BTR). Nối thêm bằng dấu chấm: động tác, nét mặt (dấu cách viết `_`), `noi` để miệng nói. Ví dụ `BONG.Chỉ_tay.Cười_hết_cỡ.noi`. Viết sai tên thì máy báo.

**Viết tắt (100 tập đều dùng):** nét mặt `vui cuoi nguong so ha khoc meu gian nghi suy long hao nhay chan roi thuong`; động tác `vay chi hong gio vo nhao chay di giat gai lac gat nga truot om mua keo day cui che viet dt ngoi nghieng thi nem da dua nang nhat cat coi lui dap`. Ví dụ `BONG.ha.gio` là há hốc, giơ tay.

**Mặc nhanh cho mọi vai:** `:mua ke ngu thao truong vutru tron vua tien lab xanh do vang trang`, ví dụ `TEO:thao`. `trang` là mất hết màu từ đầu tới chân.

**Để máy tự đạo diễn:** không ghi góc máy, nét mặt, động tác thì máy tự chọn theo đoạn. Phần giữa để trống thì giữ người và đồ của cảnh trước. Cận mặt mà cúi thì máy tự đổi sang nghiêng đầu cho thấy mặt.

**Thêm từ mùa 2 (tập 101 trở đi)**

- Đầu tệp: `do: BONG=032 BI=046` mặc cả tập một bộ (số BTR), cảnh nào ghi `BONG:003` thì theo cảnh đó.
- Ghi cạnh bối cảnh: `nghieng=0>12` nghiêng khung hình (độ), `toi=0>.6` trời tối dần (0 sáng, 1 tối hẳn), `xam=0>1` rút màu về xám (0 đủ màu, 1 xám hẳn; `xam=1>0` là trả màu lại).
- Trên người: `^kinh` kính râm (mèo cũng đeo được), `^non` nón lá, `^mao` mào tóc. Trên người và đồ: `^net` người này nét, mọi thứ khác mờ; `^mo` riêng món này mờ; `^gian=3` phình dần tới 3 lần (`^gian=.4` là co lại); `^truot=1.2` trượt ngang mà không quay người.
- `"CHỮ"^bang=1@x,z*cỡ` biến chữ nổi thành **tấm biển gỗ có chân** đứng thật trong cảnh, đặt được chỗ (chữ nổi thường luôn tự nằm ở mép trên). Màu: 1 đỏ, 2 xanh lá, 3 xanh lam, 4 vàng, 5 trắng, 6 tím, 7 kem. Hai dòng thì ngăn bằng `/`: `"BÁN_NHÀ/GẤP"^bang=4`.
- `^tinh` ở món đồ: máy quay tính cả món đó khi lấy khung. Không ghi thì khung chỉ ôm người, đồ để xa quá 0,6 sẽ bị cắt.
- Nhóm `Nếu thì` dùng nhạc NBG-111, 112, 113. Nhạc mở, hồi hộp, kết, chào đổi luân phiên theo số tập.
- Đạo cụ mùa 2: `BDC-338` trở đi, công thức ở `tai-san/kho/do-vat-5.js`, danh mục `tai-san/danh-muc-mua-2.json`.

**Cầm đồ trước ngực:** `^cam=061` (số BDC). `=BDC-901` là cái chổi, làm thêm cho phim.

**Đồ và phép:** `=BDC-022` hoặc `=BSC-013` đồ vật, `%5` con vật, `&1(0>.6)` cơ chế số 1 chạy từ 0 đến 60%, `*36` hiệu ứng, `"CHỮ_NỔI"` chữ 3D.

**Đặt chỗ:** `@x,z,xoay`, `/cao`, `*cỡ`. Không ghi thì máy tự xếp người.

**Cử động thêm:** `^di=x` đi tới, `^nhay` `^run` `^xoay` `^lo` lơ lửng, `^to` nở ra, `^nho` thu nhỏ, `^roi` rơi xuống, `^nang` bay lên, `^lat` lật, `^m2=` đổi nét mặt và `^d2=` đổi động tác ở nửa sau cảnh.

**Lời:** `*từ khóa*` tô đỏ trên phụ đề, `!!CHỮ TO` nhãn lớn, `~BAT-057@giây:dB` hoặc `~TT-028` thêm tiếng, `+1.2s` nghỉ. Cảnh không lời phải có `+…s`. Máy đã tự thêm tiếng cho chuyển cảnh, hiệu ứng, nhãn và vài động tác.

## Tên dùng được

**Nét mặt:** `Bối_rối`, `Chán_nản`, `Cười_hết_cỡ`, `Cười_ngượng`, `Cười_nhẹ`, `Giận_dỗi`, `Há_hốc`, `Khóc_toon`, `Mắt_long_lanh`, `Mếu`, `Nheo_mắt_nghi_ngờ`, `Nháy_mắt`, `Nhíu_mày_suy_nghĩ`, `Sợ_nhẹ`, `Trung_tính`, `Tự_hào`.

**Động tác:** `Bật_lui`, `Che_miệng_cười`, `Chạy`, `Chạy_tại_chỗ`, `Chỉ_tay`, `Chống_nạnh`, `Chớp_mắt`, `Cúi_chào`, `Cúi_nhặt`, `Cầm_bút_viết`, `Giơ_tay_phát_biểu`, `Gãi_đầu`, `Gõ_điện_thoại`, `Gật_đầu`, `Há_miệng_nói`, `Kéo`, `Leo_cầu_thang`, `Lắc_đầu`, `Múa_nhịp_đơn`, `Nghiêng_đầu`, `Ngã_ngồi_toon`, `Ngồi_xuống`, `Nhảy`, `Nâng_đồ`, `Ném_nhẹ`, `Phản_ứng_giật_mình`, `Quay_người`, `Thì_thầm`, `Thổi_còi`, `Trượt_chân_toon`, `Tạo_dáng_catwalk`, `Vẫy_tay`, `Vỗ_tay`, `Ôm_đồ`, `Đi_thường`, `Đá_bóng`, `Đưa_nhận_đồ`, `Đạp_xe`, `Đẩy`, `Đứng_dậy`.

**Tiếng thu thật:** xem `tai-san/am/thu.json`. Các mã khác tra ở `tai-san/danh-muc.json` hoặc bảng ảnh `tai-san/bang/`.

## Phim dài khung ngang

Mẫu chạy được: `phim/thu-ngang/` (15 giây). Thêm vào đầu kịch bản:

```
khung: ngang      // 1920×1080, không ép 150 giây; phim thật phải 10–15 phút (600–900 giây)
phim: 3           // số phim dài (1–110), máy lấy bài chủ đề NBG cho mở và kết
```

- **Kho mới dùng y như cũ:** `N60` nhân vật, `BONG:029` trang phục, `=076` đạo cụ, `&101(0>1)` phép, `*37` hiệu ứng, `BBC-060` bối cảnh. Nhóm người (như `N83`) và con vật cũng nhận động tác, nét mặt.
- **Động tác hai người:** `N59.Ôm_nhau ME`, người ghi ngay sau là bạn diễn. Có: Xoa đầu, Ôm nhau, Bắt tay, Đập tay ăn mừng, Khoác vai, Kéo tay nhau chạy, Cõng, Bế em (người lớn ghi trước), Nắm áo đi thành hàng dài, Kéo dây cả nhóm, Ngồi chồng lên nhau, Giơ máy chụp ảnh chung, Giằng nhau món đồ, Mời nhau nhiều lần.
- **Thời tiết:** ghi ngay sau bối cảnh: `BBC-089 Mưa_rào`. Có: `Sáng_sớm_tinh_mơ Trưa_nắng_gắt Hoàng_hôn_cam Đêm_đèn_đường Mưa_rào Sương_mù Không_khí_Tết Đêm_Trung_thu Gió_giật_mạnh Nắng_xiên_bóng_dài Đêm_không_trăng Nắng_vàng_sau_mưa`.
- **Chuyển cảnh:** `>>218` trang sách, `>>219` giấy xé, `>>220` thu tròn, `>>221` ngăn kéo, `>>222` khói, `>>223` vật bay che khung, `>>286` đóng dấu che màn, `>>287` kéo rèm, `>>288` lật tờ biên bản.
- **Tên 45 động tác và 14 nét mặt mới:** BMD-139 đến BMD-197 trong `tai-san/danh-muc-phim.json`. Thêm 36 động tác, 5 nét mặt BMD-239→275 và 296→299 trong `tai-san/danh-muc-phim-2.json`.

### Cú pháp chỉ có ở phim dài (đã nối vào xưởng 29/12/2026)

Mẫu thật: `phim/dai-062/`, `phim/dai-086/`. Phim thử các thẻ: `phim/thu-ngang-3/`.

**Dòng riêng giữa các cảnh**

- `==! TÊN PHIM`: thẻ tên phim, đặt sau phần mở.
- `== TÊN CHƯƠNG`: thẻ chương. Máy tự đánh số và tự viết mục lục vào mô tả trong `seo.json`.
- `# rac 37`: vào đoạn "rắc rối" nhưng dùng bài NBG-037. Đổi số để nhạc các chương khác nhau.

**Đặt ở đầu phần lời**

| Viết | Ra gì |
|---|---|
| `[[luat:dòng 1/dòng 2/dòng 3]]` | bảng luật kỳ lạ |
| `[[so:3,8 cm/nghĩa của số/Nguồn: NASA]]` | thẻ CON SỐ THẬT, **bắt buộc có nguồn tra được**. Mỗi dòng chỉ một thẻ `[[…]]`; trong thẻ, dấu `/` là dấu ngăn trường |
| `[[tuong:câu ngắn]]` | thẻ CHỈ LÀ TƯỞNG TƯỢNG |
| `[[ten:TÊN/vai]]` | thẻ tên nhân vật |
| `[[mo:290/TIÊU ĐỀ/dòng 1/dòng 2/dòng 3]]` | mở phim: 289 biên bản phường, 290 thư tay, 291 bản đồ; 224 dừng hình, 225 bản tin, 226 nhật ký, 227 camera |
| `[[ket:CHỮ]]` kèm `+7s` ở cuối lời | màn kết có hai ô gắn video |

**Vai phụ nói:** `{BI} câu nói` đọc cả câu bằng giọng vai ấy. Khóa: `COM MIT ME CO BA BAN BH BO ONG TT CT BI TEO DUY MAY MA COC NHI RU` (BGI-004 đến BGI-022). Người kể vẫn luôn là Trúc Ly. Mỗi phim nên có 15–25 câu như vậy.

**Ảnh bìa ngang:** `bia_kieu: vat` (mặc định nên dùng), `mat`, `hang` (kèm `bia_so`), `hoang`; `bia_lech: -.14` đẩy hình sang phải chừa chỗ chữ; `bia_gan: 1.4,.6,.5` phóng to 1,4 lần quanh điểm ngang 0,6, dọc 0,5.

**Máy tự làm:** cảnh dài quá 6 giây tự tách thành nhiều góc, nhắm vào người đang nói. Cảnh không ghi bối cảnh thì giữ luôn thời tiết, `toi`, `xam` của cảnh trước.

**Độ dài:** phải ra 600–900 giây. Đo thật: khoảng 2.950 chữ, 115–120 dòng cảnh mới đủ 10 phút.

**Lỗi hay gặp**

- Bộ đồ nhóm (BTR-114, 165, 167…) vẽ ra cả nhóm người. Chỉ ghi cho một nhân vật trong cảnh, đừng để trong `do:`.
- `BBC-160`, `BBC-161`, `BBC-119` có sẵn trăng khuyết. Phim có nhân vật Mặt Trăng thì dùng `BBC-327` hoặc `BBC-279`.
- `BBC-017` có xe đạp che trước mặt, `BBC-247` có đám đông sẵn.
- Đồ to đặt cạnh người dễ che mặt: để z âm hoặc đẩy ra ngoài x ±0,9.
- Áo dài trắng (BTR-035) đi với cảnh đêm trông như đồ tang.
- Nhãn `!!CHỮ TO` phải đứng cuối lời và có dấu cách phía trước. Chữ sau nhãn không được đọc.
- Bối cảnh tối mà mặt người đen thì thêm mã vào `TOI` trong `san.js`.

### Dựng phim dài trên GitHub

Ghi số phim vào `phim/hang-doi-dai.txt` (cách nhau bằng dấu cách), đẩy lên nhánh `dung-phim-dai`. Năm máy chia nhau đọc giọng, một máy trộn tiếng, mười máy cùng quay, một máy ghép. Phim nằm ở artifact `dai-XXX`, giữ 5 ngày. Lấy về, kiểm, chép `phu-de.srt`, `anh-bia.jpg`, `seo.json` vào `phim/dai-XXX/` rồi chạy `python3 cong-cu/bang-tap.py`.

## Độ dài

Tập thật phải 150–175 giây, máy tự nhắc nếu lệch. Lệch thì thêm bớt chữ, không đổi tốc độ giọng.

## Nguồn

Cách gộp câu thành cụm đọc và canh chữ theo quãng lặng của giọng học từ xưởng kênh Bi (cùng chủ). Hình, nhạc, tiếng, chữ, giọng đều của kho Bông.
