import json,os
J='jobs/spacelander_bike/'
w=json.load(open(J+'transcript_words.json',encoding='utf-8'))
def S(l,i,a=None,b=None):
    if a: w[str(l)][i]['s']=a
    if b: w[str(l)][i]['e']=b
# source_vocals.wav 음량과 컷 경계 기준 보정
S(20,1,44.9,45.05);S(22,0,46.85);S(22,10,None,48.9);S(47,0,102.57,103.15);S(48,0,104.0);S(48,1,104.2,104.36)
S(49,5,106.1,106.33);S(49,6,106.35,107.0);S(49,7,107.05,107.2);S(49,8,107.2,107.45);S(51,2,110.0,110.25)
S(52,0,110.65,110.75);S(52,6,111.25,111.7);S(60,0,126.75);S(60,3,127.38,127.45);S(61,0,127.78,128.17);S(61,1,128.19,128.45)
S(75,2,162.55);S(101,9,None,229.92);S(120,3,272.95)
json.dump(w,open(J+'transcript_words.json','w',encoding='utf-8'),ensure_ascii=False)
def N(t,b,s=None,**k): return {"type":"narration","text":t,"broll_t":b,"broll_id":0,"sfx":s,**k}
def C(a,b,subs,s=None,**k): return {"type":"clip","from_id":a,"to_id":b,"subs":subs,"sfx":s,"mark":False,**k}
X=lambda f,t,d=1.2,**k:[{"file":f"ext/{f}.mp4","t":t,"dur":d,**k}]
seg=[
N("선물 받은 자전거가 [big:yellow:2,800만원]!",84.05,"impact/085_둥(큰북소리)"),
N("운전하던 [cyan:첨리]가 딱 발견했죠",132.2,"whoosh/190_훅"),
N("보통 자전거와 달리 [cyan:우주선]을 닮았는데",22.3,"swell/053_샤스륵 효과음",ext=X("41875",2.2)),
N("프랑스 박물관에서 똑같은 걸 보자",58.27,"surprise/042_마법봉"),
C(20,20,["@손님 [red:분위기] 확 깨졌죠"],skip_words=1),
C(22,22,["@손님 신혼여행보다 [orange:자전거]에 더 설렜거든요"]),
N("열 살 [pink:크리스마스]에 받아 평생 아꼈지만",81.17,"ding/185_Ting",ext=X("41888",5.6)),
C(43,43,["@손님 [red:소송]이 생겨서 돈이 급해요"],skip_words=1),
N("얼마를 원하냐고 묻자",99.7),
C(47,47,["{big} @손님 [yellow:2,800만원]이요!"],"cash/010_철컥띵 (캐셔)"),
C(48,48,["@첨리 어우야…"]),
C(49,49,["{big} @첨리 [yellow:980만원] 어때요?"],"cash/201_코인5",skip_words=5),
C(51,51,["@첨리 [green:현금]으로 바로요!"]),
C(52,52,["{big} @손님 [yellow:1,680만원]은요?"],"ding/316_캡션 딩동"),
N("[green:1,190만원]을 부르자 머리를 싸매더니",115.4,"question/144_띠용(빠른)"),
N("[green:1,260만원]이면 판다는 손님",118.7),
N("첨리가 딱 [orange:42만원]만 더 깎자",88.3,"pop/008_팝"),
C(60,61,["@손님 [red:재판]이 코앞이라…","@손님 좋아요!"]),
N("[green:1,218만원]에 극적으로 거래 성사",128.9,"success/341_짜잔_금관악기"),
N("그런데 가게로 돌아오자",159.4,"whoosh/573_Whoosh(Transition)"),
C(75,75,["@코리 누가 그런 [red:큰돈]을 쓰래!"],skip_words=2),
C(100,100,["@릭 [yellow:1,260만원]도 안 주고 샀죠"]),
N("비싸면 [green:2,800만원]까지 가는 자전거",61.0,"ding/239_정답음_띠롱_띵동"),
C(104,104,["@릭 그래서 [orange:보너스] 줄 거예요"]),
N("10년 만에 받은 첫 보너스 [big:yellow:140만원]!",236.75,"cash/467_코인4"),
C(109,109,["@첨리 와, [green:고마워요]!"]),
C(118,118,["@첨리 이걸로 [yellow:금니 그릴] 낄래요!"],skip_words=1),
C(120,120,["@영감님 금 그릴엔 [orange:햄버거] 못 굽는다"],"question/103_띠요용(바운스)",skip_words=3),
N("출시 땐 고작 [red:12만5천원]이었는데",135.4,epilogue=True),
N("안 팔려서 겨우 [cyan:522대]만 나왔대요",50.5,epilogue=True),
]
F=lambda a,b,cx,cy,h:{"from":a,"to":b,"cx":cx,"cy":cy,"h":h}
fr=[F(83.9,87.47,.58,.5,1),F(131.77,135.3,.35,.39,.78),F(60.8,65.7,.5,.5,1),F(233,236.7,.38,.39,.78),F(87.47,92.47,.53,.39,.78),F(20.77,26.23,.5,.5,1),F(58.23,60.8,.5,.5,1),F(43.03,50.43,.58,.38,.76),
F(81.13,83.9,.58,.4,.78),F(92.47,97.8,.6,.38,.76),F(99.67,101.73,.6,.5,1),F(101.73,103.47,.68,.38,.76),F(103.47,104.63,.49,.38,.76),
F(106.07,110.5,.53,.38,.76),F(110.5,112.6,.7,.38,.76),F(115.33,121.5,.52,.38,.76),F(97.8,99.67,.5,.38,.76),F(126.53,128.5,.54,.38,.76),
F(128.5,131.77,.62,.4,.8),F(159.37,160.9,.52,.39,.78),F(162.53,165.4,.67,.39,.78),F(223,229.93,.38,.39,.78),F(236.7,239.73,.6,.5,1),
F(242,245.17,.57,.39,.78),F(265.77,272.93,.55,.4,.8),F(272.93,277.33,.52,.45,.9),F(135.33,138.33,.52,.5,1),F(50.43,54.33,.55,.5,1)]
json.dump({"title_lines":[{"text":"크리스마스에 받은","color":"yellow"},{"text":"자전거의 충격 가격","color":"white"}],
"credit":"","pinned_comment":"","upload":{"title":"크리스마스 선물 자전거, 값이 2,800만원?!",
"description":"열 살 크리스마스에 선물 받은 우주선 모양 자전거 '스페이스랜더'! 2,800만원을 부른 손님과 첨리의 흥정, 그리고 10년 만의 첫 보너스까지. #전당포사나이들 #크리스마스 #희귀자전거 #첨리 #쇼츠",
"tags":["전당포사나이들","Pawn Stars","스페이스랜더","희귀자전거","크리스마스선물","빈티지자전거","첨리","흥정","보너스"]},
"segments":seg,"framing":fr},open(J+'plan.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
B="broadcast transcript "
json.dump({"company":"Chumlee buys a 1959/60 Bowden Spacelander bicycle from its original owner Gregory",
"product":"Pawn Stars clip 'Chum Gets BIG BONUS for BIKE BARGAIN (Season 8)' (YouTube wX0oTbxom5Q, about 6.9M views)",
"facts":[{"fact":f,"source":s} for f,s in [
("Christmas gift in 1960, when he was about 10",B+"50.8-52.4, 83-85.4s"),
("Saw one in a museum in France on his honeymoon; more excited about the bike",B+"39.8-48.8s"),
("Needs cash for a legal case",B+"93.8-96, 126.9-127.9s"),
("$20,000 -> 7,000 -> 12,000 -> 8,500 -> 9,000 -> 8,700 deal",B+"and on-screen price tags 102-131s"),
("Rick: can go as high as $20,000",B+"226.7-230s"),
("$1,000 bonus, first ever in 10 years; gold grill joke",B+"237-274.5s"),
("Launch price $89.50 (x1,400 = 125,300 KRW), thought too expensive","on-screen caption 73-78s"),
("522 shipped before production stopped (seller says about 80 on the show; not used)","https://en.wikipedia.org/wiki/Benjamin_Bowden")]],
"sources":["https://www.youtube.com/watch?v=wX0oTbxom5Q","https://en.wikipedia.org/wiki/Benjamin_Bowden","https://brooklynmuseum.org/objects/2587","https://www.looper.com/429457/the-rare-bike-that-fetched-big-bucks-for-chumlee-on-pawn-stars"],
"exchange_rate":"1 USD = 1,400 KRW","epilogue_note":"Launch price and production count.",
"ext_clips":"Mixkit free stock: 41875, 41888 (couple riding bicycles)"},open(J+'research.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for s in seg:
    if s["sfx"]:
        n=s["sfx"].split('/')[1]; assert os.path.exists(f'assets/sfx_pack/{n}.mp3'),n
