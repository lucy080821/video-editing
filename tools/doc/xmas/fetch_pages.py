"""Lấy ảnh chính của bài Wikipedia, kiểm giấy phép trên Commons, tải qua thumb.php. python3 fetch_pages.py"""
import requests, json, re, time, pathlib, sys
S = requests.Session(); S.headers['User-Agent'] = 'paper-collage-video-research/1.0'
C = 'https://commons.wikimedia.org/w/api.php'; E = 'https://en.wikipedia.org/w/api.php'
FREE = re.compile(r'public domain|^pd|cc0|cc[- ]by|cc[- ]by-sa', re.I)
PAGES = json.load(open('pages.json'))
out = pathlib.Path('assets'); (out / 'raw').mkdir(exist_ok=True)
cred = json.load(open(out / 'credits.json'))
def get(url, params, tries=6):
    for k in range(tries):
        try:
            r = S.get(url, params=params, timeout=60)
            if r.ok and r.text.startswith('{'):
                j = r.json()
                if 'error' not in j: return j
        except Exception: pass
        time.sleep(10 * (k + 1))
    return {}
def lic(title):
    j = get(C, {'action': 'query', 'format': 'json', 'prop': 'imageinfo', 'titles': title, 'iiprop': 'extmetadata|mime|url'})
    for p in j.get('query', {}).get('pages', {}).values():
        if 'imageinfo' not in p: return None
        ii = p['imageinfo'][0]; m = ii.get('extmetadata', {}); g = lambda k: re.sub('<[^>]+>', '', m.get(k, {}).get('value', '')).strip()
        if FREE.search(g('LicenseShortName') or '') and ii.get('mime') in ('image/jpeg', 'image/png'):
            return {'title': title, 'license': g('LicenseShortName'), 'artist': g('Artist')[:120], 'page': 'https://commons.wikimedia.org/wiki/' + title.replace(' ', '_')}
    return None
for key, page in PAGES.items():
    if key in cred and (out / 'raw' / f'{key}.jpg').exists(): continue
    j = get(E, {'action': 'query', 'format': 'json', 'prop': 'images', 'titles': page, 'imlimit': 40})
    files = []
    for p in j.get('query', {}).get('pages', {}).values():
        files = [x['title'] for x in p.get('images', []) if re.search(r'\.(jpe?g|png)$', x['title'], re.I) and not re.search(r'icon|logo|commons-|flag|symbol|wiki|button|edit|portal|question|folder|ambox|padlock', x['title'], re.I)]
    hit = None
    for f in files[:14]:
        h = lic(f)
        if h: hit = h; break
        time.sleep(1)
    if not hit: print('NONE', key, page, files[:3]); continue
    for k in range(6):
        b = S.get('https://commons.wikimedia.org/w/thumb.php', params={'f': hit['title'][5:], 'w': 1280}, timeout=120)
        if b.ok and b.content[:2] in (b'\xff\xd8', b'\x89P'): break
        time.sleep(8 * (k + 1))
    else: print('dl fail', key); continue
    (out / 'raw' / f'{key}.jpg').write_bytes(b.content)
    # chuyển png -> jpg
    from PIL import Image
    Image.open(out / 'raw' / f'{key}.jpg').convert('RGB').save(out / 'raw' / f'{key}.jpg', quality=92)
    cred[key] = hit; json.dump(cred, open(out / 'credits.json', 'w'), ensure_ascii=False, indent=1)
    print(key, '|', hit['title'], '|', hit['license']); time.sleep(3)
