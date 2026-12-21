"""Kịch bản video dài 2026-12-24: Nguồn gốc Giáng sinh (sổ tay du lịch cổ). python3 build_script.py -> doc_script.json"""
import json, os

IMG = set(json.load(open('assets/credits.json')).keys()) if os.path.exists('assets/credits.json') else set()
def P(src, x, y, w, at, rot=0, cap=None, fix='tape'):
    if src not in IMG: return N(cap or src, x, y, at, w=min(w, 420), rot=rot, size=36)  # thiếu ảnh -> mẩu ghi chú
    d = {'k': 'photo', 'src': src, 'x': x, 'y': y, 'w': w, 'at': at, 'rot': rot, 'fix': fix}
    if cap: d['cap'] = cap
    return d
def L(text, x, y, at, rot=0, size=38, kind='type'): return {'k': 'label', 'text': text, 'x': x, 'y': y, 'at': at, 'rot': rot, 'size': size, 'kind': kind}
def W(en, x, y, at, vi=None, size=84, rot=0, hl_at=None):
    d = {'k': 'word', 'en': en, 'x': x, 'y': y, 'at': at, 'size': size, 'rot': rot}
    if vi: d['vi'] = vi
    if hl_at: d['hl_at'] = hl_at
    return d
def S(text, x, y, at, rot=-8, size=60): return {'k': 'stamp', 'text': text, 'x': x, 'y': y, 'at': at, 'rot': rot, 'size': size}
def R(a, b, at): return {'k': 'string', 'a': a, 'b': b, 'at': at}
def N(text, x, y, at, w=440, rot=3, size=40): return {'k': 'note', 'text': text, 'x': x, 'y': y, 'at': at, 'w': w, 'rot': rot, 'size': size}
def H(text, x, y, w, at, size=84, rot=0): return {'k': 'headline', 'text': text, 'x': x, 'y': y, 'w': w, 'at': at, 'size': size, 'rot': rot}
def C(name, sub, x, y, at, photo=None, rot=-2): return {'k': 'card', 'name': name, 'sub': sub, 'x': x, 'y': y, 'at': at, 'photo': photo if photo in IMG else None, 'rot': rot}
def X(x, y, w, h, at): return {'k': 'cross', 'x': x, 'y': y, 'w': w, 'h': h, 'at': at}
def ST(text, sub, x, y, at): return {'k': 'stat', 'text': text, 'sub': sub, 'x': x, 'y': y, 'at': at}

scenes = []
def board(bg, vo, items, src=None):
    s = {'t': 'board', 'bg': bg, 'vo': vo, 'items': items}
    if src: s['src'] = src
    scenes.append(s)
def chapter(n, bg, vo, title, year): scenes.append({'t': 'chapter', 'n': n, 'bg': bg, 'vo': vo, 'title': title, 'year': year})

# ---------- MỞ ĐẦU ----------
board('news', "Giáng sinh an lành! Hôm nay là đêm Giáng sinh, và kênh Tiếng Anh Không Khó xin chúc các bạn một mùa lễ thật bình yên, ấm áp bên những người mình thương.", [
    H('GIÁNG SINH AN LÀNH', 960, 220, 1200, 'Giáng sinh an lành', size=104),
    W('Merry Christmas!', 960, 520, 'mùa lễ', size=120, rot=-2),
    N('Chúc bạn một đêm thật bình yên', 960, 760, 'bình yên', w=720, rot=2, size=48),
])
board('news', "Nhân dịp này, mình mở một cuốn sổ tay cũ. Trong đó có một câu hỏi rất nhỏ. Bạn có từng nhắn Merry Xmas cho bạn bè, rồi chợt lo rằng chữ X ấy có bất kính không?", [
    N('SỔ TAY · nguồn gốc Giáng sinh', 400, 240, 'sổ tay cũ', w=560, rot=-3, size=46),
    W('Merry Xmas', 1100, 470, 'Merry Xmas', size=110, rot=-2),
    L('chữ X là gì?', 1400, 660, 'chữ X', rot=3, size=52, kind='red'),
    S('BẤT KÍNH?', 560, 650, 'bất kính', rot=-8, size=74),
])
board('news', "Và còn nhiều câu hỏi khác. Vì sao chữ t trong Christmas không đọc? Vì sao lễ này rơi vào ngày hai mươi lăm tháng mười hai? Và ông già Noel đến từ đâu? Hãy cùng lật từng trang của cuốn sổ.", [
    W('Christmas', 520, 300, 'chữ t', vi='chữ t đâu rồi?', size=96, rot=-3),
    H('VÌ SAO 25/12?', 1280, 300, 760, 'ngày hai mươi lăm', size=84),
    P('nicholas', 520, 700, 340, 'ông già Noel', rot=-3, cap='ông già Noel từ đâu?', fix='pin'),
    N('lật từng trang nhé', 1300, 700, 'lật từng trang', w=520, rot=3, size=50),
])

# ---------- CHẶNG 1 ----------
chapter(1, 'parch', "Chặng một. Cái tên có từ bao giờ?", 'Cái tên có từ bao giờ?', '~1000')
board('parch', "Hãy bắt đầu với chính cái tên. Christmas gồm hai phần ghép lại: Christ, là Chúa Kitô, và mass, là thánh lễ. Cụm tiếng Anh cổ ban đầu là Cristes mæsse, nghĩa là thánh lễ của Chúa Kitô. Văn bản còn lại có từ này chỉ mới từ khoảng năm một nghìn.", [
    W('Cristes mæsse', 960, 240, 'Cụm tiếng Anh cổ', vi='tiếng Anh cổ · thánh lễ của Chúa Kitô', size=96, rot=-1),
    W('Christ', 500, 560, 'Christ, là', vi='Chúa Kitô', size=84, rot=-3),
    W('mass', 960, 600, 'mass, là', vi='thánh lễ', size=84, rot=2),
    W('Christmas', 1420, 560, 'Christmas gồm', size=96, rot=-2),
    P('chronicle', 1560, 800, 300, 'năm một nghìn', rot=3, cap='bản chép tay ~1000'),
], src='Nguồn: Etymonline "Christmas / Xmas"; Wordorigins.org')
board('parch', "Vì thế chữ t trong Christmas là chữ câm. Phiên âm của nó là kris-mờs. Chữ ch đọc như k, giống trong Christ. Chữ t vẫn được viết ra, nhưng không được đọc.", [
    W('Christmas', 700, 330, 'chữ t trong', vi='/ˈkrɪs.məs/', size=120, rot=-2),
    S('t CÂM', 1400, 330, 'chữ câm', rot=-10, size=84),
    L('ch = /k/ như Christ', 1300, 620, 'Chữ ch', size=44),
    N('viết ra, nhưng không đọc', 780, 700, 'vẫn được viết', w=560, rot=-3, size=46),
], src='Nguồn: Cambridge Dictionary, "Christmas" (IPA Anh)')
board('parch', "Còn Xmas thì sao? Chữ X không phải dấu gạch bỏ chữ Christ. Nó là chữ chi trong tiếng Hy Lạp, chữ cái đầu của Christos, nghĩa là Chúa Kitô. Cách viết tắt này đã có từ thế kỷ mười sáu.", [
    P('chirho', 560, 450, 520, 'Còn Xmas', rot=-2, cap='chữ Chi-Rho · Book of Kells', fix='pin'),
    W('Χ = X', 1330, 280, 'chữ chi', vi='chữ cái Hy Lạp "chi"', size=96, rot=2),
    W('Χριστός', 1360, 520, 'Christos', vi='Christos · Chúa Kitô', size=84, rot=-2),
    S('CÓ TỪ THẾ KỶ 16', 1380, 740, 'thế kỷ mười sáu', rot=-6, size=52),
], src='Nguồn: Etymonline "Xmas"; History.com; Cambridge Dictionary blog')
board('parch', "Một cái tên nữa là Noel. Từ này đi từ tiếng Latin natalis, nghĩa là thuộc về sự sinh ra, qua tiếng Pháp mà thành. Còn Yule, tên cổ của mùa đông lễ hội, đến từ tiếng Anh cổ geola, có họ với từ jól của người Bắc Âu cổ.", [
    W('Noel', 480, 330, 'Noel', vi='Latin nātālis · thuộc về sự sinh ra', size=110, rot=-2),
    W('Yule', 1330, 330, 'Còn Yule', vi='Old English geola · cùng họ jól Bắc Âu', size=110, rot=2),
    P('oseberg', 1330, 700, 440, 'người Bắc Âu cổ', rot=-2, cap='thuyền Oseberg · Bắc Âu cổ'),
    R([480, 480], [1100, 700], 'qua tiếng Pháp'),
], src='Nguồn: Wiktionary "noel"; Etymonline "Yule"')
board('parch', "Còn tên tiếng Việt thì sao? Giáng sinh là từ Hán Việt, viết là giáng sinh, nghĩa là giáng xuống đời để sinh ra. Còn chữ Nô-en mà ta hay nói thì mượn từ tiếng Pháp, từ thời Pháp thuộc.", [
    W('降生', 560, 330, 'từ Hán Việt', vi='giáng sinh · giáng = xuống, sinh = sinh ra', size=130, rot=-2),
    W('Noël', 1350, 330, 'mượn từ tiếng Pháp', vi='Nô-en · từ tiếng Pháp', size=110, rot=2),
    N('giáng xuống đời để sinh ra', 560, 720, 'giáng xuống đời', w=560, rot=3, size=48),
    L('từ thời Pháp thuộc', 1350, 700, 'từ thời Pháp thuộc', size=44),
], src='Nguồn: Wiktionary "Giáng sinh"; Từ điển Viện Hàn lâm Pháp (Noël)')

board('parch', "Nhân tiện, hôm nay, hai mươi bốn tháng mười hai, tiếng Anh gọi là Christmas Eve, đêm Giáng sinh. Chữ eve và chữ evening, buổi tối, cùng một gốc. Còn chính ngày hai mươi lăm gọi là Christmas Day. Khi nhắn tin cho bạn bè, bạn có thể viết Xmas. Khi viết thiệp hay thư trang trọng, nên viết đầy đủ Christmas.", [
    W('Christmas Eve', 520, 300, 'Christmas Eve,', vi='24/12 · đêm Giáng sinh', size=90, rot=-2),
    W('Christmas Day', 1380, 300, 'Christmas Day', vi='25/12 · ngày Giáng sinh', size=90, rot=2),
    L('eve ~ evening = buổi tối', 960, 520, 'cùng một gốc', size=48, kind='red'),
    N('nhắn tin: Xmas · thư trang trọng: Christmas', 960, 740, 'nên viết đầy đủ', w=760, rot=-2, size=46),
], src='Nguồn: Etymonline "eve"; FPT Shop')

# ---------- CHẶNG 2 ----------
chapter(2, 'parch', "Chặng hai. Vì sao là ngày hai mươi lăm tháng mười hai?", 'Vì sao là ngày 25/12?', '354')
board('parch', "Câu hỏi đầu tiên là: Chúa Giê-su sinh ngày nào? Câu trả lời trung thực là không ai biết. Các sách Phúc âm không ghi ngày sinh, và các sử gia cũng chưa thống nhất.", [
    P('bible', 640, 500, 380, 'Các sách Phúc âm', rot=-2, cap='Kinh Thánh Gutenberg', fix='pin'),
    S('KHÔNG GHI NGÀY SINH', 1380, 330, 'không ghi ngày sinh', rot=-6, size=56),
    N('các sử gia chưa thống nhất', 1380, 650, 'chưa thống nhất', w=520, rot=3, size=48),
], src='Nguồn: National Geographic, "How Christmas has evolved over centuries"')
board('parch', "Một trong những văn bản sớm nhất còn lại ghi ngày hai mươi lăm tháng mười hai là một cuốn lịch ở La Mã, soạn năm ba trăm năm mươi tư. Trong đó có dòng chữ Latin: Natus Christus in Betleem Iudeae. Nghĩa là: Chúa Kitô sinh ra ở Bethlehem, xứ Judea.", [
    P('chronograph', 600, 470, 520, 'cuốn lịch ở La Mã', rot=2, cap='Chronograph of 354', fix='pin'),
    S('354', 1400, 260, 'năm ba trăm năm mươi tư', rot=-8, size=110),
    W('Natus Christus', 1380, 520, 'Natus Christus', vi='Chúa Kitô sinh ra', size=70, rot=-2),
    L('in Betleem Iudeae = ở Bethlehem, Judea', 1380, 700, 'in Betleem', size=34),
], src='Nguồn: Wikipedia "Chronograph of 354" (Furius Dionysius Filocalus)')
board('parch', "Giả thuyết thứ nhất: ngày này trùng với một lễ của người La Mã. Chính cuốn lịch ấy cũng ghi, cùng ngày hai mươi lăm tháng mười hai, lễ sinh nhật của Mặt Trời Bất Khuất, tức Sol Invictus. Một số học giả cho rằng giáo hội chọn ngày này để thay cho lễ cũ.", [
    S('GIẢ THUYẾT 1', 330, 230, 'Giả thuyết thứ nhất', rot=-6, size=56),
    P('aurelian', 560, 500, 520, 'Mặt Trời Bất Khuất', rot=-3, cap='đồng aureus của Aurelian', fix='pin'),
    W('Sol Invictus', 1250, 330, 'Sol Invictus', vi='Mặt Trời Bất Khuất', size=96, rot=2),
    N('trùng ngày 25/12 trong cùng cuốn lịch', 1250, 650, 'cùng ngày', w=560, rot=-2, size=44),
], src='Nguồn: Wikipedia "Sol Invictus"; National Geographic')
board('parch', "Nhưng giả thuyết này có người phản đối. Một số học giả cho rằng chưa có bằng chứng chắc chắn là lễ Mặt Trời ngày hai mươi lăm có trước lễ Giáng sinh. Còn lễ Saturnalia kéo dài từ ngày mười bảy và kết thúc muộn nhất vào ngày hai mươi ba, nên không trùng với ngày hai mươi lăm.", [
    S('CHƯA CHẮC CHẮN', 560, 260, 'có người phản đối', rot=-6, size=64),
    P('saturnalia', 600, 620, 460, 'lễ Saturnalia', rot=2, cap='lễ Saturnalia'),
    L('Saturnalia: 17/12 → 23/12', 1380, 400, 'Saturnalia kéo dài', size=42),
    W('25/12', 1380, 620, 'ngày hai mươi lăm', vi='không nằm trong Saturnalia', size=100, rot=-2),
    X(1260, 620, 300, 110, 'nên không trùng'),
], src='Nguồn: Wikipedia "Sol Invictus" (tranh luận học thuật); National Geographic')
board('parch', "Giả thuyết thứ hai đến từ chính các tín hữu thời xưa. Họ tính rằng Chúa chịu nạn vào ngày hai mươi lăm tháng ba, và cho rằng cuộc đời của Người bắt đầu vào đúng ngày đó, lúc thụ thai. Cộng thêm chín tháng, thì ra ngày hai mươi lăm tháng mười hai.", [
    S('GIẢ THUYẾT 2', 330, 230, 'Giả thuyết thứ hai', rot=-6, size=56),
    W('25/3', 540, 480, 'hai mươi lăm tháng ba', vi='ngày thụ thai', size=110, rot=-2),
    L('+ 9 tháng', 960, 480, 'chín tháng', size=64, kind='red'),
    W('25/12', 1380, 480, 'tháng mười hai', vi='ngày sinh', size=110, rot=2),
    R([700, 520], [1250, 520], 'Cộng thêm'),
], src='Nguồn: Christianity Today, "Why December 25?"')
board('parch', "Đến nay các sử gia vẫn tranh luận về cả hai giả thuyết. Điều chắc chắn chỉ là: ngày hai mươi lăm tháng mười hai không đến từ một ghi chép ngày sinh.", [
    S('VẪN ĐANG TRANH LUẬN', 960, 300, 'vẫn tranh luận', rot=-4, size=84),
    N('chưa có đáp án cuối cùng', 960, 600, 'Điều chắc chắn', w=720, rot=2, size=54),
])
board('parch', "Và không phải ai cũng mừng vào ngày ấy. Nhiều Giáo hội Chính thống phương Đông vẫn dùng lịch Julian cũ, nên mừng Giáng sinh vào ngày bảy tháng một theo lịch ta đang dùng.", [
    P('orthodox', 620, 470, 440, 'Chính thống phương Đông', rot=-3, cap='tranh thánh Chính thống giáo', fix='pin'),
    W('7/1', 1330, 330, 'ngày bảy tháng một', vi='theo lịch Gregory', size=130, rot=2),
    L('lịch Julian cũ', 1330, 640, 'lịch Julian', size=48, kind='red'),
], src='Nguồn: Wikipedia "Christmas"; National Geographic')

# ---------- CHẶNG 3 ----------
chapter(3, 'news', "Chặng ba. Ông già Noel từ đâu đến?", 'Ông già Noel từ đâu đến?', '~300')
board('news', "Ông già Noel bắt đầu từ một nhân vật có thật theo truyền thống: Thánh Nicholas, giám mục thành Myra, nay thuộc Thổ Nhĩ Kỳ, vào khoảng thế kỷ thứ ba, thứ tư. Ông nổi tiếng vì làm việc thiện và tặng quà cho người nghèo, cho trẻ em.", [
    C('THÁNH NICHOLAS', 'Giám mục thành Myra\n(nay là Thổ Nhĩ Kỳ)', 520, 480, 'Thánh Nicholas', photo='nicholas', rot=-2),
    L('thế kỷ 3 – 4', 1230, 280, 'thế kỷ thứ ba', size=54, kind='red'),
    N('tặng quà cho người nghèo và trẻ em', 1300, 560, 'tặng quà', w=560, rot=3, size=50),
], src='Nguồn: PBS NewsHour; NBC News "Santa Claus: the real man behind the myth"')
board('news', "Người Hà Lan gọi ông là Sinterklaas, một cách nói rút gọn từ Saint Nicholas. Khi người Hà Lan sang châu Mỹ, cái tên ấy được người nói tiếng Anh đọc trại đi, thành Santa Claus.", [
    W('Saint Nicholas', 420, 300, 'Saint Nicholas', size=80, rot=-3),
    W('Sinterklaas', 960, 520, 'Sinterklaas', vi='tiếng Hà Lan', size=90, rot=2),
    W('Santa Claus', 1480, 300, 'thành Santa Claus', size=96, rot=-2),
    P('sinterklaas', 1480, 720, 360, 'châu Mỹ', rot=3, cap='Sinterklaas · thế kỷ 19'),
    R([560, 340], [820, 500], 'rút gọn'), R([1110, 500], [1380, 340], 'đọc trại'),
], src='Nguồn: PBS NewsHour, "From St. Nick to Santa to Kris Kringle"')
board('news', "Nhiều người nghĩ bộ đồ đỏ của ông là do một hãng nước ngọt nghĩ ra. Đó là huyền thoại. Họa sĩ Thomas Nast đã vẽ ông mặc đồ đỏ từ khoảng năm một nghìn tám trăm sáu mươi chín, hơn bốn mươi năm trước quảng cáo nổi tiếng ấy.", [
    S('HUYỀN THOẠI?', 460, 260, 'huyền thoại', rot=-8, size=84),
    P('nast', 1000, 540, 380, 'Thomas Nast', rot=2, cap='Santa của Nast · 1863', fix='pin'),
    ST('1869', 'Nast vẽ Santa mặc đồ đỏ', 1560, 400, 'một nghìn tám trăm sáu mươi chín'),
    N('quảng cáo nước ngọt: đầu thập niên 1930', 480, 700, 'quảng cáo nổi tiếng', w=520, rot=-3, size=42),
], src='Nguồn: Coca-Cola Company, "The definitive history of Santa Claus"; PBS NewsHour')
board('news', "Ở Anh, ông còn một cái tên khác: Father Christmas, nghĩa là Cha Giáng sinh. Vì thế, cùng một nhân vật mà bạn có thể nghe ba cách gọi: Santa Claus, Father Christmas, và Saint Nick.", [
    W('Santa Claus', 480, 340, 'Santa Claus,', size=96, rot=-2),
    W('Father Christmas', 1250, 340, 'Father Christmas,', vi='cách gọi phổ biến ở Anh', size=84, rot=2),
    W('Saint Nick', 860, 620, 'Saint Nick', size=96, rot=-1),
    R([700, 380], [1050, 380], 'ba cách gọi'), R([1250, 440], [980, 600], 'ba cách gọi'),
], src='Nguồn: PBS NewsHour; Cambridge Dictionary')

# ---------- CHẶNG 4 ----------
chapter(4, 'parch', "Chặng bốn. Khi Giáng sinh bị cấm.", 'Khi Giáng sinh bị cấm', '1647')
board('parch', "Có thời, Giáng sinh từng bị cấm. Theo nhiều nguồn, năm một nghìn sáu trăm bốn mươi bảy, Quốc hội nước Anh, khi ấy do những người Thanh giáo, tức Puritan, nắm quyền, ra luật không mừng lễ Giáng sinh nữa. Họ cho rằng ngày này không có căn cứ trong Kinh Thánh và quá phóng túng.", [
    P('cromwell', 620, 480, 420, 'Quốc hội nước Anh', rot=-2, cap='Oliver Cromwell · Thanh giáo', fix='pin'),
    S('BỊ CẤM · 1647', 1380, 300, 'năm một nghìn sáu trăm bốn mươi bảy', rot=-7, size=70),
    W('Puritan', 1380, 560, 'Thanh giáo', vi='Thanh giáo · Anh thế kỷ 17', size=84, rot=2),
], src='Nguồn: Christian History Institute; History.com (một số nguồn ghi năm 1643)')
board('parch', "Ở Massachusetts, bên kia đại dương, một đạo luật năm một nghìn sáu trăm năm mươi chín phạt năm shilling những ai nghỉ làm hay ăn mừng vào ngày này. Luật bị bãi bỏ năm một nghìn sáu trăm tám mươi mốt. Điều thú vị là các sử gia không tìm thấy hồ sơ nào cho thấy có người thật sự bị phạt.", [
    P('boston', 560, 470, 480, 'Massachusetts', rot=-2, cap='Boston · thế kỷ 17-18'),
    ST('5 shilling', 'mức phạt năm 1659', 1330, 300, 'năm shilling'),
    L('1659 → 1681', 1330, 560, 'bãi bỏ năm', size=64, kind='red'),
    N('không có hồ sơ ai bị phạt', 1350, 740, 'không tìm thấy hồ sơ', w=520, rot=-3, size=46),
], src='Nguồn: History.com, "When Massachusetts banned Christmas"; Mass Moments')

# ---------- CHẶNG 5 ----------
chapter(5, 'parch', "Chặng năm. Giáng sinh thời Victoria.", 'Giáng sinh thời Victoria', '1843')
board('parch', "Năm một nghìn tám trăm bốn mươi ba là một năm đáng nhớ. Nhà văn Charles Dickens xuất bản A Christmas Carol, kể về ông lão keo kiệt tên là Scrooge.", [
    P('dickens', 560, 500, 360, 'A Christmas Carol', rot=-3, cap='Charles Dickens · ảnh 1867', fix='pin'),
    S('1843', 1380, 260, 'một nghìn tám trăm bốn mươi ba', rot=-8, size=100),
    W('Scrooge', 1330, 520, 'Scrooge', vi='ông lão keo kiệt', size=110, rot=2),
], src='Nguồn: English Heritage; V&A')
board('parch', "Cũng trong năm ấy, ông Henry Cole ở London cho in một nghìn tấm thiệp Giáng sinh đầu tiên, do họa sĩ John Callcott Horsley thiết kế. Từ đó thói quen gửi thiệp lan dần ra.", [
    P('cole_card', 620, 490, 380, 'tấm thiệp Giáng sinh đầu tiên', rot=2, cap='thiệp Giáng sinh · Prang 1881', fix='pin'),
    ST('1.000', 'tấm thiệp được in', 1380, 340, 'một nghìn tấm thiệp'),
    L('thiết kế: J. C. Horsley', 1380, 600, 'Horsley', size=42),
    N('thói quen gửi thiệp lan ra', 1400, 760, 'lan dần ra', w=520, rot=-2, size=44),
], src='Nguồn: V&A, "The first Christmas card"')
board('parch', "Còn cây thông thì sao? Cụm từ Christmas tree xuất hiện trong tiếng Anh Mỹ từ khoảng năm một nghìn tám trăm ba mươi lăm, dịch từ tiếng Đức Weihnachtsbaum, nghĩa là cây Giáng sinh.", [
    P('tree1848', 600, 500, 380, 'cây thông', rot=-2, cap='Winslow Homer · 1858', fix='pin'),
    W('Christmas tree', 1350, 330, 'Christmas tree', size=84, rot=2),
    W('Weihnachtsbaum', 1350, 560, 'Weihnachtsbaum', vi='tiếng Đức · cây Giáng sinh', size=60, rot=-2),
    L('từ khoảng 1835', 1350, 760, 'ba mươi lăm', size=50, kind='red'),
], src='Nguồn: Etymonline "Christmas tree"')
board('parch', "Ngày nay, mùa lễ này đã đi khắp thế giới, kể cả Việt Nam. Mỗi dịp cuối năm, những nơi như Nhà thờ Đức Bà Sài Gòn lại đông vui, rực rỡ ánh đèn.", [
    P('saigon', 680, 480, 600, 'Việt Nam', rot=2, cap='Nhà thờ Đức Bà, Sài Gòn', fix='pin'),
    N('đi khắp thế giới', 1450, 340, 'khắp thế giới', w=460, rot=-3, size=50),
    L('kể cả Việt Nam', 1450, 620, 'kể cả Việt Nam', size=48, kind='red'),
], src='Ảnh: Wikimedia Commons (xem ghi công trong mô tả)')
board('parch', "Vậy là cuốn sổ đã đi qua hơn một nghìn năm: từ một cái tên, một ngày lễ, một vị giám mục, một lệnh cấm, cho đến một tấm thiệp.", [
    L('cái tên', 300, 330, 'một cái tên', size=56, kind='red'),
    L('ngày lễ', 640, 580, 'một ngày lễ', size=56, kind='red'),
    L('giám mục', 1000, 330, 'một vị giám mục', size=56, kind='red'),
    L('lệnh cấm', 1360, 580, 'một lệnh cấm', size=56, kind='red'),
    L('tấm thiệp', 1650, 330, 'một tấm thiệp', size=56, kind='red'),
    R([300, 330], [640, 580], 'một ngày lễ'), R([640, 580], [1000, 330], 'một vị giám mục'),
    R([1000, 330], [1360, 580], 'một lệnh cấm'), R([1360, 580], [1650, 330], 'một tấm thiệp'),
])

# ---------- CHẶNG 6: PHẦN THƯỞNG ----------
chapter(6, 'news', "Chặng sáu. Phần thưởng cho bạn: từ vựng, thành ngữ và cách viết thiệp.", 'Phần thưởng Giáng sinh', 'QUÀ')
board('news', "Hai từ có lịch sử thú vị. Merry, trong tiếng Anh cổ là myrge, nghĩa là dễ chịu, vui tai vui mắt, rồi sau này mới thành vui vẻ. Còn carol vốn là một điệu nhảy vòng tròn có người hát đệm, từ tiếng Pháp cổ carole, rồi mới thành bài hát mừng Giáng sinh. Lần sau khi hát carol, hãy nhớ nó từng là một điệu múa.", [
    W('merry', 480, 300, 'Merry,', vi='Old English myrge · dễ chịu, vui tai vui mắt', size=96, rot=-2),
    W('carol', 1380, 300, 'Còn carol', vi='Old French carole · điệu nhảy vòng tròn có hát', size=96, rot=2),
    N('từ "dễ chịu" thành "vui vẻ"', 480, 640, 'rồi sau này', w=520, rot=-3, size=46),
    N('từ điệu múa thành bài hát', 1380, 640, 'rồi mới thành', w=520, rot=3, size=46),
    R([700, 340], [1160, 340], 'Hai từ'),
], src='Nguồn: Etymonline "merry", "carol"; Wordorigins.org "carol"')
board('news', "Bây giờ là phần thưởng chính. Mười từ vựng Giáng sinh, kèm phiên âm. Từ thứ nhất, Christmas, lễ Giáng sinh, chữ t câm. Từ thứ hai, carol, bài hát mừng Giáng sinh. Từ thứ ba, wreath, vòng hoa, âm cuối là th. Từ thứ tư, mistletoe, cây tầm gửi, nhấn vào âm đầu.", [
    W('Christmas', 480, 300, 'Christmas,', vi='/ˈkrɪs.məs/ · lễ Giáng sinh', size=70, rot=-2),
    W('carol', 1380, 300, 'carol,', vi='/ˈkær.əl/ · bài hát Giáng sinh', size=70, rot=2),
    W('wreath', 480, 650, 'wreath,', vi='/riːθ/ · vòng hoa', size=70, rot=2),
    W('mistletoe', 1380, 650, 'mistletoe,', vi='/ˈmɪs.əl.təʊ/ · cây tầm gửi', size=70, rot=-2),
], src='Nguồn: Cambridge Dictionary (phiên âm Anh)')
board('news', "Từ thứ năm, ornament, đồ trang trí. Từ thứ sáu, stocking, chiếc tất treo để đựng quà. Từ thứ bảy, chimney, ống khói. Từ thứ tám, reindeer, tuần lộc.", [
    W('ornament', 480, 300, 'ornament,', vi='/ˈɔː.nə.mənt/ · đồ trang trí', size=70, rot=-2),
    W('stocking', 1380, 300, 'stocking,', vi='/ˈstɒk.ɪŋ/ · tất treo quà', size=70, rot=2),
    W('chimney', 480, 650, 'chimney,', vi='/ˈtʃɪm.ni/ · ống khói', size=70, rot=2),
    W('reindeer', 1380, 650, 'reindeer,', vi='/ˈreɪn.dɪə/ · tuần lộc', size=70, rot=-2),
], src='Nguồn: Cambridge Dictionary (phiên âm Anh)')
board('news', "Từ thứ chín, Santa Claus, ông già Noel. Và từ thứ mười, gingerbread, bánh gừng. Hãy thử đọc to cả mười từ, từ chữ Christmas đầu tiên.", [
    W('Santa Claus', 560, 330, 'Santa Claus,', vi='/ˈsæn.tə ˌklɔːz/ · ông già Noel', size=84, rot=-2),
    W('gingerbread', 1340, 330, 'gingerbread,', vi='/ˈdʒɪn.dʒə.bred/ · bánh gừng', size=84, rot=2),
    N('đọc to cả 10 từ nhé!', 960, 700, 'đọc to', w=620, rot=-2, size=56),
], src='Nguồn: Cambridge Dictionary (phiên âm Anh)')
board('news', "Bây giờ là thành ngữ. Thứ nhất, Scrooge. Gọi ai là một Scrooge nghĩa là người keo kiệt, lạnh lùng, giống nhân vật của Dickens. Ví dụ: Don't be such a Scrooge, buy her a gift. Và câu cửa miệng của ông ta, Bah, humbug, nghĩa là xì, vớ vẩn!", [
    W('a Scrooge', 520, 300, 'Scrooge', vi='người keo kiệt, lạnh lùng', size=96, rot=-2),
    N("Don't be such a Scrooge, buy her a gift.", 1300, 330, 'Ví dụ', w=640, rot=2, size=46),
    W('Bah, humbug!', 960, 680, 'Bah, humbug', vi='xì, vớ vẩn!', size=96, rot=-1),
], src='Nguồn: Dickens, A Christmas Carol (1843); Cambridge Dictionary')
board('news', "Thứ hai, white Christmas, nghĩa là Giáng sinh có tuyết rơi. Ví dụ: I'm dreaming of a white Christmas. Thứ ba, câu Christmas comes but once a year, nghĩa là Giáng sinh mỗi năm chỉ có một lần, nên cứ vui hết mình.", [
    W('a white Christmas', 600, 300, 'white Christmas', vi='Giáng sinh có tuyết', size=84, rot=-2),
    N("I'm dreaming of a white Christmas.", 1350, 330, 'Ví dụ', w=600, rot=3, size=46),
    W('Christmas comes but once a year', 960, 660, 'Christmas comes', vi='Giáng sinh mỗi năm chỉ một lần, nên cứ vui hết mình', size=60, rot=1),
], src='Nguồn: IDP IELTS Vietnam; Cambridge Dictionary')
board('news', "Một câu hỏi nhỏ: nên viết Merry Christmas hay Happy Christmas? Cả hai đều đúng. Merry Christmas là câu chúc phổ biến nhất. Happy Christmas thường gặp hơn ở Anh và Ireland. Còn Merry Xmas hay dùng trong tin nhắn và thiệp. Với thiệp trang trọng, bạn có thể viết Season's Greetings.", [
    W('Merry Christmas', 480, 300, 'Merry Christmas là', vi='phổ biến nhất', size=84, rot=-2),
    W('Happy Christmas', 1380, 300, 'Happy Christmas thường', vi='hay gặp ở Anh và Ireland', size=84, rot=2),
    W('Merry Xmas', 480, 640, 'Merry Xmas hay', vi='tin nhắn, thiệp', size=84, rot=2),
    W("Season's Greetings", 1380, 640, "Season's Greetings", vi='thiệp trang trọng', size=76, rot=-2),
], src='Nguồn: FPT Shop, "Merry Christmas nghĩa là gì"; Cambridge Dictionary')
board('news', "Cuối cùng, cách viết thiệp. Một tấm thiệp tiếng Anh thường có bốn phần. Một, lời chào, như Dear Lucy. Hai, lời chúc, như Merry Christmas and a Happy New Year. Ba, một câu riêng cho người nhận. Bốn, lời ký, như With love, rồi tên bạn.", [
    N('1 · Dear Lucy,', 480, 300, 'Một, lời chào', w=480, rot=-3, size=52),
    N('2 · Merry Christmas and a Happy New Year!', 1360, 330, 'Hai, lời chúc', w=640, rot=2, size=48),
    N('3 · một câu riêng cho người nhận', 480, 640, 'Ba, một câu riêng', w=560, rot=2, size=48),
    N('4 · With love, (tên bạn)', 1360, 660, 'Bốn, lời ký', w=520, rot=-3, size=52),
])
board('news', "Bây giờ, mình cùng viết một tấm thiệp gửi người thân, tên là Lucy. Dòng đầu: Dear Lucy, nghĩa là Lucy thân mến. Dòng hai: Merry Christmas and a Happy New Year, chúc mừng Giáng sinh và năm mới. Dòng ba: Thank you for always being there for me, cảm ơn vì luôn ở bên cạnh mình. Dòng bốn: Wishing you peace, joy and good health, chúc Lucy bình yên, vui vẻ và khỏe mạnh. Dòng cuối: With love, rồi tên bạn.", [
    {'k': 'greeting', 'x': 960, 'y': 470, 'w': 1180, 'rot': -1, 'at': 'viết một tấm thiệp', 'lines': [
        {'t': 'Dear Lucy,', 'at': 'Dòng đầu'},
        {'t': 'Merry Christmas and a Happy New Year!', 'at': 'Dòng hai'},
        {'t': 'Thank you for always being there for me.', 'at': 'Dòng ba'},
        {'t': 'Wishing you peace, joy and good health.', 'at': 'Dòng bốn'},
        {'t': 'With love,  (tên bạn)', 'at': 'Dòng cuối'}]},
    L('thiệp gửi người thân: Lucy', 960, 130, 'người thân', size=46, kind='red'),
])
board('news', "Ba mẫu để bạn chép. Gửi bạn bè: Merry Christmas, my friend! Wishing you a year full of joy. Gửi đồng nghiệp: Season's Greetings, and best wishes for the New Year. Gửi gia đình: Merry Christmas! Love you always.", [
    N('Bạn bè: Merry Christmas, my friend! Wishing you a year full of joy.', 480, 400, 'Gửi bạn bè', w=520, rot=-3, size=40),
    N("Đồng nghiệp: Season's Greetings, and best wishes for the New Year.", 960, 600, 'Gửi đồng nghiệp', w=520, rot=2, size=40),
    N('Gia đình: Merry Christmas! Love you always.', 1440, 400, 'Gửi gia đình', w=520, rot=-2, size=40),
], src='Mẫu câu chúc: Cambridge Dictionary; VietJack; Quantrimang')

board('news', "Đố vui nhanh để nhớ bài. Câu một: chữ t trong Christmas có đọc không? Đáp án: không. Câu hai: chữ X trong Xmas là chữ cái của ngôn ngữ nào? Đáp án: tiếng Hy Lạp. Câu ba: ở Anh, người ta hay chúc Merry Christmas hay Happy Christmas? Đáp án: cả hai đều đúng, nhưng Happy Christmas gặp nhiều hơn. Câu bốn: Santa Claus bắt nguồn từ tên nào trong tiếng Hà Lan? Đáp án: Sinterklaas. Câu năm: tấm thiệp Giáng sinh đầu tiên được in năm nào? Đáp án: một nghìn tám trăm bốn mươi ba.", [
    N('1 · chữ t trong Christmas có đọc không?', 480, 280, 'Câu một', w=560, rot=-2, size=42),
    S('KHÔNG', 480, 440, 'Đáp án: không', rot=-6, size=70),
    N('2 · chữ X là chữ cái của tiếng nào?', 1400, 280, 'Câu hai', w=560, rot=2, size=42),
    S('HY LẠP', 1400, 440, 'tiếng Hy Lạp', rot=-6, size=70),
    N('3 · ở Anh: Merry hay Happy Christmas?', 960, 640, 'Câu ba', w=620, rot=-1, size=42),
    S('CẢ HAI ĐÚNG', 960, 800, 'cả hai đều đúng', rot=-4, size=64),
    N('4 · Santa Claus < tên Hà Lan nào?', 480, 800, 'Câu bốn', w=420, rot=2, size=34),
    S('SINTERKLAAS', 480, 920, 'Đáp án: Sinterklaas', rot=-5, size=46),
    N('5 · thiệp đầu tiên in năm nào?', 1440, 800, 'Câu năm', w=420, rot=-2, size=34),
    S('1843', 1440, 920, 'một nghìn tám trăm bốn mươi ba.', rot=-5, size=60),
], src='Nguồn: Etymonline; Cambridge Dictionary; FPT Shop')

# ---------- KẾT ----------
board('news', "Cảm ơn bạn đã đi cùng mình hết cuốn sổ tay này. Chúc bạn và gia đình một đêm Giáng sinh thật an lành, bình yên và ấm áp. Merry Christmas! Nếu thấy hay, hãy đăng ký kênh Tiếng Anh Không Khó.", [
    H('GIÁNG SINH AN LÀNH', 960, 250, 1200, 'Chúc bạn', size=100),
    W('Merry Christmas!', 960, 560, 'Merry Christmas!', size=120, rot=-2),
    L('Đăng ký kênh Tiếng Anh Không Khó', 960, 800, 'đăng ký kênh', size=44, kind='red'),
])
scenes.append({'t': 'end', 'bg': 'news', 'vo': "Học Tiếng Anh Không Khó, Chỉ Cần Nhớ Christ Cộng Mass.",
               'line1': 'Học Tiếng Anh Không Khó,', 'line2': 'Chỉ Cần Nhớ Christ Cộng Mass', 'pause_before': 1.4})

doc = {'id': '2026-12-24', 'series': 'Tiếng Anh Không Khó', 'opening': 'Chúc Giáng sinh an lành · câu hỏi về chữ Xmas',
       'music_prompt': 'Gentle documentary underscore for narration, soft felt piano and warm strings with a faint music-box celesta, cozy winter evening, curious, 80 BPM, no vocals, quiet, not a Christmas pop song',
       'music': {
           'ancient': 'Quiet ancient-Rome and medieval documentary underscore, soft lyre and recorder over low drone strings, mysterious and curious, slow tempo, no vocals, suitable under narration',
           'carol': 'Warm quiet winter underscore, soft music box and celesta with gentle strings, tender and reflective, 76 BPM, no vocals, no famous carol melody, suitable under narration'},
       'thumb': {'text': 'NGUỒN GỐC GIÁNG SINH', 'stamp': 'Xmas?'}, 'scenes': scenes}
BAD=[]
for s in scenes:
    def chk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if (k == 'at' or k.endswith('_at')) and isinstance(v, str): (v in s['vo']) or BAD.append((v, s['vo'][:50]))
                else: chk(v)
        elif isinstance(o, list): [chk(x) for x in o]
    chk(s)
print('\n'.join(map(str,BAD))); assert not BAD
json.dump(doc, open('doc_script.json', 'w'), ensure_ascii=False, indent=1)
vo = ' '.join(s['vo'] for s in scenes)
print('scenes', len(scenes), 'chars', len(vo), 'words', len(vo.split()), 'missing images:', sorted(set(['nativity','chronograph','aurelian','saturnalia','chronicle','chirho','oseberg','nicholas','sinterklaas','nast','father_christmas','boston','carol_title','scrooge','cole_card','tree1848','orthodox','saigon','bible']) - IMG))
