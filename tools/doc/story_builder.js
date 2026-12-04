// ---------- story characters ----------
const SKIN='#F6CDA0',MOUTH='#7a2e1f';
const WHO={
 ty:{name:'Tý',shirt:'#ffffff',pants:'#14254A',hair:'#1d1d1d'},
 teo:{name:'Tèo',shirt:'#3d7dd8',pants:'#a88a5a',hair:'#1d1d1d'},
 mai:{name:'Cô Mai',shirt:'#1f8a70',pants:'#1f8a70',hair:'#1d1d1d'},
 jack:{name:'Jack',shirt:'#2a9d8f',pants:'#3a3a48',hair:'#E9C46A'}};
const MOODS=['happy','confused','shock','think','proud','sad'];
function faceSVG(m){
 const eye=(x,y,r)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#222"/><circle cx="${x+3}" cy="${y-3}" r="${r/3}" fill="#fff"/>`;
 let eyes=`<g class="eyes">${eye(122,165,9)}${eye(178,165,9)}</g>`,mouth='',brows='';
 if(m=='happy'){mouth=`<path d="M128 198 Q150 228 172 198 Z" fill="${MOUTH}"/>`;brows=`<path d="M108 140 Q122 132 136 140 M164 140 Q178 132 192 140" stroke="#3a2a20" stroke-width="5" fill="none" stroke-linecap="round"/>`}
 if(m=='confused'){mouth=`<path d="M132 210 Q141 202 150 210 T168 206" stroke="${MOUTH}" stroke-width="5" fill="none" stroke-linecap="round"/>`;brows=`<path d="M108 144 L136 144 M164 136 Q178 122 194 132" stroke="#3a2a20" stroke-width="5" fill="none" stroke-linecap="round"/>`}
 if(m=='shock'){eyes=`<g class="eyes">${eye(122,163,12)}${eye(178,163,12)}</g>`;mouth=`<ellipse cx="150" cy="212" rx="12" ry="16" fill="${MOUTH}"/>`;brows=`<path d="M106 132 Q122 122 138 132 M162 132 Q178 122 194 132" stroke="#3a2a20" stroke-width="5" fill="none" stroke-linecap="round"/>`}
 if(m=='think'){eyes=`<g class="eyes">${eye(126,158,9)}${eye(182,158,9)}</g>`;mouth=`<path d="M140 208 H164" stroke="${MOUTH}" stroke-width="5" stroke-linecap="round"/>`;brows=`<path d="M108 138 Q122 130 136 136 M164 134 Q178 128 192 138" stroke="#3a2a20" stroke-width="5" fill="none" stroke-linecap="round"/>`}
 if(m=='proud'){eyes=`<g class="eyes"><path d="M110 168 Q122 154 134 168 M166 168 Q178 154 190 168" stroke="#222" stroke-width="6" fill="none" stroke-linecap="round"/></g>`;mouth=`<path d="M124 196 Q150 234 176 196 Z" fill="${MOUTH}"/><path d="M134 200 Q150 208 166 200" stroke="#fff" stroke-width="5" fill="none"/>`;brows=`<path d="M108 138 Q122 130 136 138 M164 138 Q178 130 192 138" stroke="#3a2a20" stroke-width="5" fill="none" stroke-linecap="round"/>`}
 if(m=='sad'){mouth=`<path d="M132 212 Q150 196 168 212" stroke="${MOUTH}" stroke-width="5" fill="none" stroke-linecap="round"/>`;brows=`<path d="M108 136 L136 144 M164 144 L192 136" stroke="#3a2a20" stroke-width="5" fill="none" stroke-linecap="round"/>`}
 return `<g class="m-${m}" style="display:none">${brows}${eyes}<g class="mo">${mouth}</g></g>`}
function charSVG(who){const w=WHO[who];let back='',hair='',extra='',body='';
 if(who=='mai'){back=`<path d="M70 160 Q60 62 150 68 Q240 62 230 160 L238 330 Q150 350 62 330 Z" fill="${w.hair}"/>`;
  hair=`<path d="M72 156 Q74 70 150 70 Q226 70 228 156 Q200 104 150 100 Q110 104 72 156 Z" fill="${w.hair}"/>`;
  extra=`<g fill="none" stroke="#333" stroke-width="4"><circle cx="122" cy="165" r="21"/><circle cx="178" cy="165" r="21"/><path d="M143 163 H157"/></g>`;
  body=`<path d="M90 255 Q150 236 210 255 L236 532 H64 Z" fill="${w.shirt}"/><path d="M150 250 V532" stroke="rgba(0,0,0,.12)" stroke-width="4"/>`}
 else{body=`<rect x="112" y="420" width="32" height="118" rx="12" fill="${w.pants}"/><rect x="156" y="420" width="32" height="118" rx="12" fill="${w.pants}"/><rect x="85" y="250" width="130" height="190" rx="40" fill="${w.shirt}" stroke="rgba(0,0,0,.12)" stroke-width="3"/>`;
  if(who=='ty'){hair=`<path d="M72 152 Q74 72 150 72 Q226 72 228 152 Q214 112 150 108 Q86 112 72 152 Z" fill="${w.hair}"/><path d="M150 76 Q136 34 162 16 Q156 44 178 50 Q160 60 150 76 Z" fill="${w.hair}"/>`;
   extra=`<path d="M124 254 L176 254 L150 306 Z" fill="#E4572E"/><path d="M150 262 L136 330 L150 320 L162 330 Z" fill="#c9431f"/>`}
  if(who=='teo'){hair=`<path d="M74 140 Q76 64 150 64 Q224 64 226 140 Z" fill="#E4572E"/><path d="M200 132 Q262 128 272 146 Q230 150 196 146 Z" fill="#c9431f"/><circle cx="150" cy="66" r="9" fill="#c9431f"/>`}
  if(who=='jack'){hair=`<path d="M72 150 L80 96 L100 108 L108 76 L128 96 L144 66 L160 94 L178 70 L190 100 L212 84 L216 112 L230 120 L228 150 Q212 110 150 108 Q88 110 72 150 Z" fill="${w.hair}"/>`;
   extra=`<g fill="#c98a5a" opacity=".6"><circle cx="112" cy="190" r="3"/><circle cx="122" cy="196" r="3"/><circle cx="182" cy="196" r="3"/><circle cx="192" cy="190" r="3"/></g>`}}
 const arms=`<g class="armL"><rect x="58" y="262" width="32" height="140" rx="16" fill="${w.shirt}" stroke="rgba(0,0,0,.12)" stroke-width="3"/><circle cx="74" cy="408" r="17" fill="${SKIN}"/></g><g class="armR" style="transform-origin:226px 272px"><rect x="210" y="262" width="32" height="140" rx="16" fill="${w.shirt}" stroke="rgba(0,0,0,.12)" stroke-width="3"/><circle cx="226" cy="408" r="17" fill="${SKIN}"/></g>`;
 const shoes=`<ellipse cx="124" cy="540" rx="28" ry="12" fill="#2b2b2b"/><ellipse cx="176" cy="540" rx="28" ry="12" fill="#2b2b2b"/>`;
 return `<svg viewBox="0 0 300 560" width="321" height="600" style="overflow:visible"><ellipse cx="150" cy="550" rx="100" ry="13" fill="rgba(0,0,0,.13)"/>${back}${shoes}${body}${arms}<rect x="134" y="222" width="32" height="36" fill="${SKIN}"/>${who=='ty'?extra:''}<circle cx="72" cy="166" r="16" fill="${SKIN}"/><circle cx="228" cy="166" r="16" fill="${SKIN}"/><circle cx="150" cy="160" r="78" fill="${SKIN}"/><circle cx="104" cy="194" r="13" fill="#f29b8b" opacity=".35"/><circle cx="196" cy="194" r="13" fill="#f29b8b" opacity=".35"/>${MOODS.map(faceSVG).join('')}<g class="talk" style="display:none"><ellipse cx="150" cy="208" rx="16" ry="11" fill="${MOUTH}"/></g>${hair}${who!='ty'?extra:''}</svg>`}
function placeSVG(p){
 const W=1920,H=1080;let g='';
 const floor=`<rect x="0" y="880" width="${W}" height="200" fill="rgba(20,37,74,.07)"/><path d="M0 880 H${W}" stroke="rgba(20,37,74,.25)" stroke-width="4"/>`;
 if(p=='class'){g=`<rect x="520" y="70" width="880" height="360" rx="10" fill="#8a5a33"/><rect x="540" y="90" width="840" height="320" fill="#2f4f46"/><path d="M600 150 h200 M600 200 h300 M600 250 h160" stroke="rgba(255,255,255,.25)" stroke-width="6" stroke-linecap="round"/><rect x="560" y="410" width="800" height="14" fill="#6b4426"/>${floor}`}
 if(p=='cafe'){g=`<rect x="80" y="80" width="420" height="300" rx="14" fill="#2b2b2b"/><text x="290" y="150" text-anchor="middle" font-family="PH" font-size="54" fill="#F2B705">MENU</text><path d="M130 200 h320 M130 250 h260 M130 300 h300" stroke="rgba(255,255,255,.35)" stroke-width="6" stroke-linecap="round"/>${[700,1100,1500].map(x=>`<path d="M${x} 0 V120" stroke="#555" stroke-width="4"/><path d="M${x-60} 170 Q${x} 100 ${x+60} 170 Z" fill="#F2B705"/>`).join('')}<rect x="0" y="700" width="${W}" height="40" fill="#8a5a33"/><rect x="0" y="740" width="${W}" height="340" fill="#a8774a"/>`}
 if(p=='home'){g=`<rect x="1380" y="120" width="380" height="320" rx="8" fill="#cfe6f5" stroke="#8a5a33" stroke-width="18"/><path d="M1570 120 V440 M1380 280 H1760" stroke="#8a5a33" stroke-width="10"/><circle cx="1690" cy="190" r="34" fill="#F2B705"/><rect x="120" y="640" width="260" height="290" rx="10" fill="#1f8a70" opacity=".25"/><path d="M250 640 Q180 520 250 470 Q320 520 250 640" fill="#1f8a70" opacity=".6"/>${floor}`}
 if(p=='exam'){g=`<circle cx="1700" cy="180" r="90" fill="#fff" stroke="#14254A" stroke-width="10"/><path d="M1700 180 V120 M1700 180 L1740 200" stroke="#14254A" stroke-width="8" stroke-linecap="round"/>${[260,700,1140].map(x=>`<rect x="${x}" y="760" width="360" height="30" rx="6" fill="#8a5a33"/><rect x="${x+20}" y="790" width="20" height="140" fill="#6b4426"/><rect x="${x+320}" y="790" width="20" height="140" fill="#6b4426"/>`).join('')}${floor}`}
 return `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0">${g}</svg>`}
function stressWord(w,big){return w.split(/([·\- ])/).map(p=>p==='·'||p==='-'?'<span style="opacity:.35">·</span>':p===' '?' ':(p===p.toUpperCase()&&/[A-Z]{2}/.test(p)?`<span style="color:#E4572E;font-size:1.22em">${esc(p)}</span>`:esc(p))).join('')}
B.story=o=>{const s=o.sc.scene;o.cam.className='cam paper';drift(o,.02);if(s.src)o.src=s.src;
 if(s.place){const bg=add(o,placeSVG(s.place),'left:0;top:0;width:1920px;height:1080px');o.A(bg,'fade',0,.4)}
 if(s.caption){const c=add(o,`<span class="chip" style="background:#E4572E">${esc(s.caption)}</span>`,'left:150px;top:44px');o.A(c,'left',.05,.4)}
 const big=s.big;const n=s.chars.length;
 const xs=big?(n==1?[1420]:[1200,1640]):(n==1?[960]:n==2?[620,1300]:[480,960,1440]);
 const C={};
 s.chars.forEach((c,i)=>{const x=xs[i];const e=add(o,charSVG(c.who),`left:${x-160}px;top:${900-600}px;width:321px;height:600px`);
  if(c.flip)e.firstChild.style.transform='scaleX(-1)';
  const nm=add(o,esc(WHO[c.who].name),`left:${x-160}px;top:904px;width:321px;text-align:center;font:800 30px MS;color:#14254A;letter-spacing:.06em;opacity:.0`);
  o.A(e,'up',(c.at!=null?c.at:.1+i*.15),.5);o.A(nm,'fade',(c.at!=null?c.at:.1+i*.15)+.3,.4);
  const mark=add(o,'',`left:${x+70}px;top:${900-640}px;font:400 110px AN;color:#E4572E`);
  C[c.who]={e,x,i,mood:c.mood||'happy',moods:[{t:-1,m:c.mood||'happy'}],bub:[],mark}});
 (s.moods||[]).forEach(m=>C[m.who].moods.push({t:m.at,m:m.mood}));
 Object.values(C).forEach(c=>c.moods.sort((a,b)=>a.t-b.t));
 (s.bubbles||[]).forEach(b=>{const c=C[b.who];const wmax=n>=3?440:big?600:600;
  let bx=c.x;const y=big?(c.i==0?120:250):(n>=3&&c.i==1?230:120);
  const lo=big?960:40;bx=Math.max(lo+wmax/2,Math.min(1880-wmax/2,bx));
  const tail=c.x-(bx-wmax/2);
  const e=add(o,`<div style="position:relative;display:inline-block;max-width:${wmax}px;background:#fff;border:5px solid #14254A;border-radius:28px;padding:18px 30px;font:400 50px/1.2 PH;color:#14254A;box-shadow:6px 8px 0 rgba(20,37,74,.18)">${b.en?stressWord(b.text):esc(b.text)}<div style="position:absolute;left:${Math.max(30,Math.min(wmax-60,tail-20))}px;bottom:-30px;width:0;height:0;border-left:20px solid transparent;border-right:20px solid transparent;border-top:30px solid #14254A"></div></div>`,`left:${bx-wmax/2}px;top:${y}px;width:${wmax}px;text-align:center`);
  o.A(e,'pop',b.at,.35);c.bub.push({t:b.at,e})});
 Object.values(C).forEach(c=>{c.bub.sort((a,b)=>a.t-b.t);c.bub.forEach((b,k)=>{const nx=c.bub[k+1];if(nx)o.ticks.push(lt=>{if(lt>=nx.t)b.e.style.display='none';else b.e.style.display=''})})});
 if(big){const rows=big.rows.map((r,k)=>`<div class="bigrow" style="opacity:0;margin:18px 0"><div style="font:400 100px/1.1 AN;color:#14254A">${stressWord(r.w)}</div><div style="font:600 40px BV;color:#555">${esc(r.m||'')}</div></div>`).join('');
  const card=add(o,`<div class="card" style="padding:36px 46px;position:relative"><div class="tape"></div>${big.title?`<div class="lbl" style="color:#E4572E;margin-bottom:6px">${esc(big.title)}</div>`:''}${rows}</div>`,'left:120px;top:190px;width:800px');o.A(card,'up',big.rows[0].at-.25,.45,{base:'rotate(-1.5deg) '});
  card.querySelectorAll('.bigrow').forEach((r,k)=>o.A(r,'left',big.rows[k].at,.4))}
 o.ticks.push(lt=>{Object.values(C).forEach(c=>{let m=c.moods[0].m;c.moods.forEach(x=>{if(lt>=x.t)m=x.m});
  const svg=c.e.firstChild;MOODS.forEach(k=>{svg.querySelector('.m-'+k).style.display=k==m?'':'none'});
  const talking=c.bub.some(b=>lt>=b.t&&lt<b.t+1.6);const open=talking&&Math.floor(lt*7)%2==0;
  svg.querySelector('.talk').style.display=open?'':'none';svg.querySelector('.m-'+m+' .mo').style.display=open?'none':'';
  const blink=((lt+c.i*1.3)%3.4)<.12;svg.querySelectorAll('.eyes').forEach(g=>{g.style.transformOrigin='150px 165px';g.style.transform=blink?'scaleY(.1)':''});
  svg.style.transform=(svg.style.transform.includes('scaleX')?'scaleX(-1) ':'')+`translateY(${Math.sin(lt*2.2+c.i)*5}px)`;
  svg.querySelector('.armR').style.transform=talking?`rotate(${-18+Math.sin(lt*6)*10}deg)`:'';
  c.mark.textContent=m=='confused'?'?':m=='shock'?'!':'';c.mark.style.transform=`rotate(${Math.sin(lt*3)*10}deg)`;
  c.mark.style.opacity=m=='confused'||m=='shock'?1:0;
  if(m=='think'&&!c.bulb&&n<3){c.bulb=icon('bulb',120,'#F2B705');const be=add(o,'',`left:${c.x+60}px;top:${900-680}px`);be.appendChild(c.bulb.svg);c.be=be}
  if(c.be)c.be.style.opacity=m=='think'?1:0;})});
};
