# Nhạc riêng của Bông: 122 bài

`NBG-061` đến `NBG-110` là bài chủ đề của 50 phim dài, thông số ở `bai_phim.py`. `NBG-111` đến `NBG-122` là 12 bài thêm cho mùa 2 (nhóm Nếu thì, và nhạc mở, hồi hộp, kết, chào để đổi luân phiên), thông số ở `bai_mua2.py`. Phần dưới viết cho 60 bài đầu.

Tự soạn, tự phối, tự tạo tiếng nhạc cụ bằng mã. Không dùng bài có sẵn, bản thu hay mẫu nhạc của ai, nên không vướng bản quyền nhạc.

- 001–030: 10 nhóm chủ đề, mỗi nhóm 3 bài (mở luật vui, rắc rối leo thang, cao trào).
- 031–050: theo đoạn phim (3 giây đầu, ví dụ hài, hồi hộp, rượt đuổi, buồn nhẹ, kết ấm, cú lật, lời chào).
- 051–060: nhạc hiệu Bông, nhạc kết, chuyển cảnh, ta đa, hụt rồi.

`nhac.json` ghi tên, chỗ dùng, độ dài. Bài 001–050 nối vòng được. Câu nhạc nhận diện của Bông nằm trong nhạc hiệu và bài mở của cả 10 nhóm.

```
python3 soan.py 12                  # làm lại bài 12 (thông số ở bai.py)
python3 soan.py nen 12 nen.wav      # bản nhẹ bỏ giai điệu, để dưới lời đọc
```

Trạng thái: máy đã đo âm lượng và độ khác nhau, **chưa có người nghe duyệt**.
