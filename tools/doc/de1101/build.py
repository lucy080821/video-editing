"""python3 build.py script.json OUT [--est|--voice]   (chạy trong thư mục này; cần node render_states.js, ffmpeg)
script: {"scenes":[{"id","top2","segs":[{"vo","blocks":[{"c","h"}]}]}]}
--voice: tạo giọng ElevenLabs (voice ueSxRO0nLF1bj93J2hVt, model eleven_v3) -> OUT/voice.mp3 + alignment.json. Tốn ký tự quota!
--est: không có giọng, ước lượng thời gian (xem thử hình)."""
import json, os, sys, subprocess, pathlib, base64
sc = json.load(open(sys.argv[1], encoding='utf-8')); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
mode = sys.argv[3] if len(sys.argv) > 3 else '--est'
W, H, FPS = 1920, 1080, 25
def run(c): subprocess.run(c, check=True)
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)]).decode())
# flatten: scene vo, seg offsets, blocks with s index
scenes = []
for s in sc['scenes']:
    vo, offs, blocks = '', [], []
    for i, g in enumerate(s['segs']):
        if vo: vo += ' '
        offs.append(len(vo)); vo += g['vo']
        for b in g.get('blocks', []): blocks.append({'c': b.get('c',''), 'h': b['h'], 's': i})
    scenes.append({'id': s['id'], 'top': s.get('top','TIẾNG ANH KHÔNG KHÓ'), 'top2': s.get('top2',''), 'vo': vo, 'offs': offs, 'blocks': blocks, 'nseg': len(s['segs'])})
# every seg owns a state: states count = max(s)+1 ; segs without blocks get no state change (handled by mapping)
full = ' '.join(s['vo'] for s in scenes)
starts = []; p = 0
for s in scenes: starts.append(p); p += len(s['vo']) + 1
json.dump({'scenes': [{k: v for k, v in s.items() if k != 'vo'} for s in scenes]}, open(OUT/'states.json','w'), ensure_ascii=False)
if mode == '--voice':
    import requests, time
    EL = os.environ['EL_KEY']; V, M = 'ueSxRO0nLF1bj93J2hVt', 'eleven_v3'; HD = {'xi-api-key': EL, 'Content-Type': 'application/json'}
    chunks, cur = [], []
    for s in scenes:
        if cur and len(' '.join(cur + [s['vo']])) > 1800: chunks.append(cur); cur = []
        cur.append(s['vo'])
    chunks.append(cur)
    chars, st, en, parts, off = [], [], [], [], 0.0
    for ci, ch in enumerate(chunks):
        pf = OUT / f'voice_{ci:02d}.mp3'; jf = OUT / f'voice_{ci:02d}.json'
        if not (pf.exists() and jf.exists()):  # không gọi lại chunk đã có (tiết kiệm quota)
            for a in range(3):
                r = requests.post(f'https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps', headers=HD, json={'text': ' '.join(ch), 'model_id': M, 'output_format': 'mp3_44100_128'}, timeout=600)
                if r.ok: break
                print('chunk', ci, r.status_code, r.text[:150]); time.sleep(10)
            else: sys.exit('voice failed')
            j = r.json(); pf.write_bytes(base64.b64decode(j['audio_base64'])); jf.write_text(json.dumps(j.get('alignment') or j['normalized_alignment']))
        al = json.load(open(jf)); parts.append(pf)
        if ci: chars.append(' '); st.append(off); en.append(off)
        chars += al['characters']; st += [off + x for x in al['character_start_times_seconds']]; en += [off + x for x in al['character_end_times_seconds']]
        off += dur(pf)
    (OUT/'vp.txt').write_text(''.join(f"file '{x.name}'\n" for x in parts))
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(OUT/'vp.txt'),'-c:a','libmp3lame','-b:a','160k',str(OUT/'voice.mp3')])
    json.dump({'characters': chars, 'st': st, 'en': en}, open(OUT/'alignment.json','w'), ensure_ascii=False)
    if ''.join(chars) != full: print('WARNING alignment text differs')
    print('voice ok', round(off,1), 's', len(full), 'chars'); sys.exit()
# timing
if (OUT/'alignment.json').exists():
    al = json.load(open(OUT/'alignment.json')); ST = al['st']; total = dur(OUT/'voice.mp3')
    T = lambda ci: ST[min(ci, len(ST)-1)]
else:
    total = len(full) / 15.0; T = lambda ci: ci / 15.0
json.dump({'scenes': [{'id': s['id'], 'top': s['top'], 'top2': s['top2'], 'blocks': s['blocks']} for s in scenes]}, open(OUT/'states_in.json','w'), ensure_ascii=False)
if not (OUT/'img'/'boxes.json').exists(): run(['node','render_states.js',str(OUT/'states_in.json'),str(OUT/'img')])  # xoá thư mục img để dựng lại hình
boxes = json.load(open(OUT/'img'/'boxes.json'))
sfx_events = []  # (time, file)
vids = []
for i, s in enumerate(scenes):
    t0 = T(starts[i]); t1 = T(starts[i+1]) if i+1 < len(scenes) else total
    D = max(t1 - t0, 1.0)
    # state k appears at start of seg index that first has blocks with s==k-1... states indexed by seg idx
    segs_with = sorted({b['s'] for b in s['blocks']})
    trans = []  # (state_idx_k, time)
    for k, si in enumerate(segs_with):
        trans.append((si, T(starts[i] + s['offs'][si]) - t0))
    ns = max(b['s'] for b in s['blocks']) + 1
    # image for "after seg si" = show(k) with k=si+1
    inputs = [str(OUT/'img'/f"{s['id']}_0.png")] + [str(OUT/'img'/f"{s['id']}_{si+1}.png") for si, _ in trans]
    times = [0.0] + [max(tt, 0.0) for _, tt in trans]
    # nếu mốc đầu < 0.3s thì đẩy lên 0.3 để có nhịp trắng ngắn
    cmd = ['ffmpeg','-v','error','-y']
    for x in inputs: cmd += ['-loop','1','-framerate',str(FPS),'-t',f'{D:.3f}','-i',x]
    cmd += ['-loop','1','-framerate',str(FPS),'-t',f'{D:.3f}','-i','pen.png']
    fc = []; prev = '[0:v]'; penspec = []
    for n in range(1, len(inputs)):
        gap = (times[n+1] if n+1 < len(times) else D) - times[n]
        d = max(0.15, min(0.9, gap - 0.05)); off = min(times[n], D - d - 0.05)
        fc.append(f"{prev}[{n}:v]xfade=transition=wipeleft:duration={d:.3f}:offset={off:.3f}[x{n}]"); prev = f'[x{n}]'
        # pen y: first block of this seg
        bi = next(j for j, b in enumerate(s['blocks']) if b['s'] == trans[n-1][0]); bx = boxes[s['id']][bi]
        penspec.append((off, d, bx[1] + min(bx[3], 70) - 150))
        sfx_events.append((t0 + off, 'marker'))
    pn = len(penspec); pi = len(inputs)
    if pn:
        fc.append(f"[{pi}:v]format=rgba,split={pn}" + ''.join(f'[p{j}]' for j in range(pn)))
        for j, (off, d, y) in enumerate(penspec):
            fc.append(f"{prev}[p{j}]overlay=x='-20+({W}+60)*(t-{off:.3f})/{d:.3f}':y={max(y,0):.0f}:enable='between(t,{off:.3f},{off+d:.3f})':shortest=1[o{j}]"); prev = f'[o{j}]'
    fc.append(f"{prev}format=yuv420p[vout]")
    outp = OUT / f"sc_{i:03d}.mp4"
    cmd += ['-filter_complex', ';'.join(fc), '-map','[vout]','-t',f'{D:.3f}','-r',str(FPS),'-c:v','libx264','-preset','veryfast','-crf','20', str(outp)]
    if not outp.exists(): run(cmd)  # xoá sc_*.mp4 để dựng lại cảnh
    vids.append(outp); sfx_events.append((t0, 'whoosh'))
    print('scene', s['id'], f'{D:.1f}s', len(inputs)-1, 'states')
(OUT/'v.txt').write_text(''.join(f"file '{v.name}'\n" for v in vids))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(OUT/'v.txt'),'-c','copy',str(OUT/'silent.mp4')])
# audio: voice + sfx (trộn bằng numpy để tránh hàng trăm input ffmpeg)
if (OUT/'voice.mp3').exists():
    import numpy as np
    SR = 44100
    def load(f):
        raw = subprocess.check_output(['ffmpeg','-v','error','-i',f'../../sfx/{f}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'])
        return np.frombuffer(raw, dtype=np.float32)
    S = {'marker': load('marker') * 0.5, 'whoosh': load('whoosh') * 0.35}
    buf = np.zeros(int((total + 3) * SR), dtype=np.float32)
    for t, f in sfx_events:
        i = int(t * SR); x = S[f][:len(buf) - i]; buf[i:i + len(x)] += x
    import wave
    with wave.open(str(OUT/'sfx.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(buf, -1, 1) * 32767).astype('<i2').tobytes())
    run(['ffmpeg','-v','error','-y','-i',str(OUT/'voice.mp3'),'-i',str(OUT/'sfx.wav'),'-filter_complex','[0:a]aresample=44100,aformat=channel_layouts=mono[v];[v][1:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]','-map','[a]','-c:a','aac','-b:a','160k',str(OUT/'mix.m4a')])
    run(['ffmpeg','-v','error','-y','-i',str(OUT/'silent.mp4'),'-i',str(OUT/'mix.m4a'),'-c:v','copy','-c:a','copy','-shortest',str(OUT/'body.mp4')])
    print('body.mp4', round(dur(OUT/'body.mp4'),1), 's')
else:
    print('silent.mp4 only (no voice)', round(dur(OUT/'silent.mp4'),1), 's')
json.dump(sfx_events, open(OUT/'sfx.json','w'))
