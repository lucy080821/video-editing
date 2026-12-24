// Hàm phụ dùng chung cho reel.html và thumb.html
const SVG=(w,h,vb,inner,st)=>`<svg width="${w}" height="${h}" viewBox="${vb}" style="display:block;overflow:visible;${st||''}">${inner}</svg>`;
const T=(o,f)=>o.ticks.push(f), show=(o,e,a,z)=>{T(o,lt=>{e.style.visibility=lt>=a&&lt<(z||1e9)?'':'hidden'});return e};
const bob=(o,e,a=8,f=3,r=0)=>{T(o,lt=>{e.style.translate=`0 ${Math.sin(lt*f)*a}px`;if(r)e.style.rotate=`${Math.sin(lt*f*.8)*r}deg`});return e};
// chữ một dòng, tự thu nhỏ cho vừa bề rộng w
const F=(t,fs,w,st='')=>`<span class="f" data-w="${w}" style="font-size:${fs}px;${st}">${t}</span>`;
const fit=r=>r.querySelectorAll('.f').forEach(e=>{const w=e.offsetWidth,m=+e.dataset.w;if(w>m)e.style.fontSize=parseFloat(e.style.fontSize)*m/w+'px'});
const FIT=o=>{let d=0;T(o,()=>{if(!d){d=1;fit(o.cam)}})};
const nz=w=>w.toLowerCase().replace(/[.,:!?“”"]/g,'');
// mốc (giây trong cảnh) của một cụm trong lời đọc, và của từng từ kể từ mốc t0
const ws=o=>TL.cues.flatMap(c=>c.w).filter(w=>w[1]>=o.sc.start-.05&&w[1]<o.sc.end).map(w=>[nz(w[0]),w[1]-o.sc.start]);
const at=(o,p)=>{const w=ws(o),q=p.split(' ').map(nz);const i=w.findIndex((_,i)=>q.every((x,j)=>w[i+j]&&w[i+j][0]===x));if(i<0)throw Error('không thấy: '+p);return w[i][1]};
const words=(t,m={})=>t.split(' ').map(w=>w=='/'?'<br>':`<span class="wd" data-c="${m[nz(w)]||''}">${w}</span>`).join(' ');
const lamp=(o,e,times,off,on)=>{const sp=[...e.querySelectorAll('.wd')];T(o,lt=>sp.forEach((s,i)=>{const t=times[i],k=lt>=t;s.style.color=k?(s.dataset.c||on):off;s.style.scale=k&&lt<t+.3?1+.12*Math.sin((lt-t)/.3*Math.PI):1}))};
const after=(o,t0)=>ws(o).filter(w=>w[1]>=t0-.06).map(w=>w[1]);
