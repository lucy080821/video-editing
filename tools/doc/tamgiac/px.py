import os,requests,json,sys,concurrent.futures as F
from PIL import Image
import io
Q={'brick':'brick','brickwall':'brick wall','trowel':'trowel','helmet':'construction helmet','bucket':'bucket','notebook':'notebook','coffee':'coffee cup','island':'palm island','bell':'hotel bell','suitcase':'suitcase','ear':'ear','mouth':'lips','dictionary':'book open','headphones':'headphones','mic':'microphone','phone':'smartphone','clock':'alarm clock','key':'key','door':'door','hand':'hand pointing','bread':'bread','meat':'steak','star':'gold trophy','house':'house','crane':'crane construction','shoes':'shoes','radio':'radio','speaker':'loudspeaker','pencil':'pencil','magnifier':'magnifying glass','eiffel':'eiffel tower','calendar':'calendar','breakfast':'breakfast','gift':'gift box','hammer':'hammer','tv':'retro tv','camera':'camera','scissors':'scissors','moon':'moon','building':'hotel building','lego':'ladder'}
def go(kv):
    k,q=kv;r=requests.get('https://pixabay.com/api/',params={'key':os.environ['PX_KEY'],'q':q,'colors':'transparent','image_type':'all','safesearch':'true','per_page':20,'order':'popular'},timeout=40)
    if not r.ok:return k,r.status_code,[]
    H=sorted(r.json()['hits'],key=lambda h:h['type']!='photo')[:4];o=[]
    for n,h in enumerate(H):
        b=requests.get(h['webformatURL'],timeout=40).content
        try:im=Image.open(io.BytesIO(b)).convert('RGBA')
        except Exception:continue
        a=im.getchannel('A').histogram();tr=a[0]/sum(a)
        im.save(f'raw/{k}_{n}.png');o.append(dict(f=f'{k}_{n}',page=h['pageURL'],type=h['type'],tr=round(tr,2),big=h['largeImageURL'],user=h['user']))
    return k,len(H),o
with F.ThreadPoolExecutor(6) as ex:R=list(ex.map(go,Q.items()))
json.dump({k:o for k,_,o in R},open('raw/meta.json','w'),indent=1)
print([(k,n) for k,n,o in R if not o])
# bảng xem
from PIL import ImageDraw
W=Image.new('RGB',(1760,42*0+ (len(R)//3+1)*150),(90,150,160));d=ImageDraw.Draw(W)
for i,(k,_,o) in enumerate(R):
    x0,y0=(i%3)*585,(i//3)*150;d.text((x0+4,y0+2),k,fill='yellow')
    for j,z in enumerate(o):
        im=Image.open(f"raw/{z['f']}.png");im.thumbnail((138,130));W.paste(im,(x0+4+j*144,y0+15),im)
W.save('raw/bang.png')
