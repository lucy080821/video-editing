"""SEO 3 nền tảng cho video 2026-12-24. python3 build_seo.py -> out/seo_3_nen_tang.txt"""
import json
ch = open('out/chapters.txt', encoding='utf-8').read().strip()
cr = json.load(open('assets/credits.json'))
LINK = {'chronicle': 'Biên niên sử Peterborough (trang đầu)', 'sinterklaas': 'St. Nikolaas bij een Snoeper', 'aurelian': 'Đồng aureus của Aurelian', 'bible': 'Gutenberg Bible Leaf',
        'tree1848': 'Winslow Homer, Christmas Tree (1858)', 'nicholas': 'Saint Nicholas of Myra', 'nast': 'Thomas Nast, Santa Claus in Camp (1863)', 'cole_card': 'Thiệp Giáng sinh Louis Prang (1881)',
        'dickens': 'Charles Dickens (1867)', 'cromwell': 'Oliver Cromwell'}
imgs = '\n'.join(f"- {LINK[k]}: {v['license']}. {v['page']}" for k, v in cr.items() if k in LINK)
T = 'Nguồn gốc Giáng sinh: Christmas, Xmas, Noel nghĩa là gì? (Học tiếng Anh qua lễ Giáng sinh)'
GREET = 'Giáng sinh an lành! Chúc bạn và gia đình một đêm Giáng sinh bình yên, ấm áp.'
END = 'Học Tiếng Anh Không Khó, Chỉ Cần Nhớ Christ Cộng Mass.'
yt = f"""{GREET}

Nguồn gốc Giáng sinh có thể làm bạn bất ngờ: chữ t trong Christmas không đọc, chữ X trong Xmas là chữ cái Hy Lạp, và ông già Noel từ một vị giám mục có thật.

Trong video này, bạn sẽ biết Christmas, Xmas và Noel nghĩa là gì và từ đâu ra.

Bạn cũng biết vì sao Giáng sinh rơi vào ngày 25/12, với hai giả thuyết mà các sử gia còn tranh luận.

Video kể về Thánh Nicholas, Sinterklaas, Santa Claus, và vì sao bộ đồ đỏ không phải do một hãng nước ngọt nghĩ ra.

Bạn còn thấy Giáng sinh từng bị cấm ở Anh và ở Massachusetts, rồi trở lại thời Victoria với thiệp và cây thông.

Phần thưởng cuối video có 10 từ vựng Giáng sinh kèm phiên âm, các thành ngữ như Scrooge và white Christmas, cùng cách viết thiệp bằng tiếng Anh.

Chữ t trong Christmas là chữ câm, phiên âm là /ˈkrɪs.məs/.

Hãy bình luận đáp án: Merry Christmas hay Happy Christmas, bạn hay dùng câu nào?

Đăng ký kênh Tiếng Anh Không Khó để học thêm mỗi ngày.

MỤC LỤC:
{ch}

NGUỒN THAM KHẢO:
- National Geographic: How Christmas has evolved over centuries.
- Etymonline: Christmas, Xmas, Yule, Christmas tree, eve, merry, carol.
- Wiktionary: noel, Giáng sinh.
- Wikipedia: Chronograph of 354, Sol Invictus, Christmas.
- Christianity Today: Why December 25?
- PBS NewsHour: From St. Nick to Santa to Kris Kringle.
- Coca-Cola Company: The definitive history of Santa Claus.
- History.com: When Massachusetts banned Christmas.
- V&A: The first Christmas card.
- Cambridge Dictionary (phiên âm các từ vựng).

ẢNH TƯ LIỆU (phạm vi công cộng hoặc CC0):
{imgs}

{END}

🌐 Website học tiếng Anh Lucy Tutor: https://lucytutor.online
"""
tags = 'nguồn gốc giáng sinh, nguồn gốc lễ giáng sinh, christmas nghĩa là gì, xmas là gì, noel nghĩa là gì, merry christmas nghĩa là gì, từ vựng giáng sinh, từ vựng tiếng anh về giáng sinh, lời chúc giáng sinh bằng tiếng anh, cách viết thiệp giáng sinh tiếng anh, ông già noel, tại sao giáng sinh 25/12, học tiếng anh qua lễ giáng sinh, tiếng anh không khó'
tk = f"""{GREET}

Chữ t trong Christmas không đọc! Phiên âm là /ˈkrɪs.məs/.

Xmas không phải viết tắt thiếu tôn trọng: chữ X là chữ cái Hy Lạp, đầu của Christos.

Vì sao Giáng sinh là 25/12? Có hai giả thuyết, và các sử gia vẫn đang tranh luận.

Bộ đồ đỏ của ông già Noel không phải do một hãng nước ngọt nghĩ ra.

Xem bản đầy đủ trên kênh Tiếng Anh Không Khó.

Merry Christmas hay Happy Christmas, bạn hay dùng câu nào? Bình luận nhé!

{END}

#giangsinh #christmas #xmas #noel #tienganh #hoctienganh #tienganhkhongkho #tuvungtienganh #merrychristmas
"""
fb = f"""{GREET}

Bạn có từng nhắn Merry Xmas rồi chợt lo chữ X ấy không đúng?

Thật ra X là chữ chi trong tiếng Hy Lạp, chữ cái đầu của Christos, và cách viết tắt này đã có từ thế kỷ 16.

Còn chữ t trong Christmas là chữ câm: /ˈkrɪs.məs/.

Video đầy đủ trên kênh Tiếng Anh Không Khó kể về nguồn gốc Giáng sinh qua 6 chặng: cái tên, ngày 25/12, ông già Noel, lệnh cấm Giáng sinh, thời Victoria và phần thưởng từ vựng.

Bạn đã biết Giáng sinh từng bị cấm ở Anh và Massachusetts chưa? Hãy kể ở phần bình luận nhé!

{END}

#giangsinh #christmas #xmas #noel #tienganh #hoctienganh #tienganhkhongkho #merrychristmas
"""
open('out/seo_3_nen_tang.txt', 'w', encoding='utf-8').write(f"=== YOUTUBE · TIÊU ĐỀ ===\n\n{T}\n\n=== YOUTUBE · MÔ TẢ ===\n\n{yt}\n=== YOUTUBE · TAGS ===\n\n{tags}\n\n=== TIKTOK · CAPTION ===\n\n{tk}\n=== FACEBOOK · CAPTION ===\n\n{fb}")
import re
y = open('out/seo_3_nen_tang.txt', encoding='utf-8').read()
a, b = y.split('=== TIKTOK'), None
assert not re.search(r'tiktok|facebook', y.split('=== YOUTUBE · TAGS')[0], re.I)
print('ok', len(y))
