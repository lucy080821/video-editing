# -*- coding: utf-8 -*-
"""python3 gen_part.py 1 18 part1.json  -> kịch bản (scenes/segs) cho câu 1..18 + mở đầu/kết"""
import json, re, sys
from exam_text import EX, ARR
Q = json.load(open('questions.json', encoding='utf-8'))['q']
IPA = json.load(open('ipa.json')) if __import__('os').path.exists('ipa.json') else {}
a, z, outp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
def plain(h): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h.replace('&nbsp;', ' '))).strip()
def vo_blank(t): return re.sub(r'\((\d)\)\s*_+', lambda m: f'chỗ trống số {m.group(1)}', plain(t)).replace('______', 'chỗ trống')
KIND = {'cloze-passage': 'Điền vào đoạn văn', 'arrange': 'Sắp xếp câu', 'reading': 'Đọc hiểu', 'reading-vocab': 'Đọc hiểu · từ vựng', 'reading-ref': 'Đọc hiểu · đại từ', 'reading-paraphrase': 'Đọc hiểu · diễn đạt lại', 'reading-detail': 'Đọc hiểu · chi tiết', 'reading-locate': 'Đọc hiểu · tìm đoạn'}
L = 'ABCD'
scenes = []
PROMISE = 'Phần 2 sẽ giải tiếp câu 19 đến câu 40 của đề này.'
if a == 1:
    scenes.append({'id': 'open', 'top2': 'Đề 1101 · Phần 1', 'segs': [
     {'vo': 'Chào bạn, mình là kênh Tiếng Anh Không Khó. Hôm nay mình giải chi tiết đề thi tiếng Anh tốt nghiệp THPT năm 2025, mã đề 1101.', 'blocks': [{'c': 'big', 'h': 'GIẢI CHI TIẾT<br>ĐỀ TIẾNG ANH THPT 2025'}, {'c': 'big2', 'h': 'MÃ ĐỀ 1101 · PHẦN 1: CÂU 1–18'}]},
     {'vo': 'Video này là phần một, giải từ câu một đến câu mười tám. ' + PROMISE + ' Bạn nhớ theo dõi kênh để không bỏ lỡ phần hai nhé.', 'blocks': [{'c': 'tip', 'h': '<b>Phần 1:</b> câu 1–18 (video này)<br><b>Phần 2:</b> câu 19–40 · sẽ có trên kênh Tiếng Anh Không Khó'}]},
     {'vo': 'Mỗi câu mình đọc đề, dịch nghĩa, phân tích từng đáp án, chỉ mẹo làm nhanh và ghi lại từ vựng cần nhớ. Câu nào khó sẽ có dấu sao. Bạn nên tự làm trước, rồi mới xem lời giải.', 'blocks': [{'c': 'note', 'h': '① Đọc đề + dịch &nbsp; ② Phân tích từng đáp án<br>③ Mẹo làm nhanh &nbsp; ④ Từ vựng cần nhớ &nbsp; <span class=star>★</span> = câu khó'}]},
     {'vo': 'Đề thi là đề chính thức của Bộ Giáo dục và Đào tạo, kỳ thi tốt nghiệp trung học phổ thông 2025, thi ngày hai mươi bảy tháng sáu. Đáp án do kênh tự giải và đối chiếu thêm, phiên âm lấy từ từ điển Cambridge.', 'blocks': [{'c': 'vi s', 'h': 'Nguồn: Đề thi chính thức, Bộ GD&ĐT, kỳ thi tốt nghiệp THPT 2025, môn Tiếng Anh, mã đề 1101. Phiên âm: Cambridge Dictionary.'}]}]})
def hdr(n, sub, star):
    return {'c': 'h', 'h': f"Câu {n}{' <span class=star>★</span>' if star else ''} <small>{sub}</small>"}
def optrow(i, t, st='', ex=''): return {'c': ('opt s ' + st).strip(), 'h': f"<span class='m'>{L[i]}.</span> {t}{ex}"}
def vocab_blocks(n):
    segs = []
    for w, pos, vi, ex in Q[str(n)]['vocab']:
        if not w or ex in ('', '...'): continue
        ip = IPA.get(w.lower()); ip = f"/{ip}/ " if ip else ''
        spoken = f"{w}: {vi}." + (f" Ví dụ: {ex}" if ex else '')
        segs.append({'vo': spoken, 'blocks': [{'c': '', 'h': f"<div class='voc'><span class='w'>{w}</span><span class='p'>{ip}{pos}</span><span class='d'>{vi}<small>{ex}</small></span></div>"}]})
    return segs
for n in range(a, z + 1):
    q = Q[str(n)]; kind = KIND.get(q['type'], 'Đọc hiểu'); top2 = f"Đề 1101 · Câu {n}"
    ans = L.index(q['ans'])
    if n in EX:
        e = EX[n]; segs = [{'vo': f"Câu {n}. {kind}." + (' Câu khó, có đánh dấu sao.' if q['star'] else ''), 'blocks': [hdr(n, kind, q['star'])]}]
        if e['stem']: segs.append({'vo': plain(e['stem']), 'blocks': [{'c': 'en s', 'h': e['stem']}]})
        segs.append({'vo': ('Đọc đoạn: ' if n <= 5 else 'Câu trong bài: ') + vo_blank(e['ctx']), 'blocks': [{'c': 'en xs', 'h': e['ctx']}]})
        segs.append({'vo': 'Nghĩa là: ' + q['vi'], 'blocks': [{'c': 'vi s', 'h': q['vi']}]})
        for i, o in enumerate(e['opts']): segs.append({'vo': f"{L[i]}, {o}.", 'blocks': [optrow(i, o)]})
        scenes.append({'id': f'q{n}a', 'top2': top2, 'segs': segs})
        # analysis, 2 options per page
        for pg in range(2):
            sg = []
            for i in (2 * pg, 2 * pg + 1):
                o = e['opts'][i]; t = L[i]
                if i == ans: vo = f"Đáp án {t} đúng. {q['why']}"; blk = [optrow(i, o, 'ok', ' ✔'), {'c': 'note s', 'h': q['why']}]
                else:
                    r = q['wrong'][t]; vo = f"Đáp án {t} sai. {r}"; blk = [optrow(i, o, 'no'), {'c': 'vi s', 'h': r}]
                sg.append({'vo': vo, 'blocks': blk})
            if pg == 0: sg.insert(0, {'vo': 'Phân tích từng đáp án.', 'blocks': [hdr(n, 'phân tích', q['star'])]})
            scenes.append({'id': f'q{n}b{pg}', 'top2': top2, 'segs': sg})
    else:
        e = ARR[n]; segs = [{'vo': f"Câu {n}. {kind}." + (' Câu khó, có đánh dấu sao.' if q['star'] else ''), 'blocks': [hdr(n, kind, q['star'])]}]
        for i, (it, g) in enumerate(zip(e['items'], e['gist'])): segs.append({'vo': f"Câu {'abcde'[i]}: {g}.", 'blocks': [{'c': 'en xs', 'h': f"<b class='k'>{'abcde'[i]}.</b> {it}"}]})
        scenes.append({'id': f'q{n}a', 'top2': top2, 'segs': segs})
        sg = [{'vo': 'Bốn phương án sắp xếp là: ' + '. '.join(f"{L[i]}, {o}" for i, o in enumerate(e['opts'])) + '.', 'blocks': [{'c': 'opt s', 'h': '  '.join(f"<b>{L[i]}.</b> {o.replace(', ', '–')}" for i, o in enumerate(e['opts']))}]}]
        sg.append({'vo': f"Thứ tự đúng là {e['order'].replace('→', ',')}. Chọn đáp án {q['ans']}.", 'blocks': [{'c': 'opt s ok', 'h': f"{e['order']} &nbsp; ✔ đáp án {q['ans']}"}]})
        sg.append({'vo': q['why'], 'blocks': [{'c': 'note s', 'h': q['why']}]})
        for t in L:
            if t != q['ans']: sg.append({'vo': f"Đáp án {t} sai. {q['wrong'][t]}", 'blocks': [{'c': 'vi s', 'h': f"<b>{t}</b> – {q['wrong'][t]}"}]})
        scenes.append({'id': f'q{n}b', 'top2': top2, 'segs': [{'vo': 'Phân tích.', 'blocks': [hdr(n, 'phân tích', q['star'])]}] + sg})
    sg = [{'vo': 'Mẹo làm nhanh.', 'blocks': [hdr(n, 'mẹo và từ vựng', False)]}, {'vo': q['tip'] + (' Ngữ pháp cần nhớ: ' + q['grammar'] if q['grammar'] else ''), 'blocks': [{'c': 'tip', 'h': '<b>Mẹo:</b> ' + q['tip'] + (f"<br><b>Ngữ pháp:</b> {q['grammar']}" if q['grammar'] else '')}]}]
    vs = vocab_blocks(n)
    if vs: sg.append({'vo': 'Từ vựng cần nhớ.', 'blocks': []}); sg += vs
    scenes.append({'id': f'q{n}c', 'top2': top2, 'segs': sg})
if a <= 6 <= z:
    i6 = next(i for i, s in enumerate(scenes) if s['id'] == 'q6a')
    scenes.insert(i6, {'id': 'pass1', 'top2': 'Đề 1101 · Bài đọc 6–13', 'segs': [
     {'vo': 'Từ câu sáu đến câu mười ba là một bài đọc về nông nghiệp dự án, tiếng Anh gọi là project farming. Trước khi làm, bạn nắm bốn đoạn.', 'blocks': [{'c': 'h', 'h': 'Bài đọc 6–13 <small>project farming</small>'}]},
     {'vo': 'Đoạn một: nông dân hợp tác làm dự án lớn, dùng GPS, cảm biến, máy bay không người lái và phân tích dữ liệu để ra quyết định nhanh hơn.', 'blocks': [{'c': 'en s', 'h': '<b class=k>Đoạn 1:</b> công nghệ giúp nông dân cộng tác và ra quyết định nhanh'}]},
     {'vo': 'Đoạn hai: GPS vẽ bản đồ ruộng, bẫy ảnh cảnh báo côn trùng, nên giảm hoá chất và tiết kiệm tiền.', 'blocks': [{'c': 'en s', 'h': '<b class=k>Đoạn 2:</b> GPS, bẫy ảnh, giảm hoá chất'}]},
     {'vo': 'Đoạn ba: công nghệ tưới tiêu thông minh, tiết kiệm nước và chi phí bơm.', 'blocks': [{'c': 'en s', 'h': '<b class=k>Đoạn 3:</b> tưới tiêu thông minh'}]},
     {'vo': 'Đoạn bốn: dấu vết số và blockchain theo dõi nông sản, phân tích dữ liệu để dự báo nhu cầu thị trường.', 'blocks': [{'c': 'en s', 'h': '<b class=k>Đoạn 4:</b> dữ liệu số, blockchain, dự báo thị trường'}]}]})
if z == 18:
    scenes.append({'id': 'end', 'top2': 'Đề 1101 · Hết phần 1', 'segs': [
     {'vo': 'Vậy là mình đã giải xong phần một, từ câu một đến câu mười tám. Nếu video hữu ích, bạn nhớ thích và đăng ký kênh.', 'blocks': [{'c': 'big', 'h': 'HẾT PHẦN 1'}, {'c': 'big2', 'h': 'Câu 1–18 · mã đề 1101'}]},
     {'vo': PROMISE + ' Hẹn bạn ở phần hai trên kênh Tiếng Anh Không Khó.', 'blocks': [{'c': 'tip', 'h': '<b>PHẦN 2</b> · giải chi tiết câu 19–40 (greenwashing, triển lãm, leaflet) · sắp có trên kênh'}]},
     ]})
    scenes.append({'id': 'endlogo', 'top2': 'Đề 1101 · Hết phần 1', 'segs': [{'vo': 'Học Tiếng Anh Không Khó, Chỉ Cần Đọc Trước Sau Rồi Mới Chọn!', 'blocks': [{'c': 'endC', 'h': '<img class=logoC style=height:380px;margin-top:90px src=logo.png><div class=big2 style=color:#c0392b;font-size:64px;margin-top:40px>Học Tiếng Anh Không Khó,<br>Chỉ Cần Đọc Trước Sau Rồi Mới Chọn!</div>'}]}]})
json.dump({'scenes': scenes}, open(outp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('scenes', len(scenes), 'chars', sum(len(g['vo']) + 1 for s in scenes for g in s['segs']))
