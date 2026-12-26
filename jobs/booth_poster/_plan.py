import json
J='jobs/booth_poster/'
w=json.load(open(J+'_words_orig.json',encoding='utf-8'))
print(w['13'])
def S(l,i,a=None,b=None):
    if a: w[str(l)][i]['s']=a
    if b: w[str(l)][i]['e']=b
# source_vocals.wav 음량과 컷 경계 기준 보정
S(77,-1,184.3,184.66);S(101,-1,None,226.2);S(103,-1,None,229.66);S(142,-1,343.5,344.1);S(161,-1,None,379.62)
S(176,0,418.62,419.36);S(176,1,419.66,419.95);S(177,-1,None,423.95)
S(179,-1,426.96,428.88);S(182,0,433.58,433.85);S(182,1,433.93,434.45);S(184,0,435.8)
json.dump(w,open(J+'transcript_words.json','w',encoding='utf-8'),ensure_ascii=False)
def N(t,b,s=None,**k): return {"type":"narration","text":t,"broll_t":b,"broll_id":0,"sfx":s,**k}
def C(a,b,subs,s=None,**k): return {"type":"clip","from_id":a,"to_id":b,"subs":subs,"sfx":s,"mark":False,**k}
X=lambda f,t,d=1.2,**k:{"file":f"ext/{f}.mp4","t":t,"dur":d,**k}
seg=[
N("링컨 암살범 전단이 [big:yellow:2억5,200만원]!",240.9,"impact/085_둥(큰북소리)"),
N("암살 엿새 뒤 찍어낸 [cyan:현상수배 전단]인데",195.65,"whoosh/119_넘기는소리(장면효과)"),
C(13,13,["@손님 그때 [cyan:몇 장] 안 찍었거든요"]),
N("상태만 좋으면 [yellow:1억4천만원]짜리라",51.3,"swell/053_샤스륵 효과음",ext=[X("46425",7.5,1.2,fx=.3)]),
C(8,8,["{big} @손님 [yellow:4,620만원]은요!"],"cash/010_철컥띵 (캐셔)"),
C(77,77,["@릭 옛날 사람이 [red:위조]했으면 어떡해요?"],"question/144_띠용(빠른)"),
N("그래서 [cyan:전문가]를 불렀더니",204.9,"whoosh/190_훅"),
C(97,97,["@전문가 고객이 [green:진품]을 갖고 있어요"],skip_words=5),
C(101,101,["@전문가 이건 [green:확실한 진품]이에요"]),
C(103,103,["@릭 우와, 세상에!"],"surprise/042_마법봉"),
N("두 전단을 나란히 비교하자",308.3,"swell/253_긴장된 심장박동"),
C(145,145,["@전문가 손님 건 [red:기념품 복제본]이에요"],None,skip_words=2,drop_end_words=1),
C(142,142,["{big} @전문가 [red:14만원]도 안 돼요"],"surprise/255_놀람_반전"),
N("손님이 떠나자 릭이 [cyan:전문가]를 붙잡는데",357.3,"whoosh/573_Whoosh(Transition)"),
C(160,160,["@릭 이건 [cyan:얼마]예요?"],skip_words=1),
C(161,161,["@전문가 [pink:진심]이세요?"],"question/103_띠요용(바운스)"),
N("진품 값은 무려 [yellow:2억5,200만원]",391.05,"cash/467_코인4"),
N("릭이 [yellow:1억4천만원]을 불러도 퇴짜",405.75,"pop/008_팝"),
C(176,176,["{big} @릭 [yellow:1억6,800만원]?"],"ding/185_Ting"),
C(177,177,["@전문가 지금 그 값엔 [red:안 돼요]"]),
C(179,181,["{big} @전문가 [yellow:2억2,400만원]!","@전문가 수표 쓰시면","@전문가 [green:바로 끝]이에요"],"cash/201_코인5",skip_words=4),
C(182,183,["{big} @릭 [yellow:1억7,500만원]!","@릭 고객한테 전화 좀 해봐요"],"ding/316_캡션 딩동"),
C(184,184,["@전문가 그건 [red:못 해드려요]"],drop_end_words=2),
N("마지막 가격 [yellow:2억1천만원]에도",393.45),
C(188,188,["@릭 다음에 또 봬요!"],"fail/019_삐삑 (오답 -짧은)"),
N("결국 [red:거래 불발]",475.0),
C(196,196,["@릭 찔러는 봐야죠, 그쵸?"],"fail/099_허무한 결말"),
N("진품은 세상에 [cyan:딱 4장]뿐이고",244.9,None,ext=[X("45831",4.2,1.2,fx=.5)],epilogue=True),
N("현상금은 당시 미국 [yellow:역대 최고]였대요",234.2,None,epilogue=True),
]
F=lambda a,b,cx,cy=.5,h=1:{"from":a,"to":b,"cx":cx,"cy":cy,"h":h}
fr=[F(240.43,243.5,.42),F(51.16,54.56,.5),F(37.5,40.9,.67,.39,.78),F(194.9,198.36,.57),F(393.36,395.4,.5),F(26.7,31.86,.64,.37,.74),F(178.43,185.3,.35,.39,.78),
F(204.83,206.4,.37,.42,.84),F(215.33,217.96,.67,.39,.78),F(224.63,227.7,.3,.39,.78),F(227.7,230.03,.3,.39,.78),F(307.16,316.5,.42),
F(341.66,346.1,.33,.4,.8),F(346.1,353.6,.37,.4,.8),F(357.23,361.7,.4),F(376.33,377.66,.33,.4,.8),F(377.66,381.9,.62,.4,.8),F(391,393.36,.6),
F(405.7,408.46,.41,.39,.74),F(418.63,421.33,.43,.37,.74),F(421.33,424.76,.67,.4,.8),F(426.93,432.23,.64,.4,.8),F(432.23,435.76,.5,.37,.74),
F(435.76,436.9,.7,.4,.8),F(481.2,486,.5),F(452.96,456.53,.35,.38,.74),F(474.73,481.2,.52),F(472.1,474.4,.39,.4,.8),F(244.83,249.7,.52),F(234.1,237.73,.48)]
plan={"title_lines":[{"text":"링컨 암살범을 쫓던","color":"yellow"},{"text":"전단의 소름돋는 값","color":"white"}],"credit":"","pinned_comment":"",
"upload":{"title":"링컨 암살범 수배 전단, 진짜는 2억5,200만원?!","description":"링컨 대통령 암살범을 쫓던 1865년 현상수배 전단! 손님 것은 14만원도 안 되는 복제본으로 밝혀졌는데, 비교하려고 가져온 진품에 릭이 반해 버렸습니다. 과연 살 수 있을까요? #전당포사나이들 #링컨 #현상수배 #골동품 #쇼츠",
"tags":["전당포사나이들","Pawn Stars","링컨","존윌크스부스","현상수배","전단지","미국역사","골동품","감정","릭해리슨"]},
"segments":seg,"framing":fr}
json.dump(plan,open(J+'plan.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
f=lambda a,b:{"fact":a,"source":b}
json.dump({"company":"Seller John brings a framed John Wilkes Booth wanted poster","product":"Pawn Stars clip 'John Wilkes Booth Wanted Poster Makes SERIOUS Money (Season 4)' (YouTube uEzZI5Poqvg, about 1.06M views)","facts":[
f("Booth shot Lincoln April 14, 1865; poster printed April 20 (6 days later)","on-screen caption 13-26s; transcript 42.9-47.3s"),
f("Pristine example about $100,000 (1.4억); seller asks one third, shown as $33,000 (4,620만원)","transcript 143-151s; on-screen tag 152s"),
f("Seller's poster is an early souvenir reproduction, worth under $100 (14만원)","transcript 325-354s"),
f("Expert's comparison poster is genuine; only four of this type known to exist; $100,000 reward was the highest ever issued in America at that time","transcript 224-250s"),
f("Negotiation for the genuine one: 180k / 100k / 120k / 160k / 125k / 150k final, no deal","transcript 400-456s, on-screen tags")],
"sources":["https://www.youtube.com/watch?v=uEzZI5Poqvg"],"exchange_rate":"1 USD = 1,400 KRW","epilogue_note":"No confirmed post-show sale of this exact poster; epilogue uses the broadcast only.",
"ext_clips":"Mixkit free stock: 46425 (woman visiting gallery), 45831 (woman walking through archive shelves)"},open(J+'research.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
