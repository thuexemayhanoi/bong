// node kenh/ve.mjs <hàm> <tệp ra> ['<tham số JSON>'] …  (lặp lại từng bộ ba). Ví dụ: node kenh/ve.mjs avatar /tmp/a.png '[800,{}]'
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';
const {chromium}=await import(process.env.PLAYWRIGHT||'/opt/npm-tools/node_modules/playwright/index.mjs');const goc=path.resolve(import.meta.dirname,'..');
const ty={'.html':'text/html','.js':'text/javascript','.json':'application/json','.woff2':'font/woff2'};
const srv=http.createServer((q,s)=>{const f=path.join(goc,decodeURIComponent(q.url.split('?')[0]));if(!f.startsWith(goc)){s.writeHead(403);return s.end();}fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);return s.end();}s.writeHead(200,{'content-type':ty[path.extname(f)]||'application/octet-stream'});s.end(d);});}).listen(0,'127.0.0.1');
const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage']});
const p=await b.newPage();p.on('console',m=>m.type()==='log'&&console.log(m.text()));p.on('pageerror',e=>console.log('LỖI',e.message.slice(0,300)));await p.goto(`http://127.0.0.1:${srv.address().port}/kenh/ve.html`);await p.waitForFunction('window.xong',null,{timeout:90000});
const a=process.argv.slice(2);for(let i=0;i<a.length;i+=3){const t=Date.now();const r=await p.evaluate(([f,v])=>window[f](...v),[a[i],JSON.parse(a[i+2]||'[]')]);if(typeof r==='string')fs.writeFileSync(a[i+1],Buffer.from(r.split(',')[1],'base64'));else console.log(JSON.stringify(r));console.log(a[i+1],((Date.now()-t)/1000).toFixed(1)+'s');}
await b.close();srv.close();
