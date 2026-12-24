# Phong cách chuẩn của kênh: Vox cắt giấy (video dài và reel)

## Khôi phục môi trường

```bash
mkdir -p ~/doc && cp -r tools/doc/tamgiac ~/doc/tamgiac && cp -r tools/sfx ~/doc/sfx && cp -r tools/doc/tamgiac/nhac ~/doc/musicv && cp assets/logo.png ~/doc/logo.png
cd ~/doc && npm init -y && npm i @fontsource/anton @fontsource/be-vietnam-pro @fontsource/playfair-display @fontsource/noto-sans
mkdir -p ~/doc/tamgiac/out ~/doc/tamgiac/v ~/doc/tamgiac/raw && echo '[]' > ~/doc/tamgiac/v/chunks.json
```

Video mới: chép thư mục này sang tên khác, viết lại `vo.py`, `canh1.js`, `canh2.js` và bảng nhạc trong `mix.py`. Giữ nguyên phần chuyển động trong `eng.js`. Đổi chất giấy, màu, chữ theo nội dung (xem `CLAUDE.md`) thì sửa bản chép: bảng màu ở đầu `eng.js`, font trong `base.css`, vân giấy `st/giay.png`.

## Reel khổ dọc 1080×1920

- Thêm `DOC=1` trước lệnh, ví dụ `DOC=1 node render.js check`.
- Đặt nội dung trong khoảng y từ 260 đến 1350, tâm x = 540. Phụ đề nằm quanh y 1450.
- Tọa độ mẫu: `thu_doc.js` (chạy `node thu_doc.js`, xem `out/doc.jpg`).

## Quy trình

Thứ tự chạy, trong một thư mục làm việc đặt cạnh `node_modules`, `logo.png`, `sfx/`, `musicv/`:

1. `vo.py`: lời đọc và khoảng dừng. `voice2.py`: thu giọng (cần `v/chunks.json`, ban đầu là `[]`).
2. `st/`: miếng dán có sẵn. Cần đồ vật mới thì dùng `px.py` (tải ảnh nền trong) rồi `st.py` (làm halftone); không dùng ảnh có logo thương hiệu.
3. `tl.py`: mốc thời gian và phụ đề (tốc độ giọng K=0.94, phải khớp `atempo` trong `mix.py`).
4. `canh1.js`, `canh2.js`: từng cảnh; `eng.js`: máy dựng.
5. `node render.js check`, `node render.js sheet 0,46`, `node gap.js` (tìm cảnh trống hoặc đứng hình).
6. `mix.py`, `node render.js render K 24` với K từ 0 đến 23, rồi ghép các phần với `out/mix.wav` (`volume=5.6dB,alimiter=limit=0.82:level=false`, video crf 24, maxrate 2350k để file dưới 400 MB). Intro theo `data/introrule.json`.
