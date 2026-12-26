import os,requests,base64,json,hashlib,concurrent.futures as F
from vo import SC
C=json.load(open('v/chunks.json'));done={(i,t) for c in C for i,t in zip(c['ids'],c['t'])}
new=[s for s in SC if (s['id'],s['vo']) not in done];G=[];cur=[]
for s in new:
    if cur and len(' '.join(x['vo'] for x in cur+[s]))>1000: G.append(cur);cur=[]
    cur.append(s)
if cur:G.append(cur)
def go(g):
    t=' '.join(s['vo'] for s in g);h=hashlib.sha1(t.encode()).hexdigest()[:12]
    r=requests.post('https://api.elevenlabs.io/v1/text-to-speech/ueSxRO0nLF1bj93J2hVt/with-timestamps?output_format=mp3_44100_128',headers={'xi-api-key':os.environ['EL_KEY']},json={'text':t,'model_id':'eleven_v3','voice_settings':{'stability':0.5,'similarity_boost':0.75}},timeout=300)
    r.raise_for_status();j=r.json();open(f'v/{h}.mp3','wb').write(base64.b64decode(j['audio_base64']));json.dump(j['alignment'],open(f'v/{h}.json','w'))
    print(h,len(t),j['alignment']['character_end_times_seconds'][-1]);return dict(ids=[s['id'] for s in g],h=h,t=[s['vo'] for s in g])
with F.ThreadPoolExecutor(3) as ex: C+=list(ex.map(go,G))
json.dump(C,open('v/chunks.json','w'),ensure_ascii=False)
