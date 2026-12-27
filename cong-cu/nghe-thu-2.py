"""Cho máy nghe thử BAT-097 đến 216 (dùng lại nghe-thu.py), ghi am/nghe-am.json. Hạng tính sau khi trừ phần điểm chung của từng mô tả."""
import re,sys
from pathlib import Path
src=Path(__file__).with_name('nghe-thu.py').read_text().split("kq = {}")[0].replace("k for k in MT if int(k[4:]) < 97", "MT")
exec(src)
I=[i for i,k in enumerate(K) if int(k[4:])>96]
v=lambda k:int(k[4:])<117 or int(k[4:]) in (126,128,152,164,167,180,185,199,202,210)
kq={}
for ten,J in (('nền',[i for i in I if v(K[i])]),('hiệu ứng',[i for i in I if not v(K[i])])):
    c=chu([MT[K[i]] for i in J]); s=E[J]@c.T
    # chuẩn hoá theo cột để mô tả "dễ dãi" không át
    s=s-s.mean(0,keepdims=True)
    for a,i in enumerate(J): kq[K[i]]={'mo_ta':MT[K[i]],'hang':int((s[a]>s[a,a]).sum())+1,'trong':len(J),'may_nghe_ra':MT[K[J[int(s[a].argmax())]]]}
    h=[kq[K[i]]['hang'] for i in J]; print(ten,'hạng giữa',np.median(h),'/',len(J),'| top5',sum(x<=5 for x in h))
    for i in J:
        q=kq[K[i]]
        if q['hang']>10: print('  ',K[i],q['mo_ta'],'| hạng',q['hang'],'| nghe ra:',q['may_nghe_ra'])
o=json.loads((G/'am/nghe-am.json').read_text());o.update(kq);(G/'am/nghe-am.json').write_text(json.dumps(o,ensure_ascii=False,indent=0))
