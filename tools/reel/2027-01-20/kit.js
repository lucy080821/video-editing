// Bộ hình isometric dùng chung cho reel.html và thumb.html
const C={IN:'#1f5fe0',ON:'#e85d04',AT:'#8e24aa',nv:'#14213d',ok:'#0b8a4a',no:'#d3162b'};
const I=(ox,oy,u)=>{const P=(x,y,z=0)=>[ox+(x-y)*.866*u,oy+(x+y)*.5*u-z*u];
 const pg=(pts,f,x='')=>`<polygon points="${pts.map(p=>p.map(v=>v.toFixed(1)).join()).join(' ')}" fill="${f}" ${x}/>`;
 const top=(x,y,z,w,d,f,e)=>pg([P(x,y,z),P(x+w,y,z),P(x+w,y+d,z),P(x,y+d,z)],f,e);
 const fy=(x,y,z,w,h,f,e)=>pg([P(x,y,z),P(x+w,y,z),P(x+w,y,z+h),P(x,y,z+h)],f,e);
 const fx=(x,y,z,d,h,f,e)=>pg([P(x,y,z),P(x,y+d,z),P(x,y+d,z+h),P(x,y,z+h)],f,e);
 const box=(x,y,z,w,d,h,c)=>fy(x,y+d,z,w,h,c[1])+fx(x+w,y,z,d,h,c[2])+top(x,y,z+h,w,d,c[0]);
 // vẽ phẳng trên mặt khối, 100 đơn vị = 1 ô; gốc ở góc trên bên trái của mặt
 const M=(m,p,s)=>`<g transform="matrix(${m.map(v=>(v*u/100).toFixed(4)).join()},${p[0].toFixed(1)},${p[1].toFixed(1)})">${s}</g>`;
 const Y=(x,y,z,s)=>M([.866,.5,0,1],P(x,y,z),s),X=(x,y,z,s)=>M([.866,-.5,0,1],P(x,y,z),s),T=(x,y,z,s)=>M([.866,.5,-.866,.5],P(x,y,z),s);
 return{P,pg,top,fy,fx,box,Y,X,T,u}};
const svg=(w,h,s,st='')=>`<svg class="deco" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" style="overflow:visible;display:block;${st}">${s}</svg>`;
const R=(x,y,w,h,f,r=0,e='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${e}/>`;
const PALS=[['#fff1d6','#f4b860','#d98f3a'],['#e3f4ff','#7cc4ee','#4a9bcb'],['#ffe1dc','#f58f7c','#d2685a'],['#e2f7e4','#7fcf98','#4fa873'],['#f1e4ff','#b994e6','#8f68c4'],['#ffffff','#d5deea','#a9b8cc']];
const wins=(w,h,f)=>{let s='';for(let r=0;r<Math.floor(h/60);r++)for(let c=0;c<Math.floor(w/60);c++)s+=R(16+c*60,20+r*60,30,32,(r*3+c*5)%4?f:'#ffe27a',3);return s};
function bld(k,x,y,w,d,h,c,z=0){return k.box(x,y,z,w,d,h,c)+k.Y(x,y+d,z+h,wins(w*100,h*100-20,'#ffffffb0'))+k.X(x+w,y+d,z+h,wins(d*100,h*100-20,'#ffffff80'))+(w>1.2?k.box(x+.3,y+.3,z+h,.6,.6,.3,c):'')}
function tree(k,x,y,s=1){const p=k.P(x,y),u=k.u*s;return `<rect x="${p[0]-u*.06}" y="${p[1]-u*.5}" width="${u*.12}" height="${u*.5}" fill="#8a5a2b"/><circle cx="${p[0]}" cy="${p[1]-u*.75}" r="${u*.36}" fill="#2f9e5b"/><circle cx="${p[0]-u*.1}" cy="${p[1]-u*.85}" r="${u*.2}" fill="#5cc47f"/>`}
// thành phố phủ từ y0 xuống đáy; pal={road,block}
function city(y0,p={},seed=1){const k=I(540,0,62),a=[];for(let i=-6;i<16;i++)for(let j=-6;j<16;j++){const x=i*4,y=j*4,c=k.P(x+2,y+2);if(c[0]<-260||c[0]>1340||c[1]<y0||c[1]>2060)continue;a.push([i+j,x,y,Math.abs(i*7+j*13+seed*5)])}
 a.sort((m,n)=>m[0]-n[0]);let s='';for(const[,x,y]of a)s+=k.top(x-.02,y-.02,0,4.04,4.04,p.road||'#5a6786')+k.T(x,y,0,`<path d="M20 0V400M0 20H400" stroke="#fff" stroke-width="6" stroke-dasharray="34 26" opacity=".8"/>`);
 for(const[,x,y,q]of a){s+=k.box(x+.6,y+.6,0,3,3,.12,[p.block||'#bfe8b0','#8fbf83','#77a86c']);
  const c=PALS[q%6],h=1+(q*3)%4*.45;
  if(q%5==3)s+=tree(k,x+1.2,y+1.3,1.3)+tree(k,x+2.6,y+1.5,1.6)+tree(k,x+1.7,y+2.8,1.4);
  else s+=bld(k,x+.8,y+.8,1.5,1.5,h,c)+tree(k,x+2.9,y+1.2,1)+bld(k,x+1.9,y+2.3,1.2,1,h*.6,PALS[(q+2)%6])+tree(k,x+1.2,y+3,1)}
 return svg(1080,1920,s)}
const wheel=(x,y,r)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#222a3d"/><circle cx="${x}" cy="${y}" r="${r*.45}" fill="#cfd8e6"/>`;
function bus(u,txt='BUS',c=['#ffb067','#f0761c','#c65508']){const w=4.2,d=1.6,h=1.75,W=(w+d)*.866*u,H=(w+d)*.5*u+(h+.3)*u,k=I(d*.866*u,(h+.3)*u,u);let ws='';for(let i=0;i<5;i++)ws+=R(22+i*68,28,56,58,i==1?'#bfe6ff':'#dff3ff',8);
 return svg(W,H,`<g opacity=".25">${k.top(-.1,.1,-.02,w+.3,d+.3,'#000')}</g>`+k.box(0,0,.22,w,d,h,c)+k.box(.7,.4,h+.22,1.4,.8,.14,['#ffe0c2','#f5a765','#d98238'])
 +k.Y(0,d,h+.22,ws+`<circle cx="118" cy="64" r="17" fill="#f2c39b"/><path d="M100 60a18 18 0 0 1 36 0z" fill="#3a2418"/><circle cx="254" cy="64" r="17" fill="#f2c39b"/><path d="M236 62a18 18 0 0 1 36 0z" fill="#14213d"/>`+R(364,28,46,132,'#fff3e6',6)+R(0,104,360,14,'#fff')+`<text x="30" y="160" font-family="Lexend" font-weight="800" font-size="42" fill="#fff">${txt}</text>`+wheel(80,176,30)+wheel(320,176,30))
 +k.X(w,d,h+.22,R(14,46,132,66,'#dff3ff',10)+R(28,10,104,28,'#14213d',5)+`<text x="80" y="32" text-anchor="middle" font-family="Lexend" font-weight="800" font-size="22" fill="#ffd34d">15</text>`+`<circle cx="28" cy="142" r="12" fill="#fff6b8"/><circle cx="132" cy="142" r="12" fill="#fff6b8"/>`+R(50,136,60,12,'#7a3303',5)))}
function taxi(u,txt='TAXI',c=['#ffe169','#ffc800','#dba100']){const w=3,d=1.5,W=(w+d)*.866*u,H=(w+d)*.5*u+1.75*u,k=I(d*.866*u,1.75*u,u);
 return svg(W,H,`<g opacity=".25">${k.top(-.1,.1,-.02,w+.3,d+.3,'#000')}</g>`+k.box(0,0,.2,w,d,.62,c)+k.box(.55,.12,.82,1.6,d-.24,.58,c)
 +k.Y(.55,d-.12,1.4,R(10,10,66,42,'#dff3ff',7)+R(84,10,66,42,'#dff3ff',7)+`<circle cx="118" cy="36" r="15" fill="#f2c39b"/><path d="M102 32a16 16 0 0 1 32 0z" fill="#3a2418"/>`)+k.X(2.15,d-.12,1.4,R(10,10,106,42,'#dff3ff',7))
 +k.Y(0,d,.82,(txt?`<path d="M20 12H280" stroke="#14213d" stroke-width="12" stroke-dasharray="14 14"/>`:'')+wheel(62,60,27)+wheel(238,60,27))+k.X(w,d,.82,`<circle cx="24" cy="28" r="12" fill="#fff"/><circle cx="126" cy="28" r="12" fill="#fff"/>`+R(48,24,54,14,'#14213d',5))
 +(txt?k.box(.95,.5,1.4,.8,.45,.3,['#fff','#fff','#e8e8e8'])+k.Y(.95,.95,1.7,`<text x="40" y="24" text-anchor="middle" font-family="Lexend" font-weight="800" font-size="25" fill="#14213d">${txt}</text>`):''))}
const pin=(l,c,w)=>`<svg class="deco" width="${w}" height="${w*1.3}" viewBox="0 0 200 260" style="display:block;overflow:visible;filter:drop-shadow(0 12px 0 rgba(20,33,61,.22))"><path d="M100 256C62 184 8 152 8 96A92 92 0 1 1 192 96C192 152 138 184 100 256Z" fill="${c}" stroke="#fff" stroke-width="8"/><circle cx="100" cy="96" r="66" fill="#fff"/><text x="100" y="121" text-anchor="middle" font-family="Lexend" font-weight="800" font-size="70" fill="${c}">${l}</text></svg>`;
const cloud=(w,f='#fff')=>`<svg class="deco" width="${w}" height="${w*.42}" viewBox="0 0 300 126" style="display:block;filter:drop-shadow(0 10px 0 #9fc3e8)"><path d="M40 122A38 38 0 0 1 36 48A46 46 0 0 1 112 26A62 62 0 0 1 218 30A46 46 0 0 1 270 60A32 32 0 0 1 264 122Z" fill="${f}"/></svg>`;
const sun=w=>`<svg class="deco" width="${w}" height="${w}" viewBox="0 0 200 200" style="display:block;overflow:visible"><circle cx="100" cy="100" r="96" fill="#ffd34d" opacity=".35"/><circle cx="100" cy="100" r="70" fill="#ffc21a"/><circle cx="76" cy="92" r="8" fill="#14213d"/><circle cx="124" cy="92" r="8" fill="#14213d"/><path d="M74 114Q100 140 126 114" stroke="#14213d" stroke-width="8" fill="none" stroke-linecap="round"/></svg>`;
