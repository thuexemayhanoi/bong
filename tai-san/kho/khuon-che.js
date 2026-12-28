// Khuôn dùng chung cho 120 phép của phim 51–110 (co-che-4.js, co-che-5.js).
import {THREE,dung,L,dat,gop,mo,nhuom,kep,tron,em,doan,nay} from './loi.js';import {vat} from './do-vat.js';import {datMat,cam} from './nguoi.js';import {dien,dienDoi,nghi} from './dien.js';import {q,bang} from './hieu-ung.js';
import {BLU,V,S,C,at,sc,hi,Q,R,nh,cung,fx,phongNho,ngoiGhe} from './co-che.js';import {A,B,di,dia,loi,s,c,P,P2,D,fr,RD} from './co-che-2.js';
export {THREE,dung,L,dat,gop,mo,nhuom,kep,tron,em,doan,nay,vat,datMat,cam,dien,dienDoi,nghi,q,bang,BLU,V,S,C,at,sc,hi,Q,R,nh,cung,fx,phongNho,ngoiGhe,A,B,di,dia,loi,s,c,P,P2,D,fr,RD};
export const f=x=>+(+x).toFixed(3),AK=['gach','nghe','ngoc','lam','tim','cam','hong'];
/** diễn cho cả vai lẻ lẫn vai nhóm; vật có mặt không tay thì tự nhún */
export const dg=(p,ten,u,o)=>{(p.P||[p]).forEach((x,i)=>{if(x.J&&x.J.vT)dien(x,ten,fr(u+i*.17),o);else x.song?.(u*6+i);});return p;};
/** nảy ra tại mốc a */
export const nd=(u,a,w=.15)=>nay(kep((u-a)/w));
/** lời nói và biển chữ */
export const T=(t,x,y,w=1.4,z=.45,m='den',v='trang',h=.36)=>nh(t,x,y,z,m,v,w,h);
export const K=(t,x,y,w=1.5,m='trang',v='gach',z=.15,h=.4)=>nh(t,x,y,z,m,v,w,h);
export const HT=(n,m='hong')=>R(n,()=>q(`b .05:tim:.1 #${m} !s`)),LAP=(n,m='nghe',r=.09)=>R(n,()=>q(`b .02:lap:${r} #${m} !s`)),KH=(n,m='trang')=>R(n,()=>q(`c .12,1 #${m} !m`)),GI=(n,m='troi',r=.09)=>R(n,()=>q(`b .04:giot:${r} #${m} !s`)),GIAY=(n,m='trang')=>R(n,i=>q(`h .26,.012,.18 #${m==='mau'?AK[i%7]:m}`)),VET=(n,m='trang')=>R(n,()=>q(`h .34,.02,.02 #${m} !s`));
export const bay=(ds,u,x,y,z,on,h=.8,w=.35)=>ds.forEach((o,i)=>{const g=fr(u*1.3+i/ds.length);at(o,x+s(i*2.1)*w,y+g*h,z+c(i*2.1)*w*.4);sc(o,on?s(g*P)*1.25:0);});
export const quanh=(ds,u,x,y,z,r,on,v=1)=>ds.forEach((o,i)=>{const a=i/ds.length*P2+u*5*v;at(o,x+c(a)*r,y+s(a)*r*.8,z);sc(o,on?.7+.5*s(u*20+i*2):0);});
export const roi=(ds,u,x,w,y,z,on,v=3,xoay=0)=>ds.forEach((o,i)=>{const g=fr(RD[i]+u*v);at(o,x+(RD[i+40]-.5)*w,y-g*y,z+(RD[i+80]-.5)*.9);if(xoay)o.rotation.set(g*5+i,i,g*7);hi(o,on);});
export const tung=(ds,u,x,y,z,on,w=1.2)=>ds.forEach((o,i)=>{const g=kep(u),a=i*2.4;at(o,x+c(a)*w*g*(.5+RD[i]*.5),y+s(g*P)*.8*(.5+RD[i+9])-g*y*.8,z+s(a)*w*.5*g);o.rotation.set(g*6+i,i,g*5);hi(o,on);});
/** chia u thành n nhịp: [nhịp thứ, phần trong nhịp] */
export const nhip=(u,n)=>{const i=Math.min(n-1,Math.floor(u*n*.9999));return[i,kep(u*n-i)];};
export const nen=(m,r=2.3)=>dia(m,r);
export const nhaN=(m='hong',mai='gach',w=.9,h=.85,d=.7)=>dung(`h ${w},${h},${d} #${m};p ${d+.12}:${-w/2-.12},0,${w/2+.12},0,0,${f(w*.45)} @0,${h},0 #${mai};h ${f(w*.26)},${f(h*.5)},.03 @${f(-w*.2)},0,${f(d/2+.005)} #nau;h ${f(w*.28)},${f(h*.3)},.03 @${f(w*.22)},${f(h*.4)},${f(d/2+.005)} #troi+`);
export const cot=(h=1.2,m='go')=>dung(`t .03,${h} #${m}`);
export const bangV=(t,w=1.5,h=.6,m='trang',v='gach',cao=1.1)=>dung(`t .03,${cao} @${f(-w*.36)},0,0 x2 #nau;h ${w},${h},.06,.03 @0,${cao},0 #${v};v ${f(w*.88)},${f(h*.72)}:chu:${t.replace(/ /g,'_')}|${m} @0,${f(cao+h/2)},.034`);
export const cay3=(k=1,m='la')=>dung(`t ${f(.07*k)},${f(.5*k)},${f(.05*k)} #nau;c ${f(.36*k)},.95 @0,${f(.75*k)},0 #${m};c ${f(.22*k)} @${f(.2*k)},${f(.62*k)},.05 #${m}+`);
