"""Kịch bản video 22/12/2026: Ý nghĩa tên tiếng Anh (cây gia phả). python3 build_tree.py -> doc_script.json"""
import json
LC = {'heb': '#2b4a8b', 'gre': '#1f7a6d', 'lat': '#a3262a', 'ger': '#3d6b2c', 'eng': '#b07a1e', 'sur': '#6b3f8b', 'ink': '#3a2a1c'}
def M(name, sub, lang, x, y, at, r=105, rot=0):  # huy hiệu tên
    return {'k': 'medal', 'name': name, 'sub': sub, 'lang': lang, 'x': x, 'y': y, 'at': at, 'r': r, 'rot': rot}
def B(a, b, at, lang='ink'):  # nhánh vẽ dần
    return {'k': 'branch', 'a': a, 'b': b, 'at': at, 'lang': lang}
def T(text, lang, x, y, at, rot=0, size=32):  # dải ruy băng ngôn ngữ
    return {'k': 'chip', 'text': text, 'lang': lang, 'x': x, 'y': y, 'at': at, 'rot': rot, 'size': size}
def L(text, x, y, at, rot=0, size=38, kind='type'):
    return {'k': 'label', 'text': text, 'x': x, 'y': y, 'at': at, 'rot': rot, 'size': size, 'kind': kind}
def W(en, x, y, at, vi=None, size=84, rot=0, hl_at=None):
    d = {'k': 'word', 'en': en, 'x': x, 'y': y, 'at': at, 'size': size, 'rot': rot}
    if vi: d['vi'] = vi
    if hl_at: d['hl_at'] = hl_at
    return d
def S(text, x, y, at, rot=-8, size=60):
    return {'k': 'stamp', 'text': text, 'x': x, 'y': y, 'at': at, 'rot': rot, 'size': size}
def N(text, x, y, at, w=440, rot=3, size=40):
    return {'k': 'note', 'text': text, 'x': x, 'y': y, 'at': at, 'w': w, 'rot': rot, 'size': size}
def H(text, x, y, w, at, size=84, rot=0):
    return {'k': 'headline', 'text': text, 'x': x, 'y': y, 'w': w, 'at': at, 'size': size, 'rot': rot}

scenes = []
def board(vo, items, src=None):
    s = {'t': 'board', 'vo': vo, 'items': items}
    if src: s['src'] = src
    scenes.append(s)
def chapter(n, lang, tag, vo, title):
    scenes.append({'t': 'chapter', 'n': n, 'lang': lang, 'tag': tag, 'vo': vo, 'title': title})
BT = 'Nguồn: Behind the Name; Wikipedia'

# ---------- MỞ ĐẦU ----------
board("Bạn tên là John? Vậy bạn đang mang một cái tên nghĩa là “Chúa nhân từ”. Cái tên ấy không sinh ra ở nước Anh. Nó khởi đầu ở tiếng Do Thái, đi qua Hy Lạp, qua La Mã, rồi mới đến tiếng Anh.", [
    H('Ý NGHĨA TÊN TIẾNG ANH', 960, 210, 1180, 'Bạn tên là John', size=68),
    L('“CHÚA NHÂN TỪ”', 960, 345, 'Chúa nhân từ', kind='red', size=44),
    M('Yoḥanan', 'TIẾNG DO THÁI', 'heb', 330, 560, 'tiếng Do Thái', r=105),
    M('Ioannes', 'HY LẠP', 'gre', 735, 560, 'Hy Lạp', r=105),
    M('Iohannes', 'LA MÃ', 'lat', 1140, 560, 'La Mã', r=105),
    M('John', 'TIẾNG ANH', 'eng', 1560, 560, 'đến tiếng Anh', r=125),
    B([440, 560], [625, 560], 'Hy Lạp'), B([845, 560], [1030, 560], 'La Mã'), B([1250, 560], [1430, 560], 'đến tiếng Anh'),
], src=BT + ' "John (given name)"')

board("Ý nghĩa tên tiếng Anh thường nằm ngay trong cái tên, nhưng ít ai kể lại. Mỗi tên là một nhánh trên một cây gia phả rất dài. Hôm nay mình lần theo cây ấy qua bốn nhánh: gốc Do Thái, gốc Hy Lạp và La Mã, người Giécmanh cùng người Norman, và cuối cùng là họ của bạn.", [
    T('TÊN CỦA BẠN', 'eng', 960, 820, 'Mỗi tên là', size=44),
    T('GỐC DO THÁI', 'heb', 330, 300, 'gốc Do Thái', size=36),
    T('HY LẠP + LA MÃ', 'gre', 760, 190, 'Hy Lạp và La Mã', size=36),
    T('GIÉCMANH + NORMAN', 'ger', 1210, 190, 'người Giécmanh', size=36),
    T('HỌ CỦA BẠN', 'sur', 1600, 300, 'họ của bạn', size=36),
    B([940, 770], [380, 335], 'gốc Do Thái', 'heb'), B([950, 770], [770, 230], 'Hy Lạp và La Mã', 'gre'),
    B([970, 770], [1200, 230], 'người Giécmanh', 'ger'), B([985, 770], [1570, 335], 'họ của bạn', 'sur'),
])

# ---------- NHÁNH 1: DO THÁI ----------
chapter(1, 'heb', 'DO THÁI', "Nhánh thứ nhất: những cái tên gốc Do Thái.", 'Nhánh Do Thái: tên gắn với Chúa')

board("Bắt đầu với John. Trong tiếng Do Thái, tên này là Yoḥanan, ghép từ tên Chúa với một động từ nghĩa là ban ơn. Người Hy Lạp đọc là Ioannes, người La Mã viết là Iohannes, và tiếng Anh rút gọn thành John. Cũng vì quá được ưa chuộng, mỗi nước lại có một phiên bản riêng: Jean của Pháp, Juan của Tây Ban Nha, Ivan của vùng Slav, Hans của Đức, Sean của Ireland và Ian của Scotland.", [
    M('John', '“Chúa nhân từ”', 'heb', 480, 440, 'Bắt đầu với John', r=135),
    T('Yoḥanan → Ioannes → Iohannes', 'heb', 480, 740, 'Yoḥanan', size=30),
    T('Jean · Pháp', 'lat', 1450, 230, 'Jean của Pháp', size=34), T('Juan · Tây Ban Nha', 'lat', 1450, 340, 'Juan của Tây Ban Nha', size=34),
    T('Ivan · Slav', 'gre', 1450, 450, 'Ivan của vùng Slav', size=34), T('Hans · Đức', 'ger', 1450, 560, 'Hans của Đức', size=34),
    T('Sean · Ireland', 'ger', 1450, 670, 'Sean của Ireland', size=34), T('Ian · Scotland', 'ger', 1450, 780, 'Ian của Scotland', size=34),
    B([610, 440], [1250, 230], 'Jean của Pháp', 'ink'),
    B([610, 440], [1250, 340], 'Juan của Tây Ban Nha', 'ink'),
    B([610, 440], [1250, 450], 'Ivan của vùng Slav', 'ink'),
    B([610, 440], [1250, 560], 'Hans của Đức', 'ink'),
    B([610, 440], [1250, 670], 'Sean của Ireland', 'ink'),
    B([610, 440], [1250, 780], 'Ian của Scotland', 'ink'),
], src=BT + ' ("John"); sách tham khảo trích trong Behind the Name: Hanks & Hodges, A Dictionary of First Names (Oxford)')

board("Mary thì phức tạp hơn. Nó đến từ Maria trong tiếng Latinh, xuất phát từ Miryam, tên người chị gái của Moses trong Kinh Thánh. Còn nghĩa gốc thì chưa ai chắc. Có giả thuyết là “biển đắng”, có giả thuyết là “nổi loạn”, có giả thuyết là “đứa con mong đợi”, và có cả giả thuyết cho rằng nó vốn là một tên Ai Cập, nghĩa là “người được yêu”. Mình nói rõ điều này vì nhiều bài trên mạng chỉ chép một nghĩa, như thể đã chắc chắn.", [
    M('Mary', 'Miryam → Maria → Mary', 'heb', 480, 450, 'Mary thì phức tạp', r=125),
    S('CHƯA CHẮC CHẮN', 480, 720, 'chưa ai chắc', rot=-6, size=58),
    N('“biển đắng”', 1230, 230, 'biển đắng', w=360, rot=-3, size=44), N('“nổi loạn”', 1560, 330, 'nổi loạn', w=330, rot=3, size=44),
    N('“đứa con mong đợi”', 1260, 500, 'đứa con mong đợi', w=440, rot=2, size=44), N('Ai Cập: “người được yêu”', 1520, 690, 'Ai Cập', w=520, rot=-2, size=42),
], src=BT + ' ("Mary") ghi rõ nghĩa gốc chưa chắc chắn')

board("Ba cái tên nữa cũng đi theo cách đó. David nghĩa là “người được yêu”. Michael là một câu hỏi: “Ai giống như Chúa?”, ý là không ai cả. Elizabeth nghĩa là “Chúa là lời thề của tôi”, và có tài liệu ghi là “Chúa dồi dào”. Còn Anna là dạng Latinh của Hannah, nghĩa là “ân huệ”.", [
    M('David', '“người được yêu”', 'heb', 330, 470, 'David nghĩa là', r=95), M('Michael', '“Ai giống như Chúa?”', 'heb', 760, 470, 'Michael là một câu hỏi', r=95),
    M('Elizabeth', '“Chúa là lời thề”', 'heb', 1190, 470, 'Elizabeth nghĩa là', r=95), M('Anna', '“ân huệ”', 'heb', 1590, 470, 'Còn Anna', r=95),
    L('hoặc “Chúa dồi dào”', 1190, 700, 'Chúa dồi dào', rot=-2, size=34),
], src=BT + ' ("David", "Michael", "Elizabeth", "Anna"); Wikipedia')

board("Vì sao tên tiếng Anh lại có nhiều tên Do Thái như vậy? Vì đây là tên của các nhân vật trong Kinh Thánh và các vị thánh được tôn kính trong đạo Cơ Đốc. Khi đạo này lan khắp châu Âu, cha mẹ đặt tên con theo các vị thánh. Với John, nhiều thế kỷ liền, nó thường là tên con trai phổ biến nhất nước Anh.", [
    H('TÊN THEO CÁC VỊ THÁNH', 960, 230, 1250, 'Vì sao tên tiếng Anh', size=76),
    L('nhân vật Kinh Thánh', 480, 480, 'Kinh Thánh', rot=-3, size=40), L('các vị thánh', 960, 640, 'các vị thánh', rot=2, size=40),
    L('đạo Cơ Đốc lan khắp châu Âu', 1400, 480, 'lan khắp châu Âu', rot=-2, size=40),
    N('John: tên con trai phổ biến nhất nước Anh trong nhiều thế kỷ', 960, 760, 'phổ biến nhất nước Anh', w=900, rot=-1, size=42),
], src=BT + ' ("John"); Wikipedia "John (given name)"')

# ---------- NHÁNH 2: HY LẠP + LA MÃ ----------
chapter(2, 'gre', 'HY LẠP + LA MÃ', "Nhánh thứ hai: Hy Lạp và La Mã.", 'Nhánh Hy Lạp và La Mã')

board("Peter bắt nguồn từ chữ Petros trong tiếng Hy Lạp, nghĩa là “hòn đá”. Đây là cách dịch của chữ Kefa trong tiếng Aramaic, cái tên mà theo Tân Ước, Chúa Giêsu đặt cho tông đồ Simon. Điều thú vị là người Norman mang đến nước Anh dạng tiếng Pháp cổ là Piers. Phải đến khoảng thế kỷ mười lăm, cách viết Peter mới dần thay thế.", [
    M('Peter', '“hòn đá”', 'gre', 480, 470, 'Peter bắt nguồn', r=125),
    T('Petros · Hy Lạp', 'gre', 1130, 260, 'Petros', size=36), T('Kefa · Aramaic', 'heb', 1430, 400, 'Kefa', size=36),
    T('Piers · Pháp cổ (người Norman)', 'ger', 1250, 590, 'Piers', size=34), T('Peter · từ thế kỷ 15', 'eng', 1400, 740, 'thế kỷ mười lăm', size=34),
    B([600, 440], [1010, 270], 'Petros', 'gre'), B([1280, 300], [1350, 380], 'Kefa', 'heb'), B([620, 500], [1080, 590], 'Piers', 'ink'), B([1100, 630], [1280, 730], 'thế kỷ mười lăm', 'ink'),
], src=BT + ' ("Peter"); Wikipedia "Peter (given name)"')

board("Alexander cũng là tên Hy Lạp: Alexandros, nghĩa là “người bảo vệ loài người”. Nó lan khắp châu Âu nhờ danh tiếng của Alexander Đại đế, người đã dựng nên một đế quốc từ Hy Lạp sang Ai Cập, Ba Tư và một phần Ấn Độ, vào thế kỷ thứ tư trước Công nguyên.", [
    M('Alexander', '“người bảo vệ loài người”', 'gre', 480, 470, 'Alexander cũng là', r=125),
    T('Hy Lạp', 'gre', 1150, 260, 'Hy Lạp sang', size=36), T('Ai Cập', 'gre', 1400, 380, 'Ai Cập', size=36),
    T('Ba Tư', 'gre', 1200, 500, 'Ba Tư', size=36), T('một phần Ấn Độ', 'gre', 1450, 620, 'Ấn Độ', size=36),
    S('THẾ KỶ 4 TCN', 1450, 790, 'thế kỷ thứ tư', rot=-5, size=54),
], src=BT + ' ("Alexander"); Wikipedia "Alexander (given name)"')

board("Sang La Mã. Lucy bắt nguồn từ Lucia, dạng nữ của tên Lucius. Nhiều khả năng Lucius đến từ chữ lux, nghĩa là “ánh sáng”. Nhưng có một giả thuyết khác: nó đến từ tiếng Etruscan, nghĩa là “vua”. Vì vậy, Lucy là “ánh sáng” có thể đúng, nhưng chưa phải chắc chắn tuyệt đối.", [
    M('Lucy', '“ánh sáng”', 'lat', 480, 470, 'Sang La Mã', r=125),
    T('lux · ánh sáng', 'lat', 1200, 280, 'chữ lux', size=38), T('Etruscan · “vua”?', 'ger', 1250, 560, 'tiếng Etruscan', size=38),
    B([610, 430], [1050, 290], 'chữ lux', 'lat'), B([610, 510], [1060, 560], 'tiếng Etruscan', 'ink'),
    S('NHIỀU KHẢ NĂNG', 1460, 760, 'có thể đúng', rot=-5, size=52),
], src=BT + ' ("Lucia"); Wikipedia "Lucy (given name)" và "Lucius"')

# ---------- NHÁNH 3: GIÉCMANH + NORMAN ----------
chapter(3, 'ger', 'GIÉCMANH + NORMAN', "Nhánh thứ ba: người Giécmanh và người Norman.", 'Nhánh Giécmanh và Norman')

board("Năm một nghìn không trăm sáu mươi sáu, người Norman từ nước Pháp vượt biển chinh phục nước Anh. Họ mang theo những cái tên Giécmanh mà họ đã dùng ở Pháp. Và từ đó, danh sách tên của người Anh thay đổi rất nhiều.", [
    S('1066', 480, 480, 'Năm một nghìn', rot=-5, size=150),
    L('người Norman từ Pháp', 1180, 300, 'từ nước Pháp', rot=-2, size=44), L('vượt biển', 1330, 450, 'vượt biển', rot=2, size=44),
    L('chinh phục nước Anh', 1230, 600, 'chinh phục nước Anh', rot=-2, size=44),
    N('tên Giécmanh mang từ Pháp sang', 1300, 770, 'những cái tên Giécmanh', w=560, rot=2, size=40),
], src=BT + ' ("William", "Robert", "Henry"); Wikipedia "William (given name)"')

board("William ghép từ hai chữ Giécmanh: “ý chí” và “mũ sắt”, nghĩa là người có ý chí che chở. Vua Norman đầu tiên của nước Anh tên là William, nên cái tên này trở nên cực kỳ phổ biến sau năm một nghìn không trăm sáu mươi sáu. Từ đó đến thời hiện đại, nó luôn nằm trong nhóm tên thông dụng nhất. Các biến thể quen thuộc là Will, Bill và Billy.", [
    M('William', '“ý chí” + “mũ sắt”', 'ger', 480, 470, 'William ghép', r=125),
    T('Vua Norman đầu tiên của Anh: William', 'ger', 1250, 270, 'Vua Norman đầu tiên', size=34),
    T('Will · Bill · Billy', 'eng', 1250, 520, 'Will, Bill và Billy', size=44),
    B([610, 430], [1060, 280], 'Vua Norman đầu tiên', 'ger'),
], src=BT + ' ("William"); Wikipedia "William (given name)"')

board("Henry cũng là tên Giécmanh, nghĩa là “người cai quản ngôi nhà”. Người Norman mang dạng tiếng Pháp của nó đến Anh, và về sau có tám vị vua Anh tên Henry, kết thúc với Henry thứ tám nổi tiếng. Robert, nghĩa là “danh tiếng sáng ngời”, cũng đi theo con đường đó, và cùng với John, Thomas, William, nằm trong số tên phổ biến nhất nhiều thế kỷ.", [
    M('Henry', '“người cai quản ngôi nhà”', 'ger', 480, 470, 'Henry cũng là', r=115),
    M('Robert', '“danh tiếng sáng ngời”', 'ger', 1100, 470, 'Robert, nghĩa là', r=105),
    S('8 VUA HENRY', 480, 770, 'tám vị vua', rot=-5, size=56),
    T('John · Thomas · William · Robert', 'eng', 1250, 700, 'nằm trong số tên phổ biến nhất', size=32),
], src=BT + ' ("Henry", "Robert", "Thomas"); Wikipedia "Henry (given name)"')

board("Nhưng không phải tên cũ nào cũng biến mất. Edward, nghĩa là “người giữ của cải”, là tên của nhiều vua Anglo-Saxon. Vì vị vua Edward cuối cùng được yêu mến, tên này vẫn sống sau cuộc chinh phục, trong khi hầu hết tên Anglo-Saxon khác bị thay bằng tên Norman. Alfred, nghĩa là “lời khuyên của tiên”, cũng sống sót nhờ danh tiếng của Alfred Đại đế.", [
    M('Edward', '“người giữ của cải”', 'eng', 480, 470, 'Edward, nghĩa là', r=110),
    M('Alfred', '“lời khuyên của tiên”', 'eng', 1100, 470, 'Alfred, nghĩa là', r=110),
    S('SỐNG SÓT SAU 1066', 800, 770, 'vẫn sống sau cuộc chinh phục', rot=-4, size=54),
    T('tên Anglo-Saxon', 'eng', 480, 250, 'vua Anglo-Saxon', size=34),
], src=BT + ' ("Edward", "Alfred")')

board("Nhìn lại ba nhánh, bạn sẽ thấy một điều: tên tiếng Anh không chỉ của riêng người Anh. Nó là chiếc hộp lưu giữ dấu vết của các tôn giáo, các đế quốc và các cuộc chinh phục từng đi qua hòn đảo này.", [
    M('Do Thái', 'tôn giáo', 'heb', 330, 480, 'các tôn giáo', r=95), M('La Mã', 'đế quốc', 'gre', 760, 480, 'các đế quốc', r=95),
    M('Norman', 'chinh phục', 'ger', 1190, 480, 'các cuộc chinh phục', r=95), M('Tên bạn', 'hôm nay', 'eng', 1590, 480, 'hòn đảo này', r=105),
    B([430, 480], [655, 480], 'các đế quốc', 'ink'), B([860, 480], [1085, 480], 'các cuộc chinh phục', 'ink'), B([1290, 480], [1485, 480], 'hòn đảo này', 'ink'),
])

# ---------- NHÁNH 4: HỌ ----------
chapter(4, 'sur', 'HỌ', "Nhánh cuối cùng: họ của bạn.", 'Nhánh cuối: họ của bạn')

board("Giờ sang họ. Smith là họ nghề nghiệp, nghĩa là thợ rèn, người làm việc với kim loại. Theo Wikipedia và Behind the Name, đây là họ phổ biến nhất ở nhiều nước nói tiếng Anh. Có một câu nói cũ: ngôi làng nào ở nước Anh cũng có một người tên Smith.", [
    M('Smith', 'thợ rèn, nghề nghiệp', 'sur', 480, 470, 'Smith là họ', r=125),
    T('smiþ · tiếng Anh cổ', 'sur', 1200, 300, 'thợ rèn', size=38),
    T('làng nào cũng có một Smith', 'sur', 1250, 560, 'ngôi làng nào', size=38),
], src=BT + ' ("Smith", surnames); Wikipedia "Smith (surname)"')

board("Johnson thì dễ đoán hơn: nó nghĩa là “con trai của John”. Kiểu họ lấy từ tên người cha này gọi là họ theo cha. Johnson là họ phổ biến thứ hai ở nước Mỹ. Đến đây bạn thấy vòng tròn khép lại: cái tên John ở đầu video, giờ lại nằm trong họ của hàng triệu người.", [
    W('John', 480, 420, 'Johnson thì dễ đoán', vi='tên cha', size=110),
    W('son', 960, 420, 'con trai của', vi='con trai', size=110),
    W('Johnson', 1440, 420, 'Johnson là họ', vi='con trai của John', size=110),
    S('HỌ THEO CHA', 1000, 740, 'họ theo cha', rot=-4, size=58),
], src=BT + ' ("Johnson", surnames); Wikipedia "Johnson (surname)"')

# ---------- ÁP DỤNG ----------
chapter(5, 'eng', 'ÁP DỤNG', "Bây giờ là phần áp dụng cho bạn.", 'Áp dụng: tự tra nghĩa tên của bạn')

board("Nếu bạn đang chọn một tên tiếng Anh, hãy làm ba việc. Một, tra nghĩa ở nguồn có dẫn tài liệu, như Behind the Name, và nếu nghĩa còn tranh cãi, đừng chép một nghĩa duy nhất. Hai, nghe cách đọc, vì cùng một tên có thể đọc khác nhau giữa tiếng Anh Anh và tiếng Anh Mỹ, như John. Ba, đọc câu chuyện của tên, rồi chọn cái tên hợp với bạn.", [
    M('1', 'TRA NGHĨA', 'heb', 400, 450, 'Một, tra nghĩa', r=85), M('2', 'NGHE CÁCH ĐỌC', 'gre', 960, 450, 'Hai, nghe cách đọc', r=85), M('3', 'ĐỌC CÂU CHUYỆN', 'ger', 1520, 450, 'Ba, đọc câu chuyện', r=85),
    W('/dʒɒn/ · /dʒɑːn/', 960, 740, 'như John', vi='John: Anh · Mỹ', size=64),
], src=BT + ' ("John"): phát âm /ˈd͡ʒɒn/ (Anh), /ˈd͡ʒɑn/ (Mỹ)')

board("Tên tiếng Anh nào cũng có một câu chuyện phía sau. Hãy viết tên tiếng Anh của bạn ở phần bình luận, rồi thử đoán nó nằm ở nhánh nào của cây gia phả hôm nay.", [
    H('TÊN CỦA BẠN Ở NHÁNH NÀO?', 960, 300, 1350, 'viết tên tiếng Anh của bạn', size=78),
    T('DO THÁI', 'heb', 330, 620, 'nhánh nào', size=38), T('HY LẠP · LA MÃ', 'gre', 740, 620, 'nhánh nào', size=38),
    T('GIÉCMANH · NORMAN', 'ger', 1220, 620, 'nhánh nào', size=38), T('HỌ', 'sur', 1600, 620, 'nhánh nào', size=38),
])

scenes.append({'t': 'end', 'vo': "Học Tiếng Anh Không Khó, Chỉ Cần Nhớ Chuyện Sau Mỗi Cái Tên.", 'line1': 'HỌC TIẾNG ANH KHÔNG KHÓ,', 'line2': 'CHỈ CẦN NHỚ CHUYỆN SAU MỖI CÁI TÊN'})

doc = {'id': '2026-12-22', 'series': 'Tiếng Anh Không Khó', 'opening': 'Mở đầu: Bạn tên là John?', 'lc': LC,
       'music_prompt': 'warm gentle acoustic documentary underscore, fingerstyle guitar, soft glockenspiel and light strings, curious and cozy, steady slow tempo, no vocals',
       'thumb': {'tag': 'TÊN TIẾNG ANH', 'text': 'JOHN NGHĨA LÀ GÌ?', 'highlight': 'JOHN'}, 'scenes': scenes}
for i, s in enumerate(scenes):  # kiểm tra mọi cụm neo nằm trong lời đọc
    def chk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if (k == 'at' or k.endswith('_at')) and isinstance(v, str): assert v in s['vo'], (i, v)
                else: chk(v)
        elif isinstance(o, list):
            for x in o: chk(x)
    chk(s)
json.dump(doc, open('doc_script.json', 'w'), ensure_ascii=False, indent=1)
words = sum(len(s['vo'].split()) for s in scenes)
print('scenes', len(scenes), 'words', words)
