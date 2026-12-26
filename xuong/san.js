// Sân khấu một cảnh: dựng bối cảnh, người, đồ, cơ chế, hiệu ứng theo phim.json rồi vẽ khung tại giây t.
import * as K from '../tai-san/kho/kho.js';import {PX} from '../tai-san/kho/pho-xa.js';import {TRANGPHUC} from '../tai-san/kho/dan-vai.js';
const {L,vai,NG,BC,SV,BLU,H,dien,mon}=K,{THREE,gop,kep,tron,em,nay}=L,s=Math.sin,P=Math.PI,D=P/180;
const TENPX={'PX-1':'Phố nhà ống','PX-2':'Phố nhà ống ban đêm','PX-3':'Phố nhà ống dãy khác','PX-4':'Làng quê mái ngói'};
// chỗ đứng [x,y,z] và phần che trước mặt cần ẩn, cho bối cảnh mà chỗ tự tính không hợp
export const NEO={'BBC-005':[0,0,.75],'PX-1':[0,0,3.6],'PX-2':[0,0,3.6],'PX-3':[0,0,3.6],'PX-4':[1.25,0,2.2],'BBC-001':[.35,0,2.6],'BBC-017':[-1.1,0,1.3],'BBC-047':[.15,0,2.2],'BBC-035':[0,0,2.9]};
const AN={'BBC-005':g=>{g.children.at(-1).visible=false;}};// ẩn hàng ghế trước sân khấu
const kho=new Map();
function canh(q){const m=q.ma;if(!kho.has(m)){if(kho.size>3){const k=kho.keys().next().value;kho.delete(k);}const b=(TENPX[m]?PX[TENPX[m]]:BC[m.slice(4)])();const S=L.phong(...b.nen);S.children.find(o=>o.material?.isShadowMaterial).visible=false;AN[m]?.(b.g);S.add(b.g);const n=b.nhin,h=new THREE.Vector3(n[0]-n[3],0,n[2]-n[5]),xa=h.length();h.normalize();const neo=NEO[m]||[n[3],0,n[5]+(n[2]-n[5])*.33];L.den(S,{...b.den,R:6.5,tam:[neo[0],.9,neo[2]-.6]});kho.set(m,{S,b,neo,h,xa});}
 const c=kho.get(m);const neo=q.neo?[q.neo[0]||0,q.neo[1]||0,q.neo[2]??c.neo[2]]:c.neo;return{...c,neo};}
const MIENG={b:'cuoiTo'};
function dungMon(o){const g=new THREE.Group();let ve=()=>{};
 if(o.loai==='nv'){const p=o.mac?TRANGPHUC[o.mac]():vai(o.ma,{thang:1,khongCam:1});g.add(p.g);const cao=(p.k.hong+p.k.H+.55)*(p.o?.ti||1);const d=o.d||(o.f.di!==undefined?'Đi thường':null);const ph=(+o.ma*.37)%1;
  ve=(t,T)=>{const sau=t>T*.5;let dt=sau&&o.f.d2||d,mt=sau&&o.f.m2||o.m;const v={'Chạy':1.7,'Chạy tại chỗ':1.9,'Đi thường':1.15,'Nhảy':1.1,'Vỗ tay':1.8,'Múa nhịp đơn':.9,'Trượt chân toon':1.3,'Vẫy tay':1.1}[dt]||.62;const MOT=['Phản ứng giật mình','Giơ tay phát biểu','Ngã ngồi toon','Ngồi xuống','Chỉ tay','Cúi chào','Bật lui','Cúi nhặt'].includes(dt);
   if(dt)dien(p,dt,MOT?Math.min(.62,t*1.6):(t*v+ph)%1);else{dien(p,'Đi thường',0);p.J.nay.position.y=Math.abs(s(t*2.4+ph*6))*.015;p.J.dau.rotation.z=s(t*1.3+ph*6)*.05;p.J.vT.rotation.z=.16+s(t*1.6)*.04;p.J.vP.rotation.z=-.16-s(t*1.6)*.04;}
   if(mt)NG.datMat(p,mt);else if((t+ph*3)%2.7>2.58)NG.datMat(p,{mat:'nham'});if(o.f.noi)NG.datMat(p,{...(mt?NG.BIEUCAM[mt]:{}),mieng:s(t*29+ph)+s(t*43)*.6>0?'cuoiTo':'cuoi'});};g.userData.cao=cao;}
 else if(o.loai==='vat')g.add(mon(o.ma));else if(o.loai==='con'){const v=SV[o.ma.slice(4)]();g.add(v.g);ve=t=>{v.song?.(t);v.g.position.y=Math.abs(s(t*5))*.03;};}
 else if(o.loai==='coche'){const b=BLU[+o.ma.slice(4)]();g.add(b.g);const[a,z]=o.u||[0,1];ve=(t,T)=>b.ve(tron(a,z,kep(t/Math.max(.1,T))));g.userData.cao=2;}
 else if(o.loai==='fx'){const w=new THREE.Group();g.add(w);ve=(t,T)=>{w.clear();const u=o.u?tron(o.u[0],o.u[1],kep(t/T)):kep(t/Math.min(T,1.8));if(u>0&&u<1)w.add(H.HU[o.ma.slice(4)](u));};}
 else{const w=Math.min(2.1,.28+o.ten.length*.17);g.add(H.chuK(o.ten,'nghe','gach',w,Math.min(.62,w*.42)));}
 const f=o.f,k0=o.k||1;return{o,g,cao:g.userData.cao||1,ve:(t,T,neo)=>{ve(t,T);let x=o.x,y=(o.y??(o.loai==='chu'?2.25:o.loai==='fx'?.6:0)),z=o.z,r=(o.r||0)*D,k=k0;if(f.di!==undefined){const u=em(kep(t/T*1.05));x=tron(o.x,f.di,u);if(u<.98)r=(f.di>o.x?1:-1)*1.15;}
   if(f.nhay)y+=Math.abs(s(t*7))*.22;if(f.run)x+=s(t*70)*.015;if(f.xoay)r+=t*(f.xoay===true?4:f.xoay);if(f.lo)y+=.35+s(t*2.2)*.09;if(f.to)k*=nay(kep(t/.45));if(f.nho)k*=tron(1,.35,em(kep(t/T)));if(f.roi)y+=Math.max(0,2.6-t*t*18)+(t>.38&&t<.75?s((t-.38)/.37*P)*.18:0);if(f.nang)y+=em(kep(t/T))*.9;if(o.loai==='chu')k*=nay(kep(t/.35));
   g.position.set(neo[0]+x,neo[1]+y,neo[2]+z);g.rotation.y=r;g.rotation.z=f.lat?em(kep(t/.6))*P:0;g.scale.setScalar(Math.max(.001,k));}};}
const cam=new THREE.PerspectiveCamera(34,.5625,.05,200),may={};let dang=null;
export function dungCanh(q){const c=canh(q.canh);if(dang)for(const m of dang.M)dang.c.S.remove(m.g);const M=q.mon.map(dungMon);for(const m of M)c.S.add(m.g);dang={q,c,M};return dang;}
export function khung(q,t,W,HH,ss=1.6){if(dang?.q!==q)dungCanh(q);const{c,M}=dang,T=q.giay,neo=c.neo;c.b.ve?.(q.t+t);for(const m of M)m.ve(t,T,neo);
 const N=M.filter(m=>m.o.loai==='nv'||m.o.loai==='con'||m.o.loai==='coche'),ds=N.length?N:M;const X=ds.flatMap(m=>m.o.f.di!==undefined?[m.o.x,m.o.f.di]:[m.o.x]);const r=ds.some(m=>m.o.loai==='coche')?1.15:.5;const x0=Math.min(...X,0*1)-r,x1=Math.max(...X)+r,giua=(x0+x1)/2,rong=x1-x0,cao=Math.max(1,...ds.map(m=>(m.o.y||0)+m.cao*(m.o.k||1)));
 const u=em(kep(t/T)),kieu=q.may,tk=Math.tan(17*D);let xa=Math.max(rong/(2*tk*.5625),cao/(2*tk)*({can:.95,trung:1.75,rong:2.5,thap:1.9,cao:2.3}[kieu]));if(kieu==='can')xa=Math.min(xa,cao/(2*tk)*1.35+.4);const day=q.mv.includes('+')?-.13:q.mv.includes('-')?.15:-.04;xa*=1+day*u;const ngang=(q.mv.includes('<')?-1:q.mv.includes('>')?1:.18)*(u-.5)*.55;
 const ys=kieu==='can'?cao*.72:cao*.56,yc={can:cao*.8,trung:cao*.82,rong:cao*1.05,thap:.28,cao:cao*2.3}[kieu];const g=Math.atan2(c.h.x,c.h.z)*.55,rung=q.mv.includes('!')&&t<.5?s(t*88)*.035*(1-t*2):0;const tx=neo[0]+giua+(kieu==='can'?0:ngang*.4),tz=neo[2];
 cam.fov=34;cam.position.set(tx+s(g)*xa+ngang+rung,neo[1]+yc+rung,tz+Math.cos(g)*xa);cam.lookAt(tx,neo[1]+ys+(kieu==='rong'?.12*cao:0),tz);for(const m of M)if(m.o.loai==='chu'){const tran=neo[1]+ys+(kieu==='rong'?.12*cao:0)+(yc-ys)*.75/xa+(xa-.75)*tk*.66;m.g.position.y=Math.min(m.g.position.y,tran);m.g.position.x=tx+(m.o.x||0)*.5;m.g.position.z=Math.max(m.g.position.z,neo[2]+.75);const rg=Math.min(2.1,.28+m.o.ten.length*.17),vua=2*(xa-.75)*tk*.5625*.8;if(rg>vua)m.g.scale.multiplyScalar(vua/rg);}
 const k=W+'x'+HH;return(may[k]??=new L.May(W,HH,ss)).chup(c.S,cam);}
