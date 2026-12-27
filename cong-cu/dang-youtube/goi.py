# ghép các tập đã nén thành một dòng byte liền, cắt gói 3,78 triệu byte: goi.py <tập đầu> <tập cuối> <tên lô>
import sys,os,json
C=3780000;a,b,l=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];K='/home/claude/dang/k/';P='/home/claude/dang/g/'+l+'/';os.makedirs(P,exist_ok=True)
off=0;man=[];buf=b'';g=0;du=True
for i in range(a,b+1):
    n=f'{i:03d}'
    if not os.path.exists(K+n+'.ok'): du=False;break
    r=open(K+n+'.ok').read().split();s=int(r[1]);man.append([n,off,s,r[5]]);off+=s;buf+=open(K+f't{n}.mp4','rb').read()
    while len(buf)>=C:
        f=P+f'{l}.{g:03d}'
        if not os.path.exists(f): open(f,'wb').write(buf[:C])
        buf=buf[C:];g+=1
if du and buf: open(P+f'{l}.{g:03d}','wb').write(buf);g+=1
open(P+l+'.man','w').write(json.dumps(man,separators=(',',':')))
da=set(open(P+'da-gui.txt').read().split()) if os.path.exists(P+'da-gui.txt') else set()
moi=[x for x in range(g) if str(x) not in da];print('chưa gửi:',moi[0] if moi else '-','→',moi[-1] if moi else '-')
print(l,'gói',g,'tập xong',len(man),'đủ' if du else 'chưa đủ')
