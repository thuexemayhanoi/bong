// Khuôn dùng chung cho đạo cụ phim dài 51–110: giấy, biển, sổ, hộp, bánh xe, nơ.
import {L,VE,chu,mauCua} from './loi.js';
export const s=Math.sin,c=Math.cos,f=x=>+(+x).toFixed(3),P2=6.2832;
export const vg=(n,r,g,a0=0)=>L(n,i=>{const a=a0+i/n*P2;return g(f(s(a)*r),f(c(a)*r),i,f(a*57.2958));});
export const mat=(k,w,x,y,z,o='')=>`v ${w},${f(w*.75)}:mt:${k} @${x},${y},${z} ${o}`;
/** tấm bảng có chữ, gốc ở đáy */
export const bien=(t,x,y,w,h,m='trang',n='gach',z=0,d=.03,r='')=>`h ${w},${h},${d},.012 @${f(x)},${f(y)},${z} ${r} #${n};v ${f(w*.93)},${f(h*.86)}:chu:${t}|${m} @${f(x)},${f(y+h/2)},${f(z+d/2+.006)} ${r}`;
/** biển cắm cọc */
export const coc=(t,w,h,m='trang',n='gach',o={})=>`t ${o.r||.03},${f((o.y||.9)+h)} #${o.go||'go'};${o.vien?`h ${f(w+.06)},${f(h+.06)},.025,.015 @0,${f((o.y||.9)-.03)},.02 #${o.vien};`:''}${bien(t,0,o.y||.9,w,h,m,n,.04)};t ${f((o.r||.03)*3.5)},.04 #${o.go||'go'}-`;
/** tờ giấy có tranh */
export const to=(w,h,v,o={})=>`h ${w},${h},.014,.004 @${o.x||0},${o.y||0},${o.z||0} r${o.rx||0},${o.ry||0},${o.rz||0} #${o.m||'trang'};v ${f(w*.94)},${f(h*.95)}:${v} @${f((o.x||0)+s((o.ry||0)/57.3)*.012)},${f((o.y||0)+h/2)},${f((o.z||0)+c((o.ry||0)/57.3)*.012)} r${o.rx||0},${o.ry||0},${o.rz||0}`;
/** quyển sách, sổ dựng đứng */
export const sach=(w,h,d,m,t,o={})=>`h ${w},${h},${d},.015 @${o.x||0},${o.y||0},${o.z||0} #${m};h ${f(w-.02)},${f(h-.03)},${f(d*.76)} @${f((o.x||0)+.025)},${f((o.y||0)+.015)},${o.z||0} #kem;h .035,${f(h+.006)},${f(d+.012)},.01 @${f((o.x||0)-w/2+.02)},${f((o.y||0)-.003)},${o.z||0} #${m}-;${t?`v ${f(w*.78)},${f(o.th||h*.3)}:chu:${t}|${o.tm||'nghe'} @${f((o.x||0)+.015)},${f((o.y||0)+h*(o.ty||.7))},${f((o.z||0)+d/2+.006)}`:''}`;
/** sổ mở, hai trang nghiêng vào nhau */
export const moSach=(w,h,m,a,b,o={})=>{const g=14/57.3,X=w/2,Y=o.y||0;return`h ${f(w*2+.06)},${f(h+.04)},.03,.01 @0,${f(Y-.02)},-.03 #${m};h ${w},${h},.04,.006 @${-X},${Y},0 r0,14,0 #kem;h ${w},${h},.04,.006 @${X},${Y},0 r0,-14,0 #kem;v ${f(w*.9)},${f(h*.9)}:${a} @${f(-X+s(g)*.026)},${f(Y+h/2)},${f(.027)} r0,14,0;v ${f(w*.9)},${f(h*.9)}:${b} @${f(X-s(g)*.026)},${f(Y+h/2)},${f(.027)} r0,-14,0`;};
/** hộp giấy, có thể kèm nắp mở, chữ, nơ */
export const hopG=(w,h,d,m,t,o={})=>{const x=o.x||0,y=o.y||0,z=o.z||0;return`h ${w},${h},${d},.02 @${x},${y},${z} #${m};${o.mo?`h ${f(w-.04)},.012,${f(d-.04)} @${x},${f(y+h+.002)},${z} #${m}-;h ${f(w/2)},.02,${d} @${f(x+w*.68)},${f(y+h+w*.08)},${z} r0,0,24 #${m}+;h ${f(w/2)},.02,${d} @${f(x-w*.68)},${f(y+h+w*.08)},${z} r0,0,-24 #${m}+;`:`h ${f(w+.03)},${f(h*.2)},${f(d+.03)},.015 @${x},${f(y+h*.86)},${z} #${o.nap||m+'+'};`}${o.bang?`h ${f(w*.14)},${f(h+.01)},${f(d+.012)} @${x},${y},${z} #${o.bang};`:''}${o.no?`b .05:no:${f(w*.3)} @${x},${f(y+h*1.06+w*.16)},${z} #${o.no};`:''}${t?`h ${f(w*.8)},${f(h*.32)},.012,.004 @${x},${f(y+h*.2)},${f(z+d/2+.004)} #trang;v ${f(w*.75)},${f(h*.27)}:chu:${t}|${o.tm||'gach'} @${x},${f(y+h*.36)},${f(z+d/2+.014)}`:'h .01,.01,.01 @0,0,0'}`;};
export const banh=(x,z,r=.16,w=.1,y=r)=>`t ${r},${w},${r},18 @${x},${y},${z} r90,0,0 #den;t ${f(r*.55)},${f(w+.012)},${f(r*.55)},14 @${x},${y},${z} r90,0,0 #bac`;
export const lap=(x,y,z,r=.07,m='trang')=>`b .02:lap:${r} @${x},${y},${z} #${m} !s`;
export const ban=(w,d,h,m='go',ch='nau')=>`h ${w},.05,${d},.015 @0,${h},0 #${m};h .05,${h},.05 @${f(w/2-.06)},0,${f(d/2-.06)} x2 z2 #${ch}`;
/** người rơm khối nhỏ để trong đạo cụ */
export const bup=(x,z,m,t='den',k=1,y=0,mt='hat|cuoi')=>`h ${f(.2*k)},${f(.24*k)},${f(.14*k)},.03 @${x},${f(y+.12*k)},${z} #${m};h ${f(.18*k)},${f(.14*k)},${f(.12*k)},.02 @${x},${y},${z} #than;h ${f(.26*k)},${f(.24*k)},${f(.22*k)},.05 @${x},${f(y+.37*k)},${z} #da;h ${f(.28*k)},${f(.1*k)},${f(.24*k)},.04 @${x},${f(y+.54*k)},${z} #${t};v ${f(.22*k)},${f(.15*k)}:mt:${mt} @${x},${f(y+.48*k)},${f(z+.116*k)}`;
