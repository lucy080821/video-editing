import json,io,os,requests,numpy as np,concurrent.futures as F
from PIL import Image,ImageFilter,ImageOps,ImageChops
M={z['f']:z for o in json.load(open('raw/meta.json')).values() for z in o}
def q(k,s):
    if os.path.exists(f'raw/{k}_0.png'): return
    r=requests.get('https://pixabay.com/api/',params={'key':os.environ['PX_KEY'],'q':s,'colors':'transparent','image_type':'all','safesearch':'true','per_page':5},timeout=30)
    n=0
    for h in r.json().get('hits',[])[:3]:
        time.sleep(1);b=requests.get(h['webformatURL'],timeout=40).content
        try: Image.open(io.BytesIO(b)).convert('RGBA').save(f'raw/{k}_{n}.png');M[f'{k}_{n}']=dict(f=f'{k}_{n}',page=h['pageURL'],user=h['user']);n+=1
        except Exception: pass
import time
for k,w in(('sneak','sneakers'),('sbell','reception bell'),('cloud','white cloud'),('lamp','desk lamp'),('chair','armchair'),('sailboat','sailboat')): q(k,w)
json.dump({'x':list(M.values())},open('raw/meta.json','w'),indent=1)
# tên: (nguồn, màu nhấn hoặc None)
P={'cup':('breakfast_0',None),'mug':('coffee_1',None),'palm':('island_1',None),'bags':('suitcase_0',None),'book':('dictionary_0',None),'mic':('mic_0',None),'phone':('phone_2',None),'clock':('clock_0',None),'key':('key_0',None),'door':('door_1',(120,160,255)),'hand':('hand_0',None),'bread':('bread_0',None),'meat':('meat_1',(255,75,51)),'trophy':('star_2',(255,214,10)),'crane':('crane_2',(255,214,10)),'hook':('crane_1',None),'radio':('radio_1',None),'speaker':('speaker_2',None),'pencil':('pencil_1',(255,214,10)),'glass':('magnifier_0',None),'eiffel':('eiffel_2',None),'gift':('gift_1',(255,75,51)),'camera':('camera_0',None),'trowel':('trowel_3',None),'paint':('bucket_3',None),'ruin':('brick_0',(255,120,80)),'egg':('breakfast_1',(255,214,10)),'scissors':('scissors_0',None),'hammer':('hammer_0',None),'helmet':('helmet_0',(255,214,10)),'tv':('tv_1',None)}
for k in('sneak','sbell','cloud','lamp','chair','sailboat'):
    if os.path.exists(f'raw/{k}_0.png'):P[k]=(k+'_0',None)
P['sneak']=('shoe_2',None)
os.makedirs('st',exist_ok=True)
def go(kv):
    k,(f,tint)=kv
    im=Image.open(f'raw/{f}.png').convert('RGBA')
    im=im.crop(im.getchannel('A').point(lambda v:255*(v>40)).getbbox());im.thumbnail((760,760),Image.LANCZOS)
    if max(im.size)<760: r=760/max(im.size);im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    pad=46;W=Image.new('RGBA',(im.width+2*pad,im.height+2*pad));W.paste(im,(pad,pad));A=np.asarray(W).astype(float)
    al=W.getchannel('A').point(lambda v:255 if v>90 else 0)
    rgb=A[...,:3]*(A[...,3:]/255)+255*(1-A[...,3:]/255);g=Image.fromarray((rgb@[.3,.59,.11]).astype('uint8'));g=np.asarray(ImageOps.autocontrast(g,cutoff=2)).astype(float)/255
    H,Wd=g.shape;y,x=np.mgrid[0:H,0:Wd];c=7.0;a=np.pi/4;u=(x*np.cos(a)+y*np.sin(a))/c;v=(-x*np.sin(a)+y*np.cos(a))/c
    d=(np.cos(2*np.pi*u)+np.cos(2*np.pi*v))/4+.5
    ht=np.clip((g*1.15-.08-d)*5+.5,0,1);m=.62*ht+.38*np.clip(g*1.1,0,1)
    dark=np.array([17,17,20.]);light=np.array(tint if tint else (250,250,245),float)
    if tint: hi=np.clip((g-.75)*4,0,1)[...,None];light=light*(1-hi*.55)+255*hi*.55
    col=dark+(light-dark)*m[...,None]
    ol=al.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(3)).point(lambda v:255 if v>128 else 0).filter(ImageFilter.GaussianBlur(.8))
    a0=np.asarray(al.filter(ImageFilter.GaussianBlur(.8)))[...,None]/255.;o=np.asarray(ol)/255.
    rgbo=np.array([252,252,248.])*(1-a0)+col*a0
    sh=np.asarray(ImageChops.offset(ol,9,12).filter(ImageFilter.GaussianBlur(5)))/255.*.42
    al2=o+sh*(1-o);out=rgbo*(o/np.maximum(al2,1e-3))[...,None]
    Image.fromarray(np.dstack([out,al2*255]).clip(0,255).astype('uint8')).save(f'st/{k}.png');return k,'ok'
with F.ThreadPoolExecutor(4) as ex:P={k:v for k,v in ((k,(next((c for c in [v[0]]+[v[0].rsplit('_',1)[0]+f'_{n}' for n in range(4)] if os.path.exists(f'raw/{c}.png')),None),v[1])) for k,v in P.items()) if v[0]};print({k:v[0] for k,v in P.items()});R=list(ex.map(go,P.items()))
print([r for r in R if r[1]!='ok'])
json.dump({k:M.get(v[0],{}) for k,v in P.items()},open('st/credits.json','w'),indent=1)
json.dump({k:[round(Image.open(f'st/{k}.png').width/Image.open(f'st/{k}.png').height,3)] for k,r in R if r=='ok'},open('st/ar.json','w'))
W=Image.new('RGB',(1500,1000),(255,214,10))
for i,(k,r) in enumerate(R):
    if r=='ok':
        im=Image.open(f'st/{k}.png');im.thumbnail((180,190));W.paste(im,((i%8)*186+4,(i//8)*198+4),im)
W.save('st/bang.jpg')
# vân giấy
rng=np.random.default_rng(3);n=rng.normal(0,1,(540,960));n=np.asarray(Image.fromarray(((n-n.min())/(n.max()-n.min())*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7))).astype(float);f=np.asarray(Image.fromarray(rng.integers(0,255,(54,96)).astype('uint8')).resize((960,540),Image.BICUBIC)).astype(float)
t=(n-n.mean())/n.std()*.6+(f-f.mean())/f.std()*.5
Image.fromarray(np.dstack([np.where(t[...,None]>0,255,0).repeat(3,2),np.clip(np.abs(t)*15,0,42)]).astype('uint8')).resize((1920,1080)).save('st/giay.png')
