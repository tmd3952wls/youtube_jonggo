import json
J='jobs/disney_stock/'
w=json.load(open(J+'_words_orig.json',encoding='utf-8'))
def S(l,i,a=None,b=None):
    if a: w[str(l)][i]['s']=a
    if b: w[str(l)][i]['e']=b
# source_vocals.wav 음량과 컷 경계 기준 보정
S(15,-1,None,40.8);S(20,2,None,48.86);S(59,-2,None,135.98);S(62,-1,None,142.87)
S(32,-1,None,77.68);S(31,-1,None,75.45)
S(78,3,179.08,179.7);S(78,4,179.75,180.35);S(78,5,180.4,180.55);S(78,6,180.6,180.8);S(78,7,180.85,181.2)
S(80,-1,185.4,186.05)
S(89,4,206.86,207.7);S(89,5,207.75,207.95);S(89,6,208.0,208.36)
S(90,-1,209.86,210.2);S(91,-1,None,212.5);S(92,-1,None,214.45);S(93,-1,None,217.05);S(96,-1,None,220.05);S(97,-1,None,221.2)
S(100,0,225.8);S(100,-1,None,226.85);S(101,-1,None,230.36);S(102,-1,None,231.25);S(103,-1,None,236.72)
json.dump(w,open(J+'transcript_words.json','w',encoding='utf-8'),ensure_ascii=False)
def N(t,b,s=None,**k): return {"type":"narration","text":t,"broll_t":b,"broll_id":0,"sfx":s,**k}
def C(a,b,subs,s=None,**k): return {"type":"clip","from_id":a,"to_id":b,"subs":subs,"sfx":s,"mark":False,**k}
X=lambda f,t,d=1.2,**k:{"file":f"ext/{f}.mp4","t":t,"dur":d,**k}
seg=[
N("월트 디즈니가 사인한 주식이 [big:yellow:2조8천억원]?!",32.0,"impact/085_둥(큰북소리)"),
N("세 살 때 [cyan:디즈니랜드] 개장 날에 갔던 손님",9.45,"whoosh/119_넘기는소리(장면효과)",ext=[X("707",2.6,1.3,fx=.4)]),
N("디즈니 둘째 딸의 [cyan:주식 증서]인데",16.8,"swell/053_샤스륵 효과음"),
C(15,15,["@코리 아깝다, [red:무효]된 거네요"],"question/144_띠용(빠른)",skip_words=2),
N("살아 있다면 [cyan:얼마]냐고 묻자",28.3),
C(19,19,["@손님 [yellow:2조8천억원]쯤?"],None,skip_words=4,drop_end_words=3),
C(20,20,["@코리 아마 그쯤 되겠죠"],"surprise/042_마법봉",drop_end_words=4),
C(31,32,["@코리 얼마 받으실래요?","{big} @손님 [yellow:6,300만원]요!"],"cash/010_철컥띵 (캐셔)",skip_words=3),
N("[cyan:사인 전문가]에게 사진을 보냈더니",138.55,"whoosh/190_훅",ext=[X("38512",1.9,1.2,fx=.6)]),
C(52,52,["@전문가 [red:위조]가 제일 많은데"],None,skip_words=3,drop_end_words=1),
C(55,55,["@전문가 이런 건 [cyan:평생 처음] 봐요"]),
C(59,59,["@전문가 이건 [cyan:월트]가 직접 했네요"],None,skip_words=1,drop_end_words=1),
C(62,62,["@전문가 [cyan:박물관]에 있을 물건이죠"]),
C(63,63,["@코리 그럼 [cyan:진짜]인 거죠?"]),
C(67,67,["@전문가 네, [green:진품] 같아요"],"success/239_정답음_띠롱_띵동",drop_end_words=2),
N("그럼 지금 가치는 [cyan:얼마]일까",165.6,"swell/253_긴장된 심장박동"),
C(78,78,["@전문가 최소 [yellow:4,200만원]이고요"],None,skip_words=3),
C(80,80,["{big} @전문가 [yellow:8,400만원]까지!"],"cash/467_코인4"),
N("이제 [cyan:코리]가 흥정을 시작하는데",188.76,"whoosh/573_Whoosh(Transition)"),
C(89,89,["{big} @코리 [yellow:3,920만원]!"],"pop/008_팝",skip_words=4),
C(90,90,["{big} @손님 [yellow:5,600만원]!"],"ding/185_Ting"),
C(91,91,["@코리 [yellow:4,200만원]은요?"]),
C(92,92,["@손님 [yellow:5,250만원]은요?"]),
C(93,93,["@코리 [yellow:4,480만원] 어때요?"],"ding/316_캡션 딩동"),
N("더는 [red:못 올린다]고 버티는데",217.52,"fail/019_삐삑 (오답 -짧은)"),
C(96,97,["@코리 저도 좀 남겨야죠!","@손님 저도요!"],"question/103_띠요용(바운스)"),
C(100,100,["@손님 [yellow:4,900만원]이면 드리죠"],"cash/201_코인5"),
C(101,102,["@코리 제 허리 부러지겠어요!","@손님 네!"]),
C(103,103,["@코리 [green:제가 졌어요]"]),
N("결국 [green:4,900만원]에 거래 성사",233.0,"success/341_짜잔_금관악기"),
N("근데 이거 [cyan:영화사 디즈니] 말고",22.8,None,epilogue=True),
N("월트가 따로 세운 [yellow:가족회사] 주식이래요",172.4,None,epilogue=True),
]
F=lambda a,b,cx,cy=.5,h=1:{"from":a,"to":b,"cx":cx,"cy":cy,"h":h}
fr=[F(31.87,35.9,.67),F(7.6,10.93,.6,.42,.84),F(16.7,19.2,.5),F(133.73,136.07,.6,.4,.8),F(141.33,142.93,.62,.4,.8),F(188.73,190.56,.45,.44,.86),F(217.5,219.2,.48,.37,.74),F(39.8,40.83,.3,.44,.84),F(27.9,31.86,.6),F(46.63,47.8,.62,.39,.78),F(47.8,48.96,.37,.39,.78),
F(74.87,75.8,.39,.39,.78),F(75.8,77.7,.62,.39,.78),F(138.47,141.3,.71),F(111.27,113.23,.6,.4,.8),F(113.23,115.7,.55,.4,.8),F(119.47,121.7,.6,.4,.8),
F(142.93,147.03,.47,.45,.9),F(153.73,155.6,.61,.4,.8),F(165.37,169.03,.55),F(178.8,181.2,.6,.4,.8),F(183.77,185.7,.61,.4,.8),F(185.73,188.7,.48,.45,.9),
F(206.83,208.4,.4,.37,.74),F(208.4,210.8,.56,.37,.74),F(210.83,212.8,.41,.37,.74),F(212.83,214.8,.58,.37,.74),F(214.87,217.5,.4,.37,.74),
F(219.23,220.4,.35,.37,.74),F(220.4,221.4,.58,.37,.74),F(225.73,228.26,.62,.37,.74),F(228.27,230.36,.36,.37,.74),F(230.37,232.96,.61,.37,.74),
F(232.97,235.26,.37,.37,.74),F(235.27,237.93,.3,.37,.74),F(20.3,26.4,.38),F(172.27,176.4,.55)]
plan={"title_lines":[{"text":"월트 디즈니가 사인한","color":"yellow"},{"text":"주식의 소름돋는 정체","color":"white"}],"credit":"","pinned_comment":"",
"upload":{"title":"월트 디즈니가 직접 사인한 주식, 2조8천억원?!","description":"월트 디즈니가 직접 사인해 둘째 딸에게 준 1955년 주식 증서! 살아 있는 주식이면 2조8천억원쯤 될 거라던 이 종이, 과연 얼마에 팔렸을까요? 마지막에 밝혀지는 진짜 정체까지 확인해 보세요. #전당포사나이들 #디즈니 #월트디즈니 #주식 #쇼츠",
"tags":["전당포사나이들","Pawn Stars","월트디즈니","디즈니","디즈니랜드","주식증서","사인","감정","코리해리슨","골동품"]},
"segments":seg,"framing":fr}
json.dump(plan,open(J+'plan.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
f=lambda a,b:{"fact":a,"source":b}
json.dump({"company":"Seller Fred brings a 1955 Walt Disney Incorporated stock certificate signed by Walt Disney","product":"Pawn Stars Do America clip 'DISNEY SIGNED STOCK Worth BILLIONS Today (Season 1)' (YouTube saglbDks29U, about 1.2M views)","facts":[
f("Certificate no. 3, 2 1/2 shares, issued to Sharon Mae Disney (second daughter), dated December 29, 1955, signed by Walter E. Disney, cancelled","on-screen certificate; transcript 8-25s"),
f("Seller was at Disneyland aged three on opening day; on air they guess 1.5-2 billion dollars if it were live stock","transcript 32-50s"),
f("Asks $45,000; expert Steve Grad: looks real, minimum $30,000, $50,000-60,000 at auction","transcript 76s, 154s, 177-188s"),
f("Offers 28,000 / 40,000 / 30,000 / 37,500 / 32,000 / 35,000 deal","transcript 205-237s, on-screen tags"),
f("The certificate is typed 'WED ENTERPRISES, INC., formerly' above Walt Disney Incorporated: Walt's separate private family company, not Walt Disney Productions (the studio)","on-screen certificate 20-26s; Wikipedia 'Retlaw Enterprises' citing LA Times (James F. Peltz)")],
"sources":["https://www.youtube.com/watch?v=saglbDks29U","https://en.wikipedia.org/wiki/Retlaw_Enterprises"],"exchange_rate":"1 USD = 1,400 KRW",
"epilogue_note":"The on-air billions guess treats it as studio stock; the epilogue corrects that. No confirmed resale found.",
"ext_clips":"Mixkit free stock: 707 (woman riding a carousel), 38512 (signing a document)"},open(J+'research.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
