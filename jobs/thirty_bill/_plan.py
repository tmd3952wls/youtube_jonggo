import json,os
J='jobs/thirty_bill/'
w=json.load(open(J+'transcript_words.json',encoding='utf-8'))
def S(l,i,a=None,b=None):
    if a: w[str(l)][i]['s']=a
    if b: w[str(l)][i]['e']=b
# WhisperX가 숫자를 짧게 줄인 곳: source_vocals.wav 음량 기준으로 보정
S(37,5,108.47,109.4);S(37,6,109.42,109.6);S(37,7,109.62,109.8);S(9,7,46.95,47.02)
S(92,2,235.64,236.5);S(92,3,237.18,237.36)
S(103,5,262.01,262.7);S(87,5,218.88,219.93);S(96,4,244.64,245.3)
S(10,22,54.31,54.8);S(54,7,144.72,144.79)
json.dump(w,open(J+'transcript_words.json','w',encoding='utf-8'),ensure_ascii=False)
def N(t,b,s=None,**k): return {"type":"narration","text":t,"broll_t":b,"broll_id":0,"sfx":s,**k}
def C(a,b,subs,s=None,**k): return {"type":"clip","from_id":a,"to_id":b,"subs":subs,"sfx":s,"mark":False,**k}
X=lambda f,t,d=1.2,**k:[{"file":f"ext/{f}.mp4","t":t,"dur":d,**k}]
seg=[
N("30달러 지폐가 [big:yellow:4,900만원]!",97.75,"impact/085_둥(큰북소리)"),
C(0,0,["@손님 [cyan:미국 정부]가 찍은 거예요"],skip_words=22),
C(1,1,["@첨리 어디 한번 봐요"],drop_end_words=1),
N("앞은 [cyan:20달러], 뒤집으면 [orange:10달러]",10.78,"whoosh/190_훅"),
C(9,9,["@첨리 [orange:인쇄기]가 잘못된 거예요?"],skip_words=7),
N("뒷면에 [orange:10달러]를 먼저 찍고",179.3,"swell/053_샤스륵 효과음",ext=X("24354",2.5)),
C(10,10,["@손님 앞면도 10달러로 찍어야 하는데"],skip_words=15),
N("실수로 [red:20달러]를 찍었대요",141.52,"surprise/042_마법봉"),
N("별명도 무려 [yellow:오류의 왕]",66.8),
C(34,34,["@첨리 제 눈엔 [green:완벽]한데요?"],skip_words=3),
N("얼마를 원하냐고 묻자",39.6),
C(37,37,["{big} @손님 [yellow:4,900만원]이요!"],"cash/010_철컥띵 (캐셔)",skip_words=2),
C(38,38,["@첨리 30달러치곤 [orange:큰돈]이네요"],skip_words=2),
N("결국 [cyan:지폐 전문가]를 부르는데",162.6,"whoosh/573_Whoosh(Transition)"),
N("그냥 쓰면 고작 [red:4만2천원]",168.85,"question/144_띠용(빠른)",ext=X("18297",9.8)),
C(54,54,["@전문가 그럼 [red:손해] 좀 보시죠"],drop_end_words=1),
C(72,72,["@첨리 그래서 [orange:얼마]짜리예요?"],skip_words=1),
N("보통은 [green:4,200만원], 최고로 잘 받으면",173.95,"ding/239_정답음_띠롱_띵동"),
C(75,75,["{big} @전문가 [yellow:5,600만원]!"],"success/341_짜잔_금관악기",drop_end_words=5),
N("자신감이 붙은 손님",197.53),
C(87,87,["@손님 여전히 [yellow:4,900만원]이요"]),
N("첨리가 조심스레 부른 값은",199.45,"pop/008_팝"),
C(92,92,["{big} @첨리 [yellow:2,800만원]!"],"cash/201_코인5",drop_end_words=7),
C(95,96,["@손님 그건 [red:안 되겠네요]","{big} @손님 [yellow:3,850만원]?"],"ding/316_캡션 딩동"),
C(98,98,["@첨리 이게 [orange:마지막 제안]이에요"],drop_end_words=2),
N("[green:3,080만원]까지 올려 보지만",252.72,"cash/467_코인4"),
C(103,103,["@손님 [yellow:3,500만원] 밑으론 안 돼요"]),
N("[green:420만원] 차이로 결국 [red:거래 불발]",267.3,"fail/019_삐삑 (오답 -짧은)"),
C(110,110,["@손님 3,080만원은 [red:말도 안 되죠]"],skip_words=2),
N("정부가 이 지폐를 급히 거둬들였지만",94.3,epilogue=True),
N("겨우 [cyan:26, 27장]쯤 빠져나갔대요",182.75,epilogue=True),
]
F=lambda a,b,cx,cy,h:{"from":a,"to":b,"cx":cx,"cy":cy,"h":h}
fr=[F(94.23,99.67,.5,.5,1),F(5.03,7.83,.33,.39,.78),F(7.83,10.73,.67,.39,.78),F(10.73,16.37,.4,.5,1),F(44.83,48.67,.63,.37,.74),
F(179.23,184.73,.58,.5,1),F(52.43,55.4,.27,.4,.78),F(141.5,143.23,.6,.5,1),F(66.7,72.23,.56,.5,1),F(99.67,104.73,.6,.39,.78),
F(39.57,41.17,.33,.4,.78),F(107.47,109.83,.47,.36,.7),F(109.83,112.67,.35,.39,.76),F(112.67,115.17,.74,.36,.7),F(162.5,166.3,.55,.45,.9),
F(168.8,170.87,.62,.42,.8),F(143.23,144.8,.67,.4,.78),F(184.73,187.1,.42,.39,.78),F(173.93,176.33,.62,.42,.8),F(195,197.5,.66,.4,.76),
F(197.5,199.43,.55,.42,.8),F(217.3,220.93,.29,.38,.76),F(199.43,201.57,.58,.42,.8),F(235.2,240.93,.6,.38,.74),F(240.93,248.17,.3,.38,.76),
F(248.17,252.7,.73,.38,.76),F(252.7,254.97,.74,.38,.76),F(260.73,267.23,.29,.38,.76),F(267.23,270.63,.68,.39,.77),F(273.63,280.77,.66,.4,.78)]
json.dump({"title_lines":[{"text":"세상에 없는 지폐","color":"yellow"},{"text":"30달러의 충격 가격","color":"white"}],
"credit":"","keep_usd":True,"pinned_comment":"","upload":{"title":"잘못 찍힌 30달러 지폐, 값이 4,900만원?!",
"description":"앞은 20달러, 뒤는 10달러! 1974년에 잘못 찍힌 '30달러 지폐'를 들고 온 손님. 부른 값은 4,900만원인데, 첨리는 얼마까지 불렀을까요? #전당포사나이들 #희귀지폐 #30달러지폐 #흥정 #쇼츠",
"tags":["전당포사나이들","Pawn Stars","30달러지폐","희귀지폐","인쇄오류","지폐수집","달러","첨리","흥정"]},
"segments":seg,"framing":fr},open(J+'plan.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
B="broadcast transcript "
json.dump({"company":"Collector Fred shows Chumlee a 1974 $20/$10 double-denomination error note ('$30 bill')",
"product":"Pawn Stars clip '1974 Misprinted $30 Bill (Season 14)' (YouTube JXtM7W8tWsc, about 13.3M views)",
"facts":[{"fact":f,"source":s} for f,s in [
("$20 front, $10 back, series 1974",B+"10.9-16.2, 40-41s"),
("Backs printed first with $10, then fronts accidentally printed with $20",B+"48.8-57.3s"),
("Double-denomination errors are known as 'the king of errors'","on-screen caption 18-30s"),
("Asking price $35,000 (4,900만원)",B+"107.6-110s"),
("Expert: auction value 30,000 on an average day, 40,000 on the greatest day (4,200만~5,600만원)",B+"187-198.5s"),
("Chumlee 20,000 -> seller 27,500 -> Chumlee 22,000 last offer -> seller not below 25,000 -> no deal",B+"231-268s"),
("Seller afterwards: 22K was out of the question",B+"273-275.5s"),
("The Fed retrieved as many as they could; maybe 26, 27 escaped",B+"149.6-157.4s")]],
"sources":["https://www.youtube.com/watch?v=JXtM7W8tWsc","https://www.history.com/shows/pawn-stars/season-14/episode-30"],
"exchange_rate":"1 USD = 1,400 KRW","epilogue_note":"No confirmed post-show sale found; epilogue uses the broadcast fact that about 26-27 notes escaped.",
"ext_clips":"Mixkit free stock: 24354 (woman counting dollars), 18297 (wallet with banknotes)"},open(J+'research.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for s in seg:
    if s["sfx"]: 
        n=s["sfx"].split('/')[1]; assert os.path.exists(f'assets/sfx_pack/{n}.mp3'),n
