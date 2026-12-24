// node render.js DIR still t1,t2 | node render.js DIR check | node render.js DIR sheet | node render.js DIR thumb | node render.js DIR render [workers]
// DIR chứa reel.html, thumb.html, out/timeline.json
const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');const path=require('path');
const D=path.resolve(process.argv[2]),mode=process.argv[3],OUT=path.join(D,'out'),FPS=25;
const V={width:1080,height:1920};
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
 const errs=[];
 const open=async(f,w)=>{const p=await b.newPage({viewport:V});p.on('pageerror',e=>errs.push(e.message));p.on('requestfailed',r=>errs.push('không tải được '+r.url()));await p.goto('file://'+path.join(D,f));await p.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load().catch(()=>0)));await document.fonts.ready});return p};
 const checkText=(p,maxB)=>p.evaluate(maxB=>{const out=[],rs=[];
  const vis=e=>{for(;e&&e.id!=='stage'&&e!==document.body;e=e.parentElement){const c=getComputedStyle(e);if(c.display==='none'||c.visibility==='hidden'||+c.opacity<.15)return false}return true};
  const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
  while(n=w.nextNode()){const t=n.textContent.trim();const e=n.parentElement;if(!t||!e||/^(SCRIPT|STYLE)$/.test(e.tagName)||e.closest('.deco,#sub,#src')||!vis(e))continue;
   const g=document.createRange();g.selectNodeContents(n);for(const r of g.getClientRects()){if(r.width<2)continue;
    if(r.left<12||r.right>1068||r.top<60||r.bottom>maxB)out.push(`TRÀN "${t.slice(0,40)}" [${[r.left,r.top,r.right,r.bottom].map(Math.round)}]`);
    const k=r.height*.22;rs.push({t,e,r:{left:r.left,right:r.right,top:r.top+k,bottom:r.bottom-k,height:r.height-2*k}})}}
  for(let i=0;i<rs.length;i++)for(let j=i+1;j<rs.length;j++){const a=rs[i],c=rs[j];if(a.e===c.e||a.e.contains(c.e)||c.e.contains(a.e))continue;
   const x=Math.min(a.r.right,c.r.right)-Math.max(a.r.left,c.r.left),y=Math.min(a.r.bottom,c.r.bottom)-Math.max(a.r.top,c.r.top);
   if(x>12&&y>.3*Math.min(a.r.height,c.r.height))out.push(`CHỒNG CHỮ "${a.t.slice(0,30)}" × "${c.t.slice(0,30)}"`)}
  return [...new Set(out)]},maxB);
 if(mode==='thumb'){const p=await open('thumb.html');for(const m of await checkText(p,1860))console.log(m);await p.screenshot({path:path.join(OUT,'thumb.png')});if(errs.length){console.log('LỖI',errs);process.exitCode=1}await b.close();return}
 const TL=JSON.parse(fs.readFileSync(path.join(OUT,'timeline.json')));
 const page=async()=>{const p=await open('reel.html');await p.evaluate(tl=>window.boot(tl),TL);return p};
 const shot=async(p,t,o)=>{await p.evaluate(t=>window.seek(t),t);return p.screenshot(o)};
 if(mode==='still'){const p=await page();for(const t of process.argv[4].split(',').map(Number))await shot(p,t,{path:path.join(OUT,`still_${t}.jpg`),type:'jpeg',quality:80})}
 else if(mode==='check'){const p=await page();let bad=0;for(const s of TL.scenes)for(const q of [.55,.97]){await p.evaluate(t=>window.seek(t),s.start+(s.end-s.start)*q);for(const m of await checkText(p,1285)){bad++;console.log(`cảnh ${s.i} (${s.t}) @${Math.round(q*100)}%: ${m}`)}}console.log(bad?`${bad} lỗi bố cục`:'BỐ CỤC OK');if(bad)process.exitCode=1}
 else if(mode==='sheet'){// ảnh tổng: mỗi cảnh 2 khung (40%, 95%), ghép 6 cột
  const p=await page();const S=path.join(OUT,'sheet');fs.rmSync(S,{recursive:true,force:true});fs.mkdirSync(S);let k=0;for(const s of TL.scenes)for(const q of [.4,.95])await shot(p,s.start+(s.end-s.start)*q,{path:path.join(S,String(k++).padStart(3,'0')+'.jpg'),type:'jpeg',quality:80});
  await new Promise(r=>spawn('ffmpeg',['-v','error','-y','-i',path.join(S,'%03d.jpg'),'-vf',`scale=324:-1,tile=6x${Math.ceil(k/6)}`,'-frames:v','1',path.join(OUT,'sheet.jpg')],{stdio:'inherit'}).on('close',r))}
 else if(mode==='render'){const W=+(process.argv[4]||4),total=Math.ceil(TL.total*FPS),per=Math.ceil(total/W);
  await Promise.all([...Array(W).keys()].map(async k=>{const a=k*per,z=Math.min(total,a+per);if(a>=z)return;const p=await page();
   const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',String(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-r',String(FPS),path.join(OUT,`part_${k}.mp4`)],{stdio:['pipe','inherit','inherit']});
   for(let f=a;f<z;f++){const buf=await shot(p,f/FPS,{type:'jpeg',quality:88});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
   ff.stdin.end();const code=await new Promise(r=>ff.on('close',r));if(code)errs.push('ffmpeg lỗi part '+k)}));
  fs.writeFileSync(path.join(OUT,'parts.txt'),[...Array(W).keys()].filter(k=>k*per<total).map(k=>`file 'part_${k}.mp4'\n`).join(''));
  const code=await new Promise(r=>spawn('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i',path.join(OUT,'parts.txt'),'-i',path.join(OUT,'mix.m4a'),'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','44100','-c:a','aac','-b:a','192k','-t',String(TL.total),'-movflags','+faststart',path.join(OUT,'reel.mp4')],{stdio:'inherit'}).on('close',r));if(code)errs.push('ghép lỗi')}
 if(errs.length){console.log('LỖI',[...new Set(errs)]);process.exitCode=1}
 await b.close()})().catch(e=>{console.error(e);process.exit(1)});
