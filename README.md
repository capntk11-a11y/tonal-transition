# tonal-transition

Skill cho Claude: nối nhạc bằng tonal SFX.

## Cài
    git clone https://github.com/capntk11-a11y/tonal-transition ~/.claude/skills/tonal-transition

## Nghe thử một chỗ nối
Cần `ffmpeg`, Python 3 và `numpy`.

    python3 scripts/noi.py --cu a.mp3 --moi b.mp3 --ra 62.4 --vao 15.0 \
      --drone d.wav --riser r.wav --hit h.wav -o thu.wav

`--ra` là giây của cú kết trong bài cũ, `--vao` là giây của phách 1 trong bài mới.

## Đóng góp
Mỗi người một nhánh, mở pull request. Thêm kinh nghiệm vào `NHAT-KY.md`.
Không đưa file nhạc hay SFX lên repo (bản quyền).
