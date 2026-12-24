"""Đo nhu cầu tìm kiếm thật của từ khóa.
python3 kw.py suggest "cụm 1" "cụm 2"   -> gợi ý Google + YouTube (vi, VN)
python3 kw.py expand "cụm"              -> gợi ý khi thêm a..z sau cụm
python3 kw.py views "từ khóa"           -> lượt xem + tuổi các video YouTube đứng đầu
"""
import json, re, string, sys, time, requests
UA = {'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'vi'}

def suggest(q, yt):
    p = {'q': q, 'client': 'firefox', 'hl': 'vi', 'gl': 'vn'}
    if yt: p['ds'] = 'yt'
    for k in range(4):
        r = requests.get('https://suggestqueries.google.com/complete/search', params=p, headers=UA, timeout=20)
        if r.ok: return json.loads(r.content.decode(r.encoding or 'utf-8', 'replace'))[1]
        time.sleep(3 * (k + 1))
    sys.exit(f'suggest bị chặn: {r.status_code}')

def views(q):
    r = requests.get('https://www.youtube.com/results', params={'search_query': q, 'hl': 'vi', 'gl': 'VN'}, headers=UA, timeout=30); r.raise_for_status()
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', r.text, re.S)
    out = []
    def walk(o):
        if isinstance(o, dict):
            v = o.get('videoRenderer')
            if v: out.append((v.get('viewCountText', {}).get('simpleText', '?'), v.get('publishedTimeText', {}).get('simpleText', '?'), v['title']['runs'][0]['text'], v['videoId']))
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(json.loads(m.group(1)) if m else {})
    return out[:10]

if __name__ == '__main__':
    mode, args = sys.argv[1], sys.argv[2:]
    for a in args:
        print('##', a)
        if mode == 'views':
            for v in views(a): print('  ', ' | '.join(v))
        else:
            for q in [a] + ([f'{a} {c}' for c in string.ascii_lowercase] if mode == 'expand' else []):
                for yt in (0, 1): print('  ', 'YT' if yt else 'GG', q, '=>', '; '.join(suggest(q, yt)))
        time.sleep(.5)
