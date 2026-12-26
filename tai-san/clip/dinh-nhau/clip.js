// Clip mẫu "Đụng hàng là dính nhau": ve(t) thuần theo thời gian, trả canvas một khung dọc.
import * as K from '../../kho/kho.js';
const {L,vai,NG,BC,BLU,H,dien,mon}=K,{THREE,dung,dat,gop,kep,tron,em,doan,nay}=L,P=Math.PI,s=Math.sin,c=Math.cos;
export const TL=await fetch(new URL('./dinh-nhau.json',import.meta.url)).then(r=>r.json());const C=TL.canh,W=TL.w,HH=TL.h;await L.napChu();
const may=new L.May(W,HH,1.6),cam=new THREE.PerspectiveCamera(34,W/HH,.05,200);
const nhin=(p,q,f=34)=>{cam.fov=f;cam.position.set(...p);cam.lookAt(...q);};
const lerp=(a,b,t)=>a.map((v,i)=>tron(v,b[i],t));
const canh=(k,them={})=>{const b=BC[k](),x=L.phong(...b.nen);x.children.find(o=>o.material?.isShadowMaterial).visible=false;L.den(x,{...b.den,R:6.5,...them});x.add(b.g);x.userData.b=b.g;return x;};
const fx=(cha,k,x,y,z,sc=1)=>{const g=new THREE.Group();g.position.set(x,y,z);g.scale.setScalar(sc);cha.add(g);return u=>{g.clear();if(u>0&&u<1)g.add(H.HU[k](u));};};
const noi=(p,t,a,b,m='cuoiTo')=>{if(t>a&&t<b)NG.datMat(p,{mieng:s(t*31)+s(t*47)*.6>0?m:'cuoi'});};
const NV=(m,o={})=>vai(m,{thang:1,khongCam:1,...o});
const tu=(t,a,d)=>kep((t-a)/d);
// ---- cảnh 1–3: sân trường ----
const S1=canh(TL.san||'014'),bong=NV('001');bong.g.position.set(0,0,1.1);const D=BLU[1]();D.g.position.set(0,0,1.0);S1.add(bong.g,D.g);const f1=fx(S1,'013',0,.02,1,1);
const ban=[NV('010'),NV('009',{ao:['Áo đồng phục','trang','ham'],duoi:['vayLy','ham','lam']})];ban[0].g.position.set(-1.7,0,-.9);ban[1].g.position.set(1.8,0,-1.2);S1.add(...ban.map(p=>p.g));
const D2={p:[NV('009',{ao:['Áo Bông','kem','den'],duoi:['vay','den','than'],giay:['Giày bệt','kem'],pk:['Nơ lớn']}),NV('001')]};const cap=gop(D2.p.map(p=>p.g));cap.position.set(0,0,1);S1.add(cap);const mo2=fx(S1,'015',-.24,1.35,1,.7);
// ---- cảnh 4–6: sân khấu, đội múa ----
const S2=canh('005');S2.userData.b.children.at(-1).visible=false;const SAN=.58,Z0=-1.1;const TOCM=[['Tóc búi','nau'],['Bob ngang','den'],['Tóc đuôi ngựa','nau-'],['Tóc búi','den'],['Tóc mái lệch','cam-'],['Bob ngang','nau']];
const PKD=[['Nơ lớn','ngoc'],['Nơ lớn','nghe'],['Băng đô','lam'],['Nơ lớn','tim'],['Băng đô','nghe'],['Nơ lớn','hong']];
const mua=TOCM.map((tc,i)=>{const p=NG.nguoi({nu:1,toc:tc,ao:['Áo múa','gach','trang'],duoi:['vayXoe','gach','nghe'],giay:['Giày bệt','gach'],pk:[PKD[i]],mat:{mieng:'cuoiTo'}});S2.add(p.g);return p;});
const HANG=mua.map((_,i)=>[(i%3-1)*.9+(i>2?.42:0)-(i>2?.2:0),i<3?-.6:-1.7]);
const B2=['den','nghe'].map(m=>{const p=NV('001',{pk:[['Nơ lớn',m],'Khuyên ngọc']});S2.add(p.g);return p;});const fMay=H.HU['014']?fx(S2,'014',0,SAN,Z0,1.6):()=>{},fNo=fx(S2,'036',0,1.2,.2,2.1),fSao=fx(S2,'005',0,1.5,.1,1),fDen=fx(S2,'035',0,SAN+1.2,-2.2,1.5);
// ---- cảnh 7: ba ông bố ----
const S3=canh('005');S3.userData.b.children.at(-1).visible=false;const BO=K.H&&(await import('../../kho/dan-vai.js')).TRANGPHUC['024']();const bo=BO.P;BO.g.children.slice().forEach(o=>S3.add(o));const f3=fx(S3,'013',0,.02,2.5,1.2),f3s=fx(S3,'003',0,2.2,2.5,1);
const chu3=H.chuK('CẠCH! CẠCH!','nghe','den',1.9,.6);S3.add(chu3);
// ---- cảnh 8: kết ----
const S4=L.phong('#ffe7b8','#f3a08e');L.den(S4,{R:3});const b4=NV('001');S4.add(b4.g);const f4=fx(S4,'036',0,.6,-.6,1.7);
function c1(t){const u=t/C.dinh;D.g.visible=false;cap.visible=false;bong.g.visible=true;f1(0);mo2(0);dien(bong,'Chỉ tay',.35+.25*s(t*2.2));NG.datMat(bong,{mat:t%2>1.25&&t%2<1.36?'nham':'hat'});noi(bong,t,.15,1.75);bong.g.rotation.y=.1*s(t*3);bong.J.nay.position.y=Math.abs(s(t*7))*.03;dien(ban[0],'Vẫy tay',t*1.2%1);dien(ban[1],'Nhảy',t*1.1%1);nhin(lerp([.9,1.5,7.1],[.5,1.4,6.0],em(u)),[0,1.42,1],36);return S1;}
function c2(t){const v=t-C.dinh;bong.g.visible=false;cap.visible=false;D.g.visible=true;mo2(0);dien(ban[0],'Phản ứng giật mình',kep((v-1.4)/.6));dien(ban[1],'Che miệng cười',v*1.4%1);const u=v<1.2?.02+v/1.2*.15:.18+(v-1.2)*.17;D.ve(Math.min(u,.62));f1(tu(v,1.4,.7));const r=v>1.43&&v<1.75?s(v*80)*.03*(1.75-v)/.3:0;nhin([.35+r,1.6+r,lerp([8.3],[6.4],em(v/2.4))[0]],[0+r,1.38,1],36);return S1;}
function c3(t){const v=t-C.com;bong.g.visible=false;D.g.visible=false;cap.visible=true;f1(0);const[a,b]=D2.p;dien(a,'Chạy tại chỗ',v*1.9%1,{dung:0});dien(b,'Chạy tại chỗ',(v*1.9+.5)%1,{dung:0});const g3=s(v*9)*.05;a.g.position.set(-.27+g3,0,.06);b.g.position.set(.27+g3,0,-.06);a.g.rotation.y=-.62;b.g.rotation.y=.95;cap.rotation.y=s(v*4)*.16+.05;NG.datMat(b,'Bối rối');NG.datMat(a,'Mếu');if(v>.15&&v<1.3&&s(v*33)>0)NG.datMat(a,{...NG.BIEUCAM['Sợ nhẹ'],mieng:'o'});mo2((v*.55)%1);nhin([-.1,1.4,5.0],[-.02,1.2,1],30);return S1;}
const TACH=C.tach+.97;
function sk(t){mua.forEach((p,i)=>{const a=i/6*P*2+(t>8.2?(Math.min(t,TACH)-8.2)*1.15:0),k=nay(kep((t-7.75-i*.05)/.5)),r=kep((t-TACH)/.55);const x0=(i%3-1)*1.02+(i>2?.3:0),z0=(i>2?-2.3:-.2);const rx=s(a)*.44,rz=Z0+c(a)*.44;const no=t>TACH;let x=tron(x0,rx,k),z=tron(z0,rz,k),y=SAN;const e=em(r);x=tron(x,HANG[i][0],e);z=tron(z,HANG[i][1],e);y+=s(r*P)*.75;
 if(t<8.0)dien(p,'Múa nhịp đơn',(t*.9+i*.17)%1);else if(!no)dien(p,'Trượt chân toon',(t*1.4+i/6)%1,{dung:0});else if(r<1)dien(p,'Nhảy',.5);else dien(p,i%2?'Tạo dáng catwalk':'Múa nhịp đơn',(t*.9+i*.12)%1);
 if(!no&&t>8.2)NG.datMat(p,['Há hốc','Mếu','Bối rối'][i%3]);if(no)NG.datMat(p,'Cười hết cỡ');p.g.position.set(x,y,z);p.g.rotation.y=tron(k>.02&&!no?a*k:0,0,0)+(no?tron(a%(P*2),a%(P*2)>P?P*2:0,e):0);for(const q in p.J.pk)p.J.pk[q].visible=no;});}
function c4(t){const v=t-C.mua;sk(t);B2.forEach(p=>p.g.visible=false);fNo(0);fSao(0);fMay(tu(t,8.2,.8));fDen((v*.35)%1);nhin(lerp([.7,2.6,6.6],[.35,3.5,5.0],em(v/2.8)),lerp([0,1.5,-1.1],[0,1.3,-1.1],em(v/2.8)),38);return S2;}
function c5(t){const v=t-C.nghi;sk(t);const p=B2[0];p.g.visible=true;B2[1].g.visible=false;p.g.position.set(-.42,0,1.0);p.g.rotation.y=.2;fNo(0);fMay(0);fDen(0);fSao(tu(v,1.35,1.3));
 if(v<1.4){dien(p,'Gãi đầu',v*.9%1);NG.datMat(p,'Nhíu mày suy nghĩ');noi(p,v,.1,1.3,'o');}else{dien(p,'Giơ tay phát biểu',kep((v-1.4)/.5)*.6);NG.datMat(p,'Mắt long lanh');noi(p,v,1.5,2.8,'tuoi');}nhin(lerp([.5,1.5,6.0],[.3,1.42,5.2],em(v/2.8)),[0,1.25,.6],33);return S2;}
function c6(t){const v=t-C.tach,doi=v>.42;sk(t);B2[0].g.visible=!doi;B2[1].g.visible=doi;const p=B2[doi?1:0];const g=em(kep((t-TACH-.25)/.5));p.g.position.set(tron(-.42,-.5,g),0,tron(1.0,1.3,g));p.g.rotation.y=doi&&v<.8?nay((v-.42)/.38)*P*2:.12;dien(p,v<.42?'Nâng đồ':t>TACH+.2?'Vỗ tay':'Tạo dáng catwalk',v<.42?.5:(v*1.6)%1,{dung:0});NG.datMat(p,'Tự hào');if(t>TACH)NG.datMat(p,'Cười hết cỡ');noi(p,v,.1,.95);fSao(v<1?tu(v,.35,.6):0);fNo(tu(t,TACH+.12,2.4));fMay(tu(t,TACH,.7));fDen((v*.3)%1);const k=em(kep((t-TACH+.12)/.4));nhin(lerp([.3,1.42,5.2],[.15,2.3,7.4],k),lerp([0,1.25,.6],[0,1.3,-.6],k),34);return S2;}
function c7(t){const v=t-C.bo,k=nay(kep((v-1.42)/.34));bo.forEach((p,i)=>{const a=(i-1)*P*2/3;const x=tron((i-1)*.86,s(a)*.3,k),z=2.45+tron(0,c(a)*.3-.05,k);p.g.position.set(x,.0,z);p.g.rotation.y=a*k+(k>.5?s(v*6)*.12:0);if(v<1.42){dien(p,['Vỗ tay','Gõ điện thoại','Vẫy tay'][i],v*1.3%1,{dung:i===1?1:0});NG.datMat(p,['Cười nhẹ','Trung tính','Cười hết cỡ'][i]);}else{dien(p,'Phản ứng giật mình',Math.min(.5,(v-1.42)*1.5));NG.datMat(p,['Há hốc','Bối rối','Cười ngượng'][i]);}});f3(tu(v,1.5,.7));chu3.visible=v>1.48;chu3.scale.setScalar(Math.max(.001,nay(kep((v-1.48)/.35))));chu3.position.set(0,2.2,3.0);chu3.rotation.z=.08;const r=v>1.5&&v<1.8?s(v*85)*.03*(1.8-v)/.3:0;nhin(lerp([.4+r,1.8,9.0],[.1+r,1.7,7.9],em(v/3.3)),[0,1.3+r,2.4],36);return S3;}
function c8(t){const v=t-C.ket;dien(b4,'Vẫy tay',v*1.3%1);NG.datMat(b4,v>2.35?'Nháy mắt':'Cười hết cỡ');noi(b4,v,.25,1.95);b4.g.position.y=0;b4.J.nay.position.y=Math.abs(s(v*6))*.05;b4.g.rotation.y=.1;f4(tu(v,.1,2.8));nhin([.35,1.15,5.2],[0,1.42,0],34);return S4;}
const DS=[[C.ket,c8],[C.bo,c7],[C.tach,c6],[C.nghi,c5],[C.mua,c4],[C.com,c3],[C.dinh,c2],[-1,c1]];
const ra=document.createElement('canvas');ra.width=W;ra.height=HH;
export function ve(t){const S=DS.find(d=>t>=d[0])[1](t);const x=ra.getContext('2d');x.drawImage(may.chup(S,cam),0,0);
 if(t<C.dinh+1.2){x.save();const e=kep((t-C.dinh-.95)/.25);x.globalAlpha=1-e;H.DOHOA['Nhãn hook dọc'](x,W,HH,{u:.12+t*1.2});x.restore();}
 if(t>=C.ket){x.save();x.translate(W*.14,-HH*.115);x.scale(.72,.72);H.DOHOA['Biển kết và logo Bông'](x,W,HH,{u:kep((t-C.ket-.1)/1.2)});x.restore();}
 const l=TL.loi.findLast(l=>t>=l[1]-.05);const het=TL.loi[TL.loi.indexOf(l)+1]?.[1]??TL.dai;if(l&&t<het-.05)H.DOHOA['Caption hai dòng'](x,W,HH,{chu:l[2],y:.8});
 for(const w of TL.wipe){const d=Math.abs(t-w);if(d<.3)H.wipe(x,W,HH,1-d/.3);}
 return ra;}
