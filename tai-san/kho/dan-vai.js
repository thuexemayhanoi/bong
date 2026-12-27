// 38 nhân vật và 28 bộ trang phục của Bông.
import {THREE,dung,L,dat,gop,nhuom,mo,VE,chu} from './loi.js';
import {nguoi,cam,datMat,no,BIEUCAM} from './nguoi.js';
import {vat} from './do-vat.js';
export const BONG={khung:'be_nu',nu:true,toc:['Tóc Bông','den'],ao:['Áo Bông','kem','den'],duoi:['vay','den','than'],giay:['Giày bệt','kem'],pk:['Nơ lớn','Khuyên ngọc'],mat:{mieng:'cuoiTo'}};
export const BI={khung:'be_nam',toc:['Tóc em trai','nau-'],ao:['Áo kẻ','ngoc','kem'],duoi:['short','cam'],giay:['Dép','lam'],mat:{mieng:'cuoiTo',tanNhang:1},ti:.86};
const lon=(o)=>({khung:'lon',...o,mat:{tre:false,...(o.mat||{})}}),gia=(o)=>({khung:'gia',...o,mat:{tre:false,nep:1,mayMau:'bac',mieng:'cuoi',...(o.mat||{})}});
export const VAI={
'001':BONG,'002':BI,
'003':lon({nu:1,toc:['Tóc búi','nau'],ao:['Áo sơ mi','dao','trang'],duoi:['vayMidi','ngoc','ngoc-'],pk:['Khuyên ngọc'],mat:{mieng:'cuoi'}}),
'004':lon({toc:['Rẽ ngôi','den'],ao:['Áo polo','lam','ham'],duoi:['quan','cat','cat-'],giay:['Giày thể thao','trang'],pk:[['Kính chữ nhật','nau']],mat:{mieng:'cuoiTo'},beo:.1}),
'005':gia({toc:['Tóc bạc ngắn'],ao:['Áo khoác nhẹ','trang','nau'],duoi:['quan','xam','than'],giay:['Dép','nau'],pk:[['Kính tròn','nghe']],mat:{ria:'bac'}}),
'006':gia({nu:1,toc:['Tóc bạc búi'],ao:['Áo gile','oai','tim'],duoi:['quan','tim-','tim'],giay:['Dép','hong'],mat:{mat:'nham'}}),
'007':gia({toc:['Tóc trọc bo','bac'],ao:['Áo kẻ','trang','lam'],duoi:['quan','ham','lam'],giay:['Dép','den'],pk:[['Mũ nồi','la']],mat:{mieng:'cuoiTo',ria:'bac'}}),
'008':gia({nu:1,toc:['Tóc bạc búi'],ao:['Áo dài cách điệu','la','nghe'],duoi:['quan','trang','trang'],pk:['Khăn quàng'],mat:{mieng:'tuoi'},beo:.08}),
'009':{nu:1,toc:['Tóc tết hai bên','nau-'],ao:['Áo múa','hong','trang'],duoi:['vayXoe','hong','trang'],giay:['Giày bệt','hong'],pk:[['Băng đô','nghe']],mat:{mieng:'tuoi'}},
'010':{khung:'be_nam',toc:['Tóc xoăn','nau-'],ao:['Áo hoodie','gach','nghe'],duoi:['quan','ham','lam'],giay:['Giày thể thao','la'],mat:{mieng:'luoi',may:[.1,.6],tanNhang:1}},
'011':{khung:'be_nam',toc:['Rẽ ngôi','den'],ao:['Áo gile','trang','lam'],duoi:['short','nau'],tatNgan:'trang',pk:[['Kính tròn','den']],mat:{mieng:'cuoi'}},
'012':{nu:1,ti:.8,toc:['Tóc mái ngố','nau'],ao:['Áo phông cổ tròn','trang','cam'],duoi:['yem','cam','cam-'],pk:[['Nơ tóc nhỏ','cam']],mat:{mat:'long',mieng:'oNho'}},
'013':{nu:1,ti:.95,toc:['Bob ngang','ham'],ao:['Áo hoodie','oai','tim'],duoi:['quan','tim-','tim'],giay:['Giày thể thao','trang'],mat:{mieng:'luon',ngh:.6,nhin:[-.6,.6],ma:1}},
'014':{khung:'be_nam',ti:1.06,toc:['Tóc ngắn dựng','den'],ao:['Áo thể thao','la','trang'],duoi:['short','trang'],tatNgan:'la',giay:['Giày thể thao','den'],pk:[['Băng đô','trang']],mat:{mieng:'lech',ngh:-.3}},
'015':{khung:'be_nam',beo:.18,toc:['Tóc mái ngố','den'],ao:['Áo polo','tim','oai'],duoi:['quan','than','den'],pk:[['Kính chữ nhật','gach']],mat:{mat:'nheo',mieng:'thang',ngh:-.3}},
'016':{nu:1,toc:['Tóc đuôi ngựa','nau'],ao:['Áo vest','gach','gach-'],duoi:['vay','ham','lam'],pk:[['Nơ cổ','nghe']],mat:{mieng:'cuoiTo',may:.5}},
'017':lon({toc:['Rẽ ngôi','than'],ao:['Áo vest','than','gach'],duoi:['quan','than','den'],giay:['Giày bệt','den'],pk:[['Kính chữ nhật','den']],mat:{mieng:'thang',ngh:-.7,ria:'than',ma:0}}),
'018':lon({nu:1,toc:['Tóc dài thẳng','nau-'],ao:['Áo dài cách điệu','hong','trang'],duoi:['quan','trang','trang'],giay:['Giày bệt','trang'],mat:{mieng:'cuoi'}}),
'019':lon({beo:.22,toc:['Tóc trọc bo','bac'],ao:['Áo vest','nau','nau-'],duoi:['quan','nau-','nau'],giay:['Giày bệt','den'],pk:[['Kính tròn','nghe']],mat:{mieng:'cuoi',mayMau:'bac',nep:1}}),
'020':lon({beo:.12,toc:['Tóc ngắn dựng','xam'],ao:['Bộ đồng phục công cộng','lam','ham'],duoi:['quan','ham','lam'],giay:['ung','den'],pk:['Mũ bảo vệ'],mat:{mieng:'lech',ria:'xam'}}),
'021':lon({nu:1,toc:['Tóc búi','den'],ao:['Áo kẻ','la','trang'],duoi:['quan','nau','nau-'],giay:['Dép','gach'],pk:['Nón lá',['Tạp dề','nghe']],mat:{mieng:'cuoiTo'}}),
'022':lon({beo:.2,toc:['Tóc ngắn dựng','den'],ao:['Áo ba lỗ','trang','gach'],duoi:['quan','lam-','ham'],giay:['Dép','nau'],pk:[['Khăn đội đầu','gach'],['Tạp dề','gach']],mat:{mieng:'cuoiTo',mohoi:1}}),
'023':lon({toc:['Tóc xoăn','cam-'],ao:['Áo sơ mi','trang','nghe'],duoi:['quan','cam-','nau'],pk:[['Tạp dề','cam'],['Mũ nồi','cam']],mat:{mieng:'cuoiTo',ria:'cam-'}}),
'024':lon({beo:.1,toc:['Tóc ngắn dựng','nau-'],ao:['Bộ đồng phục công cộng','ngoc','trang'],duoi:['quan','than','den'],giay:['Giày bệt','den'],pk:[['Mũ lưỡi trai','ngoc']],mat:{mieng:'lech',may:.3}}),
'025':lon({beo:.28,toc:['Tóc ngắn dựng','den'],ao:['Áo blouse','trang','gach'],duoi:['quan','than','den'],pk:['Mũ đầu bếp',['Nơ cổ','gach']],mat:{mieng:'cuoiTo',ria:'den'}}),
'026':lon({toc:['Tóc ngắn dựng','tim'],ao:['Áo gile','trang','tim'],duoi:['quan','den','tim'],giay:['Giày bệt','gach'],mat:{mieng:'lech',ria:'tim'}}),
'027':lon({toc:['Tóc ngắn dựng','den'],ao:['Áo kẻ','trang','den'],duoi:['short','den'],tatNgan:'den',giay:['Giày thể thao','den'],pk:['Còi cổ'],mat:{mieng:'thang',ngh:-.6}}),
'028':lon({nu:1,toc:['Tóc xoăn','gach-'],ao:['Áo khoác nhẹ','den','nghe'],duoi:['vayDai','den','nghe'],giay:['Giày bệt','nghe'],pk:[['Kính tròn','gach'],'Khuyên ngọc'],mat:{mat:'nheo',mieng:'lech',may:[.6,0]}}),
'029':lon({nu:1,toc:['Tóc đuôi ngựa','hong-'],ao:['Áo kẻ','trang','hong'],duoi:['yem','mint','ngoc'],giay:['Giày thể thao','hong'],pk:[['Mũ lưỡi trai','hong']],mat:{mieng:'cuoiTo'}}),
'030':lon({toc:['Tóc ngắn dựng','nau-'],ao:['Áo khóa kéo','cam','than'],duoi:['short','than'],giay:['Giày thể thao','cam'],pk:[['Mũ lưỡi trai','cam'],['Túi đeo','than']],mat:{mieng:'tuoi',mohoi:1}}),
'031':lon({beo:.12,toc:['Tóc ngắn dựng','xam'],ao:['Bộ kỹ thuật viên','nghe','than'],duoi:['quan','lam-','nghe'],giay:['ung','nau'],pk:['Mũ bảo hộ'],mat:{mieng:'lech',ria:'xam'}}),
'032':lon({nu:1,toc:['Tóc dài thẳng','oai'],ao:['Áo tiên','oai','mint'],duoi:['dam','oai','mint'],pk:['Khuyên ngọc'],mat:{mieng:'cuoi',mayMau:'tim'}}),
'033':lon({than:1,da:'troi',toc:['Chỏm','ham'],ao:['Áo ba lỗ','ham','nghe'],duoi:['chuong','troi','nghe'],mat:{mieng:'cuoiTo',ria:'ham',ngh:-.3,maMau:'rgba(80,90,200,.35)'}}),
'034':lon({beo:.25,toc:['Tóc xoăn','bac'],ao:['Áo vua','tim','nghe'],duoi:['quan','tim-','nghe'],giay:['Giày bệt','nghe'],pk:['Vương miện'],mat:{mieng:'luon',mohoi:1,ria:'bac',may:.5,ngh:.4}}),
'035':lon({toc:['Tóc ngắn dựng','den'],ao:['Áo dài cách điệu','lam','nghe'],duoi:['quan','den','den'],giay:['ung','den'],pk:['Mũ quan','Râu dài'],mat:{mieng:'thang',ngh:-.5}}),
'036':lon({toc:['Tóc ngắn dựng','nau'],ao:['Bộ đồng phục công cộng','gach','trang'],duoi:['quan','trang','nghe'],giay:['ung','den'],pk:['Mũ sĩ quan'],mat:{mieng:'thang',mat:'cham',may:.2}}),
'037':lon({da:'xam+',daDau:'xam+',gang:'xam',toc:['Tóc ngắn dựng','xam-'],ao:['Áo khoác nhẹ','xam','xam-'],duoi:['quan','xam-','xam'],giay:['Giày bệt','xam-'],pk:[['Mũ nồi','xam']],mat:{mieng:'thang',mat:'nham',ma:0}}),
'038':lon({da:'la',toc:['Không'],ao:['Áo phi hành','trang','cam'],duoi:['quan','trang','cam'],giay:['ung','cam'],gang:'cam',pk:[['Ăng-ten','la']],mat:{mat:'to',mieng:'cuoi',maMau:'rgba(240,200,40,.5)',mayMau:'khong'}}),
};
const CAM={'005':['P','BDC-030',[0,0,0],1],'011':['P','BDC-010',[0,0,80],.8],'014':['T','BDC-046',[0,0,0],1],'015':['P','BDC-054',[0,0,0],1.1],'016':['P','mic',[0,0,20],1],'017':['P','BDC-010',[90,0,0],1],'018':['T','BDC-002',[70,0,0],1.1],'021':['T','BDC-044',[0,0,0],1],'022':['P','BDC-031',[0,0,0],1],'023':['P','BDC-032',[0,0,0],1.1],'024':['P','volang',[0,0,0],1],'025':['P','muoi',[0,0,0],1],'026':['P','keo',[0,0,0],1],'028':['P','diem10',[0,0,0],1],'029':['P','BDC-040',[0,0,0],1.1],'030':['P','BDC-066',[0,0,0],1],'031':['P','cole',[0,0,0],1],'032':['P','duaphep',[0,0,0],1.1],'035':['P','giao',[0,0,0],1],'036':['P','ken',[0,0,0],1],'037':['P','covẽ',[0,0,0],1],'027':['P','thedo',[0,0,0],1]};
Object.assign(vat,{mic:'t .022,.16,.03 @0,-.02,0 #den;c .05 @0,.17,0 #bac','volang':'o .15,.022 @0,.02,.05 #den;h .28,.03,.03 @0,.005,.05 #than;t .04,.03 @0,0,.05 r90,0,0 #nghe','muoi':'t .016,.34 @0,-.1,0 #go;t .07,.05,.09 @0,.23,0 #bac',keo:'o .035,.012 @.035,-.03,0 x2 #gach;p .015:-.012,0,.012,0,.004,.2,-.004,.2 @0,.01,0 r0,0,9 x2 #bac','diem10':'t .015,.22 @0,-.06,0 #go;t .13,.03 @0,.14,0 r90,0,0 #nghe;v .2,.2:chu:10|gach @0,.155,.02',cole:'h .04,.26,.03 @0,-.04,0 #bac;p .03:-.07,0,.07,0,.07,.09,.03,.05,-.03,.05,-.07,.09 @0,.2,0 #bac',duaphep:'t .014,.32 @0,-.05,0 #trang;b .04:sao:.09 @0,.33,0 #nghe !s;b .03:no:.06 @0,.24,.02 #hong',giao:'t .018,1.5 @0,-.85,0 #go;p .03:-.05,0,.05,0,0,.22 @0,.65,0 #bac;c .05 @0,.62,0 #gach','ken':'t .018,.34,.03 @0,-.05,0 r60,0,0 #nghe;k .08,.14,12,.03 @0,.19,.2 r240,0,0 #nghe','covẽ':'t .012,.24 @0,-.05,0 #xam-;t .02,.04 @0,.18,0 #bac;k .02,.07 @0,.21,0 #xam',thedo:'h .1,.15,.012,.01 #gach'});
const lay=(k)=>k.startsWith('BDC')?vat[k]():dung(vat[k]);
const DANG={'001':[-.35,-.9,.5,.0],'002':[2.7,0,.25,0],'006':[.35,-1.2,.5,-.4],'009':[1.2,0,1.2,0],'010':[.3,0,2.5,-.5],'012':[.3,-1.6,.3,-1.6],'013':[.12,-1.9,.12,-1.9],'019':[.3,-1.3,.3,-1.3],'034':[.6,-1.8,.6,0],'033':[.5,-2,.5,-2],'038':[.3,0,2.4,0],'003':[.3,0,1,-1.9],'008':[.3,-1.2,.3,-1.2],'007':[.3,0,1,-1.5],'004':[.5,-1.9,.25,0],'020':[.3,0,2.2,-1.9],'036':[.12,0,.3,0]};
export {CAM,DANG,lon,gia,vaiThu,vaiNV,nhieu};
export function vai(ma,them={}){const o0=VAI[ma];if(!o0)throw Error('chưa có vai '+ma);if(typeof o0==='function')return o0(them);const o={...o0,...them,mat:{...(o0.mat||{}),...(them.mat||{})}};const p=nguoi(o);const d=DANG[ma]||[.2,0,.2,0];const c=!them.khongCam&&CAM[ma];if(!them.thang){p.J.vT.rotation.z=d[0];p.J.kT.rotation.x=d[1];p.J.vP.rotation.z=-d[2];p.J.kP.rotation.x=d[3];if(c){const k=c[0];p.J['v'+k].rotation.set(-.35,0,k==='T'?.25:-.25);p.J['k'+k].rotation.x=-1.15;}}
 if(c){const v=lay(c[1]);const w=cam(p,c[0],v,0,-.05,.04,[c[2][0]+86,c[2][1],c[2][2]],c[3]);p.vat=w;}
 for(const k in o.gan||{}){const x=dung(o.gan[k]);if(k==='than'&&o.vua)x.scale.set(p.k.W/.35,p.k.H/.36,p.k.T/.23);p.J[k].add(x);}
 if(ma==='033'){p.J.hT.visible=p.J.hP.visible=false;p.J.hong.add(dung('k .34,.42,10,.06 @0,-.68,0 r180,0,0 #troi;c .1 @.1,-.72,.05 #troi+;t .3,.07,.3,12 @0,-.02,0 #gach'));p.g.add(dat(dung('n .5,.13,.26,1.3,1.1 @0,.05,0 #nghe;t .12,.05 #nghe-;p .08:0,0,.2,.06,.26,.16,.2,.17,0,.1 @.24,.08,0 #nghe;o .08,.02 @-.3,.13,0 #nghe'),0,-.02,0,0,1));p.J.nay.position.y=.42;}
 if(ma==='037')p.g.add(dung('t .42,.16,.38,8 @0,-.16,0 #xam')),p.g.position.y=.16;
 return p;}
// ---- trang phục ----
const B=(o)=>()=>vaiThu({...BONG,...o});const vaiThu=o=>{const p=nguoi(o);p.J.vT.rotation.z=.4;p.J.kT.rotation.x=-.3;p.J.vP.rotation.z=-.4;return p;};
const vaiNV=(m,o)=>()=>vaiThu({...VAI[m],...o,mat:{...(VAI[m].mat||{}),...(o.mat||{})}});
const nhieu=(f,n=3,x=.62)=>()=>{const g=new THREE.Group();const P=[];for(let i=0;i<n;i++){const p=f(i);p.g.position.set((i-(n-1)/2)*x,0,-Math.abs(i-(n-1)/2)*.12);g.add(p.g);P.push(p);}return{g,J:P[0].J,P};};
export const TRANGPHUC={
'001':B({}),'002':B({ao:['Áo đồng phục','trang','ham'],duoi:['vayLy','ham','lam'],tatNgan:'trang',giay:['Giày bệt','den']}),
'003':B({ao:['Áo ngủ','troi','trang'],duoi:['quan','troi','trang'],giay:['Dép','trang'],pk:['Nơ lớn','Mũ ngủ'].slice(1),mat:{mat:'nheo',mieng:'oNho'}}),
'004':B({ao:['Áo khoác nhẹ','trang','dat'],duoi:['vay','dat-','dat'],giay:['ung','nau']}),
'005':B({ao:['Áo khóa kéo','troi','lam'],duoi:['quan','ham','troi'],giay:['Giày thể thao','trang']}),
'006':()=>{const p=B({ao:['Áo trơn','nghe'],duoi:['short','dat'],giay:['Dép','ngoc']})();p.J.than.add(dung('v .24,.2:chu:NGHỈ~TRƯA|gach @0,.2,.122;b .02:trang:.04 @.12,.29,.115 #trang'));return p;},
'007':()=>{const p=B({duoi:['short','den']})();for(const c of'TP'){p.J['g'+c].add(dung('h .125,.13,.135,.02 @0,-.15,0 #gach;h .13,.026,.14,.008 @0,-.14,0 *3:0,.045,0 #trang'));}mo(p.J.gT,.22);return p;},
'008':B({ao:['Áo ba lỗ','trang','ngoc'],duoi:['vayXoe','ngoc','trang'],giay:['Dép','nghe'],pk:['Mũ rơm','Khuyên ngọc']}),
'009':B({pk:['Nơ lớn','Khuyên ngọc',['Khăn quàng','gach']]}),
'010':()=>{const p=B({})();cam(p,'P',vat['BDC-024'](),0,-.08,.02,[0,90,0],1.1);return p;},
'011':B({duoi:['vayXoe','gach','nghe'],ao:['Áo Bông','trang','gach']}),
'012':B({ao:['Áo múa','gach','trang'],duoi:['vayXoe','gach','nghe'],giay:['Giày bệt','gach'],pk:[['Nơ lớn','gach'],'Khuyên ngọc']}),
'013':B({ao:['Áo thể thao','ngoc','trang'],duoi:['short','ngoc-'],tatNgan:'trang',giay:['Giày thể thao','nghe'],pk:[['Nơ lớn','ngoc']],toc:['Tóc đuôi ngựa','den']}),
'014':B({ao:['Áo ba lỗ','ngoc','nghe'],duoi:['short','ngoc'],giay:['Dép','nghe'],pk:[['Mũ bơi','nghe']],toc:['Tóc Bông','den']}),
'015':B({ao:['Áo tiên','mint','hong'],duoi:['vayXoe','mint','hong'],pk:[['Nơ lớn','hong']]}),
'016':B({ao:['Áo múa','oai','nghe'],duoi:['dam','oai','hong'],pk:['Vương miện','Khuyên ngọc']}),
'017':()=>{const p=B({ao:['Áo phi hành','trang','dat'],duoi:['quan','trang','dat'],giay:['ung','dat'],gang:'dat',pk:['Mũ kính']})();p.J.dau.add(dat(dung('b .06:no:.2 #troi !k;b .02:no:.14 @0,0,.04 #ngoc !s;t .012,.16 @0,-.2,0 #bac'),0,.86,0));return p;},
'018':B({ao:['Áo blouse','trang','ngoc'],duoi:['quan','ngoc-','ngoc'],giay:['Giày thể thao','ngoc'],pk:[['Nơ lớn','ngoc'],['Kính tròn','ngoc']]}),
'019':vaiNV('002',{ao:['Áo đồng phục','trang','ham'],duoi:['short','ham'],giay:['Giày thể thao','gach']}),
'020':vaiNV('002',{ao:['Áo ba lỗ','trang','lam'],duoi:['short','lam'],mat:{mieng:'luoi'}}),
'021':vaiNV('009',{ao:['Áo múa','gach','trang'],duoi:['vayXoe','gach','nghe'],giay:['Giày bệt','gach'],pk:[['Nơ lớn','gach']]}),
'022':vaiNV('010',{ao:['Áo thể thao','cam','trang'],duoi:['short','trang'],tatNgan:'cam',pk:[['Băng đô','trang']]}),
'023':nhieu(i=>vaiThu({nu:1,toc:[['Tóc búi','Bob ngang','Tóc đuôi ngựa'][i],['nau','den','nau-'][i]],ao:['Áo múa','gach','trang'],duoi:['vayXoe','gach','nghe'],giay:['Giày bệt','gach'],pk:i===1?[]:[],mat:{mieng:['cuoi','tuoi','cuoiTo'][i]}})),
'024':nhieu(i=>vaiThu({...VAI['004'],beo:[.1,.25,0][i],toc:[['Rẽ ngôi','den'],['Tóc trọc bo','nau'],['Tóc ngắn dựng','xam']][i],ao:['Áo kẻ','trang','gach'],pk:i?[]:[['Kính chữ nhật','nau']],mat:{tre:false,mieng:['cuoi','cuoiTo','thang'][i],ria:i===1?'nau':null}}),3,.72),
'025':vaiNV('004',{ao:['Áo phông cổ tròn','ham','nghe']}),'026':vaiNV('006',{pk:[['Tạp dề','la'],'Nón lá']}),
'027':vaiNV('034',{ao:['Áo vua','gach','nghe'],mat:{mieng:'cuoiTo',mohoi:0,ngh:0}}),'028':()=>{const p=vaiNV('024',{})();p.J.than.add(dung('h .16,.07,.02 @.1,.2,.16 #trang;v .15,.06:chu:TÀI_XẾ|gach @.1,.235,.172'));return p;},
};

// Mặc nhanh một kiểu đồ cho bất kỳ vai nào, giữ mặt và tóc của vai: vaiMac('010','mua')
export const KIEU={mua:{ao:['Áo múa','gach','trang'],duoi:['vayXoe','gach','nghe'],giay:['Giày bệt','gach']},ke:{ao:['Áo kẻ','trang','gach']},ngu:{ao:['Áo ngủ','troi','trang'],duoi:['quan','troi','trang'],giay:['Dép','trang']},thao:{ao:['Áo thể thao','ngoc','trang'],duoi:['short','ngoc-'],giay:['Giày thể thao','nghe']},
truong:{ao:['Áo đồng phục','trang','ham']},vutru:{ao:['Áo phi hành','trang','dat'],duoi:['quan','trang','dat'],giay:['ung','dat'],gang:'dat'},tron:{ao:['Áo trơn','trang']},vua:{ao:['Áo vua','gach','nghe']},tien:{ao:['Áo tiên','mint','hong']},lab:{ao:['Áo blouse','trang','ngoc']},xanh:{ao:['Áo trơn','lam']},do:{ao:['Áo trơn','gach']},vang:{ao:['Áo trơn','nghe']}};
// kiểu 'trang': mất hết màu từ đầu tới chân, chỉ còn nét mặt
const trangHet=v=>{const o={da:'trang'};for(const k of['toc','ao','duoi','giay'])if(v[k])o[k]=[v[k][0],'trang','trang'];o.pk=(v.pk||[]).map(x=>[Array.isArray(x)?x[0]:x,'trang']);return o;};
export const vaiMac=(ma,k)=>vaiNV(ma,k==='trang'?trangHet(VAI[ma]):KIEU[k])();
