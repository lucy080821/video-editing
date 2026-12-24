# Video dài kiểu Vox cắt giấy (1920×1080)

Thứ tự chạy, trong một thư mục làm việc đặt cạnh `node_modules`, `logo.png`, `sfx/`, `musicv/`:

1. `vo.py`: lời đọc và khoảng dừng. `voice2.py`: thu giọng (cần `v/chunks.json`, ban đầu là `[]`).
2. `px.py`, `st.py`: tải ảnh nền trong và làm miếng dán halftone vào `st/`.
3. `tl.py`: mốc thời gian và phụ đề (tốc độ giọng K=0.94, phải khớp `atempo` trong `mix.py`).
4. `canh1.js`, `canh2.js`: từng cảnh; `eng.js`: máy dựng.
5. `node render.js check`, `node render.js sheet 0,46`, `node gap.js` (tìm cảnh trống hoặc đứng hình).
6. `mix.py`, `node render.js render K 24` với K từ 0 đến 23, rồi ghép với intro 13 giây.
