"""python3 pack.py REELS_DIR OUT.zip : mỗi reel 1 thư mục (video, thumbnail, phụ đề, SEO), kiểm từng file rồi nén. Dừng nếu có file hỏng."""
import csv, io, json, pathlib, subprocess, sys, zipfile
root, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
bad, rows, items = [], [], []
def probe(p, stream, ent):
    return subprocess.run(['ffprobe', '-v', 'error', '-select_streams', stream, '-show_entries', ent, '-of', 'csv=p=0', str(p)], capture_output=True, text=True).stdout.strip()
for d in sorted(root.glob('20*')):
    s = json.load(open(d / 'reel_script.json', encoding='utf-8')); o = d / 'out'; slug = s['slug']
    files = {f'{slug}.mp4': o / 'reel.mp4', f'{slug}-thumbnail.png': o / 'thumb.png', f'{slug}.srt': o / 'subtitles_nointro.srt', 'seo_3_nen_tang.txt': d / 'seo_3_nen_tang.txt'}
    miss = [str(p) for p in files.values() if not p.exists() or p.stat().st_size < 200]
    if miss: bad.append(f'{d.name} thiếu {miss}'); continue
    total = json.load(open(o / 'timeline.json'))['total']
    v, a, th = probe(o / 'reel.mp4', 'v:0', 'stream=width,height,duration'), probe(o / 'reel.mp4', 'a:0', 'stream=codec_name,duration'), probe(o / 'thumb.png', 'v:0', 'stream=width,height')
    if not v.startswith('1080,1920') or abs(float(v.split(',')[2]) - total) > .3: bad.append(f'{d.name} hình {v} cần {total}')
    if not a.startswith('aac') or abs(float(a.split(',')[1]) - total) > .3: bad.append(f'{d.name} tiếng {a} cần {total}')
    if total < 61: bad.append(f'{d.name} chỉ {total} giây, cần ít nhất 61')
    if th != '1080,1920': bad.append(f'{d.name} thumbnail {th}')
    items += [(f'{d.name}_{slug}/{n}', p) for n, p in files.items()]
    rows.append([s['date'], s['title'], s['keyword'], s.get('demand', ''), round(total, 1), f'{d.name}_{slug}'])
for k in (1, 2, 5):
    x = [r[k] for r in rows]; dup = {i for i in x if x.count(i) > 1}
    if dup: bad.append(f'trùng: {dup}')
if bad: print('\n'.join(bad)); sys.exit(1)
buf = io.StringIO(); w = csv.writer(buf); w.writerow(['Ngày đăng', 'Tiêu đề', 'Từ khóa chính', 'Bằng chứng nhu cầu tìm kiếm', 'Giây', 'Thư mục']); w.writerows(rows)
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_STORED) as z:
    z.writestr('00_lich_dang.csv', '\ufeff' + buf.getvalue())
    for n, p in items: z.write(p, n)
assert zipfile.ZipFile(dst).testzip() is None
print(len(rows), 'reel', round(dst.stat().st_size / 1e6, 1), 'MB')
