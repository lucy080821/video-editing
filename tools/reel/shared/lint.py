"""python3 lint.py DIR... : kiểm kịch bản (reel_script.json) và SEO (seo_3_nen_tang.txt) theo quy tắc trong CLAUDE.md"""
import json, pathlib, re, sys
MAXC = 1000
bad = 0
def err(d, m):
    global bad; bad += 1; print(f'{d.name}: {m}')
for d in map(pathlib.Path, sys.argv[1:]):
    s = json.load(open(d / 'reel_script.json', encoding='utf-8')); sc = s['scenes']
    vo = ' '.join(x['vo'] for x in sc); n = len(vo)
    if not 930 <= n <= MAXC: err(d, f'lời đọc {n} ký tự, cần 930-{MAXC}')
    if not 8 <= len(sc) <= 12: err(d, f'{len(sc)} cảnh, cần 8-12')
    if sum(bool(x.get('pause_before')) for x in sc) != 2: err(d, 'cần đúng 2 cảnh có pause_before (sau câu đố giữa bài và sau câu luyện nói)')
    m = re.search(r'Học Tiếng Anh Không Khó, Chỉ Cần [^.!?]+[.!]$', vo)
    if not m: err(d, 'câu kết sai mẫu')
    if re.search(r'\bLan\b', json.dumps(s, ensure_ascii=False)): err(d, 'có tên Lan')
    if re.search(r'youtube|facebook|tiktok', vo, re.I): err(d, 'lời đọc nhắc nền tảng')
    if '—' in vo or '/' in vo: err(d, 'lời đọc có ký tự khó đọc (— hoặc /)')
    def walk(o, v, i):
        if isinstance(o, dict):
            for k, x in o.items():
                if (k == 'at' or k.endswith('_at')) and x not in v: err(d, f'cảnh {i}: mốc "{x}" không có trong lời đọc')
                walk(x, v, i)
        elif isinstance(o, list): [walk(x, v, i) for x in o]
    for i, x in enumerate(sc): walk({k: v for k, v in x.items() if k != 'vo'}, x['vo'], i)
    for k in ('id', 'date', 'keyword', 'slug', 'title', 'topic', 'covered', 'sources', 'visual'):
        if not s.get(k): err(d, f'thiếu trường {k}')
    if not re.fullmatch(r'[a-z0-9-]+', s.get('slug', '')): err(d, 'slug sai')
    p = d / 'seo_3_nen_tang.txt'
    if not p.exists(): err(d, 'thiếu SEO'); continue
    t = p.read_text(encoding='utf-8')
    parts = re.split(r'=+\n(YOUTUBE \(SHORTS\)|TIKTOK|FACEBOOK)\n=+\n', t)
    if parts[1::2] != ['YOUTUBE (SHORTS)', 'TIKTOK', 'FACEBOOK']: err(d, 'SEO sai khung 3 phần'); continue
    for name, body, ban in zip(parts[1::2], parts[2::2], ('tiktok|facebook', 'youtube|facebook|#shorts', 'youtube|tiktok|#shorts')):
        if re.search(ban, body, re.I): err(d, f'{name} nhắc nền tảng khác')
        if m and m.group(0).rstrip('.!') not in body: err(d, f'{name} thiếu câu kết')
        if s['keyword'].lower() not in body.lower(): err(d, f'{name} thiếu từ khóa chính')
        if 'HASHTAG:' not in body: err(d, f'{name} thiếu hashtag')
        prose = re.split(r'NGUỒN THAM KHẢO:|TAGS:|HASHTAG:', body)[0]
        if re.search(r'[^\n]\n[^\n]', prose): err(d, f'{name}: các câu phải cách nhau một dòng trống')
    yt = parts[2]
    tt = re.search(r'TIÊU ĐỀ:\s*\n+(.+)', yt)
    if not tt or len(tt.group(1)) > 100: err(d, 'tiêu đề thiếu hoặc quá 100 ký tự')
    elif s['keyword'].lower() not in tt.group(1).lower(): err(d, 'tiêu đề thiếu từ khóa')
    for k in ('MÔ TẢ:', 'NGUỒN THAM KHẢO:', 'TAGS:'):
        if k not in yt: err(d, f'YOUTUBE thiếu {k}')
print('LINT OK' if not bad else f'{bad} lỗi'); sys.exit(bool(bad))
