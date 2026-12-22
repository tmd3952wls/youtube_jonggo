import json
J='jobs/washington_suit/'
w=json.load(open(J+'transcript_words.json',encoding='utf-8'))
for i in ('40','82','83','12','57'): print(i,[(a['w'],a['s'],a['e']) for a in w[i]])
# "1.5?" 실제 소리(음량 기준) 222.75~223.40
w['88'][0]['s'],w['88'][0]['e']=222.75,223.40
w['90'][-1]['e']=228.88
w['96'][-1]['s'],w['96'][-1]['e']=245.18,245.32
json.dump(w,open(J+'transcript_words.json','w',encoding='utf-8'),ensure_ascii=False)
def N(t,b,s=None,**k): return {"type":"narration","text":t,"broll_t":b,"broll_id":0,"sfx":s,**k}
def C(a,b,subs,s=None,**k): return {"type":"clip","from_id":a,"to_id":b,"subs":subs,"sfx":s,"mark":False,**k}
seg=[
N("워싱턴이 입던 옷이 [big:yellow:42억원]!",50.4,"impact/085_둥(큰북소리)"),
C(12,12,["@릭 와, [orange:놀랍네요]"]),
N("미국 초대 대통령 조지 워싱턴의 [cyan:3피스 정장]",11.95,"whoosh/190_훅",ext=[{"file":"ext/40603.mp4","t":2.0,"dur":1.2}]),
C(18,18,["@릭 이건 [orange:어디서] 났어요?"]),
N("[cyan:워싱턴 집안]에서 대대로 물려받다",68.5,"swell/087_스르륵 효과음"),
N("뉴욕 경매에 나온 걸 샀대요",123.1),
N("손님이 [cyan:21년] 넘게 아낀 보물인데",83.36),
C(20,20,["@손님 [cyan:워싱턴 칼] 사기 전엔 1등이었죠"],None,skip_words=12),
N("[cyan:1750~60년대] 옷인데 전부 비단",13.95,"surprise/042_마법봉",ext=[{"file":"ext/48151.mp4","t":8.4,"dur":1.2}]),
C(40,40,["@전문가 [orange:200년] 넘은 옷이잖아요"],None,skip_words=1),
N("전문가도 [green:진품]으로 보는데",139.95,"ding/239_정답음_띠롱_띵동"),
C(46,46,["@릭 이 옷도 [orange:가격]이 있어요?"],None,skip_words=5),
N("값 없는 물건은 없다는 손님",138.15),
C(53,53,["@릭 그래서 [orange:얼마]예요?"]),
C(55,55,["{big} @손님 [yellow:42억원]!"],"cash/010_철컥띵 (캐셔)"),
N("큰돈이라고 놀라자",151.45,"question/144_띠용(빠른)"),
C(57,57,["@손님 [cyan:그만한] 옷이죠"],None,skip_words=1),
N("수십억 물건도 고민한 적 없다던 릭",173.2),
C(83,83,["@릭 [orange:지금까지는]요"]),
N("결국 [cyan:호텔]에서 다시 만난 두 사람",193.0,"whoosh/573_Whoosh(Transition)"),
C(88,88,["{big} @릭 [yellow:21억원]?"],"cash/201_코인5"),
N("무려 [red:반값]을 불러 버리자",213.33,"surprise/255_놀람_반전"),
C(90,90,["@손님 제 [cyan:핵심 소장품]이라서요"],None,skip_words=1),
N("릭이 [green:28억원]까지 올리자",211.7,"cash/467_코인4"),
C(93,94,["@손님 진짜 [orange:마지막 가격]은","{big} @손님 [yellow:35억원]이요!"],"ding/316_캡션 딩동"),
N("처음보다 [green:7억원] 깎아준 값",108.95,"pop/008_팝"),
C(96,96,["@손님 [red:절대] 못 깎아요"]),
C(97,97,["@릭 그럼 옷은 [red:포기]할게요"],"fail/019_삐삑 (오답 -짧은)",skip_words=2),
C(98,99,["@릭 근데 그거 알아요?","@릭 어차피 [orange:저한테 안 맞아요]"],None,skip_words=5),
N("42억원 정장, 결국 [red:거래 불발]",183.85),
N("근데 누렇게 바랜 이 옷, 원래는 [pink:분홍색]",125.2,epilogue=True),
N("지금도 [pink:분홍빛]이 남아 있대요",99.62,epilogue=True),
]
F=lambda a,b,cx,cy,h:{"from":a,"to":b,"cx":cx,"cy":cy,"h":h}
fr=[F(173.13,177.43,.72,.4,.74),F(50.33,53.5,.58,.5,1),F(47.63,48.97,.74,.42,.78),F(11.93,13.93,.6,.5,1),F(65.53,66.57,.66,.42,.78),
F(68.43,75.17,.4,.5,1),F(123.03,125.17,.5,.5,1),F(75.17,78.33,.62,.42,.78),F(13.93,16.1,.4,.5,1),
F(116.7,118.5,.3,.42,.78),F(139.93,141.93,.5,.5,1),F(144.9,146.4,.68,.42,.8),F(149.8,151.4,.4,.42,.78),
F(151.4,153.27,.7,.4,.72),F(155.57,156.53,.4,.4,.78),F(206.57,208.57,.40,.36,.7),F(83.33,85.5,.72,.42,.78),F(129.77,131.5,.8,.42,.78),F(138.13,139.93,.75,.42,.78),F(213.3,215.5,.74,.4,.78),F(108.93,112.67,.5,.5,1),F(99.6,101.6,.45,.5,1),F(245.5,247.4,.38,.38,.76),F(192.1,196.23,.68,.45,.8),
F(221.27,223.43,.42,.38,.76),F(227.1,228.93,.62,.4,.78),F(211.67,213.3,.5,.4,.78),F(233.6,237.87,.72,.4,.78),
F(237.87,238.73,.72,.45,.8),F(241.27,245.5,.72,.4,.78),F(249.07,251.47,.4,.38,.76),F(253.33,255.83,.35,.42,.8),
F(183.77,186.47,.3,.5,1),F(125.17,127.6,.55,.5,1),F(88.97,90.5,.5,.5,1),F(90.5,91.73,.55,.5,1)]
json.dump({"title_lines":[{"text":"조지 워싱턴이 입던","color":"yellow"},{"text":"옷이 42억원이라고?!","color":"white"}],
"credit":"","pinned_comment":"","upload":{"title":"조지 워싱턴이 입던 정장, 42억원 부른 주인",
"description":"미국 초대 대통령 조지 워싱턴이 입던 3피스 정장! 주인이 부른 값은 42억원. 릭은 21억원, 28억원까지 올려 보는데... #전당포사나이들 #조지워싱턴 #골동품 #흥정 #쇼츠",
"tags":["전당포사나이들","Pawn Stars","조지워싱턴","워싱턴정장","미국대통령","골동품","경매","릭해리슨","흥정"]},
"segments":seg,"framing":fr},open(J+'plan.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
B="broadcast transcript "
json.dump({"company":"Collector Brian shows George Washington's three-piece suit to Rick and Mark Hall-Patton in Washington D.C.",
"product":"Pawn Stars clip 'George Washington's 3-Piece Suit (Season 15)' (YouTube cebDq18OqMc, about 6.69M views)",
"facts":[{"fact":f,"source":s} for f,s in [
("Three-piece suit Washington acquired in the mid-18th century; seller thinks 1750s or 60s",B+"11.7-18.9, 82.2-85.2s"),
("Seller bought it over 21 years ago; passed down family member to family member, then an auction in New York City",B+"29.0-36.7, 66.7-72.9s"),
("Top of his collection until he purchased the Washington sword; dropped to number two",B+"74.9-80.2s"),
("It was pink back then; some of the pink can still be seen",B+"86.2-91.2s"),
("All silk",B+"102.2-104.2s"),
("Expert (Mark Hall-Patton): thinks it is legit; over 200 years old",B+"105.2-118.2s"),
("Seller will not sell for less than $3,000,000 (42억원)",B+"148.6-151.6s and on-screen price"),
("Rick: offered items in the millions before but never really considered them until now",B+"202.5-208.7s"),
("Rick 1.5M (21억원) -> seller declines -> Rick 2M (28억원) -> seller absolute best 2.5M (35억원), firm -> Rick passes: it didn't fit me anyway",B+"216.2-255.5s")]],
"sources":["https://www.youtube.com/watch?v=cebDq18OqMc","https://marketrealist.com/what-was-the-value-of-george-washingtons-suit-on-pawn-stars/"],
"exchange_rate":"1 USD = 1,400 KRW","epilogue_note":"No confirmed post-show fate found; epilogue uses the broadcast fact that the suit was originally pink.",
"ext_clips":"Mixkit free stock: 40603 (groom in a suit), 48151 (tailor working)"},open(J+'research.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
