import os,requests,base64,json,hashlib,sys,concurrent.futures as F
from vo import SC
CH=[];cur=[]
for i,s in enumerate(SC):
    if cur and (SC[cur[-1]]['ch']!=s['ch'] and len(' '.join(SC[k]['vo'] for k in cur))>500 or len(' '.join(SC[k]['vo'] for k in cur+[i]))>1300): CH.append(cur);cur=[]
    cur.append(i)
CH.append(cur);os.makedirs('v',exist_ok=True)
def go(n):
    t=' '.join(SC[k]['vo'] for k in CH[n]);h=hashlib.sha1(t.encode()).hexdigest()[:12];p=f'v/{h}'
    if os.path.exists(p+'.json'): return n,h,'có sẵn'
    r=requests.post('https://api.elevenlabs.io/v1/text-to-speech/ueSxRO0nLF1bj93J2hVt/with-timestamps?output_format=mp3_44100_128',headers={'xi-api-key':os.environ['EL_KEY']},json={'text':t,'model_id':'eleven_v3','voice_settings':{'stability':0.5,'similarity_boost':0.75}},timeout=600)
    if not r.ok: return n,h,f'LỖI {r.status_code} {r.text[:200]}'
    j=r.json();open(p+'.mp3','wb').write(base64.b64decode(j['audio_base64']));a=j['alignment'];json.dump(a,open(p+'.json','w'))
    return n,h,(''.join(a['characters'])==t,len(t),a['character_end_times_seconds'][-1])
with F.ThreadPoolExecutor(3) as ex: R=list(ex.map(go,range(len(CH))))
for r in R: print(r)
json.dump([dict(sc=CH[n],h=h) for n,h,_ in R],open('v/chunks.json','w'))
