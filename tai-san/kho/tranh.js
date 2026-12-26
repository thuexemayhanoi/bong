// Tranh vẽ tay cho bảng, giấy, màn hình (canvas, nét riêng của Bông)
import {VE,chu,mauCua,PHONG,rng} from './loi.js';
const h=c=>'#'+mauCua(c).getHexString();const R=(x,c,a,b,w,q,r=0)=>{x.fillStyle=h(c);x.beginPath();x.roundRect(a,b,w,q,r);x.fill();};const O=(x,c,a,b,r,s=r)=>{x.fillStyle=h(c);x.beginPath();x.ellipse(a,b,r,s,0,0,7);x.fill();};const N=(x,c,w,f)=>{x.strokeStyle=h(c);x.lineWidth=w;x.lineCap=x.lineJoin='round';x.beginPath();f(x);x.stroke();};
const dau=(x,X,Y,s,toc,ao,nu)=>{R(x,ao,X-s*.5,Y+s*.5,s,s*.8,s*.2);R(x,'da',X-s*.5,Y-s*.5,s,s,s*.24);R(x,toc,X-s*.56,Y-s*.62,s*1.12,s*.42,s*.12);if(nu){R(x,toc,X-s*.6,Y-s*.4,s*.18,s*1.1,s*.06);R(x,toc,X+s*.42,Y-s*.4,s*.18,s*1.1,s*.06);}for(const q of[-1,1])O(x,'den',X+q*s*.2,Y+s*.05,s*.05,s*.1);N(x,'gach-',s*.05,c=>c.arc(X,Y+s*.16,s*.13,.3,2.84));};
export const MATBONG=(x,X,Y,s)=>{dau(x,X,Y,s,'den','kem',1);x.fillStyle=h('den');for(const q of[-1,1]){x.beginPath();x.moveTo(X,Y-s*.72);x.lineTo(X+q*s*.5,Y-s*1.02);x.lineTo(X+q*s*.5,Y-s*.48);x.fill();}};
Object.assign(VE,{
 trang:(x,W,H,a)=>{R(x,a||'trang',0,0,W,H);},
 giadinh:(x,W,H)=>{R(x,'troi',0,0,W,H);R(x,'la',0,H*.75,W,H*.3);dau(x,W*.25,H*.42,H*.3,'den','lam');dau(x,W*.5,H*.5,H*.26,'den','kem',1);dau(x,W*.75,H*.42,H*.3,'nau','ngoc',1);},
 bong:(x,W,H,a)=>{R(x,a||'hong',0,0,W,H);MATBONG(x,W/2,H*.56,Math.min(W,H)*.46);},
 phongcanh:(x,W,H)=>{R(x,'dao',0,0,W,H);O(x,'nghe',W*.7,H*.35,H*.15);x.fillStyle=h('ngoc');x.beginPath();x.moveTo(0,H*.8);x.lineTo(W*.3,H*.35);x.lineTo(W*.55,H*.75);x.lineTo(W*.75,H*.5);x.lineTo(W,H*.8);x.lineTo(W,H);x.lineTo(0,H);x.fill();R(x,'la',0,H*.8,W,H*.2);},
 bang:(x,W,H,a)=>{R(x,'rung-',0,0,W,H);const r=rng(4);x.globalAlpha=.06;for(let i=0;i<40;i++)R(x,'trang',r()*W,r()*H,W*.12,H*.03);x.globalAlpha=.95;chu(x,(a||'Thứ Hai~Bông có mặt').replace(/_/g,' '),W/2,H*.42,W*.8,H*.2,h('trang'),null,PHONG.nho);N(x,'nghe',H*.015,c=>{c.moveTo(W*.3,H*.8);c.lineTo(W*.7,H*.78);});x.globalAlpha=1;},
 oly:(x,W,H,a)=>{R(x,'trang',0,0,W,H);x.globalAlpha=.5;const s=W/12;for(let i=0;i<=12;i++)N(x,'troi',1.5,c=>{c.moveTo(i*s,0);c.lineTo(i*s,H);});for(let j=0;j*s<H;j++)N(x,'troi',1.5,c=>{c.moveTo(0,j*s);c.lineTo(W,j*s);});x.globalAlpha=1;N(x,'gach',3,c=>{c.moveTo(s*2,0);c.lineTo(s*2,H);});if(a)chu(x,a.replace(/_/g,' '),W*.56,H*.5,W*.7,H*.24,h('ham'),null,PHONG.nho);},
 de:(x,W,H,a)=>{R(x,'trang',0,0,W,H);chu(x,(a||'ĐỀ THI').replace(/_/g,' '),W/2,H*.12,W*.7,H*.12,h('den'));for(let i=0;i<7;i++){R(x,'xam+',W*.12,H*(.26+i*.1),W*(.5+(i*37%30)/100),H*.03,3);}O(x,'gach',W*.8,H*.85,W*.08);},
 thucdon:(x,W,H)=>{R(x,'ham-',0,0,W,H);chu(x,'HÔM NAY',W/2,H*.12,W*.8,H*.12,h('nghe'));[['Phở','la'],['Bún','hong'],['Bánh','cam'],['Kem','troi']].forEach(([t,c],i)=>{O(x,c,W*.2,H*(.32+i*.18),H*.05);chu(x,t,W*.6,H*(.32+i*.18),W*.5,H*.12,h('trang'),null,PHONG.nho);});},
 bando:(x,W,H)=>{R(x,'cat',0,0,W,H);R(x,'troi',W*.1,H*.55,W*.34,H*.35,20);R(x,'la',W*.55,H*.12,W*.35,H*.3,16);x.setLineDash([12,10]);N(x,'gach',6,c=>{c.moveTo(W*.15,H*.2);c.quadraticCurveTo(W*.6,H*.5,W*.78,H*.82);});x.setLineDash([]);chu(x,'✕',W*.78,H*.8,W*.3,H*.2,h('gach'));R(x,'nau',W*.22,H*.16,W*.1,H*.12,4);},
 nhac:(x,W,H)=>{R(x,'trang',0,0,W,H);for(let i=0;i<5;i++)N(x,'xam',2,c=>{c.moveTo(0,H*(.3+i*.1));c.lineTo(W,H*(.3+i*.1));});[[.2,.6],[.4,.45],[.6,.55],[.8,.35]].forEach(([a,b])=>{O(x,'den',W*a,H*b,H*.06,H*.045);N(x,'den',4,c=>{c.moveTo(W*a+H*.055,H*b);c.lineTo(W*a+H*.055,H*(b-.28));});});},
 may:(x,W,H,a)=>{const[t='BÔNG',m='ngoc']=(a||'').split('|');R(x,'ham-',0,0,W,H);R(x,m,W*.05,H*.07,W*.9,H*.86,10);R(x,'trang',W*.05,H*.07,W*.9,H*.14,6);for(let i=0;i<3;i++)O(x,['gach','nghe','la'][i],W*(.1+i*.06),H*.14,H*.03);chu(x,t.replace(/_/g,' '),W/2,H*.57,W*.78,H*.3,h('trang'),h('ham-'));},
 game:(x,W,H)=>{R(x,'troi',0,0,W,H);R(x,'la',0,H*.75,W,H*.25);for(let i=0;i<4;i++)R(x,'go',W*(.15+i*.2),H*(.55-i%2*.18),W*.14,H*.08,3);O(x,'nghe',W*.8,H*.2,H*.09);R(x,'gach',W*.2,H*.42,W*.06,H*.12,3);},
 icon:(x,W,H)=>{R(x,'ham',0,0,W,H,W*.1);['gach','nghe','la','ngoc','tim','hong','lam','cam','mint'].forEach((c,i)=>R(x,c,W*(.12+i%3*.27),H*(.14+(i/3|0)*.27),W*.21,H*.2,W*.05));},
 gachmen:(x,W,H,a)=>{const[c='trang',d='mint',n=6]=(a||'').split('|');R(x,d,0,0,W,H);const s=W/n;for(let i=0;i<n;i++)for(let j=0;j*s<H;j++)R(x,(i+j)%2?c:d+'+',i*s+2,j*s+2,s-4,s-4,5);},
 caro:(x,W,H,a)=>{const[c='trang',d='den',n=8]=(a||'').split('|');const s=W/n;for(let i=0;i<n;i++)for(let j=0;j*s<H;j++)R(x,(i+j)%2?d:c,i*s,j*s,s+1,s+1);},
 mosaic:(x,W,H)=>{const r=rng(7),C=['ngoc','nghe','dat','kem','troi','gach','mint'];const s=H/4;for(let i=0;i*s<W;i++)for(let j=0;j<4;j++)R(x,C[r()*7|0],i*s+2,j*s+2,s-4,s-4,3);},
 lich:(x,W,H,a)=>{R(x,'trang',0,0,W,H);R(x,'gach',0,0,W,H*.24);chu(x,a||'1',W/2,H*.62,W*.8,H*.5,h('den'));},
 ma:(x,W,H)=>{R(x,'trang',0,0,W,H);const r=rng(3);x.fillStyle=h('den');for(let i=0;i<9;i++)for(let j=0;j<9;j++)if(r()>.5)x.fillRect(W*(.1+i*.089),H*(.1+j*.089),W*.09,H*.09);},
 dien:(x,W,H,a)=>{x.globalAlpha=1;chu(x,a.split('|')[0].replace(/_/g,' '),W/2,H/2,W*.86,H*.62,h(a.split('|')[1]||'trang'),h(a.split('|')[2]||'den'),PHONG.to,.26);},
 sao3:(x,W,H)=>{R(x,'ham-',0,0,W,H);const r=rng(9);for(let i=0;i<60;i++)O(x,'trang',r()*W,r()*H,1+r()*3);O(x,'dat',W*.7,H*.4,H*.2);N(x,'nghe',8,c=>c.ellipse(W*.7,H*.4,H*.34,H*.07,-.3,0,7));},
});
export {R,O,N,dau,h as hx};
