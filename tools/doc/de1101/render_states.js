// node render_states.js script.json outdir -> outdir/<sceneId>_<k>.png + outdir/boxes.json
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const S=JSON.parse(fs.readFileSync(process.argv[2]));const O=process.argv[3];fs.mkdirSync(O,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+path.resolve('stage_scribe.html'));await p.evaluate(()=>document.fonts.ready);
const boxes={};let bad=0;
for(const sc of S.scenes){const r=await p.evaluate(s=>window.load(s),sc);await p.evaluate(()=>document.fonts.ready);
 if(r.over){console.log('OVERFLOW',sc.id,r.sh,'>',r.ch);bad++}
 boxes[sc.id]=r.boxes;
 const ns=Math.max(...sc.blocks.map(b=>b.s))+1;for(let k=0;k<=ns;k++){await p.evaluate(k=>window.show(k),k);await p.screenshot({path:path.join(O,`${sc.id}_${k}.png`)})}}
fs.writeFileSync(path.join(O,'boxes.json'),JSON.stringify(boxes));await b.close();console.log('scenes',S.scenes.length,'overflow',bad)})();
