import json,subprocess,numpy as np,glob
SR=44100;TL=json.load(open('timeline.json'));N=int((TL['total']+.5)*SR);H='/root/doc/'
def dec(f,flt='anull',ch=1):
    r=subprocess.check_output(['ffmpeg','-v','error','-i',f,'-af',flt,'-f','f32le','-ac',str(ch),'-ar',str(SR),'-']);a=np.frombuffer(r,np.float32);return a if ch==1 else a.reshape(-1,2)
V={};v=np.zeros(N,np.float32)
for h,a0,a1,sp in json.load(open('cuts.json')):
    if h not in V:V[h]=dec(f'v/{h}.mp3','atempo=0.94,highpass=f=70')
    x=V[h][int(a0*SR):int(a1*SR)].copy();k=int(.012*SR);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);i=int(sp*SR);v[i:i+len(x)]+=x[:N-i]
v*=.16/np.sqrt((v[np.abs(v)>.01]**2).mean())
m=np.zeros((N,2),np.float32);T=[(0,'synth_2'),(1,'lofi_3'),(2,'acoustic_3'),(3,'ukulele_1'),(4,'jazz_3'),(5,'pizz_2'),(6,'funk_1'),(7,'lofi_2'),(8,'chiptune_2'),(9,'acoustic_4')]
S=TL['scenes']
for c,f in T:
    a=min(s['start'] for s in S if s['ch']==c);z=max(s['end'] for s in S if s['ch']==c)
    g=dec(H+f'musicv/{f}.mp3',ch=2);g=g/np.sqrt((g**2).mean())*.034;xf=int(1.2*SR);b=[g]
    n=int((z-a+.8)*SR);out=np.zeros((n+len(g),2),np.float32);p=0;w=np.linspace(0,1,xf)[:,None].astype(np.float32);G=g.copy();G[:xf]*=w;G[-xf:]*=w[::-1]
    while p<n:out[p:p+len(G)]+=G[:len(out)-p];p+=len(G)-xf
    out=out[:n];out[-xf:]*=w[::-1];i=int(a*SR);m[i:i+n]+=out[:N-i]
# nhạc hạ khi có giọng
k=int(.05*SR);e=np.sqrt(np.convolve(v[::k//50]**2,np.ones(50)/50,'same'));act=(e>.02).astype(float);act=np.convolve(act,np.ones(400)/400,'same');g=np.interp(np.arange(N),np.arange(len(act))*(k//50),1.2-.5*np.clip(act*1.4,0,1)).astype(np.float32)
m*=g[:,None]
sx=np.zeros(N,np.float32);C={}
for t,n,vol in json.load(open('out/sfx.json')):
    if n not in C:
        C[n]=dec(H+f'sfx/{n}.mp3','lowpass=f=7000');C[n]=C[n]/max(1e-3,np.abs(C[n]).max())
    i=max(0,int(t*SR));x=C[n];sx[i:i+len(x)]+=x[:max(0,N-i)]*vol*.24
o=m+(v+sx)[:,None]
def P(x,q=99):
    n=SR//10;r=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1));return round(float(20*np.log10(np.percentile(r,q)+1e-9)),1)
print('dB giọng p90',P(v,90),'sfx p95/p99/max',P(sx,95),P(sx,99),P(sx,100),'nhạc p50',P(m[:,0],50))
o=o/np.abs(o).max()*.9
import wave
w=wave.open('out/mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR)
for a in range(0,N,SR*30):w.writeframes((o[a:a+SR*30]*32767).astype('<i2').tobytes())
w.close();print('xong mix',round(N/SR,1))
