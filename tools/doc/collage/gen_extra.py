import os,requests,pathlib,json
H={'xi-api-key':os.environ['EL_KEY'],'Content-Type':'application/json'}
d=json.load(open('doc_script.json'))
for k in ('medieval','empire'):
    f=pathlib.Path('out')/f'music_{k}.mp3'
    if f.exists(): continue
    r=requests.post('https://api.elevenlabs.io/v1/music',headers=H,timeout=600,json={'prompt':d['music'][k],'music_length_ms':150000,'model_id':'music_v1','force_instrumental':True})
    print(k,r.status_code,len(r.content)); 
    if r.ok and len(r.content)>20000: f.write_bytes(r.content)
S={'paper':('single sheet of paper dropped onto a wooden desk, soft paper slap and rustle',0.6),
   'pin':('push pin pressed into cork board, short tack click',0.5),
   'tape':('short piece of sticky tape pulled and stuck on paper, quick rip',0.7),
   'string':('taut string plucked softly and stretched across a board',0.6)}
for k,(p,dd) in S.items():
    f=pathlib.Path('sfx')/f'{k}.mp3'
    if f.exists(): continue
    r=requests.post('https://api.elevenlabs.io/v1/sound-generation',headers=H,json={'text':p,'duration_seconds':dd,'prompt_influence':0.6},timeout=120)
    print(k,r.status_code); 
    if r.ok and len(r.content)>2000: f.write_bytes(r.content)
