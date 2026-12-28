"""Cho máy nghe thử BAT-217 đến 351 (dùng lại nghe-thu.py), gộp vào am/nghe-am.json. Hạng tính sau khi trừ phần điểm chung của từng mô tả.
Đây chỉ là máy so tiếng với mô tả tiếng Anh, không thay cho tai người."""
from pathlib import Path
src=Path(__file__).with_name('nghe-thu.py').read_text().split("kq = {}")[0].replace("if int(k[4:]) < 97","if int(k[4:]) > 216")
exec(src)
v=lambda k:int(k[4:])<225 or int(k[4:]) in (268,300,324)
kq={}
for ten,J in (('nền',[i for i,k in enumerate(K) if v(k)]),('hiệu ứng',[i for i,k in enumerate(K) if not v(k)])):
    c=chu([MT[K[i]] for i in J]); s=E[J]@c.T; s=s-s.mean(0,keepdims=True)
    for a,i in enumerate(J): kq[K[i]]={'mo_ta':MT[K[i]],'hang':int((s[a]>s[a,a]).sum())+1,'trong':len(J),'may_nghe_ra':MT[K[J[int(s[a].argmax())]]]}
    h=[kq[K[i]]['hang'] for i in J]; print(ten,'hạng giữa',np.median(h),'/',len(J),'| top5',sum(x<=5 for x in h),'| top10',sum(x<=10 for x in h))
    for i in J:
        q=kq[K[i]]
        if q['hang']>10: print('  ',K[i],q['mo_ta'],'| hạng',q['hang'],'| nghe ra:',q['may_nghe_ra'])
o=json.loads((G/'am/nghe-am.json').read_text());o.update(kq);(G/'am/nghe-am.json').write_text(json.dumps(o,ensure_ascii=False,indent=0))
