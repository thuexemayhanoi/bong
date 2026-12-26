"""Bảng 60 bài nhạc của Bông. A, B: vòng hợp âm (0 = chủ). Đổi số ở đây rồi chạy soan.py <số bài>."""
BAI, NGAN = {}, {}
def n(k, nhom, ten, dung, bpm, khoa, the, A, B, le, le2, dem, nd, bas, nb, go, ry, ry2, **o): BAI[k] = dict(ten=ten, nhom=nhom, dung=dung, bpm=bpm, khoa=khoa, the=the, A=[int(c) for c in A], B=[int(c) for c in B], le=le, le2=le2, dem=dem, nd=nd, bas=bas, nb=nb, go=go, ry=ry, ry2=ry2, hat=700 + k, **o)
V, R_, C = 'mở luật, ví dụ vui', 'rắc rối leo thang', 'cao trào, gỡ rối'
g = 'Tủ đồ phép thuật'
n(1, g, 'Nơ nghiêng gió nổi', V, 112, 62, 'lydi', '01050140', '34013440', 'tranh', 'chuong', 'uke', 'uke', 'om', 'dan', 'lac', 'vua', 'thua', bong=1, xoay=.6, gv='vuot')
n(2, g, 'Cả tủ áo nổi loạn', R_, 124, 57, 'dori', '00330044', '33663344', 'gay', 'ken', 'dam', 'nguyet', 'lech', 'tuba', 'ron', 'nghich', 'vua', nang=1, gv='truot')
n(3, g, 'Thay đồ thần tốc', C, 146, 62, 'truong', '04530434', '34153445', 'nguyet', 'chuong', 'uke', 'uke', 'di', 'tram', 'duoi', 'day', 'vua', bong=1, gv='vuot')
g = 'Nhà Bông'
n(4, g, 'Bữa sáng nhà Bông', V, 98, 60, 'truong', '05340534', '31403144', 'huyt', 'trung', 'uke', 'uke', 'om', 'dan', 'lac', 'vua', 'thua', bong=1, xoay=.9)
n(5, g, 'Bố mẹ đang giảng giải', R_, 108, 55, 'thu', '00335544', '55662244', 'ken', 'gay', 'cham', 'gay', 'di', 'tuba', 'ron', 'nghich', 'nghich', xoay=.6, gv='moi')
n(6, g, 'Cả nhà cùng chạy', C, 138, 60, 'truong', '03040344', '53405344', 'trung', 'huyt', 'uke', 'nguyet', 'nhun', 'dan', 'nhay', 'day', 'vua')
g = 'Sân trường'
n(7, g, 'Trống vào lớp', V, 120, 65, 'truong', '00440344', '35403544', 'sao', 'dochoi', 'cham', 'dochoi', 'om', 'tuba', 'ruoc', 'vua', 'day', bong=1, gv='trong')
n(8, g, 'Thầy gọi tên ai', R_, 104, 57, 'thu', '00004400', '33001144', 'gay', 'sao', 'cham', 'gay', 'giu', 'tuba', 'ron', 'nghich', 'thua', nang=1)
n(9, g, 'Tan học ùa ra', C, 150, 67, 'truong', '04530415', '34013454', 'dochoi', 'sao', 'uke', 'uke', 'di', 'tram', 'hoi', 'day', 'vua', gv='trong')
g = 'Ăn gì hôm nay'
n(10, g, 'Gõ bát gõ đũa', V, 116, 60, 'mixo', '00660344', '33006644', 'trung', 'nguyet', 'uke', 'uke', 'lech', 'tram', 'bat', 'vua', 'nghich', bong=1)
n(11, g, 'Sợi phở dài mãi', R_, 126, 62, 'dori', '00330066', '33443344', 'bau', 'trung', 'dam', 'nguyet', 'lech', 'dan', 'bat', 'thua', 'day', nang=1, gv='truot')
n(12, g, 'Đại tiệc cả phố', C, 140, 60, 'truong', '03410341', '53415344', 'xep', 'trung', 'cham', 'uke', 'om', 'tuba', 'hoi', 'day', 'vua')
g = 'Hội thú cưng'
n(13, g, 'Mèo đi rón rén', V, 100, 57, 'dori', '00330044', '66330044', 'gay', 'ken', 'cham', 'gay', 'di', 'gay', 'ron', 'nghich', 'vua', xoay=1., gv='moi')
n(14, g, 'Đàn vịt lạch bạch', R_, 114, 60, 'truong', '00440044', '33005544', 'ken', 'gay', 'cham', 'uke', 'om', 'tuba', 'nhay', 'vua', 'day', xoay=.8)
n(15, g, 'Đuổi theo cún con', C, 158, 62, 'truong', '04530434', '53415344', 'trung', 'ken', 'uke', 'nguyet', 'nhun', 'tram', 'duoi', 'day', 'day', gv='truot')
g = 'Công nghệ dở khóc dở cười'
n(16, g, 'Bấm nhầm một nút', V, 122, 60, 'truong', '05340534', '34253445', 'vuong', 'dochoi', 'rai', 'vuong', 'lech', 'vi', 'may', 'vua', 'nghich', bong=1, tron=dict(dem=.7))
n(17, g, 'Còn một phần trăm', R_, 132, 57, 'thu', '00550066', '33664444', 'vuong', 'ma', 'dam', 'vuong', 'nhun', 'vi', 'may', 'nghich', 'day', nang=1, tron=dict(dem=.7))
n(18, g, 'Khởi động lại', C, 144, 62, 'mixo', '06300630', '34063404', 'dochoi', 'vuong', 'rai', 'dochoi', 'di', 'vi', 'may', 'day', 'vua')
g = 'Phố xá kỳ quặc'
n(19, g, 'Phố đông xe chậm', V, 108, 62, 'truong', '01450145', '34013444', 'xep', 'tranh', 'cham', 'nguyet', 'om', 'tuba', 'cho', 'vua', 'thua', bong=1, xoay=.6)
n(20, g, 'Xếp hàng theo chiều ngang', R_, 118, 57, 'dori', '00660033', '33660044', 'tranh', 'xep', 'dam', 'nguyet', 'lech', 'tuba', 'cho', 'nghich', 'vua', nang=1, gv='moi')
n(21, g, 'Thang máy chạy ngang', C, 136, 60, 'truong', '03450345', '51345134', 'nguyet', 'xep', 'uke', 'uke', 'di', 'tram', 'hoi', 'day', 'vua')
g = 'Thi đấu mà như diễn hài'
n(22, g, 'Vào sân', V, 126, 62, 'truong', '00340034', '35143544', 'dong', 'sao', 'cham', 'nguyet', 'om', 'tuba', 'ruoc', 'vua', 'day', bong=1, gv='trong')
n(23, g, 'Hiệp phụ căng thẳng', R_, 134, 57, 'thu', '00660055', '33660044', 'trung', 'dong', 'dam', 'nguyet', 'nhun', 'tram', 'hoi', 'nghich', 'day', nang=1, gv='trong')
n(24, g, 'Nước rút', C, 162, 62, 'truong', '04530434', '34153444', 'dong', 'nguyet', 'uke', 'uke', 'nhun', 'tram', 'duoi', 'day', 'vua', gv='trong')
g = 'Cổ tích bị lỗi'
n(25, g, 'Ngày xửa ngày xưa nhầm trang', V, 132, 65, 'lydi', '01050145', '34013444', 'chuong', 'tranh', 'rai', 'tranh', 'om', 'dan', 'van', 'vua', 'thua', ba=1, bong=1, gv='vuot')
n(26, g, 'Ma sợ người', R_, 112, 57, 'oan', '00110044', '33004411', 'ma', 'gay', 'cham', 'gay', 'di', 'tuba', 'ron', 'thua', 'nghich', nang=1)
n(27, g, 'Phép thuật chạy đúng', C, 150, 65, 'truong', '04530434', '53415344', 'tranh', 'chuong', 'rai', 'tranh', 'di', 'dan', 'van', 'day', 'vua', ba=1, gv='vuot')
g = 'Vũ trụ xàm xí'
n(28, g, 'Trạm vũ trụ tan ca', V, 104, 60, 'lydi', '01010141', '45014544', 'ma', 'trung', 'cham', 'chuong', 'lech', 'vi', 'cho', 'thua', 'vua', bong=1, xoay=.5)
n(29, g, 'Trọng lực đi lạc', R_, 116, 57, 'oan', '00110055', '33114444', 'trung', 'ma', 'dam', 'vuong', 'lech', 'vi', 'ron', 'nghich', 'thua', nang=1, gv='truot')
n(30, g, 'Phi thuyền lao vút', C, 148, 62, 'mixo', '06340634', '36143644', 'vuong', 'trung', 'rai', 'chuong', 'nhun', 'vi', 'duoi', 'day', 'vua')
g = 'Theo đoạn phim'
n(31, g, 'Chuyện là thế này', '3 giây đầu, nêu luật', 124, 62, 'truong', '04530434', '34053444', 'nguyet', 'trung', 'uke', 'uke', 'lech', 'tram', 'nhay', 'nghich', 'vua', dang=['A', 'B', 'A3'], bong=1)
n(32, g, 'Cái gì thế kia', '3 giây đầu, chuyện lạ', 118, 57, 'dori', '00330044', '66334444', 'gay', 'dochoi', 'cham', 'gay', 'di', 'tuba', 'ron', 'nghich', 'nghich', dang=['A', 'B', 'A3'])
n(33, g, 'Một ví dụ, hai ví dụ', 'loạt ví dụ hài', 120, 60, 'truong', '03040304', '51345134', 'trung', 'ken', 'uke', 'uke', 'om', 'tuba', 'nhay', 'vua', 'nghich', xoay=.7)
n(34, g, 'Tỉnh bơ', 'hài mặt lạnh', 92, 57, 'dori', '00330033', '66330044', 'ken', 'uke', 'cham', 'uke', 'di', 'gay', 'lac', 'nghich', 'thua', xoay=1.)
n(35, g, 'Hàng xóm thì thào', 'tin đồn, tò mò', 106, 60, 'mixo', '00660066', '33006644', 'dochoi', 'gay', 'cham', 'gay', 'lech', 'gay', 'ron', 'day', 'nghich', gv='moi')
n(36, g, 'Mọi thứ hỏng bét', 'rắc rối lớn', 128, 55, 'thu', '00665544', '33664444', 'dong', 'gay', 'dam', 'nguyet', 'nhun', 'tuba', 'hoi', 'nghich', 'day', nang=1, gv='trong')
n(37, g, 'Đếm ngược', 'sắp trễ, hồi hộp', 120, 57, 'thu', '00005555', '33334444', 'trung', 'ma', 'rai', 'gay', 'nhun', 'gay', 'tim', 'thua', 'nghich', nang=1)
n(38, g, 'Rón rén vào hang', 'bí mật, hồi hộp nhẹ', 96, 55, 'oan', '00110044', '55114444', 'bau', 'gay', 'cham', 'gay', 'giu', 'dan', 'tim', 'thua', 'nghich')
n(39, g, 'Chạy ngay đi', 'rượt đuổi', 168, 57, 'thu', '00665544', '33664444', 'nguyet', 'dong', 'dam', 'nguyet', 'nhun', 'tram', 'duoi', 'day', 'day', gv='truot')
n(40, g, 'Rượt nhau quanh chợ', 'rượt đuổi vui', 160, 62, 'truong', '00440044', '33004444', 'xep', 'trung', 'uke', 'uke', 'om', 'tuba', 'duoi', 'day', 'vua')
n(41, g, 'Bông chống cằm', 'Bông suy nghĩ', 84, 60, 'truong', '05340534', '31403144', 'trung', 'huyt', 'rai', 'uke', 'giu', 'dan', 'em', 'nghich', 'thua', dang=['mo', 'A', 'B', 'A3'])
n(42, g, 'À, ra rồi', 'Bông nghĩ ra cách', 116, 62, 'lydi', '01010145', '34453445', 'chuong', 'nguyet', 'uke', 'uke', 'lech', 'dan', 'lac', 'vua', 'day', bong=1, gv='vuot')
n(43, g, 'Kế hoạch của đại tỷ', 'chuẩn bị, lập đội', 112, 57, 'dori', '00330044', '66334444', 'nguyet', 'dong', 'cham', 'nguyet', 'di', 'tuba', 'cho', 'nghich', 'vua', xoay=.6)
n(44, g, 'Buồn một chút thôi', 'buồn nhẹ, bị hiểu lầm', 72, 57, 'thu', '05260526', '33663344', 'bau', 'sao', 'rai', 'uke', 'giu', 'dan', 'khong', 'thua', 'thua', dang=['mo', 'A', 'B', 'A3'], phong=.9, vang=-12)
n(45, g, 'Xin lỗi nhé', 'làm lành', 80, 60, 'truong', '04530434', '53415344', 'sao', 'chuong', 'rai', 'tranh', 'giu', 'dan', 'em', 'thua', 'vua', dang=['mo', 'A', 'B', 'A3'], phong=.8, vang=-13)
n(46, g, 'Được rồi', 'gỡ xong, ăn mừng', 132, 62, 'truong', '03410341', '53415344', 'dong', 'tranh', 'uke', 'uke', 'di', 'tuba', 'hoi', 'vua', 'day', bong=1, gv='trong')
n(47, g, 'Cả phố nhảy múa', 'kết vui đông người', 126, 60, 'truong', '05340534', '34053444', 'xep', 'huyt', 'uke', 'uke', 'lech', 'tuba', 'hoi', 'vua', 'day')
n(48, g, 'Ấm như nồi cơm', 'kết ấm, gia đình', 88, 65, 'truong', '04530434', '31403144', 'tranh', 'huyt', 'rai', 'uke', 'om', 'dan', 'em', 'vua', 'thua', bong=1, phong=.8)
n(49, g, 'Khoan, còn nữa', 'cú lật cuối', 110, 57, 'dori', '00330044', '11441144', 'ken', 'dochoi', 'cham', 'gay', 'di', 'tuba', 'lac', 'nghich', 'vua', dang=['A', 'B', 'A3'], xoay=.8, gv='moi')
n(50, g, 'Hẹn mai gặp lại', 'lời chào cuối tập', 118, 62, 'truong', '04530434', '34153444', 'huyt', 'tranh', 'uke', 'uke', 'lech', 'dan', 'nhay', 'vua', 'thua', dang=['A', 'B', 'A3'], bong=1)
g = 'Nhạc hiệu và chuyển cảnh'
def s(k, ten, dung, giay, khoa, the, no, goo=()): NGAN[k] = dict(ten=ten, nhom=g, dung=dung, giay=giay, khoa=khoa, the=the, goo=list(goo), **{'not': no})
B0 = [(0, 7, .3), (.27, 9, .3), (.54, 10, .2), (.72, 9, .36), (1.08, 8, .36)]
s(51, 'Nhạc hiệu Bông', 'logo mở đầu', 3.4, 62, 'truong', [(t, b, d, c, v) for t, b, d in B0 + [(1.44, 11, .3), (1.8, 14, 1.2)] for c, v in (('nguyet', .8), ('chuong', .35))] + [(1.8, b, 1.3, 'uke', .5) for b in (0, 4, 7, 9)], [(0, 'TR', .6), (.54, 'MO', .5), (1.08, 'TR', .5), (1.44, 'TC', .5), (1.8, 'TR', .8), (1.8, 'VT', .5)])
s(52, 'Nhạc hiệu kết', 'biển kết', 5.2, 62, 'truong', [(t * 1.15, b, d, c, v) for t, b, d in B0 + [(1.44, 11, .3), (1.8, 9, .3), (2.16, 8, .3), (2.52, 7, 1.6)] for c, v in (('huyt', .7), ('tranh', .6))] + [(2.9, b, 1.8, 'tranh', .45) for b in (0, 4, 7, 9, 11)], [(0, 'TR', .5), (.62, 'BN', .5), (1.24, 'TR', .5), (1.86, 'BN', .5), (2.48, 'TR', .5), (2.9, 'TR', .7)])
s(53, 'Chuyển cảnh nơ nở', 'wipe nơ', 1.6, 62, 'truong', [(i * .055, 4 + i, .5, 'tranh', .55 + i * .03) for i in range(10)] + [(.6, 14, .9, 'chuong', .7)], [(.6, 'BN', .7)])
s(54, 'Chuyển cảnh lộn xuống', 'đổi cảnh hụt', 1.6, 57, 'dori', [(i * .07, 14 - i, .4, 'trung', .7) for i in range(9)] + [(.7, 3, .5, 'ken', .8)], [(.72, 'TR', .8)])
s(55, 'Ta đa', 'khoe kết quả', 1.8, 62, 'truong', [(0, b, .16, 'dong', .6) for b in (4, 7, 9)] + [(.2, b, 1., 'dong', .7) for b in (7, 9, 11)] + [(.2, 14, 1., 'chuong', .5)], [(0, 'TC', .6), (.2, 'TR', .9), (.2, 'VT', .6)])
s(56, 'Hụt rồi', 'thất bại hài', 2.4, 57, 'thu', [(0, 9, .36, 'ken', .8), (.42, 8, .36, 'ken', .8), (.84, 7, .36, 'ken', .8), (1.26, 5, .95, 'ken', .9), (1.26, -2, .8, 'gay', .9)], [(1.26, 'TR', .6)])
s(57, 'Lóe ý tưởng', 'Bông nghĩ ra', 1.5, 62, 'lydi', [(0, 7, .3, 'chuong', .6), (.09, 9, .3, 'chuong', .6), (.18, 11, .3, 'chuong', .7), (.27, 14, 1., 'chuong', .9)])
s(58, 'Dừng hình', 'khựng lại, im bặt', 1.4, 57, 'thu', [(0, 7, .1, 'gay', 1.), (.12, 10, .1, 'gay', 1.), (.24, 6, .5, 'gay', 1.1)], [(.24, 'TR', .9), (.8, 'MO', .5)])
s(59, 'Ba nhịp vào chuyện', 'vào ví dụ', 1.5, 60, 'truong', [(0, 7, .2, 'nguyet', .8), (.3, 7, .2, 'nguyet', .8), (.6, 11, .7, 'nguyet', 1.)], [(0, 'MO', .7), (.3, 'MO', .7), (.6, 'TR', .8), (.6, 'MO2', .7)])
s(60, 'Vỗ tay hạ màn', 'hết tập', 2.6, 62, 'truong', [(0, 11, .2, 'xep', .7), (.22, 9, .2, 'xep', .7), (.44, 8, .2, 'xep', .7), (.66, 7, 1.4, 'xep', .8), (.66, 0, 1.2, 'tranh', .6), (.66, 4, 1.2, 'tranh', .5)], [(0, 'TR', .6), (.44, 'TC', .5), (.66, 'TR', .8), (1.1, 'VT', .5), (1.32, 'VT', .5), (1.54, 'VT', .6)])

# ---- phối màu riêng từng bài: nhạc cụ, bộ gõ, lớp nền, độ vang ----
def p(k, **o): BAI[k].update(o)
for k, o in {
 1: dict(nen='day', go='lacnhe', dem='rai', nd='tranh'), 2: dict(le='clar', le2='ken', nd='gay', dem='dam', go='bongo'), 3: dict(nen='day', go='rock', nb='vi'),
 4: dict(go='lacnhe', le2='uke'), 5: dict(le='ken', nd='piano', dem='stride', nb='piano', go='stride', bas='om'), 6: dict(go='choi', nd='uke', le='huyt', le2='piano'),
 7: dict(go='dieu'), 8: dict(go='khong', le='clar', nd='piano', dem='cham', nb='piano', bas='giu'), 9: dict(go='dieu', nd='piano', dem='stride', le='sao', le2='dong'),
 10: dict(go='samba'), 11: dict(go='bat', nd='gay', nen='day'), 12: dict(go='samba', le='dong', le2='xep', nd='piano', dem='uke'),
 13: dict(le='clar', nd='gay', dem='cham', go='ron'), 14: dict(le='ken', le2='clar', nd='piano', dem='stride', go='stride', nb='tuba'), 15: dict(le='piano', le2='clar', nd='piano', dem='stride', go='choi', nb='piano', bas='om'),
 19: dict(go='tango', dem='tango', nd='xep', le='vi', le2='xep', nb='piano'), 20: dict(go='tango', dem='tango', nd='piano', le='xep', le2='vi', nb='piano', bas='om'), 21: dict(go='cho', le='xep', le2='nguyet', nd='xep', dem='cham'),
 22: dict(go='dieu', nd='dong', dem='cham'), 23: dict(go='rock', le='ong', le2='dong', nd='ong', nb='vi', nen=None), 24: dict(go='rock', nd='dong', dem='dam', nb='vi', nen='day'),
 25: dict(go='khong', nen='day', le='dochoi', phong=1.1, vang=-11), 26: dict(go='khong', le='ma', nd='gay', nen='ong', phong=1.2, vang=-10), 27: dict(go='khong', nen='day', le='sao', le2='chuong', phong=1.1, vang=-11),
 28: dict(go='bongo', nd='ong', dem='cham', phong=.9), 29: dict(go='bongo', le='ong', le2='ma', nd='trung', dem='dam', phong=.9), 30: dict(go='rock', le='ma', le2='vuong', nd='vuong', dem='rai', nen='ong'),
 31: dict(go='choi', nd='piano', dem='stride'), 32: dict(go='khong', le='gay', le2='clar', nd='gay'), 33: dict(le='piano', le2='clar', nd='piano', dem='stride', nb='piano', go='stride'), 34: dict(le='clar', nd='gay', nb='tuba', bas='om', go='stride'),
 35: dict(le='dochoi', nd='uke', dem='uke', go='lacnhe'), 36: dict(go='rock', nd='dong', dem='dam', nen='day'), 37: dict(go='tim', nen='day', nd='trung', dem='rai'), 38: dict(go='khong', nen='day', phong=1.2, vang=-10),
 39: dict(go='rock', le='vi', le2='dong', nd='vi', dem='dam', nb='vi'), 40: dict(go='choi', le='xep', le2='piano', nd='piano', dem='stride', nb='piano'), 41: dict(go='khong', le='piano', le2='huyt', nd='piano', dem='rai', nb='piano'),
 42: dict(nen='day', go='lacnhe'), 43: dict(go='choi', le='dong', le2='clar', nd='piano', dem='cham', nb='gay'), 44: dict(le='vi', le2='bau', nd='piano', dem='rai', nb='piano', nen='day'), 45: dict(le='sao', le2='vi', nd='piano', dem='rai', nen='day', go='khong'),
 46: dict(go='dieu', nen='day', nd='dong', dem='cham'), 47: dict(go='samba', nd='uke'), 48: dict(le='uke', le2='huyt', nd='uke', nen='xep', go='khong'), 49: dict(go='choi', le='ken', le2='clar', nd='gay', nb='gay'), 50: dict(go='lacnhe', nd='uke', nen=None)}.items(): p(k, **o)
