// Sân khấu rối dây: hình dùng chung cho reel.html và thumb.html
const INK='#2a1216',RED='#a3122a',GOLD='#f2b93b',CRM='#fff3d9',OK='#0f7a52',NO='#cf1f33',WOOD='#e3a869',BLUE='#1f5fa8';
const sg=(w,h,vb,s,st='')=>`<svg width="${w}" height="${h}" viewBox="${vb}" style="display:block;overflow:visible;${st}">${s}</svg>`;
const O=`stroke="${INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"`;
const HAIR={
 quiff:`<path d="M80 92 Q70 30 128 30 Q150 4 206 26 Q236 48 220 94 Q206 62 160 66 Q110 70 80 92Z" fill="#33201c" ${O}/>`,
 hat:`<path d="M84 60 H216 L206 -44 Q150 -60 94 -44Z" fill="#26333f" ${O}/><rect x="86" y="30" width="128" height="24" fill="${NO}" ${O}/><rect x="56" y="54" width="188" height="20" rx="10" fill="#26333f" ${O}/>`,
 bun:`<circle cx="150" cy="14" r="32" fill="#6b3b22" ${O}/><path d="M76 110 Q66 34 150 32 Q234 34 224 110 Q206 66 150 68 Q94 66 76 110Z" fill="#6b3b22" ${O}/>`,
 nurse:`<path d="M76 120 Q62 40 150 40 Q238 40 224 120 Q206 70 150 72 Q94 70 76 120Z" fill="#8a3f1e" ${O}/><path d="M96 54 L88 4 Q150 -18 212 4 L204 54 Q150 36 96 54Z" fill="#fff" ${O}/><path d="M150 6 V38 M134 22 H166" stroke="${NO}" stroke-width="11"/>`,
 chef:`<path d="M96 64 V24 Q58 16 72 -18 Q90 -46 118 -30 Q150 -66 182 -30 Q214 -46 230 -14 Q236 18 204 24 V64Z" fill="#fff" ${O}/><path d="M122 58 V34 M150 58 V30 M178 58 V34" stroke="#d9cbb0" stroke-width="5"/>`,
 grad:`<path d="M82 100 Q72 44 150 44 Q228 44 218 100 Q200 74 150 74 Q100 74 82 100Z" fill="#33201c" ${O}/><path d="M150 -14 L250 28 L150 66 L50 28Z" fill="#26407a" ${O}/><path d="M236 32 V84" stroke="${GOLD}" stroke-width="7"/><circle cx="236" cy="90" r="10" fill="${GOLD}" ${O}/>`,
 helmet:`<path d="M80 66 Q82 -4 150 -6 Q218 -4 220 66Z" fill="#ffc928" ${O}/><rect x="60" y="58" width="180" height="18" rx="9" fill="#ffc928" ${O}/><path d="M136 -4 V56 H164 V-4" fill="#ffe38a" ${O}/>`,
 straw:`<ellipse cx="150" cy="58" rx="116" ry="22" fill="#ecc668" ${O}/><path d="M92 54 Q100 -8 150 -8 Q200 -8 208 54Z" fill="#ecc668" ${O}/><path d="M94 42 Q150 58 206 42" stroke="${NO}" stroke-width="12" fill="none"/>`,
 long:`<path d="M70 190 Q52 30 150 30 Q248 30 230 190 L206 190 Q216 84 150 70 Q84 84 94 190Z" fill="#4a2a66" ${O}/><path d="M96 56 q16 -26 40 -6 q-10 22 -40 6Z" fill="${NO}" ${O}/>`};
const ITEM={
 cup:`<path d="M-34 -58 H34 L26 14 H-26Z" fill="#fff" ${O}/><path d="M34 -44 q34 0 26 26 q-6 16 -30 14" fill="none" ${O}/><path d="M-30 -48 H30 L28 -34 H-28Z" fill="#6b3b22"/><path class="stm" d="M-12 -72 q-12 -18 0 -34 M12 -72 q-12 -18 0 -34" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>`,
 phone:`<rect x="-22" y="-58" width="44" height="84" rx="9" fill="#26333f" ${O}/><rect x="-14" y="-46" width="28" height="54" fill="#8fe0ff"/>`,
 pan:`<path d="M0 0 L54 -10" stroke="${INK}" stroke-width="18" stroke-linecap="round"/><path d="M48 -34 H190 Q186 22 120 22 Q54 22 48 -34Z" fill="#46525c" ${O}/><g class="egg"><path d="M76 -40 q10 -24 40 -16 q34 -14 46 10 q4 16 -40 14 q-40 4 -46 -8Z" fill="#fff" ${O}/><circle cx="118" cy="-46" r="12" fill="#ffb51f"/></g>`,
 hammer:`<path d="M0 26 L0 -70" stroke="#a9672d" stroke-width="16" stroke-linecap="round"/><rect x="-40" y="-104" width="82" height="42" rx="8" fill="#7d8a94" ${O}/>`,
 book:`<path d="M-44 -50 H44 V16 H-44Z" fill="${NO}" ${O}/><path d="M-30 -32 H30 M-30 -14 H20" stroke="#fff" stroke-width="7"/>`,
 needle:`<g transform="rotate(35)"><rect x="-12" y="-64" width="24" height="56" fill="#dff6ff" ${O}/><rect x="-12" y="-36" width="24" height="28" fill="#6fd3f2"/><path d="M0 -8 V18 M-16 -76 H16 M0 -76 V-64" ${O} fill="none"/></g>`,
 qm:`<text x="0" y="-6" text-anchor="middle" font-family="Big Shoulders Display" font-weight="800" font-size="130" fill="${GOLD}" stroke="${INK}" stroke-width="12" paint-order="stroke">?</text>`};
// rối: opt {hair,body,skin,eyes,st(ria),apron,item,itemL}
const pup=(w,p)=>{const k=p.skin||'#f0bd8a';const brow=p.brow||0;
 return sg(w,w*1.9,'0 0 300 570',`<g class="str" stroke="${p.str||'#f6dfae'}" stroke-width="4"><path d="M150 40 V-1500"/><path class="sL"/><path class="sR"/></g>
 <g class="legs">${[112,188].map((x,i)=>`<g class="leg${i}"><rect x="${x-19}" y="352" width="38" height="78" rx="16" fill="${p.leg||'#33415c'}" ${O}/><circle cx="${x}" cy="436" r="13" fill="${WOOD}" ${O}/><rect x="${x-18}" y="446" width="36" height="78" rx="16" fill="${p.leg||'#33415c'}" ${O}/><path d="M${x-22} 548 q-4 -34 22 -34 q42 4 44 34Z" fill="#5a2b18" ${O} ${i?'':`transform="translate(${2*x} 0) scale(-1 1)"`}/></g>`).join('')}</g>
 <path d="M90 214 H210 L224 372 Q150 392 76 372Z" fill="${p.body}" ${O}/>${p.apron?`<path d="M108 250 H192 L206 366 Q150 380 94 366Z" fill="${p.apron}" ${O}/>`:`<path d="M150 218 V374" stroke="${INK}" stroke-width="4" opacity=".5"/><circle cx="162" cy="268" r="7" fill="${GOLD}"/><circle cx="162" cy="306" r="7" fill="${GOLD}"/><circle cx="162" cy="344" r="7" fill="${GOLD}"/>`}
 ${p.tie?`<path d="M150 224 L112 204 V246Z M150 224 L188 204 V246Z" fill="${p.tie}" ${O}/>`:''}${p.steth?`<path d="M118 216 Q116 300 150 302 Q186 300 182 216 M150 302 v18" fill="none" stroke="#26333f" stroke-width="7"/><circle cx="150" cy="330" r="13" fill="#b9c6cf" ${O}/>`:''}
 <g class="hd"><rect x="134" y="176" width="32" height="40" fill="${WOOD}" ${O}/><rect x="80" y="42" width="140" height="144" rx="56" fill="${k}" ${O}/>
 <circle cx="104" cy="134" r="14" fill="#e8604a" opacity=".55"/><circle cx="196" cy="134" r="14" fill="#e8604a" opacity=".55"/>
 <g class="e1"><circle cx="124" cy="104" r="15" fill="#fff" ${O}/><circle cx="176" cy="104" r="15" fill="#fff" ${O}/><circle cx="${124+(p.look||0)}" cy="105" r="7" fill="${INK}"/><circle cx="${176+(p.look||0)}" cy="105" r="7" fill="${INK}"/></g>
 <path d="M106 ${80+brow} Q124 ${70-brow*.4} 140 ${80-brow} M194 ${80+brow} Q176 ${70-brow*.4} 160 ${80-brow}" stroke="${INK}" stroke-width="8" fill="none" stroke-linecap="round"/>
 <path d="M150 112 v16 q0 8 -8 8" stroke="#a9672d" stroke-width="7" fill="none" stroke-linecap="round"/>
 <path class="mo" d="M124 148 H176 V156 H124Z" fill="#6b1420" ${O}/><g class="jaw"><path d="M120 152 H180 V166 Q150 192 120 166Z" fill="${k}" ${O}/></g>
 ${p.st?`<path d="M150 138 Q128 126 104 146 Q128 160 150 146 Q172 160 196 146 Q172 126 150 138Z" fill="#5a3a24" ${O}/>`:''}${HAIR[p.hair]}</g>
 <g class="aL"><rect x="78" y="222" width="34" height="126" rx="17" fill="${p.arm||p.body}" ${O}/><circle cx="95" cy="352" r="19" fill="${k}" ${O}/></g>
 <g class="aR"><rect x="188" y="222" width="34" height="126" rx="17" fill="${p.arm||p.body}" ${O}/><circle cx="205" cy="352" r="19" fill="${k}" ${O}/></g>
 <g class="iL">${p.itemL?ITEM[p.itemL]:''}</g><g class="iR">${p.item?ITEM[p.item]:''}</g>`)};
// góc tay: 0 = buông, 180 = giơ thẳng lên; dương = dang ra ngoài
function pose(e,o){const q=c=>e.querySelector('.'+c),rad=Math.PI/180;const aL=o.L||0,aR=o.R||0;
 q('aL').setAttribute('transform',`rotate(${aL} 95 236)`);q('aR').setAttribute('transform',`rotate(${-aR} 205 236)`);
 const hl=[95-Math.sin(aL*rad)*116,236+Math.cos(aL*rad)*116],hr=[205+Math.sin(aR*rad)*116,236+Math.cos(aR*rad)*116];
 q('sL').setAttribute('d',`M${hl} L${hl[0]*.8+10} -1500`);q('sR').setAttribute('d',`M${hr} L${hr[0]*.8+50} -1500`);
 q('iL').setAttribute('transform',`translate(${hl}) rotate(${o.il||0})`);q('iR').setAttribute('transform',`translate(${hr}) rotate(${o.ir||0})`);
 q('hd').setAttribute('transform',`rotate(${o.h||0} 150 200)`);const j=(o.jaw||0)*20;q('jaw').setAttribute('transform',`translate(0 ${j})`);q('mo').setAttribute('d',`M124 148 H176 V${156+j} H124Z`);
 q('leg0').setAttribute('transform',`rotate(${o.l0||0} 112 356)`);q('leg1').setAttribute('transform',`rotate(${o.l1||0} 188 356)`);q('e1').setAttribute('transform',o.wide?'translate(-60 -42) scale(1.4)':'');return e}
const WHO={hung:{hair:'quiff',body:'#ee7a2b',look:-3,item:'cup'},khach:{hair:'hat',body:'#1f7a68',st:1,tie:NO,look:3},me:{hair:'bun',body:'#8752a8',apron:'#ffd9e0',itemL:'phone'},yta:{hair:'nurse',body:'#ffffff',arm:'#bfe9f5',steth:1,item:'needle',leg:'#bfe9f5'},dau:{hair:'chef',body:'#ffffff',tie:NO,item:'pan'},sv:{hair:'grad',body:'#2f7fd1',itemL:'book',leg:'#4a3a2a'},tho:{hair:'helmet',body:'#ee7a2b',item:'hammer'},nong:{hair:'straw',body:'#5a9e3e',st:1},chi:{hair:'long',body:'#e0527a',leg:'#4a2a66'}};
const drape=(w,h,n)=>{let s='';const c=w/n;for(let i=0;i<n;i++)s+=`<path d="M${i*c} 0 H${(i+1)*c} V${h-10} Q${(i+.5)*c} ${h+26} ${i*c} ${h-10}Z" fill="${i%2?'#8c0f24':'#b51830'}"/><path d="M${(i+.3)*c} 0 V${h}" stroke="#d63a4c" stroke-width="${c*.12}" opacity=".45"/>`;return sg(w,h,`0 0 ${w} ${h}`,s+`<path d="M0 ${h-34} H${w}" stroke="${GOLD}" stroke-width="14"/><path d="M0 ${h-14} H${w}" stroke="${GOLD}" stroke-width="22" stroke-dasharray="6 6"/>`)};
const valance=()=>sg(1160,270,'0 0 1160 270',[...Array(5)].map((_,i)=>`<path d="M${i*232} 0 H${(i+1)*232} V110 Q${i*232+116} 290 ${i*232} 110Z" fill="${i%2?'#8c0f24':'#b51830'}"/><path d="M${i*232+50} 0 Q${i*232+70} 120 ${i*232+116} 194 M${i*232+182} 0 Q${i*232+162} 120 ${i*232+116} 194" stroke="#d63a4c" stroke-width="9" fill="none" opacity=".5"/><path d="M${(i+1)*232} 110 Q${i*232+116} 290 ${i*232} 110" fill="none" stroke="${GOLD}" stroke-width="16"/>`).join('')+`<rect width="1160" height="34" fill="${GOLD}"/>`);
const crowd=()=>sg(1160,330,'0 0 1160 330',[0,1,2,3,4,5,6].map(i=>`<circle cx="${70+i*170}" cy="${110+(i%2)*22}" r="66" fill="#1a0a10"/><path d="M${-40+i*170} 330 Q${-30+i*170} ${170+(i%2)*22} ${70+i*170} ${170+(i%2)*22} Q${170+i*170} ${170+(i%2)*22} ${180+i*170} 330Z" fill="#1a0a10"/>${i%3==1?`<path d="M${30+i*170} ${60+(i%2)*22} l-14 -44 40 26 M${110+i*170} ${60+(i%2)*22} l14 -44 -40 26" fill="#1a0a10"/>`:''}`).join(''));
