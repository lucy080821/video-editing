# Tiếng Anh Không Khó · quy trình tạo video

Quy tắc của anh Tuấn, chốt ngày 26/11/2026.

## Nơi tạo và gửi video

- Mọi video dài và reel đều được tạo trong phiên chat "Tổng hợp video dài và ngắn", rồi **gửi thẳng vào phiên này** bằng SendUserFile. Gửi đủ các file: video, thumbnail, phụ đề, `seo_3_nen_tang.txt`.
- **Không dùng trang duyệt bài nữa** (anh Tuấn chốt 26/11/2026). Không tải file lên đó, không ghi dữ liệu vào đó.
- Hai lịch tự động cũ ("Video dài Tiếng Anh Không Khó", "Reel vệ tinh") đã tắt. Chúng chưa bị xóa.

## Lịch làm video

Cả hai lịch đều chạy ngay trong phiên này.

- **21h tối Chủ nhật đến thứ 5:** làm 1 reel quảng bá cho video dài của thứ 7 gần nhất trước ngày đăng. Reel đăng vào ngày hôm sau, tức thứ 2 đến thứ 6.
- **Từ 16/12/2026 (anh Tuấn chốt): mỗi ngày làm 2 short**, không còn 1 reel/ngày. Hai short cùng ngày phải khác chủ đề, khác bộ hình, khác kiểu hook (theo quy tắc diversity và hook luân phiên trong `data/reelstyle.json`), cùng dài trên 60 giây. Ghi cả hai vào `data/catalog.json` (mục thứ hai thêm hậu tố `-2` vào id). Cả hai làm cùng lúc **21h tối** (Chủ nhật đến thứ 5) trong phiên này: short 1 là reel quảng bá video dài của thứ 7 gần nhất như trước, short 2 là chủ đề riêng khác short 1. **Short 2 luôn phải được nghiên cứu trước khi làm**: xu hướng hiện tại, từ khóa (lấy từ gợi ý tìm kiếm thật của YouTube/Google/TikTok) và độ hot của chủ đề; ghi lại kết quả nghiên cứu (nguồn, từ khóa chọn, lý do chọn) vào mục `catalog.json` của short đó và nói rõ trong tin nhắn gửi. Không chọn chủ đề theo cảm tính, không bịa số liệu độ hot, và vẫn không lặp nội dung trong file covered. Quy tắc "không làm trùng" tính theo từng short, không chặn short thứ hai trong ngày.
- **Sáng thứ 6 (khoảng 7h45):** đề xuất 3 chủ đề video dài (từ khóa lấy từ gợi ý tìm kiếm thật, tiêu đề, dàn ý, phần thưởng) và **gửi email** qua Gmail tới tahoanganhtuan1996@gmail.com, tiêu đề "[Duyệt chủ đề video dài] Thứ 7 ngày DD/MM/YYYY". Ghi đề xuất và threadId vào `data/proposals/<ngày thứ 7>.json`.
- **Anh Tuấn chốt chủ đề** bằng cách **trả lời email** đó (ví dụ "chốt 2" hoặc "chủ đề 1, sửa …"), hoặc nhắn trong phiên này, trước 21h tối thứ 6 cùng ngày.
- **21h tối thứ 6:** làm video dài để đăng thứ 7 hôm sau. Thứ tự chọn chủ đề:
  1. Mục `approved` trong `data/plan.json`.
  2. Email trả lời của anh Tuấn trong thread đề xuất.
  3. Tin nhắn chốt trong phiên này.
  4. Nếu chưa chốt thì làm chủ đề 1 và nói rõ điều đó.
- **Không làm trùng:** nếu `data/catalog.json` đã có video cùng loại cho ngày đăng đó thì không làm thêm, chỉ báo lại cho anh Tuấn.

## Dữ liệu (lưu trong repo này)

- `data/catalog.json`: danh sách video và reel đã làm (ngày, loại, chủ đề, từ khóa, tiêu đề, video mẹ, bộ hình). Dùng để tránh trùng và để biết video mẹ.
- `data/videos_covered.json`, `data/reels_covered.json`: nội dung chi tiết đã dạy. Video mới không được lặp lại các nội dung này.
- `data/plan.json`: kế hoạch đã duyệt. Nếu có mục `approved` cho ngày đăng thì làm đúng mục đó.
- `data/videostyle.json`, `data/reelstyle.json` (gồm mục diversity), `data/introrule.json`, `data/performance.json`: phong cách, intro và bài học từ kết quả thật.
- `assets/intro-13s.mp4`, `assets/logo.png`.
- Bộ công cụ dựng video nằm trong `tools/`, xem `tools/README.md`.
- **Sau mỗi video:** nối thêm một mục vào `data/catalog.json` và vào file covered tương ứng, đổi mục trong `data/plan.json` (nếu có) sang `done`, rồi commit và push lên nhánh `claude/determined-gauss-dry0g1`. Không commit file video.

## SEO bắt buộc cho mỗi video

1. Tiêu đề phải chứa từ khóa SEO chính, lấy từ gợi ý tìm kiếm của YouTube hoặc Google.
2. Mỗi video có mô tả chuẩn SEO riêng cho 3 nền tảng:
   - YouTube: tiêu đề, mô tả, tags.
   - TikTok: caption và hashtag.
   - Facebook: caption và hashtag.
3. Viết sao cho dễ copy: **mỗi câu là một đoạn riêng, cách nhau một dòng trống**, không để các câu dính liền nhau. Riêng các danh sách (mục lục có mốc thời gian, nguồn, khối liên kết) thì mỗi mục nằm trên một dòng.
4. Gửi kèm file `seo_3_nen_tang.txt`, đồng thời dán từng phần vào một khối code riêng trong tin nhắn trả lời để bấm copy.

## Quy tắc thêm (anh Tuấn chốt 1/12/2026, áp dụng từ 2/12/2026)

1. **Mô tả không nhắc tên nền tảng khác.**
   - Mô tả YouTube không được nhắc TikTok hay Facebook.
   - Caption TikTok không được nhắc YouTube hay Facebook.
   - Caption Facebook không được nhắc YouTube hay TikTok.
   - Khi nhắc video đầy đủ, ghi "trên kênh Tiếng Anh Không Khó".
   - Khối liên kết cuối mô tả YouTube của video dài chỉ giữ website: `🌐 Website học tiếng Anh Lucy Tutor: https://lucytutor.online`. Bỏ dòng Facebook và dòng TikTok.
2. **Câu kết của mọi video (reel và video dài) luôn là "Học Tiếng Anh Không Khó, Chỉ Cần …".**
   - Phần "…" là vài chữ ngắn gọn giúp nhớ bài. Ví dụ: "Học Tiếng Anh Không Khó, Chỉ Cần Sau decide là to V".
   - Câu này là câu đọc cuối cùng, và cũng hiện thành chữ lớn ở cảnh cuối.

## Các quy tắc cũ vẫn giữ

- Giọng đọc và model cố định: voice `ueSxRO0nLF1bj93J2hVt`, model `eleven_v3`. Khóa API nằm trong biến môi trường `EL_KEY` và `PX_KEY`; không in giá trị ra.
- Video dài phải ghép intro kênh 13 giây.
- Tên file chuẩn SEO: không dấu, nối bằng gạch ngang.
- Không dùng tên "Lan".
- Video dài có phần thưởng ở cuối.
- **Logo kênh (anh Tuấn chốt 22/12/2026):** mọi video dài luôn có 1 logo kênh nhỏ ở góc phải bên trên trong suốt video, và cảnh cuối có thêm logo kênh lớn ở giữa (phía trên câu kết). Nhãn nguồn trên hình phải đặt lệch trái để không đè logo góc.
- Mọi dữ kiện đều phải được nghiên cứu, có factCheck và dẫn nguồn (trên hình và trong mô tả).
- Có SFX ở mọi chuyển cảnh.
- Không tự đăng lên bất kỳ nền tảng nào.
