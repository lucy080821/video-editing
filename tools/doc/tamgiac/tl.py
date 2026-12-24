import json,re,subprocess,sys
from vo import SC
GAP,PRE,LEAD,TAIL=.32,1.5,.25,2.6
seg={}
for c in json.load(open('v/chunks.json')):
    a=json.load(open(f"v/{c['h']}.json"));V={s['id']:s['vo'] for s in SC};p=0
    for i in c['ids']:
        n=len(V[i]);seg[i]=(c['h'],a['character_start_times_seconds'][p:p+n],a['character_end_times_seconds'][p:p+n]);p+=n+1
K=.94;seg={i:(h,[x/K for x in a],[x/K for x in b]) for i,(h,a,b) in seg.items()}
o=0;out=[];cuts=[];cues=[]
for k,s in enumerate(SC):
    h,st,en=seg[s['id']];v=s['vo'];chap=re.fullmatch(r'c\d',s['id'])
    pre=PRE if chap else (LEAD if k==0 else GAP)
    # bỏ thẻ cảm xúc khỏi chữ hiện, giữ mốc từng ký tự
    keep=[True]*len(v)
    for m in re.finditer(r'\[.*?\] ?',v):
        for q in range(*m.span()):keep[q]=False
    txt=''.join(ch for ch,z in zip(v,keep) if z);T=[(st[q],en[q]) for q in range(len(v)) if keep[q]]
    a0=max(0,st[0]-.02);a1=en[-1]+.12;sp=o+pre
    ct=[round(sp+x[0]-a0-o,3) for x in T];end=sp+(a1-a0)+s['pa']+(TAIL if s['id']=='end' else 0)
    words=[(m.group(),round(o+ct[m.start()],3),round(sp+T[m.end()-1][1]-a0,3)) for m in re.finditer(r'\S+',txt)]
    cur=[]
    for j,w in enumerate(words):
        cur.append(w);L=len(' '.join(x[0] for x in cur));nx=words[j+1] if j+1<len(words) else None
        if not nx or L+1+len(nx[0])>54 or(w[0][-1] in '.?!:' and L>=12)or(w[0][-1]==',' and L>=34):
            cues.append(dict(s=cur[0][1],e=(min(cur[-1][2]+.25,nx[1]-.02) if nx else cur[-1][2]+.25),w=cur));cur=[]
    out.append(dict(id=s['id'],ch=s['ch'],start=round(o,3),end=round(end,3),txt=txt,ct=ct,se=round(sp+a1-a0-o,3),pa=s['pa']));cuts.append((h,a0,a1,sp));o=end
json.dump(dict(total=round(o,3),scenes=out,cues=cues),open('timeline.json','w'),ensure_ascii=False);json.dump(cuts,open('cuts.json','w'))
print('tổng',round(o/60,2),'phút',len(cues),'phụ đề')
