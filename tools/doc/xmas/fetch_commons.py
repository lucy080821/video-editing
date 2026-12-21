"""Resolve Wikimedia Commons files (exact title or search), keep only free licences, download 1400px thumbs.
python3 fetch_commons.py images.json OUTDIR   -> OUTDIR/raw/<key>.jpg + OUTDIR/credits.json
images.json: {"key": "File:Exact title.jpg" | "search:terms", ...}
"""
import json, sys, pathlib, re, requests, time
spec = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); (out / 'raw').mkdir(parents=True, exist_ok=True)
S = requests.Session(); S.headers['User-Agent'] = 'paper-collage-video-research/1.0'
API = 'https://commons.wikimedia.org/w/api.php'
FREE = re.compile(r'public domain|^pd|cc0|cc[- ]by|cc[- ]by-sa', re.I)
cred_path = out / 'credits.json'
credits = json.load(open(cred_path)) if cred_path.exists() else {}

def getj(params):
    for k in range(8):
        r = S.get(API, params=params, timeout=60)
        if r.ok and r.text.startswith('{'):
            j = r.json()
            if 'error' not in j: return j
            print('  busy', j['error'].get('code')); time.sleep(20 * (k + 1)); continue
        print('  retry', r.status_code, r.text[:80].replace('\n',' ')); time.sleep(5 * (k + 1))
    return {}

def info(titles):
    r = getj({'action': 'query', 'format': 'json', 'prop': 'imageinfo', 'titles': '|'.join(titles), 'iiprop': 'url|extmetadata|size|mime', 'iiurlwidth': 1280})
    res = []
    for p in r.get('query', {}).get('pages', {}).values():
        if 'imageinfo' not in p: continue
        ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
        g = lambda k: re.sub('<[^>]+>', '', m.get(k, {}).get('value', '')).strip()
        res.append({'title': p['title'], 'thumb': ii.get('thumburl') or ii['url'], 'page': ii.get('descriptionurl'), 'license': g('LicenseShortName'), 'artist': g('Artist')[:120], 'mime': ii.get('mime'), 'w': ii.get('width')})
    return res

for key, q in spec.items():
    if key in credits and (out / 'raw' / f'{key}.jpg').exists(): continue
    if q.startswith('search:'):
        r = {}
        for n in range(5):
            try:
                rr = S.get(API, params={'action': 'query', 'format': 'json', 'list': 'search', 'srnamespace': 6, 'srlimit': 12, 'srsearch': q[7:]}, timeout=60).json()
            except Exception as e: rr = {}
            if rr.get('query', {}).get('search'): r = rr; break
            time.sleep(15)
        cands = [x['title'] for x in r.get('query', {}).get('search', [])]
        cands = [c for c in cands if re.search(r'\.(jpe?g|png|tiff?|gif)$', c, re.I)]
    else:
        cands = [q]
    hit = None
    for c in info(cands[:12]) if cands else []:
        if FREE.search(c['license'] or '') and c['mime'] in ('image/jpeg', 'image/png', 'image/tiff', 'image/gif'):
            hit = c; break
    if not hit: print('NO FREE IMAGE', key, q, cands[:3]); continue
    for k in range(5):
        b = S.get('https://commons.wikimedia.org/w/thumb.php', params={'f': hit['title'][5:], 'w': 1280}, timeout=120)
        if b.ok: break
        time.sleep(6 * (k + 1))
    if not b.ok: print('download fail', key, b.status_code); continue
    p = out / 'raw' / f'{key}.jpg'; p.write_bytes(b.content)
    credits[key] = hit; print(key, '|', hit['title'], '|', hit['license'])
    json.dump(credits, open(cred_path, 'w'), ensure_ascii=False, indent=1)
    time.sleep(8)
json.dump(credits, open(cred_path, 'w'), ensure_ascii=False, indent=1)
