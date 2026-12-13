const {chromium}=require('playwright');const path=require('path');
const P=(src,x,y,w,rot,cap)=>({k:'photo',src,x,y,w,at:0,rot,fix:'tape',cap});
const items=[
 {k:'headline',text:'CÁC LOẠI THỊT TRONG TIẾNG ANH',x:540,y:300,w:940,at:0,size:92,rot:-1.5},
 P('cow',540,760,720,-2,'cow · con bò'),
 {k:'word',en:'beef?',x:540,y:1190,at:0,size:180,rot:2,vi:'thịt bò · gốc Pháp',hl_at:0},
 {k:'label',text:'"cow meat"',x:540,y:1470,at:0,size:76,rot:-2,kind:'red'},
 {k:'cross',x:540,y:1470,w:520,h:140,at:0},
 {k:'stamp',text:'1066',x:850,y:560,at:0,size:110,rot:-12},
];
const TL={total:10,scenes:[{i:0,t:'board',start:0,end:10,scene:{t:'board',bg:'parch',items}}],cues:[],sfx:[]};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('stage.html'));await p.evaluate(tl=>window.boot(tl),TL);await p.evaluate(()=>window.seek(9));
await p.screenshot({path:'out/thumbnail.png'});await b.close()})();
