"""Kịch bản video dài 2026-12-12: Lịch sử tiếng Anh (Vox, cắt dán giấy). python3 build_script.py -> doc_script.json"""
import json

def P(src, x, y, w, at, rot=0, cap=None, fix='tape'):  # ảnh tư liệu sticker
    d = {'k': 'photo', 'src': src, 'x': x, 'y': y, 'w': w, 'at': at, 'rot': rot, 'fix': fix}
    if cap: d['cap'] = cap
    return d
def L(text, x, y, at, rot=0, size=38, kind='type'):  # nhãn đánh máy
    return {'k': 'label', 'text': text, 'x': x, 'y': y, 'at': at, 'rot': rot, 'size': size, 'kind': kind}
def W(en, x, y, at, vi=None, size=84, rot=0, hl_at=None):  # từ tiếng Anh, tô vàng
    d = {'k': 'word', 'en': en, 'x': x, 'y': y, 'at': at, 'size': size, 'rot': rot}
    if vi: d['vi'] = vi
    if hl_at: d['hl_at'] = hl_at
    return d
def S(text, x, y, at, rot=-8, size=60):  # con dấu đỏ
    return {'k': 'stamp', 'text': text, 'x': x, 'y': y, 'at': at, 'rot': rot, 'size': size}
def R(a, b, at):  # dây đỏ có ghim
    return {'k': 'string', 'a': a, 'b': b, 'at': at}
def A(pts, at):  # mũi tên bút dạ đỏ
    return {'k': 'arrow', 'pts': pts, 'at': at}
def N(text, x, y, at, w=440, rot=3, size=40):  # mẩu giấy ghi chú viết tay
    return {'k': 'note', 'text': text, 'x': x, 'y': y, 'at': at, 'w': w, 'rot': rot, 'size': size}
def H(text, x, y, w, at, size=84, rot=0):  # khung tiêu đề viền đỏ
    return {'k': 'headline', 'text': text, 'x': x, 'y': y, 'w': w, 'at': at, 'size': size, 'rot': rot}
def C(name, sub, x, y, at, photo=None, rot=-2):  # thẻ hồ sơ nhân vật
    return {'k': 'card', 'name': name, 'sub': sub, 'x': x, 'y': y, 'at': at, 'photo': photo, 'rot': rot}
def X(x, y, w, h, at):  # gạch chéo đỏ
    return {'k': 'cross', 'x': x, 'y': y, 'w': w, 'h': h, 'at': at}

scenes = []
def board(bg, vo, items, src=None, cam=None):
    s = {'t': 'board', 'bg': bg, 'vo': vo, 'items': items}
    if src: s['src'] = src
    if cam: s['cam'] = cam
    scenes.append(s)
def chapter(n, bg, vo, title, year):
    scenes.append({'t': 'chapter', 'n': n, 'bg': bg, 'vo': vo, 'title': title, 'year': year})

# ---------- MỞ ĐẦU ----------
board('news', "Hãy nhìn hai con số này. Khoảng ba trăm tám mươi triệu người sinh ra đã nói tiếng Anh. Nhưng tổng cộng, gần một tỷ rưỡi người đang dùng nó.", [
    H('HỒ SƠ: TIẾNG ANH', 960, 150, 900, 'Hãy nhìn', size=76),
    {'k': 'bars', 'x': 960, 'y': 560, 'w': 900, 'h': 470, 'at': 'Khoảng ba trăm', 'bars': [
        {'label': 'Người bản ngữ', 'value': 380, 'text': '~380 triệu', 'at': 'Khoảng ba trăm'},
        {'label': 'Tổng số người dùng', 'value': 1457, 'text': '~1,46 tỷ', 'at': 'gần một tỷ rưỡi'}]},
    S('×4', 1560, 420, 'đang dùng nó', rot=-10, size=90),
], src='Nguồn: Ethnologue (2021), qua Wikipedia "English language"')

board('news', "Tiếng Anh là ngôn ngữ chính thức của năm mươi bảy quốc gia. Nó là ngôn ngữ của khoa học, của hàng không, của Internet. Vậy mà nó bắt đầu từ một hòn đảo nhỏ, ở rìa phía tây châu Âu.", [
    P('globe_earth', 560, 470, 620, 'Tiếng Anh là', rot=-3),
    L('57 QUỐC GIA', 1300, 220, 'năm mươi bảy', size=64, kind='red'),
    L('khoa học', 1220, 370, 'khoa học', rot=-3),
    L('hàng không', 1420, 450, 'hàng không', rot=2),
    L('Internet', 1250, 530, 'Internet', rot=-2),
    N('…bắt đầu từ một hòn đảo nhỏ', 1380, 720, 'một hòn đảo', w=520, rot=-3),
], src='Nguồn: Wikipedia "English language"')

board('news', "Làm sao một thứ tiếng của hòn đảo ấy lại chiếm được cả thế giới? Và vì sao nó viết một đằng, đọc một nẻo đến vậy? Để trả lời, ta phải mở một hồ sơ dài một nghìn năm trăm năm.", [
    H('VÌ SAO LÀ TIẾNG ANH?', 960, 230, 1300, 'Làm sao', size=100),
    W('knight', 640, 520, 'viết một đằng', vi='đọc là /naɪt/'),
    W('Wednesday', 1280, 560, 'đọc một nẻo', vi='đọc là /ˈwenzdeɪ/', rot=2),
    S('HỒ SƠ 449 – 2026', 960, 760, 'mở một hồ sơ', rot=-4, size=70),
])

board('news', "Trong hồ sơ này có những chiến binh vượt biển, một tấm thảm thêu gần một nghìn năm tuổi, một xưởng in, một nhà soạn kịch, một đế quốc và một mạng máy tính. Và cuối hồ sơ, bạn sẽ hiểu vì sao tiếng Anh không lan ra thế giới vì nó dễ.", [
    L('người vượt biển', 400, 240, 'chiến binh vượt biển', rot=-3),
    L('tấm thảm thêu ~1000 năm', 1000, 220, 'một tấm thảm thêu', rot=2),
    L('xưởng in', 1520, 260, 'một xưởng in', rot=-2),
    L('nhà soạn kịch', 480, 470, 'một nhà soạn kịch', rot=2),
    L('đế quốc', 1000, 500, 'một đế quốc', rot=-2),
    L('mạng máy tính', 1500, 470, 'một mạng máy tính', rot=3),
    R([400, 240], [1000, 220], 'một xưởng in'), R([1000, 220], [1520, 260], 'một nhà soạn kịch'),
    R([480, 470], [1000, 500], 'một mạng máy tính'), R([1000, 500], [1500, 470], 'một mạng máy tính'),
    N('không phải vì nó dễ…', 960, 730, 'vì nó dễ', w=560, rot=-2, size=50),
])

# ---------- CHƯƠNG 1 ----------
chapter(1, 'parch', "Chương một. Những người đến từ bên kia biển.", 'Những người đến từ bên kia biển', '~449')
board('parch', "Hãy quay về thế kỷ thứ năm. Quân La Mã vừa rút khỏi đảo Anh. Theo truyền thống, khoảng năm bốn trăm bốn mươi chín, các bộ tộc German bắt đầu vượt biển sang: người Angle, người Saxon và người Jute.", [
    P('angles_map', 820, 470, 760, 'Hãy quay về', rot=-2, fix='pin'),
    L('Thế kỷ V · La Mã rút đi', 1460, 200, 'Quân La Mã'),
    S('~449 · THEO TRUYỀN THỐNG', 1450, 360, 'Theo truyền thống', rot=-6, size=46),
    L('Angle', 1400, 520, 'người Angle', size=50, kind='red'),
    L('Saxon', 1560, 610, 'người Saxon', size=50, kind='red'),
    L('Jute', 1420, 700, 'người Jute', size=50, kind='red'),
], src='Nguồn: Bede, Historia ecclesiastica; Anglo-Saxon Chronicle')

board('parch', "Họ đến từ vùng mà ngày nay là miền bắc nước Đức và Đan Mạch. Và chính cái tên của người Angle đã trở thành tên của cả một dân tộc: Angles, rồi Englisc, rồi English.", [
    N('Bắc Đức + Đan Mạch ngày nay', 960, 220, 'miền bắc nước Đức', w=620, rot=-2),
    W('Angles', 420, 540, 'Angles, rồi', size=80, rot=-3),
    W('Englisc', 960, 600, 'Englisc', size=80, rot=2),
    W('English', 1500, 540, 'rồi English', size=96, rot=-2),
    R([560, 560], [830, 610], 'rồi Englisc'),
    R([1090, 610], [1340, 560], 'rồi English'),
], src='Nguồn: Wikipedia "English language"')

board('parch', "Thứ tiếng họ mang theo, ngày nay ta gọi là tiếng Anh cổ. Đây là trang đầu của Beowulf, một trong những bài thơ cổ nhất của tiếng Anh. Bạn có đọc được không? Gần như không ai đọc được.", [
    L('TIẾNG ANH CỔ · Old English', 450, 230, 'tiếng Anh cổ', size=44),
    P('beowulf', 1150, 540, 540, 'Đây là trang đầu', rot=2, cap='Beowulf · bản chép tay ~1000'),
    N('Bạn có đọc được không?', 470, 520, 'Bạn có đọc', w=500, rot=-4, size=46),
    S('KHÔNG ĐỌC ĐƯỢC', 1550, 720, 'Gần như không', rot=-12, size=56),
], src='Ảnh: Beowulf, Cotton MS Vitellius A XV (British Library), phạm vi công cộng')

board('parch', "Nhưng đừng vội nghĩ nó xa lạ. Những từ đơn giản nhất mà bạn dùng mỗi ngày, như the, is, water, mother, house, đều đến từ chính thứ tiếng cổ ấy.", [
    P('chronicle', 1530, 470, 420, 'Nhưng đừng vội', rot=3, cap='Biên niên sử Anglo-Saxon'),
    W('the', 330, 300, 'như the', size=84, rot=-3),
    W('is', 700, 330, 'is,', size=84, rot=2),
    W('water', 420, 520, 'water', size=84, rot=1),
    W('mother', 880, 560, 'mother', size=84, rot=-2),
    W('house', 600, 740, 'house', size=84, rot=2),
], src='Nguồn: Wiktionary, Oxford English Dictionary (từ nguyên)')

board('parch', "Năm năm trăm chín mươi bảy, nhà truyền giáo Augustine đến nước Anh. Cùng với đạo Kitô là chữ Latin, thứ chữ của nhà thờ và sách vở. Tiếng Anh cổ vay những từ đầu tiên từ Latin, như school là trường học, và candle là cây nến.", [
    S('597', 360, 220, 'Năm năm trăm', rot=-6, size=96),
    L('Augustine · nhà truyền giáo', 820, 250, 'nhà truyền giáo Augustine', size=42),
    P('chronicle', 1500, 420, 380, 'chữ Latin', rot=3, cap='chữ viết trong tu viện'),
    W('school', 560, 560, 'như school', vi='trường học · Latin schola', rot=-2),
    W('candle', 1050, 720, 'candle', vi='cây nến · Latin candela', rot=2),
], src='Nguồn: Wikipedia "Augustine of Canterbury"; Wiktionary "school", "candle"')

board('parch', "Đó là manh mối đầu tiên: phần lõi, phần thân thuộc nhất của tiếng Anh, là gốc German.", [
    H('MANH MỐI #1', 960, 280, 700, 'manh mối đầu tiên', size=80, rot=-1),
    N('Lõi tiếng Anh = gốc German', 960, 560, 'là gốc German', w=760, rot=2, size=56),
])

# ---------- CHƯƠNG 2 ----------
chapter(2, 'parch', "Chương hai. Người Viking và những từ ngữ đi lạc.", 'Người Viking và những từ ngữ đi lạc', '793–1066')
board('parch', "Cuối thế kỷ thứ tám, những con thuyền dài từ Scandinavia xuất hiện trên bờ biển nước Anh. Người Viking đến, rồi ở lại.", [
    P('oseberg', 800, 470, 820, 'những con thuyền', rot=-2, cap='Thuyền Oseberg, Na Uy'),
    L('Cuối thế kỷ VIII', 1500, 250, 'Cuối thế kỷ'),
    S('Ở LẠI', 1500, 600, 'rồi ở lại', rot=-8, size=80),
], src='Ảnh: Thuyền Oseberg (Museum of Cultural History, Oslo), CC BY-SA 4.0')

board('parch', "Họ định cư ở cả một vùng rộng lớn phía đông bắc, nơi áp dụng luật của người Đan Mạch, gọi là Danelaw. Người Anh và người Bắc Âu sống cạnh nhau, buôn bán, cưới hỏi, và nói chuyện với nhau.", [
    P('danelaw', 700, 480, 620, 'Họ định cư', rot=2, fix='pin'),
    L('DANELAW', 1260, 260, 'gọi là Danelaw', size=60, kind='red'),
    P('runestone', 1500, 560, 360, 'sống cạnh nhau', rot=-3, cap='Đá khắc rune Jelling'),
    L('buôn bán · cưới hỏi · trò chuyện', 1150, 800, 'buôn bán', size=36),
], src='Nguồn: Wikipedia "Danelaw" · Ảnh: Den store Jellingsten, CC0')

board('parch', "Ở phía nam, vua Alfred xứ Wessex giữ vững vương quốc của mình. Ông còn làm một việc hiếm có thời ấy: cho dịch nhiều sách quan trọng từ tiếng Latin sang tiếng Anh, để người dân có thể đọc bằng chính tiếng mẹ đẻ.", [
    C('VUA ALFRED', 'Vua xứ Wessex\n849 – 899', 480, 450, 'vua Alfred', photo='alfred', rot=-2),
    L('LATIN  →  TIẾNG ANH', 1300, 330, 'từ tiếng Latin sang tiếng Anh', size=54, kind='red'),
    N('để dân đọc bằng tiếng mẹ đẻ', 1300, 600, 'tiếng mẹ đẻ', w=580, rot=2),
], src='Nguồn: Wikipedia "Alfred the Great"')

board('parch', "Thế là tiếng Anh vay của họ những từ rất đời thường: sky là bầu trời, egg là quả trứng. Và bất ngờ nhất, cả đại từ they, nghĩa là họ, cũng là từ gốc Bắc Âu.", [
    W('sky', 420, 330, 'sky là', vi='bầu trời', rot=-3),
    W('egg', 900, 330, 'egg là', vi='quả trứng', rot=2),
    W('they', 1300, 600, 'đại từ they', vi='họ', size=130, rot=-2),
    S('GỐC BẮC ÂU', 1500, 820, 'từ gốc Bắc Âu', rot=-8, size=56),
], src='Nguồn: Wiktionary (sky < ský, egg < egg, they < þeir, tiếng Bắc Âu cổ)')

board('parch', "Có một cặp từ rất thú vị: shirt và skirt. Cả hai vốn cùng một gốc, cùng họ với chữ short, nghĩa là ngắn. Shirt đi theo đường tiếng Anh cổ, còn skirt đi theo đường Bắc Âu. Thành ra hôm nay, ta có áo sơ mi và chân váy.", [
    W('shirt', 520, 330, 'shirt và', rot=-2),
    W('skirt', 1400, 330, 'và skirt', rot=2),
    N('cùng họ với short = ngắn', 960, 520, 'chữ short', w=560, rot=-2),
    R([520, 400], [880, 500], 'cùng một gốc'),
    R([1400, 400], [1050, 500], 'cùng một gốc'),
    L('đường tiếng Anh cổ → áo sơ mi', 520, 760, 'Shirt đi theo', size=34),
    L('đường Bắc Âu → chân váy', 1400, 760, 'skirt đi theo', size=34),
], src='Nguồn: Wiktionary "skirt", "shirt"')

# ---------- CHƯƠNG 3 ----------
chapter(3, 'parch', "Chương ba. Năm một nghìn không trăm sáu mươi sáu.", 'Năm 1066: tiếng Anh "xuống hạng"', '1066')
board('parch', "Năm một nghìn không trăm sáu mươi sáu, vua Edward qua đời. Harold lên ngôi. Cũng năm ấy, một ngôi sao chổi xuất hiện trên bầu trời nước Anh, và người ta đã thêu nó lên tấm thảm Bayeux như một điềm báo.", [
    S('1066', 330, 200, 'Năm một nghìn', rot=-6, size=96),
    P('bayeux_crown', 640, 520, 700, 'Harold lên ngôi', rot=-2, cap='Harold lên ngôi'),
    P('bayeux_comet', 1340, 470, 760, 'một ngôi sao chổi', rot=2, cap='Sao chổi trên thảm Bayeux'),
    N('điềm báo?', 1500, 790, 'như một điềm báo', w=300, rot=-4),
], src='Ảnh: Thảm Bayeux (thế kỷ XI), phạm vi công cộng')

board('parch', "Bên kia eo biển, William, công tước xứ Normandy, cũng tin rằng ngai vàng thuộc về mình. Ông vượt biển, và chiến thắng ở trận Hastings.", [
    C('WILLIAM I', 'Công tước xứ Normandy\n~1028 – 1087', 430, 450, 'William, công tước', photo='william'),
    P('bayeux_ships', 1250, 400, 820, 'Ông vượt biển', rot=2, cap='Đoàn thuyền vượt eo biển'),
    L('HASTINGS · 14/10/1066', 1250, 760, 'trận Hastings', size=48, kind='red'),
], src='Ảnh: Thảm Bayeux; chân dung William I (National Portrait Gallery), phạm vi công cộng')

board('parch', "Bạn có thể đã nghe kể rằng vua Harold tử trận vì một mũi tên bắn vào mắt. Thật ra, hình thêu trên tấm thảm không rõ ràng, và các nhà sử học vẫn còn tranh cãi.", [
    N('"Mũi tên vào mắt"?', 900, 380, 'một mũi tên', w=640, rot=-3, size=58),
    S('HUYỀN THOẠI?', 1150, 620, 'không rõ ràng', rot=-12, size=90),
    L('các nhà sử học vẫn tranh cãi', 760, 800, 'vẫn còn tranh cãi'),
], src='Nguồn: Wikipedia "Bayeux Tapestry", "Harold Godwinson"')

board('parch', "Điều chắc chắn hơn là thế này: từ William cho đến vua Henry đệ tứ, gần ba trăm năm, mọi vị vua nước Anh đều nói tiếng Pháp như tiếng mẹ đẻ. Triều đình, tòa án và giới quý tộc dùng tiếng Pháp. Nhà thờ và sách vở dùng tiếng Latin. Còn tiếng Anh, là tiếng của người dân thường.", [
    S('1066 – 1399', 1560, 180, 'gần ba trăm năm', rot=-6, size=64),
    H('TIẾNG PHÁP · vua, tòa án, quý tộc', 960, 330, 1100, 'Triều đình, tòa án', size=54),
    H('TIẾNG LATIN · nhà thờ, sách vở', 960, 520, 1000, 'Nhà thờ và sách', size=54),
    H('TIẾNG ANH · người dân thường', 960, 710, 900, 'Còn tiếng Anh', size=54),
], src='Nguồn: Wikipedia "Anglo-Norman language"')

board('parch', "Và dấu vết của sự phân tầng đó vẫn nằm ngay trên bàn ăn của bạn. Người nông dân chăm con bò, gọi nó bằng tiếng Anh: cow. Nhưng khi thịt bò được dọn lên bàn quý tộc, nó mang tên Pháp: beef.", [
    P('cow', 620, 450, 560, 'chăm con bò', rot=-3),
    W('cow', 560, 790, 'tiếng Anh: cow', vi='con bò · gốc Anh', rot=-2),
    W('beef', 1380, 450, 'tên Pháp: beef', vi='thịt bò · gốc Pháp (buef)', size=120, rot=2),
    R([760, 780], [1240, 470], 'tên Pháp'),
], src='Nguồn: Wiktionary "beef" (< tiếng Pháp cổ buef)')

board('parch', "Tương tự, con lợn là pig, nhưng thịt lợn là pork. Con cừu là sheep, nhưng thịt cừu là mutton.", [
    L('CON VẬT · gốc Anh', 520, 200, 'Tương tự', size=40),
    L('MÓN ĂN · gốc Pháp', 1400, 200, 'Tương tự', size=40, kind='red'),
    W('pig', 520, 400, 'là pig', rot=-2), W('pork', 1400, 400, 'là pork', rot=2),
    R([620, 400], [1290, 400], 'là pork'),
    W('sheep', 520, 650, 'là sheep', rot=2), W('mutton', 1400, 650, 'là mutton', rot=-2),
    R([660, 650], [1250, 650], 'là mutton'),
], src='Nguồn: Wiktionary "pork", "mutton"')

board('parch', "Hàng nghìn từ Pháp tràn vào tiếng Anh như thế. Các nhà nghiên cứu ước tính, trong từ điển tiếng Anh, từ gốc Pháp và từ gốc Latin mỗi loại chiếm khoảng hai mươi tám phần trăm. Từ gốc German, dù ít hơn về số lượng, lại là những từ ta dùng nhiều nhất.", [
    {'k': 'pie', 'x': 700, 'y': 480, 'r': 300, 'at': 'Các nhà nghiên cứu', 'slices': [
        {'label': 'Latin', 'v': 28.3, 'at': 'từ gốc Latin'}, {'label': 'Pháp', 'v': 28.3, 'at': 'từ gốc Pháp'},
        {'label': 'German', 'v': 25, 'at': 'Từ gốc German'}, {'label': 'Hy Lạp', 'v': 5.3, 'at': 'mỗi loại'}, {'label': 'Khác', 'v': 13.1, 'at': 'mỗi loại'}]},
    L('~28% gốc Pháp · ~28% gốc Latin', 1420, 330, 'hai mươi tám phần trăm', size=40, kind='red'),
    N('German: ít hơn, nhưng dùng nhiều nhất', 1420, 620, 'dùng nhiều nhất', w=560, rot=-2),
], src='Nguồn: Finkenstaedt & Wolff (1973), qua Wikipedia "English language"')

board('parch', "Đây cũng là một mẹo cho bài viết IELTS. Từ gốc German thường ngắn gọn, đời thường, như ask hay buy. Từ gốc Pháp và Latin thường trang trọng hơn, như inquire hay purchase. Biết điều này, bạn sẽ chọn từ hợp văn phong hơn.", [
    H('MẸO IELTS WRITING', 960, 180, 900, 'mẹo cho bài viết', size=70),
    L('đời thường · gốc German', 520, 360, 'ngắn gọn, đời thường'),
    L('trang trọng · gốc Pháp/Latin', 1400, 360, 'trang trọng hơn', kind='red'),
    W('ask', 520, 500, 'như ask', rot=-2), W('buy', 520, 700, 'hay buy', rot=2),
    W('inquire', 1400, 500, 'như inquire', rot=2), W('purchase', 1400, 700, 'hay purchase', rot=-2),
    R([620, 500], [1240, 500], 'như inquire'), R([620, 700], [1210, 700], 'hay purchase'),
], src='Nguồn: Wiktionary "inquire", "purchase"')

board('parch', "Thậm chí có những bộ ba từ cùng nghĩa, mỗi từ một tầng lịch sử. Ask, question, interrogate, đều liên quan đến hỏi. Rise, mount, ascend, đều là đi lên. Từ đầu tiên gốc Anh, nghe gần gũi. Từ thứ hai đến qua tiếng Pháp. Từ thứ ba mang dáng Latin, nghe trang trọng nhất.", [
    L('ANH', 480, 200, 'Từ đầu tiên', size=48), L('PHÁP', 960, 200, 'Từ thứ hai', size=48, kind='red'), L('LATIN', 1440, 200, 'Từ thứ ba', size=48),
    W('ask', 480, 400, 'Ask,', size=76), W('question', 960, 400, 'question', size=76), W('interrogate', 1440, 400, 'interrogate', size=70),
    W('rise', 480, 640, 'Rise,', size=76), W('mount', 960, 640, 'mount', size=76), W('ascend', 1440, 640, 'ascend', size=76),
    N('gần gũi  →  trang trọng', 960, 840, 'trang trọng nhất', w=560, rot=-1),
], src='Nguồn: Wiktionary "ask", "question", "interrogate", "rise", "mount", "ascend"')

# ---------- CHƯƠNG 4 ----------
chapter(4, 'parch', "Chương bốn. Dịch bệnh, máy in, và những nguyên âm bỏ trốn.", 'Dịch bệnh, máy in và những nguyên âm bỏ trốn', '1348–1700')
board('parch', "Tháng sáu năm một nghìn ba trăm bốn mươi tám, dịch hạch Cái Chết Đen tràn vào nước Anh. Một phần rất lớn dân số đã chết. Xã hội thay đổi, và nhiều nhà sử học cho rằng tầng lớp người dân nói tiếng Anh dần có tiếng nói hơn.", [
    S('06 / 1348', 600, 260, 'Tháng sáu', rot=-6, size=90),
    H('CÁI CHẾT ĐEN', 1250, 330, 760, 'dịch hạch', size=80, rot=1),
    N('Xã hội thay đổi', 700, 600, 'Xã hội thay đổi', w=460, rot=-3),
    L('người nói tiếng Anh có tiếng nói hơn', 1250, 700, 'tầng lớp người dân', size=38),
], src='Nguồn: Wikipedia "Black Death in England"')

board('parch', "Năm một nghìn ba trăm sáu mươi hai, một đạo luật quy định các vụ tranh tụng tại tòa phải nói bằng tiếng Anh, vì người dân không hiểu tiếng Pháp. Và năm một nghìn ba trăm chín mươi chín, Henry đệ tứ trở thành vị vua đầu tiên kể từ cuộc chinh phục tuyên thệ bằng tiếng Anh.", [
    L('1362 · Luật Tranh tụng bằng tiếng Anh', 620, 240, 'một đạo luật', size=40, kind='red'),
    N('vì dân không hiểu tiếng Pháp', 620, 450, 'không hiểu tiếng Pháp', w=520, rot=-2),
    C('HENRY IV', 'Vua Anh 1399 – 1413\nTuyên thệ bằng tiếng Anh', 1380, 440, 'Henry đệ tứ', photo='henry4', rot=2),
    S('TIẾNG ANH TRỞ LẠI', 900, 770, 'tuyên thệ bằng', rot=-5, size=60),
], src='Nguồn: Wikipedia "Pleading in English Act 1362", "Anglo-Norman language"')

board('parch', "Rồi năm một nghìn bốn trăm bảy mươi sáu, William Caxton mở xưởng in đầu tiên ở Westminster. Một trong những cuốn sách đầu tiên ông in là Những câu chuyện Canterbury của Chaucer.", [
    S('1476', 300, 200, 'Rồi năm', rot=-6, size=90),
    P('caxton', 800, 480, 760, 'William Caxton', rot=-2, cap='Caxton trình bày bản in'),
    H('THE CANTERBURY TALES', 1480, 430, 640, 'Những câu chuyện Canterbury', size=54, rot=2),
    L('Geoffrey Chaucer', 1480, 600, 'của Chaucer', size=40, kind='red'),
], src='Nguồn: Wikipedia "William Caxton" · Ảnh: Daniel Maclise, phạm vi công cộng')

board('parch', "Máy in làm một việc rất quan trọng: nó bắt chữ viết phải đứng yên. Cách viết mỗi từ dần được cố định trong hàng nghìn bản in giống hệt nhau.", [
    P('press', 640, 470, 560, 'Máy in làm', rot=-3, cap='Xưởng in thế kỷ XVI'),
    H('CHỮ VIẾT ĐỨNG YÊN', 1360, 300, 760, 'phải đứng yên', size=64),
    W('knight', 1250, 560, 'Cách viết mỗi từ', size=70, rot=-2),
    W('knight', 1420, 680, 'hàng nghìn bản in', size=70, rot=2),
    W('knight', 1300, 800, 'giống hệt nhau', size=70, rot=-1),
], src='Nguồn: Wikipedia "History of English" · Ảnh: Jost Amman (1568), phạm vi công cộng')

board('parch', "Nhưng đúng lúc đó, trong khoảng từ năm một nghìn bốn trăm đến năm một nghìn bảy trăm, giọng nói của người Anh lại chạy đi. Các nhà ngôn ngữ học gọi đó là Great Vowel Shift, cuộc dịch chuyển nguyên âm lớn.", [
    S('1400 – 1700', 960, 220, 'trong khoảng', rot=-4, size=84),
    N('giọng nói chạy đi…', 600, 470, 'giọng nói', w=480, rot=-3),
    H('GREAT VOWEL SHIFT', 1150, 640, 1100, 'Great Vowel Shift', size=88, rot=-1),
    L('cuộc dịch chuyển nguyên âm lớn', 1150, 800, 'cuộc dịch chuyển'),
], src='Nguồn: Wikipedia "Great Vowel Shift"')

board('parch', "Chữ bite từng được đọc gần giống bít. Chữ meet từng đọc gần giống mết. Chữ name từng đọc gần giống na-mơ. Âm thay đổi, nhưng chữ viết thì vẫn giữ nguyên.", [
    W('bite', 380, 300, 'Chữ bite', size=80), L('xưa ≈ "bít"  →  nay /baɪt/', 1150, 300, 'gần giống bít', size=44),
    W('meet', 380, 500, 'Chữ meet', size=80), L('xưa ≈ "mết"  →  nay /miːt/', 1150, 500, 'gần giống mết', size=44),
    W('name', 380, 700, 'Chữ name', size=80), L('xưa ≈ "na-mơ"  →  nay /neɪm/', 1150, 700, 'gần giống na-mơ', size=44),
    S('CHỮ GIỮ NGUYÊN', 1550, 860, 'vẫn giữ nguyên', rot=-6, size=48),
], src='Nguồn: Wikipedia "Great Vowel Shift" (cách đọc xưa là ước lượng gần đúng)')

board('parch', "Còn chữ k trong knight thì sao? Ngày xưa, người ta có đọc âm k thật. Sau này âm k câm đi, nhưng chữ k vẫn nằm lại trên trang giấy, như một hóa thạch.", [
    W('knight', 960, 400, 'trong knight', size=200, hl_at='có đọc âm k'),
    X(560, 290, 150, 230, 'âm k câm đi'),
    S('HÓA THẠCH', 1350, 700, 'như một hóa thạch', rot=-10, size=80),
], src='Nguồn: Wiktionary "knight"')

board('parch', "Đó là manh mối thứ hai: tiếng Anh viết một đằng đọc một nẻo, không phải vì nó vô lý, mà vì chữ viết đã đứng yên trong khi giọng nói tiếp tục thay đổi.", [
    H('MANH MỐI #2', 960, 260, 700, 'manh mối thứ hai', size=80, rot=1),
    N('chữ viết đứng yên · giọng nói thay đổi', 960, 560, 'chữ viết đã đứng yên', w=860, rot=-2, size=50),
])

# ---------- CHƯƠNG 5 ----------
chapter(5, 'trans', "Chương năm. Shakespeare, và một cuốn Kinh Thánh.", 'Shakespeare và một cuốn Kinh Thánh', '1600')
board('trans', "Cuối thế kỷ mười sáu, ở London, có một nhà soạn kịch tên là William Shakespeare. Năm một nghìn sáu trăm hai mươi ba, bảy năm sau khi ông mất, bạn bè ông in tập kịch đầu tiên, gọi là First Folio.", [
    C('W. SHAKESPEARE', 'Nhà soạn kịch\n1564 – 1616', 450, 450, 'William Shakespeare', photo='chandos', rot=-2),
    P('globe', 1000, 400, 400, 'ở London', rot=2, cap='London, nhà hát Globe'),
    P('folio', 1500, 470, 420, 'First Folio', rot=-3, cap='First Folio, 1623'),
    S('1623', 1000, 790, 'Năm một nghìn sáu', rot=-8, size=90),
], src='Ảnh: chân dung Chandos; First Folio 1623, phạm vi công cộng')

board('trans', "Kịch của ông đã để lại cho tiếng Anh nhiều cách nói vẫn dùng đến ngày nay. Ví dụ, break the ice, phá vỡ sự im lặng ban đầu, xuất hiện trong vở The Taming of the Shrew.", [
    W('break the ice', 960, 380, 'break the ice', vi='phá vỡ sự im lặng ban đầu', size=110, rot=-1),
    L('The Taming of the Shrew', 960, 700, 'The Taming', size=44, kind='red'),
], src='Nguồn: Shakespeare, The Taming of the Shrew, Hồi 1 Cảnh 2')

board('trans', "Nhưng có một câu bạn hay nghe: Shakespeare đã phát minh ra một nghìn bảy trăm từ. Thực ra, nhiều từ trong số đó chỉ là lần ghi chép sớm nhất mà ta còn tìm thấy. Rất có thể người ta đã nói chúng từ trước, chỉ là không ai viết lại.", [
    H('"Shakespeare phát minh 1.700 từ"', 960, 260, 1300, 'Shakespeare đã phát minh', size=70),
    S('HUYỀN THOẠI?', 1300, 520, 'Thực ra', rot=-12, size=96),
    N('chỉ là lần ghi chép sớm nhất còn lại', 700, 620, 'lần ghi chép sớm nhất', w=620, rot=-3),
], src='Nguồn: Wikipedia "Influence of William Shakespeare"')

board('trans', "Năm một nghìn sáu trăm mười một, Kinh Thánh bản King James ra đời. Nó được đọc trong các nhà thờ khắp nước Anh, suốt nhiều thế hệ, và giúp định hình một thứ tiếng Anh chung cho cả quốc gia.", [
    P('kjv', 700, 470, 520, 'Kinh Thánh bản King James', rot=-2, cap='King James Bible, 1611'),
    S('1611', 1300, 260, 'Năm một nghìn sáu trăm mười một', rot=-6, size=90),
    N('một thứ tiếng Anh chung', 1350, 600, 'một thứ tiếng Anh chung', w=520, rot=2),
], src='Ảnh: trang bìa King James Bible 1611, phạm vi công cộng')

board('trans', "Hơn một trăm năm sau, năm một nghìn bảy trăm năm mươi lăm, Samuel Johnson xuất bản cuốn từ điển tiếng Anh nổi tiếng của ông. Cách viết của hàng chục nghìn từ được ghi lại một cách hệ thống, và chính tả tiếng Anh càng thêm cố định.", [
    C('SAMUEL JOHNSON', 'Tác giả từ điển\n1709 – 1784', 480, 450, 'Samuel Johnson', photo='johnson', rot=-2),
    S('1755', 1250, 240, 'năm một nghìn bảy trăm năm mươi lăm', rot=-6, size=90),
    H('A DICTIONARY OF THE ENGLISH LANGUAGE', 1280, 500, 880, 'cuốn từ điển', size=46),
    N('chính tả càng thêm cố định', 1300, 740, 'càng thêm cố định', w=560, rot=2),
], src='Nguồn: Wikipedia "A Dictionary of the English Language"')

board('news', "Tiếng Anh lúc này đã sẵn sàng. Nhưng nó vẫn chỉ là tiếng nói của vài triệu người trên một hòn đảo. Điều gì đã đưa nó ra cả thế giới?", [
    L('vài triệu người · một hòn đảo', 960, 330, 'vài triệu người', size=50),
    H('ĐIỀU GÌ ĐƯA NÓ RA THẾ GIỚI?', 960, 560, 1400, 'Điều gì', size=86),
])

# ---------- CHƯƠNG 6 ----------
chapter(6, 'news', "Chương sáu. Đế quốc mặt trời không bao giờ lặn.", 'Đế quốc "mặt trời không bao giờ lặn"', '1600–1920')
board('news', "Từ thế kỷ mười bảy, những con tàu Anh vượt đại dương. Các công ty thương mại, rồi các thuộc địa, lần lượt được lập ra ở Bắc Mỹ, Ấn Độ, châu Phi và châu Đại Dương.", [
    P('tea', 640, 450, 640, 'những con tàu', rot=-2, cap='Hộp đựng trà · hàng buôn đường biển'),
    H('TÀU BUÔN · THUỘC ĐỊA', 640, 160, 700, 'Các công ty thương mại', size=50),
    L('Bắc Mỹ', 1350, 260, 'Bắc Mỹ', size=48, kind='red'),
    L('Ấn Độ', 1550, 400, 'Ấn Độ', size=48, kind='red'),
    L('châu Phi', 1330, 540, 'châu Phi', size=48, kind='red'),
    L('châu Đại Dương', 1530, 680, 'châu Đại Dương', size=48, kind='red'),
], src='Ảnh: Tea Chest, The Metropolitan Museum of Art, CC0')

board('news', "Đến năm một nghìn chín trăm hai mươi, Đế quốc Anh trải rộng trên khoảng một phần tư diện tích đất liền của Trái Đất. Người ta gọi nó là đế quốc mà mặt trời không bao giờ lặn.", [
    P('empire_map', 760, 470, 980, 'Đế quốc Anh', rot=-1, fix='pin'),
    S('~24% ĐẤT LIỀN', 1530, 300, 'một phần tư', rot=-8, size=60),
    N('"mặt trời không bao giờ lặn"', 1500, 650, 'mặt trời không bao giờ lặn', w=520, rot=3),
], src='Nguồn: Wikipedia "British Empire" (35,5 triệu km² năm 1920)')

board('news', "Phải nói thẳng: tiếng Anh lan rộng như vậy là gắn liền với thuộc địa hóa, với việc áp đặt quyền cai trị lên nhiều dân tộc khác. Đó là một phần lịch sử không thể bỏ qua.", [
    H('PHẢI NÓI THẲNG', 960, 300, 800, 'Phải nói thẳng', size=80),
    N('lan rộng = gắn liền với thuộc địa hóa', 960, 560, 'thuộc địa hóa', w=820, rot=-2, size=50),
    S('KHÔNG BỎ QUA', 1450, 780, 'không thể bỏ qua', rot=-6, size=54),
])

board('news', "Trên những tuyến đường ấy, tiếng Anh không chỉ cho đi, mà còn nhận về. Shampoo đến từ tiếng Hindi, nghĩa gốc là xoa bóp. Pajamas đến từ tiếng Ba Tư qua tiếng Hindi và Urdu, nghĩa là đồ mặc cho chân. Còn ketchup, nhiều khả năng bắt nguồn từ một loại nước mắm ở miền nam Trung Quốc.", [
    W('shampoo', 520, 260, 'Shampoo', vi='Hindi · xoa bóp', rot=-2),
    W('pajamas', 620, 500, 'Pajamas', vi='Ba Tư → Hindi/Urdu · đồ mặc cho chân', rot=2),
    W('ketchup', 560, 740, 'ketchup', vi='nước mắm (Phúc Kiến)?', rot=-2),
    S('CHƯA CHẮC CHẮN', 1300, 760, 'nhiều khả năng', rot=-8, size=48),
], src='Nguồn: Wiktionary "shampoo", "pajamas", "ketchup"')

board('news', "Cuối thế kỷ mười chín, các tuyến cáp điện báo dưới đáy biển nối liền đế quốc. Tin tức, mệnh lệnh và giao dịch chạy khắp thế giới, và rất nhiều trong số đó được viết bằng tiếng Anh.", [
    P('cable_map', 800, 470, 1000, 'các tuyến cáp', rot=1, fix='pin'),
    L('TIN TỨC · MỆNH LỆNH · GIAO DỊCH', 1500, 760, 'Tin tức', size=34, kind='red'),
], src='Ảnh: bản đồ cáp Eastern Telegraph (1901), phạm vi công cộng')

# ---------- CHƯƠNG 7 ----------
chapter(7, 'news', "Chương bảy. Từ nước Mỹ đến Internet.", 'Từ nước Mỹ đến Internet', '1900–nay')
board('news', "Nhưng đế quốc nào rồi cũng suy yếu. Sang thế kỷ hai mươi, người kế tục ngọn đuốc tiếng Anh là một thuộc địa cũ: nước Mỹ.", [
    H('ĐẾ QUỐC SUY YẾU', 600, 260, 760, 'suy yếu', size=64),
    N('người kế tục: một thuộc địa cũ', 1350, 450, 'người kế tục', w=600, rot=-3),
    S('NƯỚC MỸ', 960, 680, 'nước Mỹ', rot=-8, size=120),
])

board('news', "Nước Mỹ trở thành nền kinh tế lớn nhất thế giới. Phát minh của họ, từ điện thoại đến máy bay phản lực, phim ảnh và âm nhạc của họ, đi khắp nơi, và mang theo tiếng Anh.", [
    L('NỀN KINH TẾ LỚN NHẤT', 960, 170, 'nền kinh tế', size=50, kind='red'),
    P('telephone', 480, 500, 440, 'điện thoại', rot=-3, cap='A. G. Bell, nhà phát minh điện thoại'),
    P('plane', 1100, 480, 640, 'máy bay phản lực', rot=2, cap='Máy bay phản lực chở khách'),
    L('phim ảnh · âm nhạc', 1580, 720, 'phim ảnh', size=44),
])

board('news', "Năm một nghìn chín trăm sáu mươi chín, hai sự kiện xảy ra cách nhau vài tháng. Tháng bảy, con người đặt chân lên Mặt Trăng, và câu nói đầu tiên ở đó là tiếng Anh. Tháng mười, mạng ARPANET gửi đi thông điệp đầu tiên, tiền thân của Internet ngày nay.", [
    S('1969', 960, 170, 'Năm một nghìn chín trăm', rot=-4, size=90),
    P('apollo', 560, 520, 600, 'Tháng bảy', rot=-2, cap='Apollo 11, tháng 7/1969 · NASA'),
    P('arpanet', 1360, 520, 640, 'mạng ARPANET', rot=2, cap='ARPANET'),
    W('"That\'s one small step…"', 560, 830, 'là tiếng Anh', size=44, rot=-2),
], src='Nguồn: Wikipedia "Apollo 11", "ARPANET" · Ảnh: NASA (phạm vi công cộng)')

board('news', "Khi khoa học, hàng không và Internet cần một thứ tiếng chung, họ chọn thứ tiếng đã có sẵn nhiều người dùng nhất. Ngày nay, tiếng Anh là ngôn ngữ làm việc của Liên Hợp Quốc, là ngôn ngữ của hàng không quốc tế, và có hơn một tỷ người dùng nó như ngôn ngữ thứ hai.", [
    P('un', 600, 380, 640, 'Liên Hợp Quốc', rot=-2, cap='Liên Hợp Quốc'),
    L('khoa học · hàng không · Internet', 1350, 220, 'Khi khoa học', size=40),
    L('ngôn ngữ của hàng không quốc tế', 1350, 420, 'hàng không quốc tế', size=40, kind='red'),
    {'k': 'stat', 'text': '> 1 tỷ', 'sub': 'người dùng tiếng Anh như ngôn ngữ thứ hai', 'x': 1350, 'y': 650, 'at': 'hơn một tỷ'},
], src='Nguồn: Ethnologue (2021): ~1,077 tỷ người dùng L2; Wikipedia "English language"')

board('news', "Một ví dụ rõ ràng là bầu trời. Từ năm hai nghìn không trăm lẻ tám, Tổ chức Hàng không Dân dụng Quốc tế yêu cầu phi công và kiểm soát viên không lưu trên các chuyến bay quốc tế phải đạt một trình độ tiếng Anh tối thiểu. Một phi công Việt Nam nói chuyện với đài kiểm soát ở Nhật Bản, họ dùng tiếng Anh.", [
    P('plane', 620, 430, 700, 'bầu trời', rot=-2),
    S('ICAO · 2008', 1400, 250, 'Từ năm hai nghìn', rot=-6, size=70),
    L('phi công + kiểm soát viên không lưu', 1350, 460, 'phi công và kiểm soát viên', size=36),
    L('trình độ tiếng Anh tối thiểu', 1350, 560, 'trình độ tiếng Anh tối thiểu', size=40, kind='red'),
    N('Việt Nam ↔ Nhật Bản = tiếng Anh', 1100, 780, 'họ dùng tiếng Anh', w=640, rot=-2),
], src='Nguồn: Wikipedia "Aviation English" (tiêu chuẩn ICAO 2008)')

# ---------- CHƯƠNG 8 ----------
chapter(8, 'news', "Chương tám. Hồ sơ khép lại.", 'Hồ sơ khép lại', '2026')
board('news', "Vậy, hãy quay lại câu hỏi ban đầu. Tiếng Anh có thành ngôn ngữ quốc tế vì nó dễ không? Câu trả lời là không. Chính tả của nó đầy ngoại lệ. Phát âm của nó khó đoán. Từ vựng của nó là một tấm thảm chắp vá của hàng chục thứ tiếng.", [
    H('VÌ NÓ DỄ?', 960, 230, 700, 'vì nó dễ không', size=100),
    S('KHÔNG', 1350, 330, 'Câu trả lời là không', rot=-12, size=100),
    L('chính tả đầy ngoại lệ', 520, 560, 'Chính tả', size=40),
    L('phát âm khó đoán', 960, 650, 'Phát âm', size=40),
    L('từ vựng chắp vá', 1400, 560, 'Từ vựng của nó', size=40),
])

board('news', "Nhà ngôn ngữ học David Crystal cho rằng một ngôn ngữ trở thành ngôn ngữ quốc tế chủ yếu vì một lý do: quyền lực của những người nói nó. Quyền lực chính trị, quân sự, rồi kinh tế, khoa học và văn hóa.", [
    C('DAVID CRYSTAL', 'Nhà ngôn ngữ học\nEnglish as a Global Language', 430, 430, 'David Crystal', photo=None, rot=-2),
    H('QUYỀN LỰC', 1250, 260, 600, 'quyền lực của những', size=96),
    L('chính trị', 1000, 480, 'chính trị', size=40, kind='red'), L('quân sự', 1300, 530, 'quân sự', size=40, kind='red'),
    L('kinh tế', 1580, 480, 'kinh tế', size=40, kind='red'), L('khoa học', 1100, 700, 'khoa học và', size=40, kind='red'),
    L('văn hóa', 1450, 720, 'văn hóa', size=40, kind='red'),
], src='Nguồn: David Crystal, English as a Global Language (Cambridge University Press, 2003)')

board('news', "Đế quốc Anh đưa tiếng Anh ra khắp thế giới. Nước Mỹ giữ cho nó ở lại. Và Internet làm cho nó có mặt ở khắp nơi, trong túi của mỗi chúng ta.", [
    P('beowulf', 300, 300, 260, 'Đế quốc Anh', rot=-4, fix='pin'),
    P('bayeux_comet', 700, 260, 330, 'Đế quốc Anh', rot=3, fix='pin'),
    P('caxton', 1150, 300, 300, 'đưa tiếng Anh', rot=-2, fix='pin'),
    P('empire_map', 1600, 300, 360, 'ra khắp thế giới', rot=3, fix='pin'),
    P('un', 600, 680, 300, 'Nước Mỹ', rot=-3, fix='pin'),
    P('apollo', 1100, 680, 300, 'giữ cho nó', rot=2, fix='pin'),
    P('arpanet', 1550, 680, 320, 'Internet', rot=-2, fix='pin'),
    R([300, 300], [700, 260], 'Nước Mỹ'), R([700, 260], [1150, 300], 'Nước Mỹ'), R([1150, 300], [1600, 300], 'giữ cho nó'),
    R([1600, 300], [600, 680], 'giữ cho nó'), R([600, 680], [1100, 680], 'Internet'), R([1100, 680], [1550, 680], 'có mặt ở khắp nơi'),
])

board('news', "Và có một điều thú vị: ngày nay, người bản ngữ chỉ là thiểu số trong số người dùng tiếng Anh. Tiếng Anh không còn là của riêng nước Anh hay nước Mỹ. Nó thuộc về tất cả những ai đang dùng nó, kể cả bạn.", [
    {'k': 'bars', 'x': 760, 'y': 500, 'w': 760, 'h': 430, 'at': 'người bản ngữ chỉ là thiểu số', 'bars': [
        {'label': 'Bản ngữ', 'value': 380, 'text': '~380 triệu', 'at': 'người bản ngữ'},
        {'label': 'Ngôn ngữ thứ hai', 'value': 1077, 'text': '~1,08 tỷ', 'at': 'thiểu số'}]},
    N('không còn là của riêng ai', 1480, 360, 'không còn là của riêng', w=480, rot=3),
    S('KỂ CẢ BẠN', 1480, 660, 'kể cả bạn', rot=-8, size=76),
], src='Nguồn: Ethnologue (2021)')

board('news', "Vì thế, nếu bạn thấy tiếng Anh khó, lỗi không nằm ở bạn. Mỗi chữ k câm, mỗi cặp cow và beef, là một dấu vết của lịch sử. Khi hiểu được dấu vết ấy, bạn sẽ nhớ từ lâu hơn. Nếu thấy hồ sơ này thú vị, hãy đăng ký kênh Tiếng Anh Không Khó.", [
    N('lỗi không nằm ở bạn', 960, 220, 'lỗi không nằm', w=600, rot=-2, size=56),
    W('knight', 560, 470, 'chữ k câm', size=90, rot=-2),
    W('cow · beef', 1340, 470, 'cow và beef', size=90, rot=2),
    S('DẤU VẾT LỊCH SỬ', 960, 680, 'dấu vết của lịch sử', rot=-5, size=66),
    L('Đăng ký kênh Tiếng Anh Không Khó', 960, 840, 'hãy đăng ký', size=40, kind='red'),
])

scenes.append({'t': 'end', 'bg': 'news', 'vo': "Học Tiếng Anh Không Khó, Chỉ Cần Hiểu Nó Từ Đâu Đến.",
               'line1': 'Học Tiếng Anh Không Khó,', 'line2': 'Chỉ Cần Hiểu Nó Từ Đâu Đến', 'pause_before': 1.4})

doc = {'music_prompt': 'Minimal investigative documentary underscore, soft felt piano, gentle muted pizzicato strings, subtle ticking pulse, curious and mysterious, 85 BPM, no vocals, quiet, suitable under narration', 'id': '2026-12-12', 'series': 'Tiếng Anh Không Khó', 'opening': 'Mở đầu: nghịch lý 380 triệu và 1,46 tỷ',
       'music': {
           'modern': 'Minimal investigative documentary underscore, soft felt piano, gentle muted pizzicato strings, subtle ticking pulse, curious and mysterious, 85 BPM, no vocals, quiet, suitable under narration',
           'medieval': 'Quiet medieval documentary underscore, solo lute and soft recorder over low drone strings, mysterious and curious, slow tempo, no vocals, no percussion hits, suitable under narration',
           'empire': 'Quiet documentary underscore with soft distant brass, warm strings and piano, stately and reflective, 80 BPM, no vocals, not triumphant, suitable under narration',
       },
       'thumb': {'left': 'beowulf', 'text': 'TỪ ĐÂY… ĐẾN ĐÂY?', 'stamp': '1.500 NĂM'},
       'scenes': scenes}
for s in scenes:  # kiểm tra anchor
    def chk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if (k == 'at' or k.endswith('_at')) and isinstance(v, str): assert v in s['vo'], (v, s['vo'][:60])
                else: chk(v)
        elif isinstance(o, list): [chk(x) for x in o]
    chk(s)
json.dump(doc, open('doc_script.json', 'w'), ensure_ascii=False, indent=1)
vo = ' '.join(s['vo'] for s in scenes)
print('scenes', len(scenes), 'chars', len(vo), 'words', len(vo.split()))
