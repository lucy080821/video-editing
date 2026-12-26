const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+__dirname+'/stage.html');
console.log(await p.evaluate(async()=>{D.th=o=>{bg(o,SKY,'rays','rgba(255,255,255,.3)');const q={t:.01,sfx:null};
['æ','ʃ','θ','ɜː','ʌ','dʒ'].forEach((c,i)=>lab(o,c,[1120,1350,1590,1800,1150,1780][i],[150,110,150,330,880,850][i],{...q,font:"'NS'",wt:800,size:130,bg:[Y,BL,P,G,RD,W][i],fg:[K,W,K,W,W,K][i],pad:'0 34px 20px',rot:[-6,4,7,-5,5,-7][i]}));
const m=mieng(o,1440,560,820,[[.01,[1,.8,0],8]],q);
hd(o,'BẢNG IPA',500,200,{...q,size:215,bg:K,fg:Y,rot:-3});hd(o,'44 ÂM',460,570,{...q,size:260,bg:RD,fg:W,rot:2});hd(o,'CHO NGƯỜI MẤT GỐC',530,895,{...q,size:118,bg:W,fg:K,rot:-2})};
const r=await boot({total:9,cues:[],scenes:[{id:'th',ch:0,start:0,end:9,txt:'x',ct:[0],se:1,pa:0}]});seek(4);return r.ERR}));await p.screenshot({path:'out/th.png'});await b.close()})()
