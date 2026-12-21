# Video 2026-12-24 · Nguồn gốc Giáng sinh (sổ tay du lịch cổ)

Dựa trên bộ `tools/doc/collage`. Chạy trong thư mục làm việc có `node_modules` (xem `tools/README.md`).

- `build_script.py` → `doc_script.json` (45 cảnh, ~10:28). Ảnh thiếu tự thành mẩu ghi chú.
- `fetch_pages.py` + `pages.json`: lấy ảnh chính của bài Wikipedia, kiểm giấy phép trên Commons, tải bằng `thumb.php`. Tìm kiếm Commons và `upload.wikimedia.org` thường bị 429 từ máy chủ này.
- `make_paper.py`: giấy kraft + trang sổ tay kẻ dòng, sticker halftone.
- `stage_collage.html`: góc dán ảnh, chữ "CHẶNG", "HẾT CHUYẾN ĐI".
- `timeline_collage.py`: không intro, mục lục bắt đầu từ 0:00, nhạc theo chặng.
- Chưa làm: tải đủ ảnh, dựng hình (`node render_collage.js out 4`), thumbnail (`thumb_xmas.html`), SEO 3 nền tảng.
