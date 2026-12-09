# Bộ dựng Vox cắt dán giấy (video 2026-12-12, "Lịch sử tiếng Anh")

Chạy trong `~/doc` (xem `tools/README.md` để khôi phục môi trường), thêm font:
`npm i @fontsource/ibm-plex-mono @fontsource/playfair-display @fontsource/patrick-hand @fontsource/be-vietnam-pro @fontsource/anton`.

1. `python3 build_script.py` → `doc_script.json` (cảnh `board`/`chapter`/`end`, mỗi món có `at` là cụm nguyên văn trong lời đọc).
2. `python3 fetch_commons.py images.json assets` → ảnh Wikimedia Commons (chỉ giữ PD/CC0/CC BY/CC BY-SA) + `assets/credits.json`.
3. `python3 make_paper.py` → sticker halftone viền trắng, nền giấy da/giấy báo, mặt nạ grunge. Sau đó tạo `fonts_collage.css` (gộp file CSS của fontsource, đổi tên family BV/PF/PM/PH/AN) và `grunge.css` (mặt nạ grunge dạng data URI, vì file:// chặn mask-image).
4. `python3 doc_media.py doc_script.json out` (giọng) + `python3 gen_extra.py` (nhạc trung cổ/đế quốc, SFX paper/pin/tape/string).
5. `python3 timeline_collage.py doc_script.json out` → timeline, phụ đề, mục lục, mix (SFX theo loại món, nhạc đổi theo chương).
6. `node render_collage.js out still t1,t2` để xem thử; `node render_collage.js out 4` để dựng (~60 phút cho 12 phút).
7. Ghép phần, ghép âm thanh, ghép intro theo `data/introrule.json`. Thumbnail: `thumb_collage.html`.
