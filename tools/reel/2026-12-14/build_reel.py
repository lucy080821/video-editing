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
def board(bg,vo,items,src=None): scenes.append({'t':'board','bg':bg,'vo':vo,'items':items,**({'src':src} if src else {})})

board('news',"Các loại thịt trong tiếng Anh: con bò là cow, vậy sao thịt bò lại là beef? Gọi món cow meat là lộ ngay đấy!",[
  Hd('CÁC LOẠI THỊT TRONG TIẾNG ANH',540,250,900,'Các loại thịt',size=64,rot=-1),
  P('cow',540,640,640,'con bò là cow',rot=-2,cap='cow · con bò'),
  W('beef',540,1000,'là beef',vi='thịt bò',size=120,rot=2),
  L('"cow meat"',540,1220,'Gọi món',size=54,kind='red',rot=-2),
  X(540,1220,380,110,'lộ ngay'),
],src='Nguồn: Wiktionary "beef", "cow"')

board('parch',"Con heo là pig, nhưng thịt heo trên bàn ăn là pork.",[
  P('pigs',540,560,620,'Con heo',rot=2,cap='Chăn heo · tranh thế kỷ 15'),
  W('pig',260,1080,'là pig',vi='con heo',rot=-3),
  W('pork',800,1080,'là pork',vi='thịt heo',rot=3),
  R([350,1080],[690,1080],'là pork'),
],src='Ảnh: Très Riches Heures (tháng 11), public domain · Wiktionary "pork"')

board('parch',"Con cừu là sheep, còn thịt cừu là mutton.",[
  P('sheep',540,560,700,'Con cừu',rot=-2,cap='sheep · con cừu'),
  W('sheep',270,1000,'là sheep',vi='con cừu',rot=-2),
  W('mutton',790,1000,'là mutton',vi='thịt cừu',rot=2),
  R([400,1000],[640,1000],'là mutton'),
],src='Nguồn: Wiktionary "mutton"')

board('parch',"Hai món sang hơn: con bê là calf, thịt bê là veal. Con hươu là deer, thịt hươu là venison.",[
  P('calf',290,470,460,'con bê',rot=-3,cap='calf · con bê'),
  W('veal',790,470,'là veal',vi='thịt bê',rot=3),
  R([290,470],[700,470],'là veal'),
  P('deer',290,960,460,'Con hươu',rot=2,cap='deer · con hươu'),
  W('venison',770,960,'là venison',vi='thịt hươu',size=84,rot=-2),
  R([290,960],[640,960],'là venison'),
],src='Nguồn: Wiktionary "veal", "venison"')

board('parch',"Vì sao một con vật lại có hai tên? Năm một nghìn không trăm sáu mươi sáu, người Norman nói tiếng Pháp chiếm nước Anh.",[
  Hd('VÌ SAO HAI TÊN?',540,230,820,'Vì sao',size=76,rot=1),
  P('william',540,640,460,'Năm một nghìn',rot=-2,cap='William Kẻ Chinh Phục'),
  S('1066',820,1110,'người Norman',size=120,rot=-12),
  L('Norman · nói tiếng Pháp',400,1230,'nói tiếng Pháp',size=40,rot=-2),
],src='Nguồn: Wikipedia "Norman conquest" · ảnh NPG, public domain')

board('parch',"Người chăn nuôi vẫn nói tiếng Anh, còn giới quý tộc ngồi ăn thì nói tiếng Pháp.",[
  L('CHUỒNG TRẠI: tiếng Anh',540,250,'Người chăn nuôi',size=50,rot=-1),
  P('cow',300,500,420,'vẫn nói tiếng Anh',rot=-3,cap='cow'),
  P('feast',660,880,520,'giới quý tộc',rot=2,cap='Tiệc quý tộc · tranh thế kỷ 15'),
  L('BÀN TIỆC: tiếng Pháp',540,1210,'nói tiếng Pháp',size=50,kind='red',rot=1),
],src='Ảnh: Très Riches Heures (tháng 1), public domain')

board('parch',"Thế nên beef, pork, mutton, veal, venison đều có gốc tiếng Pháp cổ.",[
  W('beef',290,330,'beef,',vi='Pháp cổ: buef',size=88,rot=-3),
  W('pork',790,330,'pork,',vi='Pháp cổ: porc',size=88,rot=2),
  W('mutton',290,640,'mutton,',vi='Pháp cổ: moton',size=88,rot=2),
  W('veal',790,640,'veal,',vi='Anh-Norman: veel',size=88,rot=-2),
  W('venison',540,940,'venison',vi='Pháp cổ: veneison',size=88,rot=1),
  S('GỐC PHÁP',540,1200,'gốc tiếng Pháp',size=90,rot=-6),
],src='Nguồn: Wiktionary, Online Etymology Dictionary')

board('news',"Nhưng coi chừng bẫy! Thịt gà vẫn là chicken, cá vẫn là fish, và thịt cừu non là lamb. Đều là từ gốc Anh, không đổi tên.",[
  S('BẪY!',820,230,'coi chừng bẫy',size=100,rot=-10),
  P('hen',320,520,480,'Thịt gà',rot=-3,cap='chicken'),
  P('fish',760,800,470,'cá vẫn',rot=3,cap='fish'),
  W('lamb',300,1060,'là lamb',vi='cừu non / thịt cừu non',size=96,rot=-2),
  L('GỐC ANH · không đổi tên',620,1230,'gốc Anh',size=44,kind='red',rot=1),
],src='Nguồn: Wiktionary "chicken", "fish", "lamb"')

board('news',"Đố nhanh: thịt hươu gọi là gì? Ba, hai, một. Venison!",[
  Hd('ĐỐ NHANH',540,240,620,'Đố nhanh',size=80,rot=-1),
  P('deer',540,610,580,'thịt hươu',rot=2,cap='thịt hươu = ?'),
  S('3',290,960,'Ba,',size=150,rot=-6),
  S('2',540,960,'hai,',size=150,rot=5),
  S('1',790,960,'một.',size=150,rot=-4),
  W('venison',540,1190,'Venison!',size=120,rot=-2),
])

board('news',"Muốn biết đầy đủ chuyện năm một nghìn không trăm sáu mươi sáu, xem video Lịch sử tiếng Anh trên kênh Tiếng Anh Không Khó nhé.",[
  N('Muốn biết đầy đủ chuyện năm 1066?',540,280,'Muốn biết',w=760,rot=-2,size=50),
  P('mother',540,720,900,'xem video',rot=1,cap='Lịch sử tiếng Anh · video đầy đủ'),
  L('▶ trên kênh Tiếng Anh Không Khó',540,1150,'trên kênh',size=46,kind='red',rot=-1),
])

scenes.append({'t':'end','bg':'news','vo':"Học Tiếng Anh Không Khó, Chỉ Cần Nhớ: Con Vật Gốc Anh, Món Ăn Gốc Pháp.",'pause_before':0.8,
  'lines':[{'text':'Học Tiếng Anh','y':330,'size':96,'at':0.2},{'text':'Không Khó,','y':460,'size':96,'at':0.5},
           {'text':'Chỉ Cần Nhớ:','y':650,'size':110,'at':1.3,'hl':1},
           {'text':'Con Vật Gốc Anh,','y':860,'size':92,'at':2.2},{'text':'Món Ăn Gốc Pháp','y':1000,'size':92,'at':3.2,'hl':1}],
  'stamp':{'text':'HỒ SƠ ĐÃ ĐÓNG','x':640,'y':1200,'at':4.4}})

doc={'id':'2026-12-14','music_prompt':'Playful medieval folk tune, plucked lute, wooden recorder, tambourine and light frame drum, bouncy and curious, 110 BPM, no vocals, bright but not loud, suitable under narration','scenes':scenes}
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
