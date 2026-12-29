"""Dịch kịch bản thành bảng dựng phim:  python3 xuong/dich.py phim/tap-001 <thư mục tạm>
Chưa có giọng: ra loi.txt và phim.json với giờ ước lượng. Có giong.flac + giong.json: canh từng cảnh theo giọng thật, ra thêm phu-de.srt, seo.json.
Cú pháp: xuong/README.md. Cách gộp cụm đọc và canh chữ theo quãng lặng lấy từ xưởng của kênh Bi (cùng chủ), phần còn lại viết riêng cho Bông."""
import json, math, pathlib, re, sys
G = pathlib.Path(__file__).resolve().parent.parent; K = G / 'tai-san'; PH = json.loads((K / 'danh-muc-phim.json').read_text('utf8')) + json.loads((K / 'danh-muc-mua-2.json').read_text('utf8')) + json.loads((K / 'danh-muc-phim-2.json').read_text('utf8')); DM = {d['ma']: d['ten'] for d in json.loads((K / 'danh-muc.json').read_text('utf8')) + PH} | {'BDC-901': 'Cái chổi'}; FPS = 24
js = lambda f, a: (lambda s: set(re.findall(r"(?:^|[,{]\s*)'([^']+)':", s[s.index(a):s.index('\n};', s.index(a)) if '\n};' in s[s.index(a):] and a != 'BIEUCAM={' else s.index('};', s.index(a))], re.M)))((K / 'kho' / f).read_text('utf8'))
DIEN, MAT = js('dien.js', 'DONGTAC={'), js('nguoi.js', 'BIEUCAM={'); DIEN |= {d['ten'] for d in PH if 'BMD-139' <= d['ma'] <= 'BMD-183' or 'BMD-239' <= d['ma'] <= 'BMD-270' or 'BMD-296' <= d['ma'] <= 'BMD-299'}; MAT |= {d['ten'] for d in PH if 'BMD-184' <= d['ma'] <= 'BMD-197' or 'BMD-271' <= d['ma'] <= 'BMD-275'}
DOI = {'Xoa đầu', 'Ôm nhau', 'Bắt tay', 'Đập tay ăn mừng', 'Khoác vai', 'Kéo tay nhau chạy', 'Cõng', 'Bế em', 'Nắm áo đi thành hàng dài', 'Kéo dây cả nhóm', 'Ngồi chồng lên nhau', 'Giơ máy chụp ảnh chung', 'Giằng nhau món đồ', 'Mời nhau nhiều lần'}  # động tác hai người: người ghi ngay sau trong dòng là bạn diễn
THOITIET = {d['ten'].replace(' ', '_'): d['ten'] for d in PH if 'BMD-198' <= d['ma'] <= 'BMD-205' or 'BMD-276' <= d['ma'] <= 'BMD-279'}; CHUYEN = {d['ma'][4:]: d['ten'] for d in PH if 'BMD-218' <= d['ma'] <= 'BMD-223' or 'BMD-286' <= d['ma'] <= 'BMD-288'}; CHUDE = {str(d['phim']): int(d['ma'][4:]) for d in PH if d['ma'].startswith('NBG')}
VAI = dict(BONG=1, BI=2, ME=3, BO=4, ONG=5, BA=6, ONGN=7, BAN=8, COM=9, TEO=10, DUY=11, MIT=12, THAY=17, CO=18, HT=19, BV=20)
PX = {'PX-1': 'Phố nhà ống', 'PX-2': 'Phố nhà ống ban đêm', 'PX-3': 'Phố nhà ống dãy khác', 'PX-4': 'Làng quê mái ngói'}
CHO = {1: [(0, 0)], 2: [(-.42, 0), (.42, 0)], 3: [(-.72, 0), (0, -.35), (.72, 0)], 4: [(-.78, .1), (-.28, -.45), (.28, .1), (.78, -.45)], 5: [(-.95, 0), (-.48, -.5), (0, .1), (.48, -.5), (.95, 0)]}
NHAC = dict(mo=31, vd=1, rac=2, nguy=37, buon=44, nghi=42, giai=3, ket=48, lat=49, chao=50)  # 1, 2, 3 = bài của nhóm chủ đề
MUA2 = dict(mo=[31, 114, 115, 116], nguy=[37, 117, 118], ket=[48, 119, 120], chao=[50, 121, 122])  # từ tập 101: đổi nhạc luân phiên cho khỏi giống nhau; nhóm Nếu thì dùng NBG-111, 112, 113
NHOM = ['Tủ đồ phép thuật', 'Nhà Bông', 'Sân trường', 'Ăn gì hôm nay', 'Hội thú cưng', 'Công nghệ dở khóc dở cười', 'Phố xá kỳ quặc', 'Thi đấu mà như diễn hài', 'Cổ tích bị lỗi', 'Vũ trụ xàm xí', 'Nếu thì', 'Phép thuật ngõ nhỏ']
THUOC = {'di', 'nhay', 'run', 'xoay', 'to', 'nho', 'roi', 'nang', 'lo', 'm2', 'd2', 'cham', 'noi', 'lat', 'cam', 'kinh', 'non', 'mao', 'net', 'mo', 'gian', 'truot', 'tinh', 'bang'}
TAT = {k: v.replace('_', ' ') for k, v in (p.split('=') for p in ('vui=Cười_nhẹ cuoi=Cười_hết_cỡ nguong=Cười_ngượng so=Sợ_nhẹ ha=Há_hốc khoc=Khóc_toon meu=Mếu gian=Giận_dỗi nghi=Nheo_mắt_nghi_ngờ suy=Nhíu_mày_suy_nghĩ long=Mắt_long_lanh hao=Tự_hào nhay=Nháy_mắt chan=Chán_nản roi=Bối_rối thuong=Trung_tính '
    'vay=Vẫy_tay chi=Chỉ_tay hong=Chống_nạnh gio=Giơ_tay_phát_biểu vo=Vỗ_tay nhao=Nhảy chay=Chạy_tại_chỗ di=Đi_thường giat=Phản_ứng_giật_mình gai=Gãi_đầu lac=Lắc_đầu gat=Gật_đầu nga=Ngã_ngồi_toon truot=Trượt_chân_toon om=Ôm_đồ mua=Múa_nhịp_đơn keo=Kéo day=Đẩy cui=Cúi_chào che=Che_miệng_cười viet=Cầm_bút_viết dt=Gõ_điện_thoại ngoi=Ngồi_xuống nghieng=Nghiêng_đầu thi=Thì_thầm nem=Ném_nhẹ da=Đá_bóng dua=Đưa_nhận_đồ nang=Nâng_đồ nhat=Cúi_nhặt cat=Tạo_dáng_catwalk coi=Thổi_còi lui=Bật_lui dap=Đạp_xe').split())}
# khi kịch bản không ghi: máy tự chọn góc quay, nét mặt, động tác theo đoạn truyện
GOC = {1: ['trung+', 'can', 'trung>', 'thap+', 'can-', 'trung<'], 2: ['trung+', 'rong<', 'trung>', 'thap', 'rong+', 'trung-'], 3: ['trung+', 'rong+', 'trung>', 'rong-', 'trung<']}
MATD = dict(mo=['Cười nhẹ', 'Cười hết cỡ'], vd=['Bối rối', 'Há hốc', 'Cười nhẹ'], rac=['Há hốc', 'Bối rối', 'Sợ nhẹ', 'Cười ngượng'], nguy=['Sợ nhẹ', 'Há hốc', 'Mếu'], buon=['Mếu', 'Chán nản'], nghi=['Nhíu mày suy nghĩ', 'Mắt long lanh'], lat=['Há hốc', 'Bối rối'], giai=['Tự hào', 'Cười nhẹ', 'Mắt long lanh'], ket=['Cười hết cỡ', 'Há hốc'], chao=['Cười hết cỡ'])
DT = dict(mo=['Chỉ tay', 'Giơ tay phát biểu', 'Chống nạnh'], vd=['Nghiêng đầu', 'Chỉ tay', 'Gãi đầu'], rac=['Gãi đầu', 'Phản ứng giật mình', 'Lắc đầu', 'Chỉ tay'], nguy=['Phản ứng giật mình', 'Chạy tại chỗ', 'Lắc đầu'], buon=['Lắc đầu', 'Nghiêng đầu'], nghi=['Gãi đầu', 'Giơ tay phát biểu'], lat=['Phản ứng giật mình', 'Bật lui'], giai=['Chỉ tay', 'Gật đầu', 'Chống nạnh', 'Vỗ tay'], ket=['Vỗ tay', 'Che miệng cười'], chao=['Vẫy tay'])
CHUNG = '#Shorts #hoathinh #hoathinh3D #haihuoc #BongDaiTy', 'hoạt hình hài, hoạt hình 3D, hoạt hình Việt Nam, phim hoạt hình ngắn, Bông Đại Tỷ, chuyện hài hước, shorts hoạt hình'
GIONG = dict(COM=4, MIT=5, ME=6, CO=7, BA=8, BAN=9, BH=10, BO=11, ONG=12, TT=13, CT=14, BI=15, TEO=16, DUY=17, MAY=18, MA=19, COC=20, NHI=21, RU=22)  # {BO} ở đầu lời: câu ấy do vai phụ nói
THE = {'luat', 'ten', 'so', 'tuong', 'mo', 'ket', 'chuong'}; TENKHUNG = {d['ma'][4:]: d['ten'] for d in PH if d['ma'].startswith('BMD')}
KIEU = 'mua ke ngu thao truong vutru tron vua tien lab xanh do vang trang'.split()
class Loi(Exception): pass
def mon(t):
    m = re.match(r'^("[^"]+"|[=%&*]?(?:[A-ZĐ]+-?\d+|[A-ZĐ]+|\d+)(?::[a-z\d]+)?)', t)
    if not m: raise Loi(f'không hiểu: {t}')
    ten, con, o = m[1], t[m.end():], {'f': {}}
    for a, v in re.findall(r'\^([a-zA-Z]+\d?)(?:=([^\^@*/]+))?(?=[\^@*/]|$)', con):
        if a not in THUOC: raise Loi(f'thuộc tính lạ ^{a}')
        v = TAT.get(v, v.replace('_', ' ')) if v else True
        if a == 'm2' and v not in MAT or a == 'd2' and v not in DIEN: raise Loi(f'không có nét mặt/động tác: {v}')
        if a == 'cam' and f'BDC-{v}' not in DM: raise Loi(f'không có đồ cầm {v}')
        o['f'][a] = v if a in ('m2', 'd2', 'cam') or v is True else float(v)
    con = re.sub(r'\^[^@^*/]+', '', con); u = re.search(r'\((-?[\d.]+)(?:>(-?[\d.]+))?\)', con)
    if u: o['u'] = [float(u[1]), float(u[2] or u[1])]; con = con.replace(u[0], '')
    v = re.search(r'@(-?(?:\d+(?:\.\d+)?|\.\d+))?(?:,(-?(?:\d+(?:\.\d+)?|\.\d+))?)?(?:,(-?(?:\d+(?:\.\d+)?|\.\d+)))?', con)
    if v: o['x'], o['z'], o['r'] = float(v[1] or 0), float(v[2] or 0), float(v[3]) if v[3] else None; con = con.replace(v[0], '')
    for k, c in (('k', r'\*([\d.]+)'), ('y', r'/(-?[\d.]+)')):
        q = re.search(c, con)
        if q: o[k] = float(q[1]); con = con.replace(q[0], '')
    dt = [TAT.get(a, a.replace('_', ' ')) for a in con.split('.') if a]
    if ten[0] == '"': o |= dict(loai='bang' if 'bang' in o['f'] else 'chu', ten=ten[1:-1].replace('_', ' '))
    elif ten[0] in '=%&*':
        ma = ten[1:]; ma = ma if '-' in ma else {'=': 'BDC-', '%': 'BSV-', '&': 'BLU-', '*': 'BFX-'}[ten[0]] + ma.zfill(3)
        if ma not in DM: raise Loi(f'không có mã {ma}')
        o |= dict(loai={'=': 'vat', '%': 'con', '&': 'coche', '*': 'fx'}[ten[0]], ma=ma)
    else:
        a, _, mac = ten.partition(':'); so = VAI.get(a) or (int(a[1:]) if re.fullmatch(r'N\d+', a) else 0)
        if not so or f'BNV-{so:03}' not in DM: raise Loi(f'không có vai: {a}')
        if mac and not mac.isdigit() and mac not in KIEU: raise Loi(f'không có kiểu đồ: {mac}')
        if mac in ('23', '023', '24', '024'): raise Loi('023, 024 là cả nhóm người, dùng :mua hoặc :ke cho từng người')
        o |= dict(loai='nv', ma=f'{so:03}', mac=(mac.zfill(3) if mac.isdigit() else mac) if mac else None, bong=a == 'BONG')
        for d in dt:
            if d == 'noi': o['f']['noi'] = True
            elif d in DIEN: o['d'] = d
            elif d in MAT: o['m'] = d
            else: raise Loi(f'không có động tác hoặc nét mặt: {d}')
    return o
def doc(f):
    D, C, doan, canh, nhr, chg = {}, [], 'mo', None, None, 0
    for n, l in enumerate(pathlib.Path(f).read_text('utf8').splitlines(), 1):
        l = l.strip()
        if not l or l.startswith('//'): continue
        if l.startswith('==!'): C.append(dict(doan=doan, nhr=nhr, may='trung', mv='', giu=2.6, canh=canh, mon=[], tieng=[['NBG-051', .05, -2]], nhan=None, loi='', the=['chuong', 'BÔNG ĐẠI TỶ', l[3:].strip()])); continue  # thẻ tên phim, sau phần mở
        if l.startswith('=='):  # thẻ chương: == TÊN CHƯƠNG
            chg += 1; C.append(dict(doan=doan, nhr=nhr, may='trung', mv='', giu=2.1, canh=canh, mon=[], tieng=[['BAT-228', .05, -3]], nhan=None, loi='', the=['chuong', f'CHƯƠNG {chg}', l[2:].strip()])); continue
        if '|' not in l or not C and re.match(r'[a-z_]+: ', l):
            if l[0] == '#':
                doan, _, nhr = l[1:].strip().partition(' '); nhr = int(nhr) if nhr else None  # "# rac 37": đoạn rắc rối, dùng nhạc NBG-037
                if doan not in NHAC: raise SystemExit(f'dòng {n}: đoạn lạ {doan}, chỉ dùng {" ".join(NHAC)}')
            else: k, v = re.sub(r'\s+//.*$', '', l).split(':', 1); D[k.strip()] = v.strip()
            continue
        try:
            a, b, c = [s.strip() for s in (l.split('|') + [''])[:3]]; q = dict(doan=doan, nhr=nhr, may=None, mv='', giu=0.)
            for t in a.split():
                m = re.fullmatch(r'(rong|trung|can|thap|cao)([-+<>!]*)', t)
                if m: q['may'], q['mv'] = m[1], m[2]; continue
                ma, _, neo = t.partition('@')
                if t in THOITIET: q['troi'] = THOITIET[t]; continue
                m = re.fullmatch(r'(toi|nghieng|xam)=(-?[\d.]+)(?:>(-?[\d.]+))?', t)  # trời tối dần, khung cảnh nghiêng dần
                if m: q[m[1]] = [float(m[2]), float(m[3] or m[2])]; continue
                if t.startswith('>>') and t[2:] in CHUYEN: q['chuyen'] = CHUYEN[t[2:]]; continue
                if ma not in PX and not (ma in DM and ma.startswith('BBC')): raise Loi(f'bối cảnh hoặc góc máy lạ: {t}')
                canh = dict(ma=ma, neo=[float(x or 0) for x in neo.split(',')] if neo else None)
            if not canh: raise Loi('cảnh đầu chưa có bối cảnh')
            if D.get('khung') == 'ngang' and not re.search(r'(BBC|PX)-\d', a):  # phim dài: không ghi bối cảnh thì giữ luôn trời, độ tối của cảnh trước
                tr = next((p for p in reversed(C) if p['mon']), {})
                if 'troi' not in q and tr.get('troi'): q['troi'] = tr['troi']
                for v in ('toi', 'xam'):
                    if v not in q and tr.get(v): q[v] = [tr[v][1]] * 2
            q['canh'] = canh; q['mon'] = [mon(t) for t in re.findall(r'"[^"]+"\S*|\S+', b)]
            if c.count('[[') > 1: raise Loi('một dòng chỉ được một thẻ [[…]], thẻ thứ hai sẽ bị đọc thành lời: tách ra hai dòng')
            m = re.search(r'\[\[(.+?)\]\]', c)  # thẻ chèn: [[so:3,8 cm/chữ/Nguồn: NASA]]
            if m:
                q['the'] = [v.strip() for v in re.split(r'[:/]', m[1], maxsplit=1)]; q['the'] = [q['the'][0], *[v.strip() for v in (q['the'][1] if len(q['the']) > 1 else '').split('/') if v.strip()]]; c = c.replace(m[0], '')
                if q['the'][0] not in THE: raise Loi(f'thẻ lạ: {q["the"][0]}')
            m = re.match(r'\s*\{([A-Z]+|\d{3})\}\s*', c)  # câu của vai phụ
            if m:
                if m[1].isalpha() and m[1] not in GIONG: raise Loi(f'không có giọng {m[1]}')
                q['ai'] = f'BGI-{GIONG[m[1]]:03}' if m[1].isalpha() else f'BGI-{m[1]}'; c = c[m.end():]
            if not b and C:  # để trống: giữ người và đồ của cảnh trước, cơ chế chạy tiếp
                q['mon'] = [json.loads(json.dumps(o)) for o in next((p['mon'] for p in reversed(C) if p['mon']), []) if o['loai'] not in ('fx', 'chu')]
                for o in q['mon']:
                    o['f'] = {}
                    if o.get('tu'): o.pop('d', None); o.pop('m', None)
                    if o['loai'] == 'coche': e = o.get('u', [0, 1])[1]; o['u'] = [e, min(1., e + .2)]
            for o in q['mon']:  # do: BONG=032 BI=046 — mặc cả tập một bộ, cảnh nào ghi riêng thì theo cảnh
                if o['loai'] == 'nv' and not o['mac']:
                    for k_, m_ in re.findall(r'([A-Z]+)=(\d+)', D.get('do', '')):
                        if VAI[k_] == int(o['ma']): o['mac'] = m_.zfill(3)
            ng = [o for o in q['mon'] if o['loai'] == 'nv']
            for a_, b_ in zip(ng, ng[1:]):
                if a_.get('d') in DOI and not a_.get('ban'): a_['doi'] = 1; b_['ban'] = 1; b_['d'] = a_['d']
            for j, o in enumerate(ng):
                if 'm' not in o and (o.get('doi') or o.get('ban')): o['m'] = None
                if 'm' not in o: o['m'] = MATD[doan][(len(C) + j) % len(MATD[doan])]; o['tu'] = 1
                if 'd' not in o and 'di' not in o['f']: o['d'] = DT[doan][(len(C) * 2 + j) % len(DT[doan])]; o['tu'] = 1
                if len(ng) == 1 and o['bong'] and not q.get('ai'): o['f']['noi'] = True
            if m and ng and not any(o['f'].get('noi') for o in ng):
                ma_ = {'TT': 117, 'COC': 340, 'CT': 170}.get(m[1]) or VAI.get(m[1]); (next((o for o in ng if ma_ and int(o['ma']) == ma_), None) or next((o for o in ng if not o['bong']), ng[0]))['f']['noi'] = True
            if not q['may']: L = GOC[3 if any(o['loai'] == 'coche' for o in q['mon']) else min(2, max(1, len(ng)))]; g = L[len(C) % len(L)]; q['may'], q['mv'] = re.match(r'([a-z]+)(.*)', g).groups()
            if q['may'] == 'can':  # cận mặt mà cúi thì chỉ thấy đỉnh đầu
                for o in ng:
                    if o.get('d') in (TAT['nhat'], TAT['cui']) and 'cam' not in o['f']: o['d'] = TAT['nghieng']
            q['tieng'] = [[m[0], float(m[1] or 0), float(m[2] or 0)] for m in re.findall(r'~((?:BAT|TT)-\d+(?:-\d)?|NBG-\d+)(?:@([\d.]+))?(?::(-?\d+))?', c)]; c = re.sub(r'~(?:BAT|TT|NBG)-[\d-]+(@[\d.]+)?(:-?\d+)?', '', c)
            for m, *_ in q['tieng']:
                tep = {'B': f'am/tep/{m}.ogg', 'N': f'nhac/tep/{m}.ogg', 'T': f'am/thu/{m if m.count("-") > 1 else m + "-1"}.ogg'}[m[0]]
                if not (K / tep).exists(): raise Loi(f'không có tiếng {m}')
            g = re.search(r'\+([\d.]+)s', c); q['giu'] = float(g[1]) if g else 0.; c = re.sub(r'\+[\d.]+s', '', c); h = re.search(r'(?:^|(?<=\s))!!(?!!)(.+)$', c); q['nhan'] = h[1].strip() if h and '"' not in b else None; q['loi'] = re.sub(r'\s+', ' ', re.sub(r'(?:^|(?<=\s))!!(?!!).+$', '', c)).strip()
            if q['loi'] and not re.search(r'\w', q['loi']): raise Loi('lời chỉ có dấu câu thì máy đọc không ra tiếng, bỏ trống và ghi +1.2s')
            if not q['loi'] and not q['giu']: raise Loi('cảnh không có lời thì phải ghi thời gian, ví dụ +1.2s')
            tu = [o for o in q['mon'] if 'x' not in o and o['loai'] == 'nv']; S = CHO.get(len(tu)) or [(-1.1 + 2.2 * i / max(1, len(tu) - 1), -.45 * (i % 2)) for i in range(len(tu))]
            for o, (x, z) in zip(tu, S): o['x'], o['z'] = x, z
            for o in q['mon']: o.setdefault('x', 0.); o.setdefault('z', 0.); o['r'] = o.get('r') if o.get('r') is not None else (round(-o['x'] * 18, 1) if o['loai'] in ('nv', 'con') else 0)
            for a_, b_ in zip(ng, ng[1:]):
                if a_.get('doi'): g_ = round((a_['x'] + b_['x']) / 2, 2); a_['x'] = b_['x'] = g_; b_['z'] = a_['z']; a_['r'] = b_['r'] = 0
            C.append(q)
        except (Loi, ValueError) as e: raise SystemExit(f'{f} dòng {n}: {e}\n  {l}')
    return D, C
am = lambda s: re.search(r'[^\W\d_]|\d', s); sach = lambda s: s.replace('*', '')
def cum(C):
    """gộp cảnh thành cụm đọc: hết câu thì cắt"""
    R, a = [], []
    for i, q in enumerate(C):
        if not q['loi']:
            if a: R.append(a); a = []
            continue
        if a and C[a[-1]].get('ai') != q.get('ai'): R.append(a); a = []
        a.append(i); s = ' '.join(sach(C[j]['loi']) for j in a); cuoi = i + 1 == len(C)
        if cuoi or q['giu'] or re.search(r'[.!?…]["”]?$', q['loi']) and (len(s) > 80 or C[i + 1]['doan'] != q['doan']): R.append(a); a = []
    return R
def canh_giong(C, R, d):
    import numpy as np, soundfile as sf
    x, sr = sf.read(d / 'giong.flac'); M = json.loads((d / 'giong.json').read_text('utf8')); h = sr // 100; vt = {a[0]: k for k, a in enumerate(R)}; t, dat, i = .12, [], 0
    if len(M) != len(R): raise SystemExit('kịch bản đã đổi so với giọng: đọc lại giọng')
    while i < len(C):
        if i not in vt: C[i]['bd'] = t; C[i]['tu'] = []; t += C[i]['giu']; i += 1; continue
        a = R[vt[i]]; m = M[vt[i]]; y = x[int(m['a'] * sr):int(m['b'] * sr)]; n = len(y) // h; e = 20 * np.log10(np.sqrt((y[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-6); im = e < e.max() - 26; P, u = [], 0
        while u < n:
            v = u
            while v < n and im[v] == im[u]: v += 1
            if im[u] and v - u >= 5 and u > 8 and v < n - 6: P.append((u / 100, v / 100))
            u = v
        W = [w for k in a for w in sach(C[k]['loi']).split() if am(w)]; dai = n / 100; moc = [(0, 0., 0.)]; dung = []
        for k in [j + 1 for j, w in enumerate(W[:-1]) if re.search(r'[,.!?:;…]["”]?$', w)]:
            du = k / len(W) * dai; U = [p for p in P if p not in dung and p[0] > moc[-1][2] and abs((p[0] + p[1]) / 2 - du) < .8]
            if U: p = max(U, key=lambda p: (p[1] - p[0]) * 1.5 - .3 * abs((p[0] + p[1]) / 2 - du)); dung.append(p); moc.append((k, *p))
        moc.append((len(W), dai, dai)); bd, kt = [0.] * len(W), [0.] * len(W)
        for (k0, _, s0), (k1, e1, _) in zip(moc, moc[1:]):
            for j in range(k0, k1): bd[j] = s0 + (e1 - s0) * (j - k0) / (k1 - k0); kt[j] = s0 + (e1 - s0) * (j + 1 - k0) / (k1 - k0)
        dat.append([round(t, 3), m['a'], m['b']]); j = 0
        for k in a: w = [z for z in C[k]['loi'].split() if am(z)]; C[k]['tu'] = [(z, t + bd[j + r], t + kt[j + r]) for r, z in enumerate(w)]; C[k]['bd'] = C[k]['tu'][0][1] if w else t; j += len(w)
        i = a[-1] + 1; t += dai + .34 + C[a[-1]]['giu'] + (.45 if i < len(C) and C[i]['doan'] != C[a[-1]]['doan'] else 0)
    return dat, t
def uoc(C):
    t = .12; het = {a[-1] for a in cum(C)}
    for i, q in enumerate(C):
        w = [z for z in q['loi'].split() if am(z)]; q['bd'] = t; q['tu'] = [(z, t + j * .184, t + j * .184 + .184) for j, z in enumerate(w)]; t += len(w) * .184 + q['giu'] + (.34 if i in het else 0) + (.45 if i + 1 < len(C) and C[i + 1]['doan'] != q['doan'] else 0)
    return [], t
def phu_de(C):
    R = []
    for q in C:
        do, g = False, []
        for w, a, b in q['tu']:
            mo = w.lstrip('"“(').startswith('*'); d = do or mo or '*' in w; dong = bool(re.search(r'\*[,.!?:;…"”]*$', w)) and (w.count('*') > 1 or do); do = (do or mo) and not dong; g.append([w.replace('*', ''), int(d), a, b])
        while g:
            n = ky = 0
            while n < len(g) and ky + len(g[n][0]) <= 30:
                ky += len(g[n][0]) + 1; n += 1
                if n > 2 and re.search(r'[,.!?:;…]["”]?$', g[n - 1][0]): break
            n = max(1, n); n = len(g) if len(g) - n == 1 else n; k = g[:n]; g = g[n:]; R.append(dict(t=round(k[0][2] - .03, 3), het=round(k[-1][3] + .35, 3), chu=[[a[0], a[1]] for a in k]))
    for a, b in zip(R, R[1:]): a['het'] = min(a['het'], b['t'])
    return R
def tieng(C):
    """đặt tiếng: do kịch bản ghi, theo hiệu ứng, theo động tác và lúc đổi cảnh; tối đa khoảng 3 tiếng mỗi 2,5 giây"""
    FX = {'BFX-003': 57, 'BFX-005': 39, 'BFX-010': 57, 'BFX-011': 44, 'BFX-013': 31, 'BFX-014': 23, 'BFX-015': 34, 'BFX-016': 35, 'BFX-018': 54, 'BFX-036': 25}; DT = {'Vỗ tay': 72, 'Chạy': 70, 'Chạy tại chỗ': 70, 'Phản ứng giật mình': 26, 'Ngã ngồi toon': 31, 'Trượt chân toon': 41, 'Nhảy': 26}; T = []
    for i, q in enumerate(C):
        a = q['t']
        for m, t, d in q['tieng']: T.append((9, a + t, m, d))
        if i and q['canh']['ma'] != C[i - 1]['canh']['ma']: T.append((5, a - .22, 'NBG-053' if q['wipe'] else f'BAT-{28 + i % 2:03}', -5))
        for o in q['mon']:
            if o['loai'] == 'fx' and o['ma'] in FX: T.append((4, a + .1, f'BAT-{FX[o["ma"]]:03}', -4))
            if o['loai'] == 'nv' and o.get('d') in DT: T.append((2, a + .08, f'BAT-{DT[o["d"]]:03}', -9))
            if o['loai'] == 'chu' or 'to' in o['f']: T.append((4, a + .05, 'BAT-057', -4))
            if 'roi' in o['f']: T.append((4, a + .35, 'BAT-032', -3))
        if q['nhan']: T.append((5, a + .06, 'BAT-023', -2))
    R, cu = [], {}
    for u, t, m, d in sorted(T, key=lambda r: (-r[0], r[1])):
        if u < 9 and (any(abs(t - r[0]) < .16 for r in R) or sum(abs(t - r[0]) < 1.25 for r in R) >= 3 or any(abs(t - c) < 2.5 for c in cu.get(m, []))): continue
        R.append([round(max(0, t), 3), m, d]); cu.setdefault(m, []).append(t)
    return sorted(R)
def srt(C, dai):
    S, cu = [], []; W = [(w.replace('*', ''), a, b) for q in C for w, a, b in q['tu']]; g = lambda t: (lambda m: '{:02d}:{:02d}:{:02d},{:03d}'.format(m // 3600000, m // 60000 % 60, m // 1000 % 60, m % 1000))(round(t * 1000))  # làm tròn cả mốc rồi mới tách, không thì 29,9996 giây thành 29,000
    for i, w in enumerate(W):
        cu.append(w); s = ' '.join(x[0] for x in cu)
        if i + 1 == len(W) or re.search(r'[.!?…]["”]?$', w[0]) and len(s) > 14 or re.search(r'[,;:]$', w[0]) and len(s) > 34 or len(s) > 66: S.append([cu[0][1], w[2] + .25, s]); cu = []
    for a, b in zip(S, S[1:]): a[1] = min(a[1], b[0] - .02)
    def dong(s):
        if len(s) <= 40: return s
        w = s.split(); k = min(range(1, len(w)), key=lambda k: abs(len(' '.join(w[:k])) - len(' '.join(w[k:])))); return ' '.join(w[:k]) + '\n' + ' '.join(w[k:])
    return '\n'.join(f'{i}\n{g(a)} --> {g(min(b, dai))}\n{dong(s)}\n' for i, (a, b, s) in enumerate(S, 1))
def goc_may(C):
    """khung ngang: cảnh dài hơn 6 giây thì tự đổi góc máy ở chỗ hết câu, chuyển động vẫn chạy liền"""
    R = []
    for i, q in enumerate(C):
        T, day = q['giay'], (q.get('the') or [''])[0]; R.append(q); q['Tg'], q['bu'] = T, 0.
        if T < 6 or day in ('chuong', 'ket', 'mo') or q.get('nghieng') or any(o['loai'] == 'chu' for o in q['mon']) or q['mv'].count('=') : continue
        n = min(4, max(2, round(T / 4.3))); H = [(b + .06 - q['t'], 1.6 if re.search(r'[.!?…]["”*]*$', w) else .7 if re.search(r'[,:;]["”*]*$', w) else 0) for w, a, b in q['tu']]; cat = [0.]
        for k in range(1, n):
            U = [(d * 1.4 - abs(x - T * k / n), x) for x, d in H if x - cat[-1] > 2.1 and T - x > 2.1]
            if U and max(U)[0] > -1.2: cat.append(max(U)[1])
        nv = [j for j, o in enumerate(q['mon']) if o['loai'] == 'nv' and not re.search(r'nhóm|[Đđ]oàn|[Đđ]ội |Bầy|Hội |Gia đình', DM['BNV-' + o['ma']]) and o.get('d') not in ('Cầm bút viết', 'Ngủ gật', 'Ngã ngồi toon', 'Vấp ngã sấp', 'Bò trườn', 'Trùm chăn') and 'di' not in o['f'] and 'truot' not in o['f'] and not o.get('ban') and not o.get('doi')]; co = any(o['loai'] == 'coche' for o in q['mon']); may = q['may']
        nv.sort(key=lambda j: (not q['mon'][j]['f'].get('noi'), not q['mon'][j].get('bong')))
        for k, a in enumerate(cat[1:], 1):
            b = cat[k + 1] if k + 1 < len(cat) else T; p = {**q, 't': round((q['t'] + a) * FPS) / FPS, 'giay': 0, 'bu': 0, 'nhan': None, 'wipe': False, 'chuyen': None, 'phu': 1, 'tieng': []}
            if day not in ('so', 'tuong', 'luat'): p['the'] = None
            for v in ('toi', 'xam'):
                if q.get(v): p[v] = [q[v][1]] * 2
            if co or not nv: p['may'], p['mv'] = (('trung', '+') if may in ('rong', 'cao') else ('rong', '-')) if k % 2 else (may, '>')
            elif k % 2: p['may'], p['mv'] = ('trung', ['-', '>', '<'][i % 3]) if may == 'can' else ('can', ['+', '', '>'][i % 3]); p['nham'] = None if may == 'can' else nv[(k // 2) % len(nv)]
            else: p['may'], p['mv'] = (('rong', '>') if len(nv) > 1 else ('thap', '+')) if may != 'rong' else ('trung', '<'); p['nham'] = None
            R.append(p)
    for a, b in zip(R, R[1:]): a['giay'] = round(b['t'] - a['t'], 4)
    for q in R:
        if q.get('phu'): q['bu'] = round(q['t'] - g0['t'], 4)
        else: g0 = q
    return R
def chuong(C):
    return [(q['t'], q['the'][2]) for q in C if (q.get('the') or [''])[0] == 'chuong' and q['the'][1] != 'BÔNG ĐẠI TỶ']
def main(thu, tam):
    thu, tam = pathlib.Path(thu), pathlib.Path(tam); tam.mkdir(parents=True, exist_ok=True); D, C = doc(thu / 'kich-ban.txt'); Y = {str(y['tap']): y for y in json.loads((G / 'phim/y-tuong.json').read_text('utf8'))}.get(D['tap'], {}); D.setdefault('ten', Y.get('ten', '')); [D.setdefault('nhom', Y['nhom']) for _ in [0] if Y]; D.setdefault('bia_canh', str(next((i for i, q in enumerate(C) if any(o['loai'] == 'coche' for o in q['mon'])), 0) + 1)); R = cum(C); (tam / 'loi.json').write_text(json.dumps([(lambda s: dict(chu=s, giong=C[a[0]]['ai']) if C[a[0]].get('ai') else s)(' '.join(sach(C[k]['loi']) for k in a)) for a in R], ensure_ascii=False, indent=1), 'utf8'); co = (tam / 'giong.json').exists()
    dat, het = canh_giong(C, R, tam) if co else uoc(C); dai = math.ceil(max(het + float(D.get('duoi', 1.6)), float(D.get('toi_thieu', 0 if D.get('khung') == 'ngang' else 150.5))) * FPS) / FPS  # kênh chốt 2:30–2:55, tập đọc nhanh thì giữ cảnh cuối thêm cho đủ
    for i, q in enumerate(C): q['t'] = 0. if i == 0 else round(max(0, q['bd'] - .08) * FPS) / FPS; q['wipe'] = bool(i and q['doan'] != C[i - 1]['doan'] and q['canh']['ma'] != C[i - 1]['canh']['ma'])
    for i, q in enumerate(C): q['giay'] = round((C[i + 1]['t'] if i + 1 < len(C) else dai) - q['t'], 4)
    CG = C; ng0 = D.get('khung') == 'ngang'
    nh = NHOM.index(D['nhom']) * 3 if 'nhom' in D else 0; NH = dict(NHAC); nh = {30: 110, 33: 0}.get(nh, nh); NH |= dict(vd=nh + 1, rac=nh + 2, giai=nh + 3); t_ = int(D['tap']); NH |= {a: L[t_ % len(L)] for a, L in MUA2.items()} if t_ > 100 else {}; ng_ = D.get('khung') == 'ngang'; NH |= {a: CHUDE[D['phim']] for a in ('mo', 'ket', 'chao')} if D.get('phim') in CHUDE else {}; NH |= {a: int(b) for a, b in re.findall(r'(\w+)=(\d+)', D.get('nhac', ''))}; doan = []
    for q in C:
        k_ = q.get('nhr') or NH[q['doan']]
        if not doan or doan[-1][0] != q['doan'] or doan[-1][2] != k_: doan.append([q['doan'], q['t'], k_])
    bia_ = int(D.get('bia_canh', 1)) - 1
    if ng0:
        CG = goc_may(C); CG[-1]['giay'] = round(dai - CG[-1]['t'], 4); bia_ = CG.index(C[bia_])
    P = dict(tap=int(D['tap']), ten=D['ten'], dai=dai, fps=FPS, rong=1920 if ng_ else 1080, cao=1080 if ng_ else 1920, canh=[{k: q.get(k) for k in ('canh', 'may', 'mv', 'mon', 't', 'giay', 'wipe', 'nhan', 'troi', 'chuyen', 'toi', 'nghieng', 'xam', 'the', 'bu', 'Tg', 'nham', 'phu')} for q in CG], chu=phu_de(C), tieng=tieng(C), doan=doan, giong=dat, bia=dict(dong=D['bia'].split('/'), canh=bia_, luc=float(D.get('bia_luc', .6)), kieu=D.get('bia_kieu'), so=D.get('bia_so'), gan=[float(v) for v in D['bia_gan'].split(',')] if 'bia_gan' in D else None, lech=float(D['bia_lech']) if 'bia_lech' in D else None)); (tam / 'phim.json').write_text(json.dumps(P, ensure_ascii=False), 'utf8')
    chu = sum(len([w for w in q['loi'].split() if am(w)]) for q in C); print(f"tập {P['tap']} {P['ten']}: {len(C)} cảnh{f' ({len(CG)} góc máy)' if ng0 else ''}, {chu} chữ, {dai:.1f} giây{'' if co else ' (ước lượng)'}, {len(P['tieng'])} tiếng, {len(R)} cụm đọc")
    if ng_ and D.get('thu') != '1' and not 600 <= dai <= 900: print(f'  CHÚ Ý: phim dài phải 10–15 phút, đang {dai / 60:.1f} phút.')
    if not ng_ and D.get('thu') != '1' and not 150 <= dai <= 175: print(f'  CHÚ Ý: phải dài 150–175 giây, đang {dai:.0f}. Cắt hoặc thêm chữ, đừng đổi tốc độ giọng.')
    if co:
        (thu / 'phu-de.srt').write_text(srt(C, dai), 'utf8')
        if 'tieude' in D:
            if len(D['tieude']) > 100: raise SystemExit('tiêu đề dài quá 100 ký tự')
            if ng_:
                M = chuong(C); ml = '\n'.join(f'{int(t) // 60}:{int(t) % 60:02} {n}' for t, n in [(0, 'Mở đầu')] + M); D['mota'] += '\n\nMục lục\n' + ml if len(M) > 1 else ''; D.setdefault('hashtag', '#hoathinh3D #phimhoathinh #haihuoc #BongDaiTy'); CH1 = 'phim hoạt hình 3D, hoạt hình Việt Nam, hoạt hình hài, phim hoạt hình dài, Bông Đại Tỷ, viễn tưởng hài hước'
            else: CH1 = CHUNG[1]
            (thu / 'seo.json').write_text(json.dumps(dict(tap=P['tap'], kenh='Bống Đến Đây', tieu_de=D['tieude'], mo_ta=D['mota'].replace('\\n', '\n') + '\n\nGiọng đọc trong phim là giọng AI. Hình 3D, nhạc và tiếng động do kênh tự làm.\n\n' + (D.get('hashtag') or CHUNG[0]), tu_khoa=list(dict.fromkeys(k.strip() for k in (D['tukhoa'] + ', ' + CH1).split(','))), hashtag=(D.get('hashtag') or CHUNG[0]).split(), binh_luan_ghim=D.get('ghim', ''), dai_giay=round(dai, 1), dinh_dang='YouTube ngang 1920x1080' if ng_ else 'YouTube Shorts dọc 1080x1920', phu_de='phu-de.srt', anh_bia='anh-bia.jpg', noi_dung_ai=True, danh_cho_tre_em=None, ghi_chu='danh_cho_tre_em để trống: chủ kênh tự chọn khi đăng. Nhớ bật nhãn nội dung AI.'), ensure_ascii=False, indent=1) + '\n', 'utf8')
if __name__ == '__main__': main(*sys.argv[1:3])
