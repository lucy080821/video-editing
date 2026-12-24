// Hàm chung cho reel này
const SVG=(w,h,vb,inner,st)=>`<svg width="${w}" height="${h}" viewBox="${vb}" style="display:block;overflow:visible;${st||''}">${inner}</svg>`;
const T=(o,f)=>o.ticks.push(f), show=(o,e,a,z)=>T(o,lt=>{e.style.visibility=lt>=a&&lt<(z||1e9)?'':'hidden'});
const ez=(lt,a,d=.5)=>eo(clamp((lt-a)/d)), rng=n=>Array.from({length:n},(_,i)=>i);
const bob=(o,e,a=8,f=3,r=0)=>T(o,lt=>{e.style.translate=`0 ${Math.sin(lt*f)*a}px`;if(r)e.style.rotate=`${Math.sin(lt*f*.8)*r}deg`});
const words=(t,m={})=>t.split(' ').map(w=>w=='|'?'<br>':`<span class="wd ${m[w]||''}">${w}</span>`).join(' ');
// sáng từng chữ đúng mốc đọc thật trong phụ đề
function lit(o,e,t0,on='on'){const ws=TL.cues.flatMap(c=>c.w).filter(w=>w[1]>=o.sc.start+t0-.06);const sp=[...e.querySelectorAll('.wd')];T(o,lt=>sp.forEach((s,i)=>s.classList.toggle(on,!!ws[i]&&lt+o.sc.start>=ws[i][1])))}
// đếm ngược 3-2-1 trong [.35,3.35]
function count3(o,e){T(o,lt=>{const q=lt-.35,n=Math.floor(q),f=q-n;e.style.visibility=q<0||n>2?'hidden':'';e.textContent=3-clamp(n,0,2);e.style.scale=1+.45*(1-eo(clamp(f*3)))})}
