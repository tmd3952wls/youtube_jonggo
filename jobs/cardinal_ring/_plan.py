import json
J='jobs/cardinal_ring/'
w=json.load(open(J+'_words_orig.json',encoding='utf-8'))
def S(l,i,a=None,b=None):
    if a: w[str(l)][i]['s']=a
    if b: w[str(l)][i]['e']=b
# source_vocals.wav 음량과 컷 경계 기준 보정
S(39,2,69.34);S(74,5,None,138.08);S(81,5,166.78);S(84,3,178.72);S(131,-1,None,261.6);S(22,-1,None,41.95)
S(108,-1,None,225.72);S(109,0,226.41,226.42);S(109,1,226.43);S(109,-1,None,226.9);S(134,-1,None,267.5);S(143,1,288.45);S(143,-1,None,289.0);S(141,-1,None,285.65)
json.dump(w,open(J+'transcript_words.json','w',encoding='utf-8'),ensure_ascii=False)
def N(t,b,s=None,**k): return {"type":"narration","text":t,"broll_t":b,"broll_id":0,"sfx":s,**k}
def C(a,b,subs,s=None,**k): return {"type":"clip","from_id":a,"to_id":b,"subs":subs,"sfx":s,"mark":False,**k}
X=lambda f,t,d=1.2,**k:{"file":f"ext/{f}.mp4","t":t,"dur":d,**k}
seg=[
N("추기경이 꼈다는 반지가 [big:yellow:840만원]?!",26.6,"impact/085_둥(큰북소리)"),
C(1,1,["@손님 [cyan:추기경] 반지 팔러 왔어요"],None,skip_words=3),
C(7,7,["@릭 성호, 이렇게 긋죠?"],"question/144_띠용(빠른)"),
N("친구에게서 얻은 [cyan:19세기] 반지인데",29.3,"whoosh/119_넘기는소리(장면효과)",ext=[X("50782",.6,1.2,fx=.35)]),
N("안쪽엔 [cyan:유명 보석상] 이름까지 있다",36.95,"swell/053_샤스륵 효과음"),
C(22,22,["@릭 [cyan:루브르]에도 있는 작품이죠"],None,skip_words=4),
C(39,39,["@릭 얼마 받으실래요?"],None,skip_words=2),
N("손님이 부른 값은 [yellow:840만원]",71.5,"cash/010_철컥띵 (캐셔)"),
C(51,51,["@손님 갖고 있어 보니 [cyan:믿음]이 가요"]),
N("릭은 [cyan:박물관 관장]을 부르는데",191.25,"whoosh/190_훅"),
C(74,74,["@전문가 [cyan:교회 표시]가 있어야 해요"],None,drop_end_words=6),
N("반지 양옆에 [cyan:십자가]는 있었지만",149.0,"swell/253_긴장된 심장박동"),
C(81,81,["@전문가 [red:교황의 상징]이 없네요"],"fail/019_삐삑 (오답 -짧은)",skip_words=5),
C(83,83,["@손님 [cyan:추기경]도 주교도 아니라고요?"]),
C(84,84,["{big} @전문가 [red:둘 다 아니에요]"],"surprise/255_놀람_반전",skip_words=3),
C(98,99,["@릭 [cyan:보석]만 멀쩡하면","@릭 제안을 해 볼게요"]),
N("릭은 [cyan:보석]이라도 확인해 보는데",218.6,"whoosh/573_Whoosh(Transition)"),
C(108,109,["@릭 [cyan:가넷]이네?","@전문가 네, 오렌지 가넷이요"]),
N("그렇게 나온 가격은 고작 [big:red:210만원]",193.3,"pop/008_팝"),
C(127,127,["@릭 비싼 건 [red:따로] 있거든요"],None,drop_end_words=2),
N("[cyan:최고가]를 물어보자",261.85),
C(131,131,["{big} @릭 [yellow:280만원]이 끝!"],"cash/467_코인4"),
C(134,134,["@릭 사이즈도 [red:못 고쳐요]"]),
N("한참 고민하던 손님은",273.2,"tension/029_째깍째깍 (시계)"),
C(140,141,["@손님 반지를 갖는 것보단","@손님 [yellow:280만원]이 더 축복이죠"]),
C(143,143,["@릭 [green:복 받으셨네요]"],"ding/185_Ting",skip_words=1),
N("결국 [green:280만원]에 거래 성사",289.95,"success/341_짜잔_금관악기"),
N("근데 이 반지, 릭네 [cyan:기술자]가 만들면",293.5,None,epilogue=True,ext=[X("51651",4.3,1.2,fx=.5)]),
N("[red:140만원]도 안 든대요",126.2,None,epilogue=True),
]
import glob,os
names={os.path.basename(f)[:-4]:f for f in glob.glob('assets/sfx_pack/*.mp3')}
for s in seg:
    if s['sfx']: assert s['sfx'].split('/')[1] in names,s['sfx']
F=lambda a,b,cx,cy=.5,h=1:{"from":a,"to":b,"cx":cx,"cy":cy,"h":h}
fr=[F(2.37,4.2,.66,.4,.8),F(8.83,11.27,.45,.39,.78),F(29.17,31.43,.76,.4,.8),F(25.57,29.16,.5),F(36.5,40.3,.52),F(40.31,42.17,.5,.4,.8),
F(69.33,71.36,.45,.39,.78),F(71.37,75.33,.5),F(90.47,92.17,.65,.37,.74),F(104.07,105.43,.3),F(135.77,138.1,.56,.45,.9),F(148.3,154.7,.35),F(154.71,156.4,.4),
F(166.77,168.65,.5,.45,.9),F(173.97,178.7,.75,.42,.84),F(178.71,180.27,.28,.45,.9),F(209.51,212.25,.24,.4,.8),F(193.2,196.72,.53),F(191.2,193.2,.36),F(205.67,209.5,.55,.4,.8),F(196.73,197.93,.35,.45,.9),F(197.94,199.97,.5),F(199.98,200.96,.35,.45,.9),
F(218.57,220.3,.55),F(220.31,224.13,.5),F(224.14,226.4,.7,.4,.8),F(226.41,227.4,.3,.4,.8),F(253.5,254.77,.52,.37,.74),F(258.77,261.8,.48,.37,.74),
F(261.81,264.27,.66,.37,.74),F(265.9,267.7,.47,.37,.74),F(271.43,276.27,.78,.37,.74),F(281.9,285.97,.66,.37,.74),F(288.4,289.36,.47,.37,.74),F(289.37,291.87,.74,.4,.8),
F(293.1,296.03,.5),F(123.8,129.2,.5)]
plan={"title_lines":[{"text":"추기경이 꼈다는","color":"yellow"},{"text":"반지의 소름돋는 정체","color":"white"}],"credit":"","pinned_comment":"",
"upload":{"title":"추기경이 꼈다는 840만원 반지, 박물관 관장의 판정은?!","description":"19세기 추기경의 반지라며 840만원을 부른 손님! 박물관 관장이 반지에서 끝내 찾지 못한 것은 무엇이었을까요? 릭이 부른 마지막 가격과 손님의 재치 있는 대답까지 확인해 보세요. #전당포사나이들 #반지 #보석 #감정 #쇼츠",
"tags":["전당포사나이들","Pawn Stars","추기경","반지","골동품","보석","가넷","감정","릭해리슨","흥정"]},
"segments":seg,"framing":fr}
json.dump(plan,open(J+'plan.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
f=lambda a,b:{"fact":a,"source":b}
json.dump({"company":"Seller Bob brings a supposed 19th-century Roman Catholic cardinal's ring marked Froment-Meurice","product":"Pawn Stars clip '19th Century Roman Catholic Cardinal Ring (Season 7)' (YouTube IciQYMjE3hM, about 8.15M views)",
"facts":[f("Got it from a friend; 19th century; jeweler Froment-Meurice's name is inside the band, pieces in the Louvre","transcript 17-42s; engraving on screen 36-40s"),
f("Asks $6,000","transcript 70-75s, on-screen tag"),
f("Mark Hall-Patton (Clark County Museum administrator): crosses on both sides but no papal symbology; probably not a ring of office for a bishop or a cardinal","transcript 133-189s"),
f("In-house gemologist: orange (hessonite) garnet; Rick: emeralds on the side","transcript 222-241s"),
f("Rick: his jewelers could make this ring for under $1,000","transcript 241-245s"),
f("Offers $1,500, then $2,000 final; not resizable; deal at $2,000","transcript 248-289s")],
"sources":["https://www.youtube.com/watch?v=IciQYMjE3hM"],"exchange_rate":"1 USD = 1,400 KRW",
"epilogue_note":"The epilogue uses Rick's own on-air remark. No later resale information was looked up.",
"ext_clips":"Mixkit free stock: 50782 (woman wearing hand jewelry), 51651 (ring being put on a hand)"},open(J+'research.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(seg),'segments')
