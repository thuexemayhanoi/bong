// Chụp ảnh mẫu và đo từng món: node cong-cu/chup.mjs <thư mục ra> [BNV,BLU-001,...]
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';
const {chromium}=await import(process.env.PLAYWRIGHT||'/opt/npm-tools/node_modules/playwright/index.mjs');
const goc=path.resolve(import.meta.dirname,'../tai-san');const [ra='tai-san/anh-mau',loc='']=process.argv.slice(2);const T=loc.split(',').filter(Boolean);
const dm=JSON.parse(fs.readFileSync(path.join(goc,'danh-muc.json'),'utf8')).filter(d=>!/^(BAT|BGI)/.test(d.ma)&&(!T.length||T.some(t=>d.ma.startsWith(t))));
const ty={'.html':'text/html','.js':'text/javascript','.json':'application/json','.woff2':'font/woff2'};
const srv=http.createServer((q,s)=>{const f=path.join(goc,decodeURIComponent(q.url.split('?')[0]));if(!f.startsWith(goc)){s.writeHead(403);return s.end();}fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);return s.end();}s.writeHead(200,{'content-type':ty[path.extname(f)]||'application/octet-stream'});s.end(d);});}).listen(0,'127.0.0.1');
fs.mkdirSync(ra,{recursive:true});const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const kq={};let i=0,loi=0;const t0=Date.now();
async function tho(){let pg,n=0;const mo=async()=>{if(pg)await pg.close();pg=await b.newPage();pg.on('console',m=>{if(m.type()==='error'&&!/404|GPU stall/.test(m.text()))console.error('TRANG',m.text().slice(0,200));});await pg.goto(`http://127.0.0.1:${srv.address().port}/kho/chup.html`);await pg.waitForFunction('window.xong',null,{timeout:60000});};await mo();
 while(i<dm.length){const d=dm[i++];if(++n%70===0)await mo();try{const r=await pg.evaluate(m=>window.mon(m),d.ma);fs.writeFileSync(path.join(ra,d.ma+'.webp'),Buffer.from(r.anh.split(',')[1],'base64'));delete r.anh;kq[d.ma]=r;}catch(e){loi++;kq[d.ma]={loi:e.message.slice(0,200)};console.error(d.ma,d.ten,e.message.split('\n')[0]);}}await pg.close();}
await Promise.all([tho(),tho()]);await b.close();srv.close();const f=path.join(ra,'do.json');let cu={};try{cu=JSON.parse(fs.readFileSync(f));}catch{}fs.writeFileSync(f,JSON.stringify({...cu,...kq}));console.log(`${dm.length} món, ${loi} lỗi, ${((Date.now()-t0)/1000).toFixed(0)} giây`);
