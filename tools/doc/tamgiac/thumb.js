const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+__dirname+'/stage.html');
console.log(await p.evaluate(async()=>{D.th=o=>{bg(o,Y,'rays','rgba(0,0,0,.07)');const q={t:.01,sfx:null};
tri(o,1430,525,640,{t:.01,r:255,vt:[.01,.01,.01],th:34});pc(o,`<div style="font:400 330px/1 'AN';color:${RD}">?</div>`,1430,575,{...q,rot:6});
hd(o,'MẤT GỐC',520,250,{...q,size:235,bg:K,fg:Y,rot:-4});hd(o,'TIẾNG ANH',480,560,{...q,size:170,bg:W,fg:K,rot:1});hd(o,'BẮT ĐẦU TỪ ĐÂU?',530,850,{...q,size:142,bg:RD,fg:W,rot:-2})};
const r=await boot({total:9,cues:[],scenes:[{id:'th',ch:0,start:0,end:9,txt:'x',ct:[0],se:1,pa:0}]});seek(4);return r.ERR}));await p.screenshot({path:'out/th.png'});await b.close()})()
