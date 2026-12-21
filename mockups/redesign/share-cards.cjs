// Link-preview cards (1200 × 630) in the Gallery style, from the site's own project data and images.
// Run with the site's preview stopped: node mockups/redesign/share-cards.cjs (needs Playwright). Writes public/images/share/*.jpg.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const R='/home/user/LMT-2026',RD=R+'/mockups/redesign',OUT=R+'/public/images/share';
const b64=(f,t)=>`data:${t};base64,`+fs.readFileSync(f).toString('base64');
const F=w=>b64(R+`/src/assets/fonts/satoshi-${w}.woff2`,'font/woff2');
const MARK=b64(R+'/src/assets/lmt-initials.png','image/png');
const P=JSON.parse(fs.readFileSync(RD+'/projects.json','utf8'));
const img=p=>b64(RD+'/'+p.img,'image/webp');
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace('YANCEYANCEREVOLUTION','YANCEYANCE<wbr>REVOLUTION');
const css=`@font-face{font-family:S;src:url(${F(400)});font-weight:400}@font-face{font-family:S;src:url(${F(500)});font-weight:500}@font-face{font-family:S;src:url(${F(700)});font-weight:700}
*{box-sizing:border-box;margin:0}html,body{width:1200px;height:630px;background:#fff;color:#000;overflow:hidden;font-family:S}
body{padding:48px 56px;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center;padding-bottom:20px;border-bottom:1px solid #e4e4e1;font:500 22px S}
.top .who{display:flex;align-items:center;gap:14px}.top img{width:38px;height:38px}.top .meta{color:#6b6b6b;font-weight:400}
.body{flex:1;display:grid;grid-template-columns:440px 1fr;gap:48px;align-items:end;padding-top:36px;min-height:0}
h1{font:700 60px/1.02 S;letter-spacing:-.02em}.label{margin-top:18px;font:400 22px/1.4 S;color:#6b6b6b}.label b{color:#000;font-weight:500}
.field{height:100%;min-height:0;display:flex;align-items:flex-end;justify-content:flex-end}
.field img{max-width:100%;max-height:100%;object-fit:contain;display:block;outline:1px solid rgba(0,0,0,.09);outline-offset:-1px}
.mark{display:inline-block;width:.5em;height:.5em;background:#000;margin-right:.35em}
.covers{display:flex;gap:20px;align-items:flex-end;margin-top:auto}.covers figure{flex:var(--r) 1 0}.covers img{width:100%;display:block;outline:1px solid rgba(0,0,0,.09);outline-offset:-1px}
.covers figcaption{margin-top:10px;font:500 15px S;white-space:nowrap}.intro{font:700 46px/1.12 S;letter-spacing:-.02em;max-width:24ch;margin-top:36px}.intro span{color:#6b6b6b;font-weight:400}`;
const top=`<div class="top"><div class="who"><img src="${MARK}">Yancy Tupas</div><div class="meta">Graphic and brand designer, Davao City</div></div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
const slugs=fs.readdirSync(OUT).map(f=>f.replace('.jpg',''));
for(const slug of slugs){let html;
 if(slug==='portfolio'){const cases=P.filter(x=>x.section==='case-studies');
  html=`${top}<p class="intro">Yancy Tupas <span>is a graphic and brand designer in Davao City, Philippines.</span></p><div class="covers">${cases.map(c=>`<figure style="--r:${c.w/c.h}"><img src="${img(c)}"><figcaption><span class="mark"></span>${esc(c.title)}</figcaption></figure>`).join('')}</div>`;}
 else{const x=P.find(q=>q.slug===slug);if(!x){console.log('skip',slug);continue}
  const isCase=x.section==='case-studies';
  html=`${top}<div class="body"><div><h1>${esc(x.title)}</h1><p class="label"><b>${isCase?'<span class="mark"></span>Case study, ':''}${esc(x.year)}</b><br>${esc(x.role)}</p></div><div class="field"><img src="${img(x)}"></div></div>`;}
 await p.setContent(`<style>${css}</style>${html}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
 await p.screenshot({path:path.join(OUT,slug+'.jpg'),type:'jpeg',quality:86});}
console.log('cards',slugs.length);await b.close()})()
