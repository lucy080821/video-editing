# Reel 2026-12-17-c · Vì sao tiếng Anh là ngôn ngữ quốc tế (Vox cắt dán giấy, quảng bá video 12/12)

Dùng bộ `tools/reel/2026-12-14` (stage, render, doc_media) với các thay đổi:
- `timeline.py` lấy kiểu chuyển cảnh từ trường `tr` của từng cảnh (để SFX khớp).
- Dùng mục `bars` (cột 380 triệu và 1,457 tỷ) và `stat` có sẵn trong stage.
- Ảnh: `images.json` (3 ảnh public domain), thông tin giấy phép trong `credits.json`.

Chạy: `python3 build_reel.py`, `python3 doc_media.py reel_script.json out`, `python3 timeline.py reel_script.json out`, `node render.js out 4`, `node thumb.js`.
