# -*- coding: utf-8 -*-
import sys, pathlib
OUT = pathlib.Path(sys.argv[1]); dur = sys.argv[2]
ch = (OUT/'chapters.txt').read_text(encoding='utf-8').strip()
title = "Giải chi tiết đề Tiếng Anh tốt nghiệp THPT 2025 mã đề 1101 | Phần 2: câu 19-40"
yt = f"""Giải chi tiết đề thi Tiếng Anh tốt nghiệp THPT 2025 mã đề 1101, phần 2 từ câu 19 đến câu 40.

Mỗi câu đều có đọc đề, dịch nghĩa, phân tích từng đáp án, mẹo làm nhanh và từ vựng cần nhớ.

Phần này gồm bài đọc hiểu greenwashing (câu 19-28, có câu chèn câu và tóm tắt bài), điền thông báo triển lãm (câu 29-34) và điền tờ rơi sống năng động (câu 35-40).

Cuối video có phần thưởng: mẹo cho ba dạng bài hay sai, bảng 40 từ cần nhớ và chiến lược chia 50 phút làm bài.

Bạn nên tự làm đề trước, rồi mới xem lời giải để đối chiếu.

Phần 1 giải câu 1 đến câu 18, xem trên kênh Tiếng Anh Không Khó.

MỤC LỤC
{ch}

NGUỒN
- Đề thi chính thức Kỳ thi tốt nghiệp THPT 2025, môn Tiếng Anh, mã đề 1101, Bộ Giáo dục và Đào tạo (thi ngày 27/6/2025).
- Bài đọc 19-28 trích từ greenpeace.org.uk, thông báo 29-34 trích từ english.vov.vn, tờ rơi 35-40 trích từ nhs.uk (theo ghi chú "Adapted from" trong đề).
- Phiên âm: Cambridge Dictionary, https://dictionary.cambridge.org
- Đáp án và lời giải do kênh tự giải, đối chiếu thêm với gợi ý đáp án của giáo viên Tuyensinh247 đăng trên Znews ngày 27/6/2025.

🌐 Website học tiếng Anh Lucy Tutor: https://lucytutor.online

#giaidetienganh #tienganhthpt2025 #made1101"""
tags = "giải đề tiếng anh tốt nghiệp thpt 2025, giải chi tiết đề tiếng anh thpt 2025, đề tiếng anh thpt 2025 mã đề 1101, mã đề 1101, đáp án tiếng anh thpt 2025, giải đề thi tốt nghiệp thpt 2025 môn tiếng anh, đề thi tiếng anh tốt nghiệp thpt 2025, luyện thi tiếng anh thpt, ôn thi tốt nghiệp tiếng anh, tiếng anh không khó"
tt = """Giải chi tiết đề Tiếng Anh tốt nghiệp THPT 2025 mã đề 1101, phần 2 câu 19-40.

Có dịch nghĩa, phân tích từng đáp án, mẹo làm nhanh và bảng 40 từ cần nhớ.

Phần 1 câu 1-18 xem trên kênh Tiếng Anh Không Khó.

#tienganhthpt2025 #giaidetienganh #made1101 #thithptquocgia #hoctienganh #tienganhkhongkho"""
fb = """Giải chi tiết đề Tiếng Anh tốt nghiệp THPT 2025, mã đề 1101, phần 2 (câu 19-40).

Bạn sẽ có dịch nghĩa, phân tích từng đáp án, mẹo làm nhanh, bảng 40 từ cần nhớ và chiến lược chia 50 phút làm bài.

Nên tự làm đề trước rồi mới xem lời giải để biết mình sai ở đâu.

Phần 1 giải câu 1-18, xem trọn bộ trên kênh Tiếng Anh Không Khó.

Bạn đang ôn thi tốt nghiệp thì lưu lại để xem dần nhé.

#tienganhthpt2025 #giaidetienganh #made1101 #thitotnghiepthpt #tienganhkhongkho"""
txt = f"===== YOUTUBE =====\nTiêu đề:\n{title}\n\nMô tả:\n{yt}\n\nTags:\n{tags}\n\n===== TIKTOK =====\nCaption:\n{tt}\n\n===== FACEBOOK =====\nCaption:\n{fb}\n"
(OUT/'seo_3_nen_tang.txt').write_text(txt, encoding='utf-8'); print(len(title), 'chars title')
