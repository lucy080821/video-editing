const {chromium}=require('playwright');const path=require('path');
const items=[
 {k:'headline',text:'VÌ SAO TIẾNG ANH LÀ NGÔN NGỮ QUỐC TẾ?',x:540,y:330,w:940,at:0,size:92,rot:-1.5},
 {k:'photo',src:'globe_earth',x:540,y:880,w:600,at:0,rot:2,fix:'tape',cap:'Trái Đất · ảnh NASA'},
 {k:'word',en:'chỉ ≈ ¼ là bản ngữ',x:540,y:1290,at:0,size:84,rot:-2,vi:'380 triệu / 1,457 tỷ người dùng',hl_at:0},
 {k:'stamp',text:'KHÔNG PHẢI VÌ DỄ',x:540,y:1560,at:0,size:72,rot:-6},
];
const TL={total:10,scenes:[{i:0,t:'board',start:0,end:10,scene:{t:'board',bg:'news',items}}],cues:[],sfx:[]};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('stage.html'));await p.evaluate(tl=>window.boot(tl),TL);await p.evaluate(()=>window.seek(9));
await p.screenshot({path:'out/thumbnail.png'});await b.close()})();
