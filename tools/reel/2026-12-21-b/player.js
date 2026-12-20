// ---------- player ----------
let TL,SC=[];const TR=['panel','slide','panel','zoom','panel','slide','wipe'];
function build(tl){TL=tl;const layers=document.getElementById('layers');
 tl.scenes.forEach((sc,i)=>{const o=S(sc);(B[sc.t]||B.fact)(o);o.tr=TR[i%TR.length];layers.appendChild(o.root);SC.push(o)})}
function render(o,lt){o.root.style.display='block';o.an.forEach(a=>ap(a,lt));o.ticks.forEach(f=>f(lt))}
function trans(o,p){const e=eo(p);const s=o.root.style;s.clipPath='';s.transform='';s.opacity=1;s.filter='';
 if(p>=1)return;switch(o.tr){case'wipe':s.clipPath=`inset(0 0 ${(1-e)*100}% 0)`;break;case'zoom':s.transform=`scale(${1.3-.3*e})`;s.opacity=e;break;case'slide':s.transform=`translateX(${(1-e)*1080}px) rotate(${(1-e)*6}deg)`;break;case'page':s.transformOrigin='0 50%';s.transform=`perspective(2400px) rotateY(${(1-e)*-80}deg)`;s.opacity=Math.min(1,e*2);break;case'belt':s.transform=`translateX(${(e-1)*1080}px) skewX(${(1-e)*-8}deg)`;break;case'crack':s.clipPath=`polygon(50% 45%,${50+60*e}% ${45-60*e}%,${50+80*e}% ${45+40*e}%,${50+30*e}% ${45+70*e}%,${50-50*e}% ${45+70*e}%,${50-80*e}% ${45+10*e}%,${50-40*e}% ${45-60*e}%)`;if(e>.98)s.clipPath='';break;case'tear':{const X=e*108;const pts=['0 0'];for(let k=0;k<=20;k++)pts.push(`${X-(k%2?4:0)}% ${k*5}%`);pts.push('0 100%');s.clipPath=`polygon(${pts.join(',')})`;if(e>.98)s.clipPath='';break}case'panel':{const w=e*100;s.clipPath=`polygon(0 0,${w}% 0,${w-8*(1-e)}% 100%,0 100%)`;s.transform=`translateX(${(1-e)*-60}px)`;if(e>.98){s.clipPath='';s.transform=''}break}case'iris':s.clipPath=`circle(${e*120}% at 50% 45%)`;break;case'ink':s.clipPath=`circle(${e*130}% at 50% 40%)`;break}}
let lastSrc=null;
window.seek=async function(t){const k=SC.findIndex(o=>t>=o.sc.start&&t<o.sc.end);const i=k<0?SC.length-1:k;
 SC.forEach(o=>o.root.style.display='none');const o=SC[i];const lt=t-o.sc.start;const TD=.5;const waits=[];
 if(i>0&&lt<TD){const pr=SC[i-1];render(pr,pr.dur-.001);pr.root.style.zIndex=1;pr.root.style.clipPath='';pr.root.style.transform='';pr.root.style.opacity=1;pr.root.style.filter='';waits.push(...setImgs(pr,pr.dur-.001))}
 o.root.style.zIndex=2;render(o,lt);trans(o,lt/TD);waits.push(...setImgs(o,lt));
 const src=document.getElementById('src');if(o.src&&lt>.4){src.style.display='block';if(lastSrc!==o.src){src.innerHTML='<b>NGUỒN</b>'+esc(o.src);lastSrc=o.src}src.style.opacity=clamp((lt-.4)/.4)}else src.style.display='none';
 // subtitles
 const sub=document.getElementById('sub');const c=TL.cues.find(c=>t>=c.s-.05&&t<c.e);
 if(c){if(sub._c!==c){sub.innerHTML='<span class="box">'+c.w.map(w=>`<i>${esc(w[0])}</i>`).join(' ')+'</span>';sub._c=c}const is=sub.querySelectorAll('i');c.w.forEach((w,j)=>{is[j].className=t>=w[1]&&t<w[2]+.12?'on':''})}else{sub.innerHTML='';sub._c=null}
 await Promise.all(waits)}
function setImgs(o,lt){return o.imgs.map(im=>{const f=Math.min(im.n,Math.floor(lt*FPS)+1);const s=im.dir+'f_'+String(f).padStart(5,'0')+'.jpg';if(im.img._s===s)return Promise.resolve();im.img._s=s;im.img.src=s;return im.img.decode().catch(()=>{})})}
window.boot=async function(tl){build(tl);await document.fonts.ready;return true}
