"""Kịch bản video dài 2026-12-22: Chữ quốc ngữ ra đời như thế nào? (giấy craft cắt dán). python3 build_qn.py -> doc_script.json"""
import json, os
exec(open('build_script.py', encoding='utf-8').read().split('scenes = []')[0])  # dùng lại P L W S R A N H C X
def have(k): return os.path.exists(f'assets/st/{k}.png')
scenes = []
def board(bg, vo, items, src=None):
    s = {'t': 'board', 'bg': bg, 'vo': vo, 'items': [i for i in items if i]}
    if src: s['src'] = src
    scenes.append(s)
def chapter(n, bg, vo, title, year): scenes.append({'t': 'chapter', 'n': n, 'bg': bg, 'vo': vo, 'title': title, 'year': year})
def PH(k, *a, **kw): return P(k, *a, **kw) if have(k) else None

WK = 'Nguồn: Wikipedia "Vietnamese alphabet"'
# ---------- MỞ ĐẦU ----------
board('news', "Bạn đang đọc những dòng này bằng chữ cái La-tinh. Nhưng suốt hàng nghìn năm, tiếng Việt không được viết như thế. Vậy chữ cái này đến từ đâu? Và vì sao, khi học tiếng Anh, bạn lại thấy nhiều chữ quen mặt đến vậy?", [
    H('HỒ SƠ: CHỮ QUỐC NGỮ', 960, 150, 1150, 'Bạn đang đọc', size=76),
    W('phở', 520, 520, 'những dòng này', vi='chữ Việt', size=110, rot=-3),
    W('photo', 1400, 540, 'quen mặt', vi='chữ Anh', size=110, rot=2),
    S('GIỐNG NHAU?', 960, 800, 'đến vậy', rot=-5, size=76),
])
board('news', "Câu chuyện bắt đầu bằng một điều ít ai ngờ. Tiếng Việt và tiếng Anh, hai ngôn ngữ chẳng họ hàng gì, đều nhận chữ cái từ những nhà truyền giáo châu Âu. Chỉ là cách nhau hơn một nghìn năm.", [
    C('TIẾNG ANH', 'chữ La-tinh · năm 597', 560, 520, 'tiếng Anh', rot=-3),
    C('TIẾNG VIỆT', 'chữ La-tinh · khoảng 1620', 1360, 520, 'Tiếng Việt', rot=3),
    R([700, 430], [1220, 430], 'nhà truyền giáo'),
    N('cách nhau hơn 1.000 năm', 960, 880, 'hơn một nghìn năm', w=600, rot=-2, size=50),
], src='Nguồn: Wikipedia "Old English Latin alphabet"; "Vietnamese alphabet"')
board('news', "Hồ sơ này đi qua năm chặng. Những loại chữ có trước. Những người ngồi ghi âm. Cách họ mượn chữ của châu Âu. Hành trình từ nhà thờ ra cả nước. Và cuối cùng là những chữ giống hệt nhau nhưng đọc khác nhau. Ở cuối hồ sơ, bạn sẽ có một tấm bản đồ nối chữ Việt với âm tiếng Anh.", [
    L('1 · chữ có trước', 480, 240, 'Những loại chữ', rot=-2),
    L('2 · người ghi âm', 1000, 300, 'Những người ngồi', rot=2),
    L('3 · mượn chữ châu Âu', 1500, 250, 'Cách họ mượn', rot=-2),
    L('4 · từ nhà thờ ra cả nước', 640, 520, 'Hành trình từ', rot=2),
    L('5 · cùng chữ, khác âm', 1300, 560, 'giống hệt nhau', rot=-2),
    N('Phần thưởng: bản đồ nối Việt–Anh', 960, 800, 'một tấm bản đồ', w=700, rot=-2, size=50),
])
# ---------- CHƯƠNG 1 ----------
chapter(1, 'parch', "Chương một. Trước khi có chữ cái La-tinh.", 'Trước khi có chữ cái La-tinh', 'trước 1600')
board('parch', "Hãy bắt đầu với tiếng Việt. Từ năm một trăm mười một trước Công nguyên, Việt Nam chịu sự cai trị của phương Bắc. Văn bản nhà nước, sách vở, kinh sách đều viết bằng chữ Hán. Đến khoảng thế kỷ mười hai, người Việt bắt đầu viết tiếng mẹ đẻ bằng chữ Nôm, dựa trên chữ Hán nhưng thêm những chữ tự tạo.", [
    S('111 TCN', 400, 230, 'năm một trăm mười một', rot=-6, size=84),
    L('Hán văn: văn bản nhà nước, kinh sách', 1250, 250, 'chữ Hán', rot=1),
    PH('hanvan', 1450, 620, 520, 'chữ Nôm', rot=3, cap='Chữ Nôm'),
    L('Thế kỷ XII · chữ Nôm', 560, 520, 'thế kỷ mười hai', size=46, kind='red'),
    N('chữ Nôm = chữ Hán + chữ tự tạo', 600, 760, 'thêm những chữ tự tạo', w=620, rot=-2, size=46),
], src=WK)
board('parch', "Còn tiếng Anh thì sao? Khoảng thế kỷ thứ năm, tiếng Anh cổ được viết bằng chữ rune, những nét khắc thẳng. Rồi năm năm trăm chín mươi bảy, đoàn truyền giáo của Giáo hoàng Grêgôriô đến vùng Kent. Cùng với đạo Kitô là bảng chữ cái La-tinh. Một trong những văn bản tiếng Anh sớm nhất viết bằng chữ La-tinh là bộ luật của vua Æthelberht, năm sáu trăm mười sáu.", [
    L('Thế kỷ V · chữ rune', 480, 230, 'chữ rune', size=46),
    PH('runes', 460, 560, 480, 'những nét khắc', rot=-3, cap='Chữ rune Anglo-Saxon'),
    S('597', 1000, 230, 'năm năm trăm chín mươi bảy', rot=-6, size=96),
    L('Đoàn truyền giáo · vùng Kent', 1380, 380, 'vùng Kent', size=44),
    PH('aethelberht', 1450, 640, 500, 'bộ luật', rot=2, cap='Luật Æthelberht · 616'),
    N('616 · bộ luật Æthelberht', 1000, 780, 'năm sáu trăm mười sáu', w=560, rot=-2, size=44),
], src='Nguồn: Wikipedia "Old English Latin alphabet"')
board('parch', "Vậy là cả hai ngôn ngữ đều từng được viết bằng một loại chữ khác, rồi đổi sang chữ La-tinh nhờ những người từ nơi xa đến. Câu hỏi là: những người ấy đã làm việc đó như thế nào?", [
    H('MANH MỐI #1', 960, 240, 700, 'Vậy là cả hai', size=80, rot=-1),
    N('cả hai đều đổi chữ nhờ người từ nơi xa đến', 960, 540, 'người từ nơi xa đến', w=880, rot=2, size=54),
    S('NHƯ THẾ NÀO?', 1500, 800, 'như thế nào', rot=-8, size=70),
])
# ---------- CHƯƠNG 2 ----------
chapter(2, 'parch', "Chương hai. Những người ngồi ghi âm.", 'Những người ngồi ghi âm', '1617–1651')
board('parch', "Năm một nghìn sáu trăm mười bảy, một tu sĩ dòng Tên người Bồ Đào Nha tên là Francisco de Pina đến miền Đàng Trong, và sống ở Hội An. Ông được xem là người châu Âu đầu tiên nói thông thạo tiếng Việt.", [
    C('Francisco de Pina', 'Bồ Đào Nha · 1585–1625', 560, 520, 'Francisco de Pina', rot=-3),
    S('1617', 1300, 230, 'một nghìn sáu trăm mười bảy', rot=-6, size=96),
    L('Hội An · Đàng Trong', 1350, 440, 'sống ở Hội An', size=46),
    PH('hoian', 1400, 700, 480, 'nói thông thạo', rot=2, cap='Hội An'),
    N('người châu Âu đầu tiên nói thông thạo tiếng Việt', 1000, 900, 'đầu tiên nói thông thạo', w=800, rot=-1, size=42),
], src='Nguồn: Wikipedia "Francisco de Pina"')
board('parch', "Ông không bắt đầu từ con số không. Ở Ma Cao, Pina được tiếp xúc với công trình của một tu sĩ khác, João Rodrigues, người từng ghi tiếng Nhật bằng chữ La-tinh, theo cách phát âm của tiếng Bồ Đào Nha. Cách làm của Pina cũng vậy: nghe thấy âm gì, thì tìm chữ ghi âm ấy.", [
    L('Ma Cao · 1611–1617', 480, 230, 'Ở Ma Cao', size=46),
    C('João Rodrigues', 'ghi tiếng Nhật bằng chữ La-tinh', 480, 560, 'João Rodrigues', rot=-3),
    N('tiếng Nhật → chữ La-tinh, theo cách đọc Bồ Đào Nha', 1380, 380, 'theo cách phát âm', w=720, rot=2, size=44),
    A([[780, 520], [1080, 640]], 'Cách làm của Pina'),
    N('tiếng Việt → chữ La-tinh: nghe âm nào, tìm chữ ghi âm ấy', 1400, 760, 'nghe thấy âm gì', w=780, rot=-2, size=44),
], src='Nguồn: Wikipedia "Francisco de Pina"')
board('parch', "Học trò nổi tiếng nhất của Pina là Alexandre de Rhodes, người Avignon. Năm một nghìn sáu trăm hai mươi bốn, ông đến Đàng Trong và học tiếng Việt với Pina. Rhodes không làm một mình. Ông dựa vào những từ điển và ghi chép của các tu sĩ trước, như Gaspar do Amaral và António Barbosa.", [
    C('Alexandre de Rhodes', 'Avignon · 1593–1660', 520, 520, 'Alexandre de Rhodes', photo='rhodes' if have('rhodes') else None, rot=-3),
    S('1624', 1250, 230, 'một nghìn sáu trăm hai mươi bốn', rot=-6, size=96),
    L('học tiếng Việt với Pina', 1350, 400, 'học tiếng Việt với Pina', size=44),
    L('Gaspar do Amaral', 1100, 640, 'Gaspar do Amaral', size=46),
    L('António Barbosa', 1500, 740, 'António Barbosa', size=46),
    R([760, 520], [1100, 640], 'Ông dựa vào'),
], src='Nguồn: Wikipedia "Alexandre de Rhodes"')
board('parch', "Cuộc đời của Rhodes đầy sóng gió. Ông bị trục xuất khỏi miền Bắc năm một nghìn sáu trăm ba mươi. Ở miền Nam, ông từng bị kết án tử hình, rồi được giảm thành trục xuất. Khoảng năm một nghìn sáu trăm bốn mươi chín, ông trở về Rome.", [
    L('1630 · bị trục xuất khỏi miền Bắc', 560, 260, 'một nghìn sáu trăm ba mươi', size=44),
    L('miền Nam · bị kết án tử hình', 1300, 380, 'kết án tử hình', size=44, kind='red'),
    L('→ giảm thành trục xuất', 1350, 520, 'giảm thành trục xuất', size=44),
    S('~1649 · ROME', 700, 700, 'trở về Rome', rot=-6, size=72),
], src='Nguồn: Wikipedia "Alexandre de Rhodes"')
board('parch', "Năm một nghìn sáu trăm năm mươi mốt, tại Rome, cuốn từ điển ba thứ tiếng Việt, Bồ Đào Nha, La-tinh của Rhodes được in, với khoảng tám nghìn mục từ. Ngay trên trang bìa có một lỗi chính tả nhỏ: chữ Annamiticum bị in thừa một chữ n. Chữ cái trong sách này chưa hoàn toàn giống hôm nay: chỉ có hai mươi ba chữ, vì Rhodes coi â, ê, ô là biến thể của a, e, o.", [
    PH('dict1651', 700, 520, 620, 'từ điển ba thứ tiếng', rot=-2, cap='Dictionarium, Rome 1651'),
    S('1651 · ROME', 1450, 230, 'tại Rome', rot=-6, size=80),
    N('trang bìa in thừa một chữ n: Annamiticum', 1450, 940, 'in thừa một chữ n', w=640, rot=2, size=36),
    {'k': 'stat', 'text': '~8.000', 'sub': 'mục từ trong từ điển Việt–Bồ–La', 'x': 1450, 'y': 470, 'at': 'tám nghìn mục từ'},
    {'k': 'stat', 'text': '23', 'sub': 'chữ cái trong từ điển 1651 (nay: 29)', 'x': 1450, 'y': 760, 'at': 'hai mươi ba chữ'},
], src='Nguồn: Wikipedia "Dictionarium Annamiticum Lusitanum et Latinum"; "Vietnamese alphabet"')
board('parch', "Tiếng Anh cổ cũng từng gặp đúng vấn đề này: chữ La-tinh không đủ chữ cho mọi âm. Người viết tiếng Anh cổ thêm vài ký tự riêng, như thorn và eth, cho âm th. Còn tiếng Việt thêm dấu: ă, â, ê, ô, ơ, ư, đ, cùng năm dấu thanh. Hai ngôn ngữ, hai cách vá cùng một lỗ hổng.", [
    H('THIẾU CHỮ → THÊM CHỮ', 960, 190, 1100, 'đúng vấn đề này', size=68),
    W('Þ  Ð', 520, 500, 'thorn và eth', vi='tiếng Anh cổ · âm th', size=130, rot=-2),
    W('ă â ê ô ơ ư đ', 1340, 500, 'ă, â, ê, ô, ơ, ư, đ', vi='tiếng Việt · dấu và gạch', size=96, rot=2),
    N('+ 5 dấu thanh: ` ´ ̉ ~ ̣', 1340, 760, 'năm dấu thanh', w=600, rot=-2, size=46),
], src='Nguồn: Wikipedia "Old English Latin alphabet"; "Vietnamese alphabet"')
# ---------- CHƯƠNG 3 ----------
chapter(3, 'parch', "Chương ba. Mượn chữ của châu Âu.", 'Mượn chữ của châu Âu', 'cách ghép chữ')
board('parch', "Vậy họ mượn chữ của ai? Wikipedia ghi rõ: cách viết chữ quốc ngữ thừa hưởng từ các ngôn ngữ Rôman như tiếng Bồ Đào Nha, tiếng Ý và tiếng Pháp. Và đây là phần thú vị cho người học tiếng Anh. Chữ g-h và g-i đến từ tiếng Ý, như trong ghetto và Giuseppe. Còn c, k, q-u đến từ Latin và Hy Lạp, giống hệt cách tiếng Anh viết cat, kite, queen.", [
    L('Bồ Đào Nha · Ý · Pháp', 960, 200, 'tiếng Bồ Đào Nha, tiếng Ý', size=50, kind='red'),
    W('gh', 440, 420, 'g-h và g-i', vi='tiếng Ý · như ghetto', size=110, rot=-3),
    W('gi', 960, 450, 'Giuseppe', vi='tiếng Ý · như Giuseppe', size=110, rot=2),
    W('c · k · qu', 1440, 420, 'c, k, q-u', vi='Latin + Hy Lạp', size=100, rot=-2),
    W('cat · kite · queen', 1380, 760, 'cat, kite, queen', vi='tiếng Anh dùng y hệt', size=70, rot=2),
], src=WK)
board('parch', "Tiếng Việt cũng dùng một mẹo quen thuộc: ghép hai chữ để ghi một âm. Có mười cặp chữ như vậy: ch, gh, gi, kh, ng, nh, ph, qu, th, tr, cộng thêm bộ ba ngh. Tiếng Anh làm y hệt: ch trong church, th trong thin và then, ph trong siphon.", [
    H('MỘT ÂM = HAI CHỮ', 960, 180, 1000, 'ghép hai chữ', size=70),
    L('ch  gh  gi  kh  ng  nh  ph  qu  th  tr  +  ngh', 960, 390, 'mười cặp chữ', size=64, kind='red'),
    L('tiếng Việt: 10 cặp + 1 bộ ba', 960, 480, 'mười cặp chữ', size=36),
    W('church', 440, 700, 'ch trong church', vi='ch', size=88, rot=-2),
    W('thin · then', 960, 740, 'th trong thin', vi='th', size=88, rot=2),
    W('siphon', 1480, 700, 'ph trong siphon', vi='ph', size=88, rot=-2),
], src=WK + '; "Digraph (orthography)"')
board('parch', "Cặp ph đặc biệt thú vị. Bảng chữ cái tiếng Việt không có chữ f, nên dùng ph để ghi âm f, như trong phở. Tiếng Anh cũng dùng ph để ghi âm f trong những từ gốc Hy Lạp, như photo, phone, siphon. Cùng một cách ghép, cùng một âm, từ hai con đường khác nhau.", [
    X(260, 330, 240, 240, 'không có chữ f'),
    W('f', 380, 470, 'không có chữ f', vi='thiếu trong bảng chữ cái Việt', size=170, rot=-3),
    W('phở', 960, 400, 'như trong phở', vi='ph = âm f', size=120, rot=2),
    W('photo · phone', 1460, 560, 'photo, phone', vi='ph = âm f (gốc Hy Lạp)', size=84, rot=-2),
    R([1130, 430], [1300, 540], 'Cùng một cách ghép'),
], src=WK + '; "Digraph (orthography)"')
board('parch', "Bốn chữ cái là f, j, w, z vắng mặt trong bảng chữ cái tiếng Việt. Chúng chỉ xuất hiện khi mượn từ nước ngoài. Đó cũng chính là những chữ tiếng Anh mà người học hay phải làm quen. Tiếng Anh cổ cũng từng như vậy: chữ j chưa ra đời, và q, z gần như không dùng.", [
    W('f', 380, 400, 'f, j, w, z', size=130, rot=-3),
    W('j', 760, 420, 'f, j, w, z', size=130, rot=2),
    W('w', 1140, 400, 'f, j, w, z', size=130, rot=-2),
    W('z', 1520, 430, 'f, j, w, z', size=130, rot=3),
    S('VẮNG MẶT', 960, 640, 'vắng mặt', rot=-6, size=84),
    N('tiếng Anh cổ: chưa có j · gần như không dùng q, z', 960, 880, 'chữ j chưa ra đời', w=860, rot=-1, size=42),
], src=WK + '; "Old English Latin alphabet"')
board('parch', "Ngay cả tên các chữ cái cũng kể chuyện. Chữ y trong tiếng Việt có tên là i-cờ-rét, nghe lạ tai, nhưng thật ra mượn từ tiếng Pháp i grec, nghĩa là chữ i Hy Lạp. Còn chữ w, một chữ vắng mặt, có tên gọi là đớp lưu, nghe giống hệt double u của tiếng Anh. Tên chữ cái đi đường vòng qua nhiều ngôn ngữ trước khi đến tai bạn.", [
    W('y', 400, 430, 'Chữ y', vi='i-cờ-rét ← i grec (Pháp)', size=200, rot=-3),
    L('i grec = chữ i Hy Lạp', 400, 760, 'chữ i Hy Lạp', size=44),
    W('w', 1300, 430, 'Còn chữ w', vi='đớp lưu ≈ double u', size=200, rot=2),
    R([620, 470], [1080, 470], 'mượn từ tiếng Pháp'),
    N('tên chữ cái đi đường vòng qua nhiều ngôn ngữ', 1300, 800, 'đường vòng', w=700, rot=-2, size=44),
], src=WK)
board('parch', "Đó là manh mối thứ hai. Những người ghi tiếng Việt năm ấy dùng cùng một bộ công cụ mà tiếng Anh vẫn dùng: ghép chữ, mượn chữ, thêm dấu. Vì thế, khi bạn học tiếng Anh, bạn đang gặp lại những người bạn cũ.", [
    H('MANH MỐI #2', 960, 240, 700, 'manh mối thứ hai', size=80, rot=-1),
    L('ghép chữ', 520, 520, 'ghép chữ', size=56, kind='red'),
    L('mượn chữ', 960, 580, 'mượn chữ', size=56, kind='red'),
    L('thêm dấu', 1400, 520, 'thêm dấu', size=56, kind='red'),
    N('bạn đang gặp lại những người bạn cũ', 960, 820, 'những người bạn cũ', w=820, rot=2, size=52),
])
# ---------- CHƯƠNG 4 ----------
chapter(4, 'news', "Chương bốn. Từ nhà thờ ra cả nước.", 'Từ nhà thờ ra cả nước', '1867–1920s')
board('news', "Nhưng chữ viết mới này không lan ra ngay. Theo Wikipedia, suốt khoảng hai trăm năm, chữ quốc ngữ chủ yếu được dùng trong cộng đồng Công giáo. Và ngay trong cộng đồng đó, các văn bản viết bằng chữ Nôm còn phổ biến hơn.", [
    {'k': 'stat', 'text': '~200 năm', 'sub': 'chữ quốc ngữ chủ yếu trong cộng đồng Công giáo', 'x': 640, 'y': 520, 'at': 'hai trăm năm'},
    N('chữ Nôm vẫn phổ biến hơn', 1450, 520, 'chữ Nôm còn phổ biến hơn', w=560, rot=3, size=52),
    S('CHƯA LAN RỘNG', 1450, 800, 'không lan ra ngay', rot=-7, size=70),
], src=WK)
board('news', "Tên gọi chữ quốc ngữ xuất hiện trong tài liệu ít nhất từ năm một nghìn tám trăm sáu mươi bảy, khi học giả Trương Vĩnh Ký xuất bản sách. Năm một nghìn chín trăm lẻ sáu, theo sử gia Liam Kelley, vua Thành Thái ban chiếu cho cha mẹ chọn cho con học Hán văn hay chữ quốc ngữ. Năm một nghìn chín trăm mười, chính quyền thuộc địa Pháp áp dụng chữ quốc ngữ. Và từ thập niên một nghìn chín trăm hai mươi, người Việt chủ yếu dùng nó.", [
    S('1867', 360, 300, 'một nghìn tám trăm sáu mươi bảy', rot=-5, size=80),
    L('Trương Vĩnh Ký xuất bản sách', 360, 430, 'Trương Vĩnh Ký', size=36),
    S('1906', 780, 600, 'một nghìn chín trăm lẻ sáu', rot=4, size=80),
    L('chiếu của vua Thành Thái', 780, 730, 'vua Thành Thái', size=36),
    S('1910', 1200, 300, 'một nghìn chín trăm mười', rot=-4, size=80),
    L('chính quyền Pháp áp dụng', 1200, 430, 'chính quyền thuộc địa Pháp', size=36),
    S('1920s', 1580, 600, 'thập niên một nghìn chín trăm hai mươi', rot=5, size=80),
    L('người Việt chủ yếu dùng', 1580, 730, 'chủ yếu dùng nó', size=36),
], src=WK)
board('news', "Các sử gia còn tranh luận về vai trò của từng bên: chính quyền Pháp, triều Nguyễn, hay các trí thức Nam Kỳ. Video này chỉ nói điều các nguồn nhìn chung đồng ý: chữ quốc ngữ do các tu sĩ châu Âu đặt nền, và sau này trở thành chữ viết chính thức của Việt Nam.", [
    S('CÒN TRANH LUẬN', 960, 260, 'còn tranh luận', rot=-5, size=90),
    N('ai đóng vai trò lớn nhất? Pháp · triều Nguyễn · trí thức Nam Kỳ', 960, 560, 'chính quyền Pháp', w=900, rot=2, size=48),
    N('điều các nguồn đồng ý: các tu sĩ châu Âu đặt nền', 960, 840, 'các tu sĩ châu Âu đặt nền', w=900, rot=-2, size=44),
], src=WK + '; "Dictionarium Annamiticum Lusitanum et Latinum"')
board('news', "Tiếng Anh cũng từng đổi chính tả khi quyền lực đổi tay. Cuối thế kỷ mười hai, thói quen viết của người Pháp lấn sang, và tiếng Anh cổ chuyển thành tiếng Anh trung đại, như video về lịch sử tiếng Anh trên kênh đã kể.", [
    W('Old English', 520, 480, 'tiếng Anh cổ', vi='đến thế kỷ XII', size=84, rot=-2),
    W('Middle English', 1380, 480, 'tiếng Anh trung đại', vi='chính tả theo kiểu Pháp', size=84, rot=2),
    R([760, 500], [1130, 500], 'lấn sang'),
], src='Nguồn: Wikipedia "Old English Latin alphabet"')
# ---------- CHƯƠNG 5 ----------
chapter(5, 'news', "Chương năm. Cùng chữ, khác âm.", 'Cùng chữ, khác âm', 'ngày nay')
board('news', "Bây giờ là phần khiến người học tiếng Anh dễ vấp. Cùng một chữ cái, nhưng hai ngôn ngữ đọc khác nhau. Lấy chữ x. Trong tiếng Việt, x đọc gần như s, như trong xe. Còn trong tiếng Anh, x đọc là k-s, như trong box.", [
    W('x', 400, 450, 'Lấy chữ x', size=240, rot=-3),
    W('xe', 960, 400, 'như trong xe', vi='đọc gần như s', size=100, rot=2),
    W('box', 1480, 520, 'như trong box', vi='đọc k-s', size=100, rot=-2),
    S('CÙNG CHỮ · KHÁC ÂM', 960, 800, 'khác nhau', rot=-5, size=70),
], src='Nguồn: Wikipedia "Vietnamese phonology"; "X"')
board('news', "Chữ d cũng vậy. Theo mô tả của Wikipedia về giọng Hà Nội, d, gi và r đều đọc giống nhau, là âm z. Âm d của tiếng Anh, trong từ dog, lại gần với chữ đ của tiếng Việt, chữ d có thêm một gạch ngang.", [
    W('d', 380, 450, 'Chữ d', size=230, rot=-3),
    L('d · gi · r = âm z (giọng Hà Nội)', 1060, 300, 'đều đọc giống nhau', size=44),
    W('dog', 1380, 560, 'trong từ dog', vi='âm d tiếng Anh', size=100, rot=2),
    W('đ', 960, 700, 'chữ đ của tiếng Việt', vi='gần với âm d tiếng Anh', size=130, rot=-2),
], src='Nguồn: Wikipedia "Vietnamese phonology"')
board('news', "Tiếng Việt còn có một thứ mà tiếng Anh không có: thanh điệu. Ở giọng chuẩn miền Bắc có sáu thanh, năm trong số đó được ghi bằng dấu trên nguyên âm. Cùng một âm, đổi thanh là đổi nghĩa. Tiếng Anh thì không đổi nghĩa bằng thanh điệu. Thay vào đó, nó dùng trọng âm và ngữ điệu, như lên giọng ở cuối câu hỏi.", [
    S('6 THANH', 420, 300, 'sáu thanh', rot=-6, size=96),
    W('ma má mả mã mà mạ', 1200, 430, 'Cùng một âm', vi='cùng một âm, đổi thanh là đổi nghĩa', size=84, rot=2),
    N('tiếng Anh: trọng âm + ngữ điệu', 520, 700, 'trọng âm và ngữ điệu', w=620, rot=-2, size=46),
    L('How are you? ↗', 1300, 780, 'lên giọng ở cuối câu hỏi', size=60, kind='red'),
], src=WK + '; "Vietnamese phonology"')
board('news', "Cặp th mới là cái bẫy lớn nhất. Trong tiếng Việt, th ghi một âm t bật hơi, như trong thở. Còn trong tiếng Anh, th là hai âm khác: âm trong thin, và âm trong then, với đầu lưỡi đặt giữa hai hàm răng.", [
    H('th: CÁI BẪY LỚN NHẤT', 960, 170, 1100, 'cái bẫy lớn nhất', size=64),
    W('thở', 420, 500, 'như trong thở', vi='âm t bật hơi', size=110, rot=-3),
    W('thin', 960, 560, 'trong thin', vi='đầu lưỡi giữa hai hàm răng', size=110, rot=2),
    W('then', 1480, 500, 'trong then', vi='âm khác, cùng chữ th', size=110, rot=-2),
    S('3 ÂM · 1 CẶP CHỮ', 960, 860, 'hai âm khác', rot=-5, size=66),
], src='Nguồn: Wikipedia "Vietnamese phonology"; "Digraph (orthography)"')
board('news', "Và còn một khác biệt không nằm ở chữ cái, mà ở cách ghép âm. Wikipedia ghi rằng trong tiếng Việt, chỉ có âm w mới ghép được với một phụ âm khác ở đầu âm tiết. Tiếng Anh thì có những cụm như s-t-r trong street. Đó có thể là một lý do khiến các cụm phụ âm tiếng Anh hay là thử thách với người Việt.", [
    W('street', 600, 450, 'trong street', vi='s + t + r liền nhau', size=130, rot=-2),
    S('TIẾNG VIỆT: CHỈ w', 1400, 330, 'chỉ có âm w', rot=-5, size=60),
    N('có thể là lý do cụm phụ âm tiếng Anh khó với người Việt', 1350, 700, 'có thể là một lý do', w=760, rot=2, size=44),
], src='Nguồn: Wikipedia "Vietnamese phonology"')
board('news', "Và chính chữ quốc ngữ cũng không hoàn hảo. Wikipedia ghi rằng chữ viết được thiết kế từ nhiều thế kỷ trước, trong khi tiếng nói đã thay đổi. Vì vậy, các chữ khác nhau giờ đọc giống nhau: c, k, q cùng một âm, d, gi, r cùng một âm. Chữ viết nào cũng có những góc quanh co, không riêng tiếng Anh.", [
    H('AI CŨNG CÓ GÓC QUANH CO', 960, 170, 1300, 'không hoàn hảo', size=60),
    L('c · k · q → cùng một âm /k/', 600, 440, 'c, k, q cùng một âm', size=52),
    L('d · gi · r → cùng một âm (Hà Nội)', 1320, 560, 'd, gi, r cùng một âm', size=52),
    N('viết sao đọc vậy? Không hẳn — tiếng Việt cũng thế', 960, 840, 'không riêng tiếng Anh', w=860, rot=-2, size=46),
], src=WK)
# ---------- PHẦN THƯỞNG ----------
chapter(6, 'news', "Phần thưởng. Tấm bản đồ nối chữ Việt với âm tiếng Anh.", 'Phần thưởng: bản đồ nối Việt–Anh', 'bản đồ')
board('news', "Đây là tấm bản đồ. Nhóm một, bạn bè: ph và f, ng như trong sing, qu như trong queen, c và k như trong cat và kite. Nhóm hai, người lạ: nh và kh, hai âm mà tiếng Anh hầu như không có. Nhóm ba, kẻ mạo danh: x, d, th. Cùng chữ nhưng khác âm.", [
    H('BẠN BÈ', 440, 170, 520, 'Nhóm một', size=64),
    L('ph = f  ·  ng = sing', 440, 360, 'ph và f', size=44), L('qu = queen', 440, 450, 'qu như trong queen', size=44), L('c, k = cat, kite', 440, 540, 'cat và kite', size=44),
    H('NGƯỜI LẠ', 960, 170, 520, 'Nhóm hai', size=64),
    L('nh  ·  kh', 960, 380, 'nh và kh', size=56),
    N('tiếng Anh hầu như không có', 960, 560, 'hầu như không có', w=420, rot=-2, size=38),
    H('KẺ MẠO DANH', 1480, 170, 560, 'Nhóm ba', size=64),
    L('x  ·  d  ·  th', 1480, 380, 'x, d, th', size=56, kind='red'),
    S('CÙNG CHỮ · KHÁC ÂM', 1480, 640, 'khác âm', rot=-6, size=46),
], src='Tổng hợp từ Wikipedia "Vietnamese alphabet", "Vietnamese phonology", "Digraph (orthography)"')
board('news', "Cách dùng tấm bản đồ này rất đơn giản. Gặp một chữ mới trong tiếng Anh, hãy hỏi: nó thuộc nhóm nào? Nhóm bạn bè thì cứ đọc theo thói quen. Nhóm kẻ mạo danh thì dừng lại một nhịp, vì chính ở đó người Việt hay đọc nhầm nhất. Và bạn không cần học lại chữ cái, vì bạn đã biết sẵn chúng.", [
    N('gặp chữ mới → nó thuộc nhóm nào?', 960, 300, 'nó thuộc nhóm nào', w=860, rot=-2, size=54),
    L('bạn bè → đọc theo thói quen', 560, 600, 'Nhóm bạn bè', size=52),
    L('kẻ mạo danh → dừng một nhịp', 1360, 680, 'dừng lại một nhịp', size=52, kind='red'),
    S('ĐÃ BIẾT SẴN CHỮ CÁI', 960, 880, 'đã biết sẵn', rot=-4, size=64),
])
board('news', "Ví dụ một, với chữ photo. Bạn nhìn thấy ph. Ph thuộc nhóm bạn bè, vì tiếng Việt cũng đọc ph là f, như trong phở. Vậy photo mở đầu bằng âm f, giống chữ phở. Bạn chỉ cần thêm phần còn lại: foto. Không ai phải học lại, vì bạn đã đọc ph như thế từ nhỏ.", [
    H('VÍ DỤ 1: PHOTO', 960, 170, 760, 'Ví dụ một', size=64),
    W('photo', 520, 470, 'photo', vi='/ˈfoʊtoʊ/', size=96),
    N('ph → nhóm bạn bè', 1140, 380, 'nhóm bạn bè', w=520, rot=2, size=44),
    N('ph = f, như phở', 1240, 560, 'như trong phở', w=520, rot=-2, size=44),
    S('ĐỌC THEO THÓI QUEN', 960, 830, 'như thế từ nhỏ', rot=-4, size=56),
], src='Tổng hợp từ Wikipedia "Vietnamese alphabet", "Digraph (orthography)"')
board('news', "Ví dụ hai, với chữ box. Bạn nhìn thấy x. X thuộc nhóm kẻ mạo danh. Trong tiếng Việt, x đọc gần như s, như trong xe. Nhưng trong box, x đọc là k và s nối nhau. Vì thế box đọc là bóc-s, chứ không phải bô-xơ. Gặp x, hãy dừng một nhịp và đọc k-s.", [
    H('VÍ DỤ 2: BOX', 960, 170, 700, 'Ví dụ hai', size=64),
    W('box', 520, 470, 'box', vi='/bɒks/', size=96),
    N('x → kẻ mạo danh!', 1200, 360, 'kẻ mạo danh', w=520, rot=2, size=44),
    L('xe: x = s', 1240, 520, 'gần như s', size=44),
    L('box: x = k + s', 1240, 620, 'k và s nối nhau', size=44, kind='red'),
    S('DỪNG MỘT NHỊP', 960, 830, 'dừng một nhịp', rot=-4, size=56),
], src='Tổng hợp từ Wikipedia "Vietnamese phonology", "Vietnamese alphabet"')
board('news', "Hồ sơ khép lại ở đây. Một bảng chữ cái đã đi từ Rome tới Kent, rồi tới Hội An. Hai ngôn ngữ ấy nhận chữ từ cùng một nguồn, nên khi học tiếng Anh, bạn không bắt đầu từ con số không. Nếu video này hữu ích, hãy đăng ký kênh để xem tiếp những hồ sơ ngôn ngữ khác.", [
    L('Rome → Kent → Hội An', 960, 360, 'từ Rome tới Kent', size=70),
    N('không bắt đầu từ con số không', 960, 600, 'con số không', w=760, rot=-2, size=56),
    L('Đăng ký kênh Tiếng Anh Không Khó', 960, 840, 'hãy đăng ký kênh', size=40, kind='red'),
])
scenes.append({'t': 'end', 'bg': 'news', 'vo': "Học Tiếng Anh Không Khó, Chỉ Cần Nhớ Cùng Chữ Khác Âm.",
               'line1': 'Học Tiếng Anh Không Khó,', 'line2': 'Chỉ Cần Nhớ Cùng Chữ Khác Âm', 'pause_before': 1.4})
doc = {'music_prompt': 'Minimal investigative documentary underscore, soft felt piano, gentle muted pizzicato strings, warm marimba, subtle ticking pulse, curious and reflective, 85 BPM, no vocals, quiet, suitable under narration',
       'id': '2026-12-22', 'series': 'Tiếng Anh Không Khó', 'opening': 'Mở đầu: chữ cái bạn đang đọc đến từ đâu?',
       'thumb': {'text': 'PHỞ = PHOTO?', 'stamp': '2 NGÔN NGỮ · 1 NGUỒN'}, 'scenes': scenes}
BAD=[]
for s in scenes:
    def chk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if (k == 'at' or k.endswith('_at')) and isinstance(v, str): (v in s['vo']) or BAD.append((v, s['vo'][:50]))
                else: chk(v)
        elif isinstance(o, list): [chk(x) for x in o]
    chk(s)
for b in BAD: print('BAD',b)
json.dump(doc, open('doc_script.json', 'w'), ensure_ascii=False, indent=1)
vo = ' '.join(s['vo'] for s in scenes)
print('scenes', len(scenes), 'words', len(vo.split()), 'chars', len(vo))
