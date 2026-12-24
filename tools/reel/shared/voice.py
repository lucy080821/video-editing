"""python3 voice.py DIR MUSIC.mp3 SFXDIR : đọc 1 lần (không đọc lại nếu lời không đổi), rồi dựng timeline + mix. SFXDIR là thư mục chứa sfx/."""
import base64, hashlib, json, os, pathlib, shutil, subprocess, sys, requests
d = pathlib.Path(sys.argv[1]).resolve(); out = d / 'out'; out.mkdir(exist_ok=True)
text = ' '.join(x['vo'] for x in json.load(open(d / 'reel_script.json', encoding='utf-8'))['scenes'])
h = hashlib.sha1(text.encode()).hexdigest(); mark = out / 'voice.sha1'
if not mark.exists() or mark.read_text() != h:
    r = requests.post('https://api.elevenlabs.io/v1/text-to-speech/ueSxRO0nLF1bj93J2hVt/with-timestamps?output_format=mp3_44100_128',
                      headers={'xi-api-key': os.environ['EL_KEY']}, json={'text': text, 'model_id': 'eleven_v3'}, timeout=300)
    if not r.ok: sys.exit(f'{d.name} giọng đọc lỗi {r.status_code} {r.text[:300]}')
    j = r.json(); (out / 'voice.mp3').write_bytes(base64.b64decode(j['audio_base64']))
    al = j.get('alignment') or j['normalized_alignment']
    k = min(1.12, max(1, al['character_end_times_seconds'][-1] / 78))  # eleven_v3 có lúc đọc chậm hẳn: kéo về nhịp quen, tối đa 12%
    if k > 1:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out / 'voice.mp3'), '-af', f'atempo={k:.4f}', '-b:a', '160k', str(out / 'v2.mp3')], check=True); (out / 'v2.mp3').replace(out / 'voice.mp3')
        for t in ('character_start_times_seconds', 'character_end_times_seconds'): al[t] = [x / k for x in al[t]]
    json.dump(al, open(out / 'alignment.json', 'w'), ensure_ascii=False); mark.write_text(h)
shutil.copy(sys.argv[2], out / 'music.mp3')
subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve().parents[2] / 'doc/timeline_reel.py'), str(d / 'reel_script.json'), str(out)], check=True, cwd=sys.argv[3])
