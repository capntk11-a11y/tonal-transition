---
name: tonal-transition
description: Nối hai bài nhạc bằng tonal SFX (drone, riser, hit cùng tông) cho recap, after movie, phim cưới, quảng cáo. Dùng khi cần chuyển nhạc cho mượt, khi bị chê "chuyển nhạc chưa hay", "nghe hụt", hoặc khi phải chọn và đặt tonal SFX.
---

# Tonal transition

Trạng thái: **bản đầu, chưa mượt hẳn.** Đây là cách chủ skill dạy Claude dùng tonal
để chuyển nhạc (rút từ các project họ đã dựng); lần Claude áp dụng vẫn cần người nghe và sửa.

## Công thức
1. Drone CÙNG TÔNG trải nền qua chỗ nối.
2. Đuôi bài cũ còn ngân, ra bằng cú kết thật của bài.
3. Riser cùng tông, dài 2,5-4 giây.
4. Hụt rất ngắn.
5. **Đỉnh riser + hit + phách 1 bài mới trùng đúng MỘT điểm.**
6. Bài mới lẻn vào ngầm khoảng 1,2 giây trước điểm đó.

## Thứ tự làm
1. Chọn in/out trước, tonal sau. Dò cú kết bài cũ trong file, không cắt khi đang to.
   Bài mới vào ở đầu ô nhịp có cú nổ, không vào giữa câu.
2. Đo phách, hợp âm, đầu vòng của từng bài rồi mới tính mốc.
3. Chọn tông. Hai bài lệch tông thì drone, riser, hit lấy nốt chung (ví dụ Rê + La),
   tránh tiếng có quãng ba.
4. Đo đỉnh từng tiếng trước khi đặt: file trong cùng một kho có thể chênh tới 20 dB.
5. Nghe thử bằng `scripts/noi.py`, rồi mới đặt vào timeline.

## Mức tiếng
- Đo RMS mỗi 0,5 giây, từ 6 giây trước đến 3 giây sau chỗ nối.
- Đầu bài mới nhỏ hơn 12-15 dB là nghe hụt: lấy drone đỡ.
- Trước cú nổ cho dải trầm rút hẳn 1-2,5 giây.
- Cả lớp tonal đỉnh dưới -5 dBFS. Drone nằm dưới lời thì hạ thêm khoảng 12 dB.
- Lớp tonal cũng che lời: lời bị chìm thì đừng chỉ hạ nhạc.

## Lỗi đã gặp
- Ghép 3 bài khác tác giả rồi đỡ chỗ nối bằng tonal SFX là chưa đủ: chọn bài hợp chất
  phim trước, tonal không cứu được bài chọn sai.

## Tự cải thiện
Sau mỗi lần làm mà người dựng duyệt chỗ nối, ghi một mục vào [NHAT-KY.md](NHAT-KY.md):
tông hai bài, tiếng đã dùng, mốc, mức dB, vì sao được. Một điều lặp lại từ 2 lần trở lên
thì đưa vào phần trên. Chưa được duyệt thì không coi là thành công.
