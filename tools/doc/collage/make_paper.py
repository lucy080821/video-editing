"""Ảnh tư liệu -> sticker đen trắng chấm halftone viền trắng; nền giấy da / giấy báo; mặt nạ grunge cho con dấu.
python3 make_paper.py   (đọc assets/raw/*.jpg, ghi assets/st/*.png và assets/bg_*.jpg, assets/grunge.png)
"""
import pathlib, random, math
import numpy as np
from PIL import Image, ImageOps, ImageDraw, ImageFilter, ImageEnhance, ImageFont

A = pathlib.Path('assets'); (A / 'st').mkdir(exist_ok=True)
rng = np.random.default_rng(7)

def halftone(img, W=900, cell=6):
    g = ImageOps.grayscale(img.convert('RGB'))
    g = ImageOps.autocontrast(g, cutoff=1)
    g = ImageEnhance.Contrast(g).enhance(1.15)
    h = int(g.height * W / g.width)
    g = g.resize((W, h), Image.LANCZOS)
    # chấm halftone xoay 45° (lấy mẫu trên lưới xoay)
    S = 3  # siêu lấy mẫu để chấm mịn
    big = Image.new('L', (W * S, h * S), 245)
    d = ImageDraw.Draw(big)
    a = math.radians(45); ca, sa = math.cos(a), math.sin(arr := a)
    arrg = np.asarray(g, np.float32) / 255.0
    R = int(math.hypot(W, h) / cell) + 2
    for i in range(-R, R):
        for j in range(-R, R):
            x = (i * ca - j * sa) * cell + W / 2; y = (i * sa + j * ca) * cell + h / 2
            if not (-cell <= x < W + cell and -cell <= y < h + cell): continue
            v = arrg[min(h - 1, max(0, int(y))), min(W - 1, max(0, int(x)))]
            r = cell * 0.74 * math.sqrt(max(0.0, 1 - v))
            if r < 0.35: continue
            d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=28)
    out = big.resize((W, h), Image.LANCZOS)
    # trộn một chút ảnh gốc để giữ chi tiết mảnh (chữ viết tay)
    out = Image.blend(out, g, 0.28)
    # sắc giấy in cũ
    rgb = Image.merge('RGB', [out.point(lambda p: int(26 + p * (243 - 26) / 255)), out.point(lambda p: int(24 + p * (238 - 24) / 255)), out.point(lambda p: int(22 + p * (226 - 22) / 255))])
    return rgb

def sticker(src, dst):
    im = Image.open(src)
    ht = halftone(im)
    B = 18
    w, h = ht.size
    st = Image.new('RGBA', (w + 2 * B, h + 2 * B), (0, 0, 0, 0))
    # viền trắng cắt tay hơi răng cưa
    m = Image.new('L', st.size, 0); dm = ImageDraw.Draw(m)
    pts = []
    for t in np.linspace(0, 1, 60, endpoint=False):
        pts.append((B * 0.25 + rng.uniform(-2, 2) + t * (st.width - B * 0.5), rng.uniform(0, 4)))
    for t in np.linspace(0, 1, 40, endpoint=False):
        pts.append((st.width - rng.uniform(0, 4), B * 0.25 + t * (st.height - B * 0.5)))
    for t in np.linspace(0, 1, 60, endpoint=False):
        pts.append((st.width - B * 0.25 - t * (st.width - B * 0.5), st.height - rng.uniform(0, 4)))
    for t in np.linspace(0, 1, 40, endpoint=False):
        pts.append((rng.uniform(0, 4), st.height - B * 0.25 - t * (st.height - B * 0.5)))
    dm.polygon(pts, fill=255)
    white = Image.new('RGBA', st.size, (250, 249, 244, 255))
    st.paste(white, (0, 0), m)
    st.paste(ht, (B, B))
    st.save(dst, optimize=True)

def noise(w, h, scale, amp):
    n = rng.normal(0, 1, (h // scale + 2, w // scale + 2)).astype(np.float32)
    im = Image.fromarray(((n * 40) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return (np.asarray(im, np.float32) - 128) / 40 * amp

def parchment():
    W, H = 1920, 1080
    base = np.zeros((H, W, 3), np.float32); base[:] = (226, 206, 165)
    n = noise(W, H, 180, 14) + noise(W, H, 40, 7) + noise(W, H, 3, 5)
    base += n[..., None] * np.array([1, 0.92, 0.75])
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2))
    base *= (1 - 0.32 * np.clip(r - 0.45, 0, 1) ** 1.4)[..., None]
    blot = noise(W, H, 260, 1.0)  # vết ố loang
    base *= (1 - 0.07 * np.clip(blot - 0.6, 0, 2))[..., None]
    fib = noise(W, H, 2, 1.0)  # sợi giấy
    base += (fib * 3)[..., None]
    Image.fromarray(base.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)).save(A / 'bg_parch.jpg', quality=90)

def newspaper():
    W, H = 1920, 1080
    base = np.zeros((H, W, 3), np.float32); base[:] = (236, 230, 214)
    n = noise(W, H, 200, 8) + noise(W, H, 3, 4)
    base += n[..., None]
    im = Image.fromarray(base.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    # cột chữ giả rất mờ (như báo cũ in lót)
    cols = 6; cw = W / cols
    for c in range(cols):
        x0 = int(c * cw + 26); x1 = int((c + 1) * cw - 26)
        d.line([(x1 + 13, 40), (x1 + 13, H - 40)], fill=(214, 207, 190), width=2)
        y = 60
        while y < H - 50:
            if rng.random() < 0.08: y += 26; continue
            ln = rng.uniform(0.6, 1) * (x1 - x0)
            x = x0
            while x < x0 + ln:
                wl = rng.uniform(14, 60)
                d.rectangle([x, y, min(x + wl, x0 + ln), y + 5], fill=(218, 211, 195))
                x += wl + 8
            y += 17
    arr = np.asarray(im, np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    crease = np.exp(-((xx - W * 0.52) ** 2) / 300) * 0.07
    arr *= (1 - crease)[..., None]
    r = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2))
    arr *= (1 - 0.22 * np.clip(r - 0.5, 0, 1) ** 1.3)[..., None]
    Image.fromarray(arr.clip(0, 255).astype(np.uint8)).save(A / 'bg_news.jpg', quality=90)

def grunge():
    W, H = 900, 300
    n = noise(W, H, 6, 1) + noise(W, H, 2, 0.8) + noise(W, H, 40, 0.6)
    a = (n > -1.5).astype(np.float32)
    a *= (noise(W, H, 90, 1) > -1.8)
    a = 0.55 + 0.45 * a
    Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5)).save(A / 'grunge.png')

def torn_note():
    W, H = 600, 260
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    top = [(x, rng.uniform(0, 10)) for x in range(0, W + 1, 12)]
    bot = [(x, H - rng.uniform(0, 12)) for x in range(W, -1, -12)]
    d.polygon(top + bot, fill=(247, 236, 196, 255))
    arr = np.asarray(im).astype(np.float32)
    arr[..., :3] += noise(W, H, 4, 6)[..., None]
    Image.fromarray(arr.clip(0, 255).astype(np.uint8)).save(A / 'note.png')

if __name__ == '__main__':
    parchment(); newspaper(); grunge(); torn_note()
    for p in sorted((A / 'raw').glob('*.jpg')):
        dst = A / 'st' / (p.stem + '.png')
        if dst.exists() and dst.stat().st_mtime > p.stat().st_mtime: continue
        sticker(p, dst); print('sticker', p.stem)
