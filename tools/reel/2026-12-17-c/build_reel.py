"""Reel 2026-12-14: Các loại thịt trong tiếng Anh (Vox cắt dán giấy, khổ dọc). python3 build_reel.py -> reel_script.json"""
import json
def P(src,x,y,w,at,rot=0,cap=None,fix='tape'):
    d={'k':'photo','src':src,'x':x,'y':y,'w':w,'at':at,'rot':rot,'fix':fix}
    if cap: d['cap']=cap
    return d
def L(text,x,y,at,rot=0,size=40,kind='type'): return {'k':'label','text':text,'x':x,'y':y,'at':at,'rot':rot,'size':size,'kind':kind}
def W(en,x,y,at,vi=None,size=96,rot=0):
    d={'k':'word','en':en,'x':x,'y':y,'at':at,'size':size,'rot':rot}
    if vi: d['vi']=vi
    return d
def S(text,x,y,at,rot=-8,size=70): return {'k':'stamp','text':text,'x':x,'y':y,'at':at,'rot':rot,'size':size}
def R(a,b,at): return {'k':'string','a':a,'b':b,'at':at}
def N(text,x,y,at,w=520,rot=3,size=44): return {'k':'note','text':text,'x':x,'y':y,'at':at,'w':w,'rot':rot,'size':size}
def Hd(text,x,y,w,at,size=70,rot=0): return {'k':'headline','text':text,'x':x,'y':y,'w':w,'at':at,'size':size,'rot':rot}
def X(x,y,w,h,at): return {'k':'cross','x':x,'y':y,'w':w,'h':h,'at':at}
scenes=[]
def board(bg,vo,items,src=None,tr=None):
    d={'t':'board','bg':bg,'vo':vo,'items':items}
    if src: d['src']=src
    if tr: d['tr']=tr
    scenes.append(d)
def ST(text,sub,x,y,at): return {'k':'stat','text':text,'sub':sub,'x':x,'y':y,'at':at}

board('news',"Vì sao tiếng Anh là ngôn ngữ quốc tế? Bạn nghĩ là vì tiếng Anh dễ học? Sai rồi nha!",[
  Hd('VÌ SAO TIẾNG ANH LÀ NGÔN NGỮ QUỐC TẾ?',540,330,940,'Vì sao',size=70,rot=-1),
  P('globe_earth',540,860,560,'ngôn ngữ quốc tế',rot=2,cap='Trái Đất · ảnh NASA'),
  N('Vì tiếng Anh dễ học?',540,1250,'Bạn nghĩ',w=720,rot=-2,size=46),
  X(540,1250,560,110,'Sai rồi'),
  S('SAI RỒI!',800,1040,'Sai rồi',size=84,rot=-10),
],src='Ảnh: NASA "The Blue Marble" (AS17-148-22727), public domain')

board('parch',"Chỉ khoảng ba trăm tám mươi triệu người sinh ra đã nói tiếng Anh. Nhưng tổng số người dùng lên tới khoảng một tỷ bốn trăm năm mươi bảy triệu.",[
  {'k':'bars','x':540,'y':800,'w':720,'h':620,'at':0.2,'bars':[
    {'label':'Bản ngữ','text':'380 triệu','value':380,'at':'ba trăm tám mươi'},
    {'label':'Tổng người dùng','text':'1,457 tỷ','value':1457,'at':'một tỷ bốn trăm'}]},
  S('NĂM 2021',270,330,'Chỉ khoảng',size=64,rot=8),
],src='Nguồn: Ethnologue (2021), dẫn qua Wikipedia "English language"',tr='swing')

board('news',"Nghĩa là cứ bốn người dùng tiếng Anh, chỉ có khoảng một người là người bản ngữ.",[
  Hd('CỨ 4 NGƯỜI DÙNG TIẾNG ANH',540,300,900,'cứ bốn người',size=64,rot=1),
  ST('≈ 1 / 4','là người bản ngữ',540,780,'chỉ có khoảng một'),
  L('còn lại: người học và dùng như ngôn ngữ thứ hai',540,1130,'người bản ngữ',size=38,kind='red',rot=-1),
],src='Tính từ số liệu Ethnologue (2021): 380 triệu / 1,457 tỷ ≈ 26%',tr='drop')

board('parch',"Tiếng Anh còn là ngôn ngữ chính thức của năm mươi bảy quốc gia, và của Liên Hợp Quốc.",[
  ST('57','quốc gia dùng tiếng Anh làm ngôn ngữ chính thức',540,520,'năm mươi bảy'),
  W('Liên Hợp Quốc',540,1000,'Liên Hợp Quốc',vi='ngôn ngữ chính thức',size=78,rot=-2),
  S('ĐÃ KIỂM CHỨNG',540,1230,'ngôn ngữ chính thức',size=56,rot=-5),
],src='Nguồn: Wikipedia "English language" (57 quốc gia có chủ quyền)',tr='slide')

board('parch',"Nhưng hòn đảo nhỏ ở rìa châu Âu ấy đã làm được nhờ một hồ sơ dài một nghìn năm trăm năm: xâm lăng, dịch bệnh, máy in, đế quốc và Internet.",[
  Hd('HỒ SƠ 1.500 NĂM',540,260,760,'hồ sơ dài',size=76,rot=-1),
  P('beowulf',300,720,440,'hòn đảo nhỏ',rot=-3,cap='Beowulf · chữ Anh cổ'),
  L('xâm lăng',770,560,'xâm lăng',size=44,rot=2),
  L('dịch bệnh',770,660,'dịch bệnh',size=44,rot=-2),
  L('máy in',770,760,'máy in',size=44,rot=2),
  L('đế quốc',770,860,'đế quốc',size=44,rot=-2),
  P('arpanet',330,1140,420,'Internet',rot=3,cap='ARPANET · 1977'),
  R([300,720],[330,1140],'Internet'),
],src='Ảnh: Beowulf (Cotton MS Vitellius A XV), bản đồ ARPANET 1977, public domain · Wikimedia Commons',tr='swing')

board('news',"Nhà ngôn ngữ học David Crystal giải thích: một ngôn ngữ thành quốc tế chủ yếu nhờ quyền lực của người nói nó, không phải vì dễ.",[
  L('David Crystal · nhà ngôn ngữ học',540,260,'David Crystal',size=44,rot=-1),
  Hd('QUYỀN LỰC',540,620,820,'quyền lực',size=120,rot=1),
  W('độ dễ',540,1000,'không phải vì dễ',vi='không phải lý do chính',size=110,rot=-2),
  X(540,1000,420,140,'không phải vì dễ'),
],src='Diễn giải ý của D. Crystal, "English as a Global Language" (2003)',tr='drop')

board('parch',"Đố bạn: shirt hay skirt là từ gốc Bắc Âu của người Viking? Ba, hai, một. Bình luận đáp án nha!",[
  Hd('ĐỐ BẠN',540,260,620,'Đố bạn',size=84,rot=-1),
  W('shirt',290,620,'shirt',vi='A',size=104,rot=-2),
  W('skirt',790,620,'skirt',vi='B',size=104,rot=2),
  L('gốc Bắc Âu của người Viking?',540,900,'gốc Bắc Âu',size=46,kind='red',rot=-1),
  S('3',290,1080,'Ba,',size=140,rot=-6),
  S('2',540,1080,'hai,',size=140,rot=5),
  S('1',790,1080,'một.',size=140,rot=-4),
  L('💬 Bình luận đáp án!',540,1250,'Bình luận',size=48,kind='red',rot=1),
],tr='slide')

board('news',"Câu chuyện đầy đủ, Lịch sử tiếng Anh, đã có trên kênh Tiếng Anh Không Khó.",[
  Hd('LỊCH SỬ TIẾNG ANH',540,330,900,'Lịch sử tiếng Anh',size=96,rot=-1),
  P('beowulf',540,830,620,'đã có',rot=1,cap='Video đầy đủ · gần 12 phút'),
  L('▶ trên kênh Tiếng Anh Không Khó',540,1230,'Tiếng Anh Không Khó',size=46,kind='red',rot=-1),
],tr='swing')

scenes.append({'t':'end','bg':'news','vo':"Học Tiếng Anh Không Khó, Chỉ Cần Nhớ: Quyền Lực, Không Phải Độ Dễ.",'pause_before':0.8,
  'lines':[{'text':'Học Tiếng Anh','y':330,'size':96,'at':0.2},{'text':'Không Khó,','y':460,'size':96,'at':0.5},
           {'text':'Chỉ Cần Nhớ:','y':650,'size':110,'at':1.3,'hl':1},
           {'text':'Quyền Lực,','y':860,'size':100,'at':2.2},{'text':'Không Phải Độ Dễ','y':1000,'size':92,'at':3.2,'hl':1}],
  'stamp':{'text':'HỒ SƠ ĐÃ ĐÓNG','x':640,'y':1200,'at':4.4}})

doc={'id':'2026-12-17-c','music_prompt':'Minimal investigative documentary music, pizzicato strings and soft piano, light ticking clock percussion, curious and slightly mysterious, 100 BPM, no vocals, quiet background suitable under narration','scenes':scenes}
for s in scenes:
    def chk(o):
        if isinstance(o,dict):
            for k,v in o.items():
                if k=='at' and isinstance(v,str): assert v in s['vo'],(v,s['vo'][:50])
                else: chk(v)
        elif isinstance(o,list): [chk(x) for x in o]
    chk(s)
json.dump(doc,open('reel_script.json','w'),ensure_ascii=False,indent=1)
vo=' '.join(s['vo'] for s in scenes);print('scenes',len(scenes),'chars',len(vo),'~sec',round(len(vo)/16.8,1))
