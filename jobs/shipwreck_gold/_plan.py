import json,glob,os
J='jobs/shipwreck_gold/'
w=json.load(open(J+'_words_orig.json',encoding='utf-8'))
def S(l,i,a=None,b=None):
    if a: w[str(l)][i]['s']=a
    if b: w[str(l)][i]['e']=b
# source_vocals.wav 음량과 컷 경계 기준 보정
S(49,4,125.41);S(55,5,140.14);S(80,-1,None,191.56);S(81,0,191.62);S(89,-1,None,214.88);S(97,4,242.0);S(97,-1,None,242.82)
S(104,0,261.92);S(111,-1,None,273.25)
for i,(a,b) in zip(range(4,8),[(304.03,304.65),(304.78,304.88),(304.9,305.1),(305.12,305.75)]): S(129,i,a,b)
S(131,0,309.68,310.42);S(134,2,315.98);S(134,5,None,317.4);S(134,6,317.42,317.5);S(134,7,317.52,317.76)
S(139,0,333.4);S(140,0,334.2,335.0)
json.dump(w,open(J+'transcript_words.json','w',encoding='utf-8'),ensure_ascii=False)
def N(t,b,s=None,**k): return {"type":"narration","text":t,"broll_t":b,"broll_id":0,"sfx":s,**k}
def C(a,b,subs,s=None,**k): return {"type":"clip","from_id":a,"to_id":b,"subs":subs,"sfx":s,"mark":False,**k}
X=lambda f,t,d=1.2,**k:{"file":f"ext/{f}.mp4","t":t,"dur":d,**k}
seg=[
N("할머니 유품에서 나온 금괴가 [big:yellow:6,720만원]?!",172.2,"impact/085_둥(큰북소리)"),
C(1,1,["@손님 [yellow:금괴] 하나 가져왔어요"],None,skip_words=1),
N("돌아가신 할머니 댁에서",21.7,"whoosh/119_넘기는소리(장면효과)"),
C(8,8,["@손님 짐 정리하다 나왔어요"]),
C(10,10,["@코리 할아버지가 [red:보석 도둑]?"],"question/144_띠용(빠른)",skip_words=5),
N("녹인 금값만 [yellow:3,360만원]",99.4,"cash/010_철컥띵 (캐셔)",ext=[X("2861",3.6,1.2,fx=.5)]),
C(49,49,["@릭 이거 [cyan:난파선] 물건 같은데?"],"surprise/255_놀람_반전",skip_words=4,drop_end_words=5),
N("할아버지는 한때 [cyan:카리브해]에 있었다는데",101.7,"swell/053_샤스륵 효과음"),
C(55,56,["@손님 거기서 뭘 건지고도","@손님 말 안 하신 걸지도요"],None,skip_words=5,drop_end_words=2),
C(61,61,["@릭 금값보다 [green:훨씬] 비쌀 수도요"]),
N("릭은 [cyan:난파선 전문가]를 부르는데",167.7,"whoosh/190_훅"),
C(80,80,["@전문가 [cyan:1500년대] 각인이네요"],"ding/185_Ting",skip_words=3),
N("금 순도를 일부러 [red:낮게] 찍은 이유는",186.6,"tension/029_째깍째깍 (시계)"),
C(87,87,["@전문가 [red:세금]을 피하려고요"]),
C(89,89,["@코리 500년 전에도 [red:탈세]를?!"],"pop/008_팝",skip_words=3),
C(96,96,["@전문가 [cyan:바닷속]에 오래 있었어요"]),
C(97,97,["{big} @전문가 [green:난파선 보물]이에요"],"success/341_짜잔_금관악기",skip_words=4),
C(104,104,["@전문가 [yellow:금값의 두 배]예요"]),
C(111,111,["@손님 [yellow:6,720만원]이라고요?"]),
C(114,114,["{big} @손님 [green:바로 그거죠!]"]),
C(129,129,["@손님 그럼 [yellow:6,720만원] 다 주세요"],"cash/467_코인4"),
C(130,130,["@릭 저랑 [red:다른 나라] 말 하시네요"],"fail/019_삐삑 (오답 -짧은)",skip_words=2,drop_end_words=3),
C(131,131,["{big} @손님 [yellow:6,160만원]?"]),
N("릭은 [red:경매 수수료 20%]를 대며",311.15,"whoosh/573_Whoosh(Transition)"),
C(134,134,["{big} @릭 [yellow:4,480만원]!"],None,skip_words=2),
C(135,135,["@손님 에이, 더 주셔야죠!"],None,drop_end_words=3),
C(137,137,["@릭 [green:4,900만원]! // @릭 이것도 주기 싫어요"],"cash/201_코인5",skip_words=2,drop_end_words=4),
C(139,140,["@손님 좋아요!","@릭 [green:4,900만원]!"]),
N("결국 [green:4,900만원]에 거래 성사",339.85,"ding/379_Correct"),
N("이런 금괴가 나온 난파 장소는 [cyan:단 두 곳]",251.9,None,epilogue=True,ext=[X("2862",4.2,1.2,fx=.5)]),
N("하나가 [cyan:1554년] 스페인 함대래요",182.6,None,epilogue=True),
]
names={os.path.basename(f)[:-4] for f in glob.glob('assets/sfx_pack/*.mp3')}
bad=[s['sfx'] for s in seg if s['sfx'] and s['sfx'].split('/')[1] not in names]; assert not bad,bad
F=lambda a,b,cx,cy=.5,h=1:{"from":a,"to":b,"cx":cx,"cy":cy,"h":h}
fr=[F(171.34,176.06,.44),F(0,1.83,.68,.45,.9),F(1.84,2.83,.42,.4,.8),F(21.61,24.73,.38),F(19.94,21.59,.36,.39,.78),F(24.74,26.53,.58,.4,.8),
F(99.34,101.56,.42),F(125.27,126.62,.58,.42,.84),F(101.57,103.76,.57,.45,.9),F(140.14,141.72,.4,.4,.8),F(149.57,152.36,.37,.42,.84),
F(167.3,169.59,.42),F(189.71,191.66,.65,.4,.8),F(185.47,189.69,.5),F(208.01,210.46,.57,.4,.8),F(210.47,215.12,.35,.42,.84),
F(233.78,235.59,.55,.4,.8),F(241.97,244.12,.44,.42,.84),F(261.64,266.7,.44,.42,.84),F(271.24,273.45,.72,.4,.8),F(275.51,278.26,.66,.4,.8),
F(302.94,306.2,.68,.38,.76),F(306.27,309.29,.5,.38,.76),F(309.31,311.09,.645,.4,.8),F(311.11,313.55,.4,.38,.76),F(315.97,317.82,.37,.38,.76),F(317.84,319.52,.68,.38,.76),
F(324.77,326.72,.38,.38,.76),F(332.67,334.02,.66,.38,.76),F(334.04,335.09,.4,.38,.76),F(339.81,342.9,.5),F(248.51,254.96,.55,.4,.8),F(181.94,185.46,.5)]
plan={"title_lines":[{"text":"할머니 유품 금괴의","color":"yellow"},{"text":"소름돋는 정체","color":"white"}],"credit":"","pinned_comment":"",
"upload":{"title":"할머니 유품에서 나온 금괴, 500년 전 난파선 보물이었다?!","description":"할머니 댁을 정리하다 나온 정체 모를 금괴! 녹인 금값만 3,360만원인데, 난파선 전문가가 보자마자 가치가 두 배로 뛰었습니다. 릭과 손님의 밀당 끝에 나온 최종 가격은 얼마였을까요? #전당포사나이들 #금괴 #난파선 #보물 #쇼츠",
"tags":["전당포사나이들","Pawn Stars","금괴","난파선","보물","스페인","골드바","감정","릭해리슨","흥정"]},
"segments":seg,"framing":fr}
json.dump(plan,open(J+'plan.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
f=lambda a,b:{"fact":a,"source":b}
json.dump({"company":"Seller Matt brings a gold bar found while cleaning out his late grandmother's home","product":"Pawn Stars clip 'SHIPWRECK TREASURE is Worth Its Weight in Gold! (Season 2)' (YouTube lEBXJ57MYVs, about 7.46M views); Season 2 Episode 25 'Gold Diggers'",
"facts":[f("Found among things after grandma passed away; Corey jokes about a jewelry store robber","transcript 18-26s"),
f("About $24,000 in gold value","transcript 51-55s, 266-268s"),
f("White growth on the back looks like coral; Rick: looks like shipwreck stuff; grandfather was in the Caribbean for a while","transcript 121-142s"),
f("Expert Mel: XX stamps are from the 1500s; marked 20 carat though purer, to avoid taxes","transcript 188-219s"),
f("Definitely shipwreck treasure; worth melt times two, about $48,000","transcript 234-275s"),
f("Seller $48,000 -> $44,000; Rick cites 20% auction fee, $32,000 -> $35,000; deal at $35,000","transcript 303-342s"),
f("Two sites have yielded bars of this type: the 1554 Spanish fleet off Texas and a site in the northern Caribbean","transcript 245-260s")],
"sources":["https://www.youtube.com/watch?v=lEBXJ57MYVs","https://www.looper.com/356348/the-shipwreck-treasure-that-had-a-huge-payout-on-pawn-stars","https://www.history.com/shows/pawn-stars/season-2/episode-25"],"exchange_rate":"1 USD = 1,400 KRW",
"epilogue_note":"Two searches found no record of a later resale, so the epilogue uses the expert's on-air statement about the two sites.",
"ext_clips":"Mixkit free stock: 2861 (pouring gold bullion), 2862 (gold ingots on a shelf)"},open(J+'research.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(seg),'segments')
