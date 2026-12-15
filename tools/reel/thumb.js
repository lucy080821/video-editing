const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
// node thumb.js REELDIR TIME  -> REELDIR/out/thumbnail.jpg (frame without subtitles/source tag)
(async()=>{const d=process.argv[2],t=+process.argv[3];const TL=JSON.parse(fs.readFileSync(d+'/out/timeline.json'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.resolve(d+'/reel.html'));
await p.evaluate(tl=>window.boot(tl),TL);await p.evaluate(t=>window.seek(t),t);await p.addStyleTag({content:'#sub,#src{display:none!important}'});
await p.screenshot({path:d+'/out/thumbnail.jpg',type:'jpeg',quality:92});await b.close()})();
