// Bộ hàm dựng khung: chữ tự co cho vừa ô (đo bằng canvas), nhóm hiện theo thời gian, đung đưa, sáng chữ theo lời đọc
const _c=document.createElement('canvas').getContext('2d');
const strip=h=>h.replace(/<[^>]+>/g,'').replace(/&lt;/g,'<').replace(/&amp;/g,'&');
const wid=(h,f,w)=>{_c.font=`${w} 100px '${f}'`;return _c.measureText(strip(h)).width/100+.92*(h.split("<svg").length-1)}; // biểu tượng svg trong dòng rộng ~.9em
// ô chữ: lines = chuỗi html hoặc [html,{f,wt,max,c}]; chuỗi thường dùng chung một cỡ
function box(o,lines,p){p={x:60,w:960,max:130,f:HF,wt:HW,c:INK,lh:1.17,px:30,py:14,al:'center',bg:'',st:'',cls:'',...p};lines=[].concat(lines.map?lines:[lines]);
 const L=lines.map(l=>Array.isArray(l)?{t:l[0],own:1,...p,...l[1]}:{t:l,...p});const W=p.w-2*p.px;
 const cm=Math.max(.01,...L.filter(l=>!l.own).map(l=>wid(l.t,l.f,l.wt)));
 L.forEach(l=>l.s=Math.min(l.max,W/(l.own?wid(l.t,l.f,l.wt):cm)));
 const H=L.reduce((a,l)=>a+l.s*l.lh,0),k=Math.min(1,(p.h-2*p.py)/H);
 const e=el('div','abs '+p.cls,L.map(l=>`<div style="font:${l.wt} ${(l.s*k).toFixed(1)}px/${l.lh} '${l.f}';color:${l.c};white-space:nowrap">${l.t}</div>`).join(''),
  `left:${p.x}px;top:${p.y}px;width:${p.w}px;height:${p.h}px;display:flex;flex-direction:column;justify-content:center;text-align:${p.al};padding:0 ${p.px}px;${p.bg?`background:${p.bg};`:''}${p.st}`);
 o.cam.appendChild(e);return e}
const P=(o,svg,x,y,st)=>add(o,svg,`left:${x}px;top:${y}px;${st||''}`);
const SVG=(w,h,vb,inner,st)=>`<svg width="${w}" height="${h}" viewBox="${vb}" style="display:block;overflow:visible;${st||''}">${inner}</svg>`;
// nhóm chỉ hiện trong [a,b)
function G(o,a,b=1e9){const g={...o,cam:add(o,'','inset:0')};o.ticks.push(lt=>{const v=lt>=a&&lt<b;g.cam.style.visibility=v?'visible':'hidden';g.cam.style.opacity=!v?0:Math.min(a<=0?1:clamp((lt-a)/.18+.2),clamp((b-lt)/.18))});return g}
const bob=(o,e,ax=0,ay=8,r=0,sp=2.4,ph=0)=>{o.ticks.push(lt=>{e.style.translate=`${Math.sin(lt*sp*.8+ph)*ax}px ${Math.sin(lt*sp+ph)*ay}px`;if(r)e.style.rotate=`${Math.sin(lt*sp*.9+ph)*r}deg`});return e};
function strike(o,e,t,c,h=14,top='50%'){const b=el('div','','',`position:absolute;left:5%;right:5%;top:${top};margin-top:-${h/2}px;height:${h}px;border-radius:9px;background:${c};transform-origin:0 50%`);e.appendChild(b);o.A(b,'sx',t,.3);return b}
// bọc từng từ để tô sáng; mốc lấy từ phụ đề (từ thứ n kể từ giây t của cảnh)
const words=s=>s.split(' ').map(w=>`<i class="k">${w}</i>`).join(' ');
function kara(o,els,times,off,on){const k=[].concat(els).flatMap(e=>[...e.querySelectorAll('i.k')]);o.ticks.push(lt=>k.forEach((e,i)=>{e.style.color=lt>=times[i]?on:off}))}
const wtimes=(o,t,n)=>{const w=TL.cues.flatMap(c=>c.w).filter(w=>w[1]>=o.sc.start+t-.08);return [...Array(n).keys()].map(i=>w[i][1]-o.sc.start)};
const even=(a,b,n)=>[...Array(n).keys()].map(i=>a+(b-a)*i/n);
const sel=(e,q)=>e.querySelector(q);
// đếm ngược 3-2-1 trong [0,T)
function count(o,e,T){const n=sel(e,'.n');o.ticks.push(lt=>{const q=lt/T*3,i=Math.min(2,Math.floor(q)),f=q-i;n.textContent=3-i;n.style.scale=String(1+.55*Math.pow(1-clamp(f*3),2)-.06*f);const r=sel(e,'.ring');if(r)r.style.strokeDashoffset=String(clamp(lt/T))})}
