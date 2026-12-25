import json,os
J='jobs/harry_potter_book/'
w=json.load(open(J+'transcript_words.json',encoding='utf-8'))
def S(l,i,a=None,b=None):
    if a: w[str(l)][i]['s']=a
    if b: w[str(l)][i]['e']=b
# source_vocals.wav 음량과 컷 경계 기준 보정
S(35,2,90.1);S(36,7,None,94.3);S(54,3,126.38);S(73,3,174.6);S(77,2,None,184.95);S(82,0,197.52);S(88,3,None,215.95)
S(91,0,221.52);S(92,0,223.08);S(93,3,227.31);S(94,0,230.18);S(113,3,None,267.86)
json.dump(w,open(J+'transcript_words.json','w',encoding='utf-8'),ensure_ascii=False)
def N(t,b,s=None,**k): return {"type":"narration","text":t,"broll_t":b,"broll_id":0,"sfx":s,**k}
def C(a,b,subs,s=None,**k): return {"type":"clip","from_id":a,"to_id":b,"subs":subs,"sfx":s,"mark":False,**k}
X=lambda f,t,d=1.2,**k:{"file":f"ext/{f}.mp4","t":t,"dur":d,**k}
seg=[
N("해리포터 사인본이 [big:yellow:1,400만원]!",41.6,"impact/085_둥(큰북소리)"),
C(7,8,["@릭 작가가 [yellow:억만장자] 됐죠","@릭 [orange:막대기] 든 꼬마 얘기로요"],"question/144_띠용(빠른)",skip_words=2),
N("전 세계에서 [cyan:1억2천만부]나 팔린 책",45.0,"swell/053_샤스륵 효과음",ext=[X("4897",3.0,1.2,fx=.62)]),
N("영국에서 샀고 [cyan:보증서]까지 있다는데",82.35,"whoosh/119_넘기는소리(장면효과)"),
C(35,35,["@릭 얼마 받고 싶으세요?"],skip_words=2),
C(36,36,["{big} @손님 [yellow:1,400만원]이요!"],"cash/010_철컥띵 (캐셔)",skip_words=2),
C(38,39,["@릭 맞을 수도, 아닐 수도 있죠","@릭 저는 전혀 [red:몰라요]"]),
N("그래서 [cyan:고서 전문가]를 불렀더니",118.6,"whoosh/190_훅"),
C(54,55,["@전문가 [green:진짜 사인본]을 가져왔어요","@전문가 사인을 비교해 보려고요"],skip_words=3),
C(71,71,["@전문가 책 상태는 [green:최고]네요"],"ding/185_Ting"),
N("금박까지 두른 [cyan:1999년 호화판]인데",159.25,"surprise/042_마법봉"),
C(73,73,["@전문가 롤링은 [red:가짜 사인]이 정말 정말 많아요"],skip_words=3),
C(76,77,["@릭 안쪽 좀 봐 주세요","@릭 [pink:마법] 한번 부려 보시죠!"],"surprise/225_Magical",skip_words=2),
N("두 사인을 나란히 비교하자",189.85,"swell/253_긴장된 심장박동"),
C(82,82,["@전문가 선을 [red:두 번] 그었죠?"],"ding/316_캡션 딩동"),
N("떨린 자국에 [red:찌그러진] 글씨까지",199.15,"pop/008_팝"),
C(88,88,["@전문가 [red:위조 사인]에 흔한 특징이죠"],skip_words=1),
C(91,92,["@전문가 유감이지만…","{big} @전문가 [red:가짜] 같아요"],"surprise/255_놀람_반전"),
C(93,93,["@손님 전혀 [orange:몰랐어요]…"],skip_words=3,drop_end_words=1),
C(94,94,["@릭 그럼 책값은요?"]),
C(97,97,["@전문가 [cyan:사인 없는 책]보다 못해요"],skip_words=3),
C(100,100,["{big} @전문가 가치는 [red:0원]!"],"impact/014_두둥탁!",skip_words=6),
C(108,108,["@릭 가짜라서 저는 [red:못 사요]"],"fail/019_삐삑 (오답 -짧은)"),
N("[yellow:1,400만원]은커녕 [red:거래 불발]",259.6),
C(113,113,["@손님 정말 [red:실망]했어요"],"fail/099_허무한 결말",skip_words=1),
N("시장에서 아예 [red:빼야 한다]던 이 책",268.0,epilogue=True),
N("아마 [cyan:증손주]에게 줄 거래요",270.8,ext=[X("4542",3.6,1.2,fx=.42)],epilogue=True),
]
F=lambda a,b,cx,cy,h:{"from":a,"to":b,"cx":cx,"cy":cy,"h":h}
fr=[F(41.5,46.83,.5,.5,1),F(15.93,18.1,.35,.39,.78),F(18.1,20.4,.44,.4,.8),F(82.3,84.46,.5,.5,1),F(89.5,91.03,.42,.39,.78),F(91.03,94.46,.6,.39,.78),
F(94.47,98.63,.41,.37,.74),F(118.4,122.36,.46,.5,1),F(126.17,130.66,.5,.37,.74),F(168.13,172.2,.4,.4,.8),F(159.17,162.33,.4,.5,1),F(173.93,177.8,.38,.4,.8),
F(181.5,183.93,.42,.4,.8),F(183.93,185.6,.3,.5,1),F(189.8,192.26,.48,.5,1),F(197.1,199.1,.34,.45,.8),F(199.1,201.3,.48,.5,1),F(211.13,217.33,.28,.39,.78),
F(221.23,224.76,.35,.39,.78),F(227.3,229.9,.62,.4,.8),F(229.9,231.43,.41,.39,.78),F(234.33,240.86,.31,.4,.8),F(240.86,244.56,.4,.39,.78),F(244.56,247.56,.33,.4,.8),
F(257.13,259.55,.28,.42,.84),F(259.55,261.43,.35,.5,1),F(84.46,86.63,.6,.4,.8),F(266.33,267.9,.34,.4,.8),F(267.9,270.76,.5,.5,1),F(270.77,271.8,.35,.4,.8)]
json.dump({"title_lines":[{"text":"해리포터 사인본의","color":"yellow"},{"text":"충격적인 감정가?!","color":"white"}],
"credit":"","pinned_comment":"","upload":{"title":"1,400만원 부른 해리포터 사인본의 충격 감정가",
"description":"영국에서 산 해리포터 '마법사의 돌' 호화판, 작가 사인까지 있다며 1,400만원을 불렀는데… 고서 전문가가 진짜 사인본과 나란히 비교하자 밝혀진 반전! #전당포사나이들 #해리포터 #JK롤링 #희귀책 #쇼츠",
"tags":["전당포사나이들","Pawn Stars","해리포터","마법사의돌","JK롤링","사인본","희귀책","감정","릭해리슨"]},
"segments":seg,"framing":fr},open(J+'plan.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
B="broadcast transcript "
json.dump({"company":"Seller Anton brings a signed Harry Potter and the Philosopher's Stone deluxe edition to Rick",
"product":"Pawn Stars clip 'UNREAL PRICE for RARE Harry Potter First Edition (Season 18)' (YouTube LIc0d5wTQkM, about 2.0M views)",
"facts":[{"fact":f,"source":s} for f,s in [
("Seller asks $10,000 (x1,400 = 14,000,000 KRW)",B+"37.5-43, 91.9-94.3s"),
("Bought from a dealer in England; has a certificate of authenticity",B+"70.7-85.4s"),
("Over 120 million copies of the book sold worldwide","on-screen caption 61-66s"),
("Deluxe edition published in 1999, gilt",B+"144-164.8s"),
("Rowling signatures are very often forged",B+"173-177.8s"),
("Lines gone over twice, shakiness, squished signature",B+"196-219s"),
("Expert: in her opinion not a real signature, worth less than an unsigned copy, should be taken off the market, value zero",B+"221.6-247.6s"),
("Rick passes; seller will probably give it to a great-grandchild",B+"258-273s")]],
"sources":["https://www.youtube.com/watch?v=LIc0d5wTQkM"],
"exchange_rate":"1 USD = 1,400 KRW","epilogue_note":"No post-show sale found; epilogue uses the broadcast only.",
"ext_clips":"Mixkit free stock: 4897 (woman reading), 4542 (father and son reading)"},open(J+'research.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
seen=set()
for s in seg:
    if s["sfx"]:
        n=s["sfx"].split('/')[1]; assert os.path.exists(f'assets/sfx_pack/{n}.mp3'),n; assert n not in seen; seen.add(n)
