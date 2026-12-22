# -*- coding: utf-8 -*-
import sys, pathlib
OUT = pathlib.Path(sys.argv[1]); dur = sys.argv[2]
ch = (OUT/'chapters.txt').read_text(encoding='utf-8').strip()
title = "Giải chi tiết đề Tiếng Anh tốt nghiệp THPT 2025 mã đề 1101 | Phần 1: câu 1-18"
yt = f"""Giải chi tiết đề thi Tiếng Anh tốt nghiệp THPT 2025 mã đề 1101, phần 1 từ câu 1 đến câu 18.

Mỗi câu đều có đọc đề, dịch nghĩa, phân tích từng đáp án, mẹo làm nhanh và từ vựng cần nhớ.

Phần này gồm bài điền câu vào đoạn văn (câu 1-5), bài đọc hiểu project farming (câu 6-13) và các câu sắp xếp (câu 14-18).

Câu khó được đánh dấu sao để bạn biết chỗ nào cần dừng lại.

Phần 2 giải tiếp câu 19 đến câu 40 và sẽ có trên kênh Tiếng Anh Không Khó.

Bạn nên tự làm đề trước, rồi mới xem lời giải để đối chiếu.

MỤC LỤC
{ch}

NGUỒN
- Đề thi chính thức Kỳ thi tốt nghiệp THPT 2025, môn Tiếng Anh, mã đề 1101, Bộ Giáo dục và Đào tạo (thi ngày 27/6/2025).
- Phiên âm: Cambridge Dictionary, https://dictionary.cambridge.org
- Đáp án và lời giải do kênh tự giải, đối chiếu thêm với gợi ý đáp án của giáo viên Tuyensinh247 đăng trên Znews ngày 27/6/2025.

🌐 Website học tiếng Anh Lucy Tutor: https://lucytutor.online

#giaidetienganh #tienganhthpt2025 #made1101"""
tags = "giải đề tiếng anh tốt nghiệp thpt 2025, giải chi tiết đề tiếng anh thpt 2025, đề tiếng anh thpt 2025 mã đề 1101, mã đề 1101, đáp án tiếng anh thpt 2025, giải đề thi tốt nghiệp thpt 2025 môn tiếng anh, đề thi tiếng anh tốt nghiệp thpt 2025, luyện thi tiếng anh thpt, ôn thi tốt nghiệp tiếng anh, tiếng anh không khó"
tt = """Giải chi tiết đề Tiếng Anh tốt nghiệp THPT 2025 mã đề 1101, phần 1 câu 1-18.

Có dịch nghĩa, phân tích từng đáp án, mẹo làm nhanh và từ vựng cần nhớ.

Phần 2 câu 19-40 sẽ có trên kênh Tiếng Anh Không Khó.

#tienganhthpt2025 #giaidetienganh #made1101 #thithptquocgia #hoctienganh #tienganhkhongkho"""
fb = """Giải chi tiết đề Tiếng Anh tốt nghiệp THPT 2025, mã đề 1101, phần 1 (câu 1-18).

Bạn sẽ có dịch nghĩa, phân tích từng đáp án, mẹo làm nhanh và danh sách từ vựng cần nhớ cho mỗi câu.

Nên tự làm đề trước rồi mới xem lời giải để biết mình sai ở đâu.

Phần 2 giải tiếp câu 19-40, xem trọn bộ trên kênh Tiếng Anh Không Khó.

Bạn đang ôn thi tốt nghiệp thì lưu lại để xem dần nhé.

#tienganhthpt2025 #giaidetienganh #made1101 #thitotnghiepthpt #tienganhkhongkho"""
txt = f"===== YOUTUBE =====\nTiêu đề:\n{title}\n\nMô tả:\n{yt}\n\nTags:\n{tags}\n\n===== TIKTOK =====\nCaption:\n{tt}\n\n===== FACEBOOK =====\nCaption:\n{fb}\n"
(OUT/'seo_3_nen_tang.txt').write_text(txt, encoding='utf-8'); print(len(title), 'chars title')
