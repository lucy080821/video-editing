# -*- coding: utf-8 -*-
"""python3 post.py OUT part  -> OUT/chapters.txt, subtitles.srt, thumb.jpg, seo_3_nen_tang.txt (video không ghép intro kênh theo yêu cầu 22/12)"""
import json, re, sys, pathlib, subprocess
OUT = pathlib.Path(sys.argv[1]); part = sys.argv[2]
S = json.load(open(OUT/'states.json'))['scenes']; al = json.load(open(OUT/'alignment.json')); ST = al['st']
sc = json.load(open(sys.argv[3], encoding='utf-8'))['scenes']
starts = []; p = 0
for s in S: starts.append(p); p += len(' '.join(g['vo'] for g in sc[len(starts)-1]['segs'])) + 1
T = lambda ci: ST[min(ci, len(ST)-1)]
CUT = T(starts[1]) if S[0]['id'] in ('open', 'open2') else 0.0  # bỏ cảnh mở đầu theo yêu cầu 22/12
open(OUT/'cut.txt','w').write(f'{CUT:.3f}')
fmt = lambda t: f"{int(t//60)}:{int(t%60):02d}"
def srt(t): h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h:02d}:{m:02d}:{int(s):02d},{int(s%1*1000):03d}"
# chapters
ch = []; seen = set()
for i, s in enumerate(S):
    m = re.match(r'q(\d+)a$', s['id'])
    if s['id'] in ('open', 'open2'): continue
    elif s['id'] == 'pass1': ch.append((T(starts[i]), 'Bài đọc 6–13: project farming (tóm tắt 4 đoạn)'))
    elif m: ch.append((T(starts[i]), f"Câu {m.group(1)}"))
    elif s['id'] == 'end': ch.append((T(starts[i]), 'Kết phần 1 và hẹn phần 2' if part == '1' else 'Kết video'))
    elif s['id'] == 'pass2': ch.append((T(starts[i]), 'Bài đọc 19–28: greenwashing (tóm tắt)'))
    elif s['id'] == 'tips3': ch.append((T(starts[i]), 'Phần thưởng: mẹo 3 dạng bài'))
    elif s['id'] == 'tab0': ch.append((T(starts[i]), 'Phần thưởng: bảng 40 từ cần nhớ'))
    elif s['id'] == 'plan': ch.append((T(starts[i]), 'Phần thưởng: chiến lược 50 phút'))
# merge Q labels with type
Q = json.load(open('questions.json', encoding='utf-8'))['q']; TY = {'cloze-passage':'điền đoạn văn','arrange':'sắp xếp','reading':'đọc hiểu','reading-vocab':'từ vựng','reading-ref':'đại từ','reading-paraphrase':'diễn đạt lại','reading-detail':'chi tiết','reading-locate':'tìm đoạn','reading-summary':'tóm tắt','reading-inference':'suy luận','insert-sentence':'chèn câu','cloze-ad':'điền thông báo','cloze-leaflet':'điền tờ rơi'}
ch = [(max(t - CUT, 0), l) for t, l in ch]
ch = [(t, re.sub(r'^Câu (\d+)$', lambda m: f"Câu {m.group(1)} ({TY[Q[m.group(1)]['type']]}){' ★' if Q[m.group(1)]['star'] else ''}", l)) for t, l in ch]
open(OUT/'chapters.txt','w').write('\n'.join(f"{fmt(t)} {l}" for t, l in ch)+'\n')
# subtitles: per seg, split into sentences
cues = []
for i, s in enumerate(sc):
    if i == 0 and CUT: continue
    vo = ' '.join(g['vo'] for g in s['segs']); base = starts[i]
    for m in re.finditer(r'[^.!?:]+[.!?:]?', vo):
        txt = m.group(0).strip()
        if not txt: continue
        a = T(base + m.start()) - CUT; b = T(base + m.end() - 1) + 0.25 - CUT
        words = txt.split(); lines = []; cur = ''
        for w in words:
            if len(cur) + len(w) + 1 > 46: lines.append(cur); cur = w
            else: cur = (cur + ' ' + w).strip()
        lines.append(cur)
        for k in range(0, len(lines), 2):
            n = (len(lines) + 1) // 2; part = lines[k:k+2]; frac = k // 2
            cues.append((a + (b - a) * frac / n, a + (b - a) * (frac + 1) / n, '\n'.join(part)))
cues=[(a,min(b,cues[i+1][0]-0.02) if i+1<len(cues) and cues[i+1][0]>a else b,t) for i,(a,b,t) in enumerate(cues)]
open(OUT/'subtitles.srt','w',encoding='utf-8').write('\n'.join(f"{i+1}\n{srt(a)} --> {srt(b)}\n{t}\n" for i, (a, b, t) in enumerate(cues)))
print('chapters', len(ch), 'cues', len(cues))
