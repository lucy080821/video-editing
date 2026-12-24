# -*- coding: utf-8 -*-
import json, sys, pathlib, re
out = pathlib.Path(sys.argv[1]); Q = json.load(open('questions.json', encoding='utf-8'))['q']; IPA = json.load(open('ipa.json'))
src = open('gen_part.py', encoding='utf-8').read(); WORDS = eval(re.search(r"WORDS = (\[.*?\])\n", src).group(1))
V = {}
for qq in Q.values():
    for w, pos, vi, ex in qq['vocab']: V.setdefault(w.lower(), (w, pos, vi, ex))
rows = ''
for i, w in enumerate(WORDS, 1):
    w0, pos, vi, ex = V[w]; ip = IPA.get(w0.lower()); ip = f"/{ip}/" if ip else ''
    rows += f"<tr><td>{i}</td><td><b>{w0}</b></td><td>{ip}</td><td>{pos}</td><td>{vi}</td><td class=e>{'' if ex=='...' else ex}</td></tr>"
html = f"""<!doctype html><meta charset=utf-8><style>body{{font:14px 'Be Vietnam Pro',Arial,sans-serif;margin:30px}}h1{{color:#c0392b;font-size:22px}}table{{border-collapse:collapse;width:100%}}td,th{{border-bottom:1px solid #ddd;padding:5px 6px;text-align:left}}.e{{color:#666;font-size:12px}}.box{{background:#fff2cc;border:2px dashed #e59a00;padding:10px 14px;margin-top:16px;border-radius:8px}}</style>
<h1>Tiếng Anh Không Khó · Đề tốt nghiệp THPT 2025, mã đề 1101: bảng 40 từ cần nhớ</h1>
<table><tr><th>#</th><th>Từ</th><th>Phiên âm (UK)</th><th>Loại</th><th>Nghĩa</th><th>Ví dụ</th></tr>{rows}</table>
<div class=box><b>Chiến lược 50 phút (gợi ý của kênh):</b> câu 1–5: 5 phút · câu 6–13: 9 phút · câu 14–18: 6 phút · câu 19–28: 12 phút · câu 29–40: 9 phút · soát lại: 9 phút. Gặp câu khó thì đánh dấu, làm câu khác trước rồi quay lại.</div>
<p class=e>Nguồn: đề thi chính thức Kỳ thi tốt nghiệp THPT 2025, môn Tiếng Anh, mã đề 1101, Bộ GD&ĐT. Phiên âm: Cambridge Dictionary. Website: https://lucytutor.online</p>"""
(out/'bang-40-tu-de-1101.html').write_text(html, encoding='utf-8')
