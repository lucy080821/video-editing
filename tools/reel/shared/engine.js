
const FPS=25;
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const eo=p=>1-Math.pow(1-p,3);
const back=p=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(p-1,3)+c1*Math.pow(p-1,2)};
const el=(tag,cls,html,style)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;if(style)e.style.cssText=style;return e};
const svgNS='http://www.w3.org/2000/svg';
const sv=(tag,attrs)=>{const e=document.createElementNS(svgNS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);return e};
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
function hl(text,h,cls='mk'){if(!h||text.indexOf(h)<0)return esc(text);const i=text.indexOf(h);return esc(text.slice(0,i))+`<span class="${cls}">${esc(h)}</span>`+esc(text.slice(i+h.length))}

// ---------- animation ----------
function ap(a,lt){const p=clamp((lt-a.t)/(a.d||.5));const e=eo(p);const s=a.el.style;const base=a.base||'';
 switch(a.k){
 case'fade':s.opacity=e;break;
 case'up':s.opacity=e;s.transform=base+`translateY(${(1-e)*50}px)`;break;
 case'down':s.opacity=e;s.transform=base+`translateY(${-(1-e)*50}px)`;break;
 case'left':s.opacity=e;s.transform=base+`translateX(${-(1-e)*120}px)`;break;
 case'right':s.opacity=e;s.transform=base+`translateX(${(1-e)*120}px)`;break;
 case'pop':s.opacity=clamp(p*3);s.transform=base+`scale(${p<=0?.4:.4+.6*back(p)})`;break;
 case'slam':s.opacity=clamp(p*4);s.transform=base+`scale(${1+1.4*(1-e)})`;break;
 case'stamp':{s.opacity=clamp(p*4);const sh=p>=1?0:0;const k=1+1.6*(1-eo(clamp(p*1.6)));const j=(p>.6&&p<1)?Math.sin(p*80)*6*(1-p):0;s.transform=base+`translate(${j}px,${j/2}px) scale(${k})`;break}
 case'mk':s.backgroundSize=`${e*100}% 100%`;break;
 case'draw':{const L=a.L||(a.L=a.el.getTotalLength?a.el.getTotalLength():1000);a.el.style.strokeDasharray=L;a.el.style.strokeDashoffset=L*(1-e);break}
 case'sx':s.transform=base+`scaleX(${e})`;break;
 case'sy':s.transform=base+`scaleY(${e})`;break;
 case'type':{const full=a.full||(a.full=a.el.textContent);const n=Math.floor(clamp((lt-a.t)/(a.d||1))*full.length);a.el.textContent=full.slice(0,n);a.el.style.opacity=lt<a.t?0:1;break}
 case'count':{const v=a.from+(a.to-a.from)*e;a.el.textContent=a.fmt?a.fmt(v):Math.round(v);break}
 case'wipe':s.clipPath=`inset(0 ${(1-e)*100}% 0 0)`;break;
 case'blur':s.opacity=e;s.filter=`blur(${(1-e)*14}px)`;s.transform=base+`scale(${1.08-.08*e})`;break;
 case'flip':s.transform=base+`perspective(1200px) rotateY(${(1-e)*-90}deg)`;s.opacity=clamp(p*3);break;
 case'flipback':s.transform=base+`perspective(1200px) rotateY(${e*180}deg)`;break;
 case'ring':{const L=a.L;a.el.style.strokeDasharray=L;a.el.style.strokeDashoffset=L*(1-e*a.to);break}
 case'class':a.el.classList.toggle(a.c,lt>=a.t);break;
 case'pulse':{const q=lt-a.t;s.transform=base+`scale(${q>0?1+.06*Math.sin(q*5):1})`;break}
 }}
// scene registry
const B={};
function S(sc,cls){const root=el('div','scene');const cam=el('div','cam '+(cls||'paper'));root.appendChild(cam);const o={root,cam,an:[],ticks:[],sc,dur:sc.end-sc.start,src:sc.scene.src||null,imgs:[]};
 o.A=(e,k,t,d,extra)=>{const a=Object.assign({el:e,k,t:+t,d},extra||{});o.an.push(a);return e};
 return o}
function add(o,html,style,cls){const e=el('div','abs '+(cls||''),html,style);o.cam.appendChild(e);return e}
function drift(o,amp=.035){o.ticks.push(lt=>{const q=lt/o.dur;o.cam.style.transform=`scale(${1+amp*q}) translate(${Math.sin(lt*.35)*6}px,${Math.cos(lt*.3)*4}px)`})}
function floaters(o,words,color){const box=el('div','abs','', 'inset:0');o.cam.appendChild(box);const fl=words.map((w,i)=>{const e=el('div','abs',esc(w),`left:${(i*397)%1700+60}px;top:${(i*263)%880+80}px;font:700 ${30+(i*7)%26}px 'NS';color:${color};opacity:.13;white-space:nowrap`);box.appendChild(e);return e});o.ticks.push(lt=>fl.forEach((e,i)=>{e.style.transform=`translate(${Math.sin(lt*.25+i)*30}px,${-lt*(6+i%5*2)}px) rotate(${(i%2?-1:1)*4}deg)`}))}
function icon(name,size=180,color='#14254A'){const s=sv('svg',{width:size,height:size,viewBox:'0 0 100 100',fill:'none',stroke:color,'stroke-width':4,'stroke-linecap':'round','stroke-linejoin':'round'});const P={
 book:['M10 22 Q30 14 50 24 Q70 14 90 22 V80 Q70 72 50 82 Q30 72 10 80 Z','M50 24 V82','M20 34 H40','M20 44 H40','M60 34 H80','M60 44 H80'],
 flask:['M38 12 H62','M42 12 V40 L20 84 Q18 90 26 90 H74 Q82 90 80 84 L58 40 V12','M28 70 H72','M40 60 a3 3 0 1 0 1 0','M55 76 a4 4 0 1 0 1 0'],
 novel:['M22 12 H76 V88 H22 Z','M30 12 V88','M40 30 H68','M40 40 H68','M40 50 H60','M60 70 l6 8 l12 -16'],
 target:['M50 10 a40 40 0 1 0 0.1 0','M50 26 a24 24 0 1 0 0.1 0','M50 42 a8 8 0 1 0 0.1 0','M50 50 L86 14','M78 14 H86 V22'],
 scale:['M50 14 V86','M30 86 H70','M18 30 H82','M18 30 L8 56 H28 Z','M82 30 L72 56 H92 Z','M50 14 a4 4 0 1 0 .1 0'],
 brain:['M48 18 Q30 10 22 26 Q8 30 14 48 Q6 62 22 70 Q26 86 46 82 Z','M52 18 Q70 10 78 26 Q92 30 86 48 Q94 62 78 70 Q74 86 54 82 Z','M30 40 Q40 44 38 56','M70 40 Q60 44 62 56'],
 gift:['M14 40 H86 V56 H14 Z','M20 56 V88 H80 V56','M50 40 V88','M50 40 Q30 18 26 32 Q24 40 50 40','M50 40 Q70 18 74 32 Q76 40 50 40'],
 bulb:['M50 12 Q24 12 24 40 Q24 54 38 64 V74 H62 V64 Q76 54 76 40 Q76 12 50 12 Z','M40 82 H60','M43 90 H57','M44 46 L50 54 L56 46'],
 glass:['M42 42 m-26 0 a26 26 0 1 0 52 0 a26 26 0 1 0 -52 0','M61 61 L88 88'],
 cal:['M14 22 H86 V88 H14 Z','M14 38 H86','M32 12 V28','M68 12 V28','M30 56 l8 8 l16 -18']};
 const paths=(P[name]||P.book).map(d=>{const p=sv('path',{d});s.appendChild(p);return p});return {svg:s,paths}}
function drawIcon(o,ic,t,d=1.2){ic.paths.forEach((p,i)=>o.A(p,'draw',t+i*.12,d))}
function srcTag(o,txt){o.src=txt}
function kicker(o,text,x,y,t,color){const e=add(o,`<span class="chip" style="background:${color||'var(--navy)'}">${esc(text)}</span>`,`left:${x}px;top:${y}px`);o.A(e,'left',t,.45);return e}


// phóng nhẹ khi rung để không hở mép đen; chỉ dọn quanh mốc để nhiều shake trong một cảnh không xóa nhau
function shake(o,t){o.ticks.push(lt=>{const q=lt-t;if(q>0&&q<.45){o.root.style.translate=`${Math.sin(q*90)*16*(1-q/.45)}px 0`;o.root.style.scale='1.035'}else if(q>=.45&&q<.55||q<=0&&q>-.1){o.root.style.translate='';o.root.style.scale=''}})}
