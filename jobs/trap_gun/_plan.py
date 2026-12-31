import json,glob,os
J='jobs/trap_gun/'
w=json.load(open(J+'_words_orig.json',encoding='utf-8'))
tr=json.load(open(J+'_tr_orig.json',encoding='utf-8'))
K=[k for k in w['0'][0] if k not in('s','e')][0]
def S(l,i,a=None,b=None):
    if a: w[str(l)][i]['s']=a
    if b: w[str(l)][i]['e']=b
# source_vocals.wav 음량과 컷 경계 기준 보정
S(4,5,None,11.5);S(23,9,None,55.98);S(25,4,None,60.4);S(41,9,None,97.9);S(46,1,109.16);S(49,5,None,118.62)
S(65,4,None,161.98);S(66,2,None,162.78);S(73,10,None,177.88);S(81,1,189.06,189.12);S(81,5,None,189.64)
S(86,5,None,201.36);S(125,1,291.0);S(125,5,None,292.04);S(127,4,None,295.25);S(128,7,None,299.7);S(130,4,None,303.86)
w['114']=[{K:'Boom','s':252.72,'e':255.0}]
for x in tr:
    ws=w[str(x['id'])]
    if ws and x['id'] in (4,23,24,25,41,46,49,51,65,66,73,81,82,83,86,113,114,122,125,126,127,128,130): x['start'],x['end']=ws[0]['s'],ws[-1]['e']+.02
c=json.load(open(J+'cuts.json'));json.dump(sorted(set(c)-{263.72,266.9}),open(J+'cuts.json','w'))
json.dump(w,open(J+'transcript_words.json','w',encoding='utf-8'),ensure_ascii=False)
json.dump(tr,open(J+'transcript.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def N(t,b,s=None,**k): return {"type":"narration","text":t,"broll_t":b,"broll_id":0,"sfx":s,**k}
def C(a,b,subs,s=None,**k): return {"type":"clip","from_id":a,"to_id":b,"subs":subs,"sfx":s,"mark":False,**k}
X=lambda f,t,d=1.2,**k:{"file":f"ext/{f}.mp4","t":t,"dur":d,**k}
seg=[
N("집 치우다 나온 총이 [big:yellow:560만원]?!",6.4,"impact/085_둥(큰북소리)"),
C(4,4,["@손님 12발 나가는 건 알아요"]),
C(6,6,["@릭 어디 [cyan:고정]해 놓고 쏴야겠는데"],"question/144_띠용(빠른)"),
N("어머니 집에서 나온 [cyan:정체불명]의 총인데",0.1,"whoosh/573_Whoosh(Transition)"),
C(23,23,["@릭 저도 뭔지 모르겠네요"],"question/015_띠동띠동(물음표)",skip_words=5),
C(24,24,["@릭 얼마 받으시려고요?"],None,skip_words=4),
C(25,25,["{big} @손님 [yellow:210만원]이요"],"cash/467_코인4"),
N("릭은 [cyan:총기 전문가]를 부르는데",72.9,"whoosh/190_훅"),
C(41,41,["@전문가 방아쇠는 또 엄청 크고"],"pop/008_팝",skip_words=4),
C(46,46,["@전문가 그럼 답은 딱 하나죠"],None,skip_words=1),
C(49,49,["{big} @전문가 [red:함정용 총]이에요"],"surprise/255_놀람_반전",skip_words=1),
C(51,51,["@전문가 문이나 창문에 설치해서"],None,skip_words=5),
N("줄을 건드리는 순간 [red:발사]된다고",141.35,"tension/253_긴장된 심장박동",ext=[X("31379",2.4,.95,fx=.45)]),
C(65,65,["@전문가 쏴 보신 적 있어요?"]),
C(66,66,["@손님 아뇨, 없어요"],"pop/037_카툰 팝",drop_end_words=1),
C(73,73,["@전문가 지금 상태면 [yellow:280만원]"],"ding/185_Ting",skip_words=8),
C(81,81,["@릭 [yellow:112만원] 드릴게요"],None,skip_words=1),
C(82,82,["@손님 [yellow:210만원] 가까이는 받아야죠 // @손님 [yellow:196만원]은 어때요?"],"fail/019_삐삑 (오답 -짧은)"),
C(83,83,["{big} @릭 [yellow:140만원]!"],"ding/201_코인5",skip_words=1,drop_end_words=2),
C(86,86,["@손님 좋아요, 그 정도면 됐어요"]),
N("[green:140만원]에 사서 사격장으로 향하고",226.85,"whoosh/212_쉭쉭 스우쉬"),
C(113,113,["@전문가 셋, 둘, 하나!"]),
C(114,114,["{big} [red:탕! 탕! 탕!]"]),
N("총은 [green:멀쩡하게] 발사되는데",262.75,"success/341_짜잔_금관악기"),
C(122,122,["@전문가 얼마 주고 샀어요?"]),
C(125,125,["@릭 [yellow:140만원] 줬죠"],None,skip_words=1),
C(126,127,["@전문가 고장 난 총이면","@전문가 그 값이 맞는데"],None,skip_words=2),
C(128,128,["{big} @전문가 [green:560만원]!"],"ding/030_띠룽 (슈퍼마리오 코인)",skip_words=4),
C(130,130,["@릭 어... 저 [green:잘 샀네요]"],"pop/062_뾰옥 (물방울)"),
N("쏴 보니 값이 [green:4배]로 뛴 셈",279.2,"ding/379_Correct"),
N("이런 [cyan:함정총], 영국에선",237.2,None,epilogue=True,ext=[X("35896",4.0,1.2,fx=.6)]),
N("[yellow:1827년]부터 [red:불법]이었대요",239.6,None,epilogue=True),
]
names={os.path.basename(f)[:-4] for f in glob.glob('assets/sfx_pack/*.mp3')}
u=[s['sfx'] for s in seg if s['sfx']]
bad=[s for s in u if s.split('/')[1] not in names]; assert not bad,bad
assert len(u)==len(set(u))
F=lambda a,b,cx,cy=.5,h=1:{"from":a,"to":b,"cx":cx,"cy":cy,"h":h}
P=lambda a,b,cx,h=.76:F(a,b,cx,h/2,h)
fr=[P(0,2.29,.42,.84),F(5.5,9.79,.55),P(9.8,11.88,.4),P(15.6,18.08,.65,.84),P(53.5,55.99,.66,.8),P(58.08,58.97,.55,.84),P(58.98,61.4,.42),
F(72.8,77.1,.42),P(96.0,98.6,.52,.8),P(109.18,111,.66,.8),P(117.18,119,.52,.8),P(123.2,126.8,.62,.7),F(141.3,143.8,.4),
F(161.38,162.82,.38),P(174.5,181,.56),P(189.0,190.4,.53),P(190.41,193.68,.4),P(193.69,195.9,.55),P(199.7,206.1,.32),
F(226.8,229.7,.42),F(246.8,248.16,.45),F(248.17,249.29,.62),F(249.3,250.49,.62),F(252.47,253.09,.58),F(253.1,254.12,.5),F(254.13,254.82,.62),F(254.83,255.63,.62),
F(262.74,266.89,.64),F(279.1,281.6,.5),P(286.4,288,.36,.8),P(288.01,293.19,.53,.84),P(293.2,295.3,.42,.8),P(298.3,300.79,.41,.8),P(300.8,302.79,.55,.84),F(302.8,305.1,.5),F(237.0,243.95,.5)]
plan={"title_lines":[{"text":"집 치우다 나온 총의","color":"yellow"},{"text":"소름돋는 정체","color":"white"}],"credit":"","pinned_comment":"",
"upload":{"title":"집 치우다 나온 괴상한 총, 알고 보니 함정이었다","description":"어머니 집을 치우다 나온 정체불명의 총! 손님은 210만원을 불렀는데, 전문가가 밝힌 정체는 뜻밖에도 함정용 총이었습니다. 직접 쏴 보니 값은 얼마로 뛰었을까요? #전당포사나이들 #골동품 #감정 #흥정 #쇼츠",
"tags":["전당포사나이들","Pawn Stars","함정총","골동품","부비트랩","앤티크","감정","릭해리슨","흥정","반전"]},
"segments":seg,"framing":fr}
json.dump(plan,open(J+'plan.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
f=lambda a,b:{"fact":a,"source":b}
T="transcript "
json.dump({"company":"Seller Steve brings a mystery 12-shot revolver found while cleaning out his mother's house",
"product":"Pawn Stars clip 'Booby Trap Gun is a BLAST! (S24)' (YouTube Tdo1jsL5QLw)",
"facts":[f("Found cleaning out mom's house; she got it from the grandparents",T+"30-37s"),
f("Asks $1,500",T+"58-60s"),
f("Expert Alex: made for a booby trap, collectors call it a trap gun; set at a house entrance, gate, window or trip line; security or ambush hunting",T+"108-141s"),
f("Pre-1899, German, quite rare",T+"152-159s"),
f("As is $2,000; Rick $800; seller $1,400; Rick $1,000; accepted",T+"174-202s"),
f("Fired at the range and worked; functioning value $4,000; Rick: I did well",T+"247-304s"),
f("Spring-guns and man-traps illegal in England since 1827","Wikipedia, Spring-gun")],
"sources":["https://www.youtube.com/watch?v=Tdo1jsL5QLw","https://en.wikipedia.org/wiki/Spring-gun"],"exchange_rate":"1 USD = 1,400 KRW",
"epilogue_note":"No later resale record was looked for; the epilogue uses the 1827 English ban on spring-guns.",
"ext_clips":"Mixkit free stock: 31379 (masked thief at a window), 35896 (man trying a padlocked door)"},open(J+'research.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(seg),'segments')
