# Tiếng Anh Không Khó · quy trình tạo video

Quy tắc của anh Tuấn, chốt ngày 26/11/2026.

## Nơi tạo và gửi video

- Mọi video dài và reel đều được tạo trong phiên chat "Tổng hợp video dài và ngắn", rồi **gửi thẳng vào phiên này** bằng SendUserFile. Gửi đủ các file: video, thumbnail, phụ đề, `seo_3_nen_tang.txt`.
- **Không dùng trang duyệt bài nữa** (anh Tuấn chốt 26/11/2026). Không tải file lên đó, không ghi dữ liệu vào đó.
- Hai lịch tự động cũ ("Video dài Tiếng Anh Không Khó", "Reel vệ tinh") đã tắt. Chúng chưa bị xóa.

## Lịch làm video (đổi ngày 18/12/2026, áp dụng từ tuần 21/12/2026)

Cả hai lịch đều chạy ngay trong phiên này.

- **Hướng nội dung video dài:** chỉ một hướng "nguồn gốc từ và lịch sử tiếng Anh" (dạng tài liệu Vox cắt dán giấy, người đi làm mất gốc, không phần thưởng), câu kết dạng "Học Tiếng Anh Không Khó, Chỉ Cần Nhớ Chuyện Sau …". Chạy thử 4 tuần rồi xem số view và thời gian xem trung bình để quyết định mở rộng hay đổi.
- **3 video dài mỗi tuần, đăng thứ 3, thứ 5, thứ 7.** Làm vào 21h tối hôm trước (thứ 2, thứ 4, thứ 6). Mỗi video có từ khóa chính lấy từ gợi ý tìm kiếm thật, tiêu đề, dàn ý.
- **1 reel mỗi ngày, thứ 2 đến thứ 7, chủ nhật nghỉ.** Làm lúc 21h tối hôm trước (chủ nhật đến thứ 6). Mỗi reel lấy một ý nhỏ từ video dài gần nhất (cùng hướng nguồn gốc từ) và dẫn người xem sang video đó trên kênh Tiếng Anh Không Khó.
- **Sáng thứ 6 (khoảng 7h45):** đề xuất kế hoạch tuần sau (3 chủ đề video dài và hook cho 6 reel, kèm từ khóa lấy từ gợi ý tìm kiếm thật) và **gửi email** qua Gmail tới tahoanganhtuan1996@gmail.com, tiêu đề "[Duyệt kế hoạch tuần] Tuần DD/MM/YYYY". Ghi đề xuất và threadId vào `data/proposals/<ngày thứ 2 của tuần>.json`.
- **Anh Tuấn chốt** bằng cách trả lời email (ví dụ "chốt 1 và 3, sửa …") hoặc nhắn trong phiên này, trước giờ làm của từng video. Thứ tự chọn chủ đề cho mỗi video:
  1. Mục `approved` trong `data/plan.json`.
  2. Email trả lời của anh Tuấn trong thread đề xuất.
  3. Tin nhắn chốt trong phiên này.
  4. Nếu chưa chốt thì làm chủ đề đề xuất đầu tiên của ngày đó và nói rõ điều đó.
- **Không làm trùng:** nếu `data/catalog.json` đã có video hoặc reel cùng loại cho ngày đăng đó thì không làm thêm, chỉ báo lại cho anh Tuấn.
- Tuần 21/12/2026: video 24/12 (Giáng sinh) đã làm sớm từ 18/12, nên chỉ còn làm video 22/12 và 26/12.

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

## Quy tắc logo (anh Tuấn chốt 18/12/2026)

- Mọi video dài có logo kênh (`assets/logo.png`) nhỏ ở góc phải bên trên suốt video để nhận diện.
- Ở phần chốt (cảnh cuối) logo hiện to ngay giữa màn hình, thay cho logo góc.
- Đã làm trong `tools/doc/collage/stage_collage.html`. Các bộ dựng khác (`stage.html`, `stage_cb.html`, `stage_story.html`) cần thêm tương tự khi dùng.

## Các quy tắc cũ vẫn giữ

- Giọng đọc và model cố định: voice `ueSxRO0nLF1bj93J2hVt`, model `eleven_v3`. Khóa API nằm trong biến môi trường `EL_KEY` và `PX_KEY`; không in giá trị ra.
- Video dài phải ghép intro kênh 13 giây.
- Tên file chuẩn SEO: không dấu, nối bằng gạch ngang.
- Không dùng tên "Lan".
- Video dài có phần thưởng ở cuối.
- Mọi dữ kiện đều phải được nghiên cứu, có factCheck và dẫn nguồn (trên hình và trong mô tả).
- Có SFX ở mọi chuyển cảnh.
- Không tự đăng lên bất kỳ nền tảng nào.
