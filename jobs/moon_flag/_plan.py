import json,glob,os
J='jobs/moon_flag/'
w=json.load(open(J+'_words_orig.json',encoding='utf-8'))
tr=json.load(open(J+'_tr_orig.json',encoding='utf-8'))
K=[k for k in w['0'][0] if k not in('s','e')][0]
def S(l,i,a=None,b=None):
    if a: w[str(l)][i]['s']=a
    if b: w[str(l)][i]['e']=b
# source_vocals.wav 음량과 컷 경계 기준 보정
S(9,5,None,46.92);S(12,10,None,54.45);S(18,1,67.24);S(18,7,None,68.1);S(22,0,79.05);S(22,5,None,80.5)
S(34,5,None,133.72);S(34,6,134.86,135.42);S(43,1,170.68);S(43,9,None,173.42);S(45,0,177.78);S(45,3,None,178.58)
S(68,0,225.62);S(68,1,225.64,225.66);S(71,10,235.21);S(71,15,None,236.7)
for i,(a,b) in enumerate([(271.14,271.4),(271.42,271.6),(271.62,272.0),(272.02,272.47)]): S(79,i,a,b)
S(78,0,268.1);S(78,3,None,269.02);S(78,4,269.64);S(79,8,273.4);S(79,10,None,274.28)
S(82,0,289.31);S(82,5,None,289.86);w['82'].append({K:'$23,900','s':290.08,'e':291.18});S(83,0,291.46,291.8)
S(89,0,300.8);S(89,10,None,304.12);S(92,0,309.22);S(92,5,None,310.58)
S(93,0,319.68);S(93,7,None,321.72);S(94,0,322.18);S(94,4,None,323.48);S(95,2,324.84);S(95,9,None,326.6)
S(96,0,334.86,335.42);S(97,0,335.55);S(97,1,None,336.24)
for x in tr:
    if x['id']==45: x['end']=178.46
    if x['id']==82: x['end']=291.2
    if x['id']==83: x['start'],x['end']=291.44,291.82
json.dump(w,open(J+'transcript_words.json','w',encoding='utf-8'),ensure_ascii=False)
json.dump(tr,open(J+'transcript.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def N(t,b,s=None,**k): return {"type":"narration","text":t,"broll_t":b,"broll_id":0,"sfx":s,**k}
def C(a,b,subs,s=None,**k): return {"type":"clip","from_id":a,"to_id":b,"subs":subs,"sfx":s,"mark":False,**k}
X=lambda f,t,d=1.2,**k:{"file":f"ext/{f}.mp4","t":t,"dur":d,**k}
seg=[
N("달에 다녀온 국기가 [big:yellow:3,346만원]?!",29.0,"impact/085_둥(큰북소리)"),
C(3,3,["@손님 이거 팔아서 [cyan:파리] 가려고요"],None,skip_words=2,drop_end_words=6),
N("1972년 [cyan:아폴로 16호]에 실렸던 국기인데",57.85,"whoosh/573_Whoosh(Transition)",ext=[X("45042",2.0,1.2,fx=.62)]),
C(9,9,["@첨리 근데 왜 이렇게 작아요?"],"question/144_띠용(빠른)"),
C(12,12,["@릭 450g 쏘는 데 [yellow:1,400만원]이거든"],"cash/467_코인4"),
C(18,18,["@릭 얼마 받고 싶으세요?"],None,skip_words=1),
N("최근 [yellow:3,346만원]에 팔린 게 있다는데",97.05,"swell/053_샤스륵 효과음",ext=[X("22990",30.2,1.2,fx=.4)]),
C(22,22,["@손님 그건 [red:아폴로 11호] 거였죠"],"pop/008_팝"),
C(25,25,["@릭 저는 벌써 [green:반했어요]"],None,drop_end_words=8),
N("릭은 [cyan:박물관 관장]을 부르는데",114.2,"whoosh/190_훅"),
C(34,34,["@릭 이게 [cyan:달]에 있었나요?"],None,drop_end_words=1),
C(34,34,["{big} @관장 [yellow:아마도요]"],"question/171_먼가 이상할때 띠용",skip_words=6),
C(43,43,["@관장 서명만 진짜라면 // @관장 [green:달에 갔던 국기]예요"],None,skip_words=1,drop_end_words=5),
C(45,45,["@손님 거봐요, 맞다니까!"],"pop/037_카툰 팝"),
N("서명이 [red:가짜]일까 봐 감정사까지 부르자",236.85,"whoosh/212_쉭쉭 스우쉬"),
C(71,71,["@손님 아이고, 떨려 죽겠네!"],"tension/253_긴장된 심장박동",skip_words=10,drop_end_words=4),
C(78,78,["@감정사 종합해 보니까요"]),
C(79,79,["{big} @감정사 [green:진품입니다]"],"success/341_짜잔_금관악기",drop_end_words=18),
C(79,79,["@손님 어머, 잘됐다!"],None,skip_words=8,drop_end_words=11),
C(82,82,["@릭 얼마면 돼요?"],None,drop_end_words=1),
C(82,82,["@손님 [yellow:3,346만원]!"],"ding/185_Ting",skip_words=6),
C(83,83,["{big} @릭 [red:안 돼요]"],"fail/019_삐삑 (오답 -짧은)"),
C(89,89,["@릭 지난번 경매에선요 // @릭 [red:490만원]에 팔렸어요"],"surprise/255_놀람_반전"),
C(92,92,["{big} @릭 [yellow:490만원]!"]),
C(93,94,["@손님 [yellow:560만원]은 안 될까요?","@손님 아니면 흥정 좀 해서"],None,drop_end_words=5),
C(95,95,["@손님 [yellow:700만원]부터 시작해 // @손님 [yellow:560만원]에서 만날까요?"],"ding/201_코인5",skip_words=2),
C(96,97,["{big} @릭 [green:560만원]!","@릭 제가 졌네요"]),
N("결국 [green:560만원]에 거래 성사",337.45,"ding/379_Correct"),
N("우주인마다 [cyan:20cm 가방]에",164.55,None,epilogue=True),
N("기념품을 챙겨 달에 갔대요",147.0,None,epilogue=True,ext=[X("44885",3.5,1.0,fx=.3)]),
]
names={os.path.basename(f)[:-4] for f in glob.glob('assets/sfx_pack/*.mp3')}
u=[s['sfx'] for s in seg if s['sfx']]
bad=[s for s in u if s.split('/')[1] not in names]; assert not bad,bad
assert len(u)==len(set(u))
F=lambda a,b,cx,cy=.5,h=1:{"from":a,"to":b,"cx":cx,"cy":cy,"h":h}
fr=[F(28.99,31.12,.63),F(25.9,28.98,.37,.38,.76),F(57.8,59.7,.55),F(45.6,47.1,.6,.42,.84),F(49.8,55.85,.77,.4,.8),F(67.2,68.88,.82,.4,.8),
F(96.95,98.82,.65),F(79.0,80.68,.38,.38,.76),F(85,88,.78,.38,.76),F(114.17,116.36,.68,.39,.78),F(132.5,134.48,.4,.38,.76),F(134.5,135.6,.6,.38,.76),F(169.2,173.7,.6,.42,.84),
F(177.1,178.62,.66,.45,.9),F(236.78,238.66,.34),F(238.67,240.3,.62,.42,.84),F(235.2,236.8,.6,.42,.84),F(266.5,272.49,.58,.42,.84),F(272.5,276,.55,.42,.84),
F(289.25,290.08,.38,.38,.76),F(290.09,291.2,.62,.42,.84),F(291.21,294,.4,.38,.76),F(300.6,304.2,.36,.4,.8),F(309.2,310.7,.33,.4,.8),
F(318.6,320.89,.72,.42,.84),F(320.9,323.5,.57,.38,.76),F(324.8,326.7,.6,.38,.76),F(332.2,337.4,.36,.38,.76),F(337.41,341.9,.5),F(164.5,166.5,.52),F(146.95,148.92,.66)]
plan={"title_lines":[{"text":"달에 다녀온 국기의","color":"yellow"},{"text":"충격적인 진짜 값","color":"white"}],"credit":"","pinned_comment":"",
"upload":{"title":"달에 다녀온 국기가 3,346만원? 릭이 부른 충격적인 값","description":"1972년 아폴로 16호에 실려 달에 다녀온 국기! 우주인 세 명의 서명까지 있는데, 손님은 3,346만원을 불렀습니다. 서명은 진짜였을까요? 그리고 릭이 부른 값은? #전당포사나이들 #아폴로16호 #달 #우주 #쇼츠",
"tags":["전당포사나이들","Pawn Stars","아폴로16호","달착륙","우주인","NASA","성조기","감정","릭해리슨","흥정"]},
"segments":seg,"framing":fr}
json.dump(plan,open(J+'plan.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
f=lambda a,b:{"fact":a,"source":b}
json.dump({"company":"Seller Darlene brings a framed US flag carried to the Moon on Apollo 16, signed by the crew",
"product":"Pawn Stars clip 'AUTOGRAPHED Apollo 16 Flag is Incredibly Rare' (YouTube D0h5FBZu7Wg); episode 'Moon Walking', first aired 2010-07-12",
"facts":[f("Wants to sell the flag to go to Paris","transcript 26-29s"),
f("Flag is small because weight was an issue; about $10,000 a pound to put something in space","transcript 45-54s"),
f("Seller found one that sold for $23,900, but it was from Apollo 11","transcript 72-80s"),
f("Museum administrator Mark: on the moon? 'Maybe'; if the signatures are right, a flown flag","transcript 132-177s"),
f("Astronauts were allowed a small bag, 8 x 4 x 2 inches (about 20 cm long), and could take souvenirs","transcript 146-159s"),
f("Handwriting examiner Drew: authentic piece, no doubt","transcript 268-273s"),
f("Asks $23,900; Rick: No, last Apollo 16 flag sold at auction for $3,500; offers $3,500; seller $4,000 or start at $5,000 and meet at $4,000; deal at $4,000","transcript 289-337s"),
f("Signatures authentic and final price $4,000, confirmed by space-memorabilia specialists","collectSPACE thread, July 2010")],
"sources":["https://www.youtube.com/watch?v=D0h5FBZu7Wg","https://www.collectspace.com/ubb/Forum3/HTML/004190.html"],"exchange_rate":"1 USD = 1,400 KRW",
"epilogue_note":"No record of a later resale was found, so the epilogue uses the museum administrator's on-air statement about the astronauts' personal bags.",
"ext_clips":"Mixkit free stock: 45042 (astronaut saluting flag), 22990 (young people waving a US flag on a boat), 44885 (astronaut on the Moon)"},open(J+'research.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(seg),'segments')
