// node shot.js <outdir> <path> [<path>...]  -> full-page screenshots after scrolling the whole page, so every lazy part has drawn
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
for(const u of process.argv.slice(3)){await p.goto('https://relevantsearchmedia.com'+u,{waitUntil:'networkidle'});
const h=await p.evaluate(()=>document.body.scrollHeight);for(let y=0;y<h;y+=600){await p.evaluate(y=>window.scrollTo(0,y),y);await p.waitForTimeout(120);}
await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(300);await p.screenshot({path:process.argv[2]+'/'+u.replace(/\//g,'_')+'.png',fullPage:true});}
await b.close()})()
