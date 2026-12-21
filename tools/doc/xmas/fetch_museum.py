"""Ảnh tư liệu từ kho mở (CC0/PD): Art Institute of Chicago (IIIF) và The Met Open Access. python3 fetch_museum.py"""
import requests, json, pathlib
from PIL import Image
H = {'User-Agent': 'paper-collage-video-research/1.0'}
SPEC = {'aurelian': ('aic', 5714), 'bible': ('aic', 91678), 'tree1848': ('aic', 158356), 'nativity': ('aic', 16205),
        'nicholas': ('met', 632895), 'nast': ('met', 427502), 'cole_card': ('met', 835010), 'dickens': ('met', 286063), 'cromwell': ('met', 359624)}
out = pathlib.Path('assets'); (out / 'raw').mkdir(exist_ok=True)
cred = json.load(open(out / 'credits.json'))
for key, (src, oid) in SPEC.items():
    if key in cred and (out / 'raw' / f'{key}.jpg').exists(): continue
    if src == 'aic':
        o = requests.get(f'https://api.artic.edu/api/v1/artworks/{oid}', params={'fields': 'id,title,artist_title,date_display,image_id,is_public_domain'}, headers=H, timeout=60).json()['data']
        assert o['is_public_domain'], key
        url = f"https://www.artic.edu/iiif/2/{o['image_id']}/full/843,/0/default.jpg"
        meta = {'title': o['title'], 'artist': o['artist_title'] or '', 'license': 'CC0 (Art Institute of Chicago)', 'page': f'https://www.artic.edu/artworks/{oid}'}
    else:
        o = requests.get(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}', headers=H, timeout=60).json()
        assert o['isPublicDomain'], key
        url = o['primaryImage']
        meta = {'title': o['title'], 'artist': o.get('artistDisplayName') or '', 'license': 'CC0 (The Met Open Access)', 'page': o['objectURL']}
    b = requests.get(url, headers=H, timeout=120); b.raise_for_status()
    p = out / 'raw' / f'{key}.jpg'; p.write_bytes(b.content)
    im = Image.open(p).convert('RGB'); im.thumbnail((1400, 1400)); im.save(p, quality=92)
    cred[key] = meta; json.dump(cred, open(out / 'credits.json', 'w'), ensure_ascii=False, indent=1); print(key, '|', meta['title'][:50], '|', im.size)
