# 책에 들어가는 그림 (모두 직접 그린 SVG)
INK='#1d2433'; BLUE='#2456a6'; SKY='#dbe8f7'; GAM='#e8692c'; CREAM='#fff8ec'; LEAF='#4f8a5b'; GRAY='#8c95a5'; SKIN='#f6d2b3'
def svg(w,h,b,bg=None):
    r=f'<rect width="{w}" height="{h}" rx="14" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{r}{b}</svg>'
def t(x,y,s,z=15,c=INK,a='middle',w=700):
    return f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="{w}" font-family="Pretendard,sans-serif">{s}</text>'
def arrow(x1,y1,x2,y2,c=GAM,w=4):
    import math
    a=math.atan2(y2-y1,x2-x1); L=11
    p=[(x2,y2)]+[(x2-L*math.cos(a+d),y2-L*math.sin(a+d)) for d in(.5,-.5)]
    ex,ey=x2-8*math.cos(a),y2-8*math.sin(a)
    return f'<line x1="{x1}" y1="{y1}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in p)}" fill="{c}"/>'
def person(x,y,s=1,who='h',mouth='smile',view='front',legs=True):
    """who h=한결(앞치마,갈색머리) e=이든(파란 코트,검은머리). x,y = 머리 중심"""
    hair,top={'h':('#7a4a2b','#ffffff'),'e':('#20232b',BLUE)}[who]
    b=''
    if legs: b+=f'<rect x="-13" y="72" width="11" height="40" rx="4" fill="#4a5164"/><rect x="2" y="72" width="11" height="40" rx="4" fill="#4a5164"/>'
    b+=f'<path d="M-25 82 V42 Q-25 24 0 24 Q25 24 25 42 V82 Z" fill="{"#c9a27c" if who=="h" else top}" stroke="{INK}" stroke-width="1.6"/>'
    if who=='h' and view!='back': b+=f'<path d="M-15 82 V44 H15 V82 Z" fill="#fff" stroke="{INK}" stroke-width="1.2"/><path d="M-12 44 L-9 26 M12 44 L9 26" stroke="#fff" stroke-width="4"/>'
    if who=='h' and view=='back': b+='<path d="M-24 58 H24" stroke="#fff" stroke-width="5"/><path d="M-9 62 L0 57 L9 62" stroke="#fff" stroke-width="5" fill="none"/>'
    if who=='e' and view!='back': b+=f'<path d="M0 30 V82" stroke="#fff" stroke-width="1.6"/><circle cx="6" cy="50" r="2" fill="#fff"/><circle cx="6" cy="64" r="2" fill="#fff"/>'
    if view=='back': b+=f'<circle r="21" fill="{hair}" stroke="{INK}" stroke-width="1.6"/>'
    else:
        b+=f'<circle r="21" fill="{SKIN}" stroke="{INK}" stroke-width="1.6"/>'
        if who=='h': b+=f'<path d="M-21 -1 Q-23 -25 0 -25 Q23 -25 21 -1 Q14 -13 3 -13 Q-10 -12 -21 -1Z" fill="{hair}"/>'
        else: b+=f'<path d="M-21 1 Q-24 -25 0 -25 Q24 -25 21 1 Q17 -9 9 -8 L5 -13 L-1 -7 L-6 -13 L-11 -7 Q-18 -7 -21 1Z" fill="{hair}"/>'
        if view=='side':
            b+=f'<path d="M-21 -2 Q-22 14 -10 19 Q-6 4 -8 -12Z" fill="{hair}"/><circle cx="11" cy="2" r="2.3" fill="{INK}"/><path d="M20 3 l5 4 l-5 2" fill="{SKIN}" stroke="{INK}" stroke-width="1.3"/><path d="M12 12 h5" stroke="{INK}" stroke-width="1.8"/>'
        else:
            b+=f'<circle cx="-8" cy="2" r="2.4" fill="{INK}"/><circle cx="8" cy="2" r="2.4" fill="{INK}"/><circle cx="-13" cy="8" r="3" fill="#f2a58b" opacity=".6"/><circle cx="13" cy="8" r="3" fill="#f2a58b" opacity=".6"/>'
            b+={'smile':f'<path d="M-5 9 Q0 14 5 9" stroke="{INK}" stroke-width="1.8" fill="none"/>','shut':f'<path d="M-4 11 H4" stroke="{INK}" stroke-width="2"/>','talk':f'<ellipse cy="11" rx="4.5" ry="4.5" fill="#a3352c"/>'}[mouth]
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def cam(x,y,s=1,rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-16" y="-11" width="28" height="22" rx="4" fill="{INK}"/><polygon points="12,-5 24,-11 24,11 12,5" fill="{INK}"/><circle cx="-7" cy="0" r="5" fill="{SKY}"/></g>'
def magpie(x,y,s=1,flip=False):
    b=(f'<path d="M-30 12 L-92 46 L-86 54 L-22 30Z" fill="{BLUE}"/><path d="M-30 14 L-80 54 L-72 60 L-18 34Z" fill="{INK}"/>'
       f'<path d="M-4 40 L-6 62 M10 40 L10 62" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
       f'<ellipse cx="2" cy="16" rx="36" ry="27" fill="#fff" stroke="{INK}" stroke-width="2"/>'
       f'<path d="M-34 14 Q-28 -16 8 -14 Q18 10 -14 26 Q-30 26 -34 14Z" fill="{INK}"/><path d="M-26 14 Q-18 -2 4 -3 Q6 10 -14 19Z" fill="{BLUE}"/>'
       f'<path d="M2 4 Q4 -34 30 -36 Q52 -34 50 -14 Q46 8 22 10Z" fill="{INK}"/><circle cx="35" cy="-19" r="6" fill="#fff"/><circle cx="37" cy="-18" r="3" fill="{INK}"/>'
       f'<path d="M49 -20 L68 -13 L48 -9Z" fill="#454d5f"/>')
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def gam(x,y,r=16):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GAM}"/><path d="M{x-r*.6} {y-r*.75} Q{x} {y-r*1.5} {x+r*.6} {y-r*.75} Q{x} {y-r*.35} {x-r*.6} {y-r*.75}Z" fill="{LEAF}"/><path d="M{x-r*.5} {y-r*.2} q3 -5 7 -6" stroke="#ffc9a8" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
def frame(x,y,w,h,inner,fill='#fff',i=[0]):
    i[0]+=1;k=f'clip{i[0]}'
    return f'<clipPath id="{k}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/></clipPath><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}"/><g clip-path="url(#{k})">{inner}</g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="{INK}" stroke-width="2.5"/>'
def bread(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 10 Q-28 -12 0 -13 Q28 -12 22 10 Q0 15 -22 10Z" fill="#d99a4e" stroke="{INK}" stroke-width="1.6"/><path d="M-10 -8 l5 9 M1 -10 l5 10 M12 -8 l3 8" stroke="#8d5a25" stroke-width="2"/></g>'
def bubble(x,y,w,h,s,dash=False,tail=0,z=14):
    d=' stroke-dasharray="5 4"' if dash else ''
    tl=f'<path d="M{x+w/2-7} {y+h-1} l{tail} 14 l{14-tail if tail<14 else 2} -14" fill="#fff" stroke="{INK}" stroke-width="2"/>' if tail else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#fff" stroke="{INK}" stroke-width="2"{d}/>{tl}'+t(x+w/2,y+h/2+5,s,z)
F={}
# 작업 순서
steps=['이야기','주인공','콘티','영상','소리','편집','올리기']; b='<path d="M60 66 H420 Q462 66 462 112 Q462 160 420 160 H112" fill="none" stroke="#f3c9a8" stroke-width="12" stroke-linecap="round"/>'
pos=[(60,66),(180,66),(300,66),(420,66),(382,160),(247,160),(112,160)]
for i,((x,y),s) in enumerate(zip(pos,steps)): b+=f'<circle cx="{x}" cy="{y}" r="24" fill="{BLUE if i<3 else GAM if i==3 else INK}"/>'+t(x,y+7,i+1,20,'#fff')+t(x,y+44,s,15)
F['flow']=svg(500,225,b,CREAM)
# 세 토막
b=''
for i,(h,s,c) in enumerate([('처음','빵이 하나 남았다',SKY),('가운데','둘 다 그 빵이 필요하다','#fde3d3'),('끝','반으로 나눈다','#e1efe3')]):
    x=14+i*160; b+=f'<rect x="{x}" y="14" width="150" height="150" rx="12" fill="{c}"/>'+t(x+75,40,h,17)+t(x+75,150,s,13)
b+=bread(89,92,1.7)+person(214,80,.55,'h','shut',legs=False)+person(284,80,.55,'e','shut',legs=False)+bread(249,104,.8)
b+=person(374,80,.55,'h',legs=False)+person(444,80,.55,'e',legs=False)+bread(394,112,.45)+bread(424,112,.45)
F['story']=svg(498,178,b)
# 인물 시트
b=''
for j,(w,n) in enumerate([('h','한결 · 이미지 1'),('e','이든 · 이미지 2')]):
    x=12+j*240; b+=f'<rect x="{x}" y="12" width="228" height="208" rx="12" fill="{"#fdeede" if j==0 else SKY}"/>'+t(x+114,38,n,16)
    for k,(v,l) in enumerate([('front','앞'),('side','옆'),('back','뒤')]): b+=person(x+42+k*72,82,.85,w,view=v)+t(x+42+k*72,206,l,13)
F['sheet']=svg(492,232,b)
# 콘티
b=''; P=[('1. 빵 하나',bread(0,0,2),0),('2. 두 사람','',0),('3. 손이 닿는다','',0),('4. 웃는다','',0)]
def hand(x,y,f=1,c=SKIN): return f'<g transform="translate({x} {y}) scale({f} 1)"><rect x="-70" y="-10" width="52" height="22" fill="{c}"/><path d="M-20 -11 Q0 -14 12 -7 L24 -3 Q28 2 22 5 L4 6 Q-6 15 -20 12Z" fill="{SKIN}" stroke="{INK}" stroke-width="1.6"/></g>'
inn=[lambda x,y:bread(x+55,y+48,1.6),lambda x,y:person(x+30,y+34,.55,'h','shut')+person(x+80,y+34,.55,'e','shut'),lambda x,y:bread(x+55,y+66,1.1)+hand(x+35,y+42,.8,'#c9a27c')+hand(x+75,y+42,-.8,BLUE),lambda x,y:person(x+55,y+42,1.3,'e')]
for i in range(4):
    x=12+i*120; b+=frame(x,12,110,88,inn[i](x,12),CREAM)+t(x+55,122,P[i][0],14)
F['conti']=svg(492,134,b)
# 화면 크기
b=''; S=[('멀리','와이드',lambda x:person(x+55,46,.42,'e')+f'<path d="M{x} 92 H{x+110}" stroke="{LEAF}" stroke-width="4"/>'+f'<rect x="{x+6}" y="42" width="30" height="50" fill="#e5cfae"/>'),('허리까지','미디엄',lambda x:person(x+55,56,.95,'e')),('얼굴만','클로즈업',lambda x:person(x+55,66,2,'e')),('손만','인서트',lambda x:bread(x+76,70,1.2)+hand(x+38,56,1,BLUE))]
for i,(a,c,f) in enumerate(S):
    x=12+i*120; b+=frame(x,12,110,100,f(x),SKY)+t(x+55,134,a,15)+t(x+55,153,c,13,GRAY)
F['size']=svg(492,164,b)
# 높이
b=''
for i,(a,c,cy,r,py) in enumerate([('눈높이','친구처럼 편안해요',66,0,62),('아래에서','커 보이고 힘세 보여요',118,-28,50),('위에서','작고 외로워 보여요',34,28,74)]):
    x=10+i*160; b+=f'<rect x="{x}" y="10" width="152" height="146" rx="12" fill="{CREAM}"/>'+person(x+112,py,.62,'h')+cam(x+34,cy,1,r)+t(x+76,178,a,15)+t(x+76,197,c,12,GRAY)
F['angle']=svg(490,206,b)
# 움직임
b=''
for i,(a,c) in enumerate([('다가가기','돌리 인'),('따라가기','트래킹'),('고개 돌리기','팬')]):
    x=10+i*160; b+=f'<rect x="{x}" y="10" width="152" height="130" rx="12" fill="{SKY}"/>'+t(x+76,162,a,15)+t(x+76,181,c,13,GRAY)
b+=cam(40,72)+arrow(68,72,102,72)+person(132,56,.55,'h')
b+=person(230,40,.45,'e')+arrow(252,56,300,56,BLUE)+cam(224,116,.9,-90)+arrow(252,116,300,116)
b+=cam(406,116,1,-90)+'<path d="M362 74 Q406 40 446 70" fill="none" stroke="'+GAM+'" stroke-width="4" stroke-linecap="round"/>'+arrow(440,65,452,78)
F['move']=svg(490,190,b)
# 180도 선
b=f'<path d="M20 100 H472" stroke="{GAM}" stroke-width="4" stroke-dasharray="10 8"/>'+person(150,78,.7,'h',legs=False)+person(342,78,.7,'e',legs=False)
b+=f'<path d="M60 112 Q246 300 432 112Z" fill="#e1efe3"/>'+cam(150,172,1,-65)+cam(246,186,1,-90)+cam(342,172,1,-115)+t(246,150,'카메라는 이쪽에만',14,LEAF)
b+=cam(246,28,1,90)+f'<path d="M226 8 l40 40 M266 8 l-40 40" stroke="#c4281c" stroke-width="5"/>'+t(330,30,'넘어가면 헷갈려요',13,'#c4281c')
F['line']=svg(492,226,b,CREAM)
# 설렘 시간표
b=''; T=[('손끝',2,'손이 닿는다',SKY),('얼굴',3,'숨을 멈춘다','#fde3d3'),('조용히',2,'아무 말 없음','#ececf1'),('반응',3,'살짝 웃는다','#e1efe3')]; x=12;s0=0
for a,n,c,col in T:
    w=n*46.8; b+=f'<rect x="{x:.1f}" y="14" width="{w-5:.1f}" height="74" rx="10" fill="{col}"/>'+t(x+w/2-2,46,a,17)+t(x+w/2-2,70,c,12.5)+t(x,108,f'{s0}초',13,GRAY,'start'); x+=w; s0+=n
b+=t(480,108,'10초',13,GRAY,'end'); F['time']=svg(492,118,b)
# 말 세 가지
b=''
for i,(a,c) in enumerate([('대사','입이 움직여요'),('속마음','입을 다물어요'),('화면 밖 목소리','말하는 사람이 안 보여요')]):
    x=10+i*160; b+=f'<rect x="{x}" y="10" width="152" height="164" rx="12" fill="{[CREAM,SKY,"#ececf1"][i]}"/>'+t(x+76,196,a,16)+t(x+76,215,c,12.5,GRAY)
b+=bubble(28,22,116,30,'빵 드릴까요?',tail=5)+person(86,97,.92,'h','talk',legs=False)+bubble(188,22,116,30,'떨린다…',dash=True)+f'<circle cx="246" cy="60" r="4" fill="#fff" stroke="{INK}" stroke-width="2"/>'+person(246,97,.92,'e','shut',legs=False)
b+=bubble(334,22,100,30,'계세요?')+arrow(338,68,364,86,GRAY,3)+person(414,97,.92,'h','shut',legs=False)
F['voice']=svg(490,224,b)
# 수정 4갈래
b=''
for i,(a,c1,c2,col) in enumerate([('그대로 쓰기','잘 나왔어요','돈 0원','#4f8a5b'),('편집하기','글자·소리·길이','돈이 거의 안 들어요',BLUE),('조금 고치기','옷이나 물건 하나','돈이 들어요','#c98a12'),('다시 만들기','얼굴이 바뀌었어요','돈이 또 들어요','#c4431c')]):
    y=12+i*50; b+=f'<rect x="12" y="{y}" width="468" height="42" rx="10" fill="{col}"/>'+t(28,y+27,f'{i+1}. {a}',16,'#fff','start')+t(262,y+27,c1,14,'#fff')+t(466,y+27,c2,13,'#fff','end',500)
F['fix']=svg(492,216,b)
# 프롬프트 샌드위치
b=''
L=[('누가','얼굴 · 옷 · 자리','#d99a4e'),('어디서','장소 · 시간 · 빛','#7fb069'),('무엇을','행동은 순서대로','#e8692c'),('어떻게 찍어','화면 크기 · 카메라','#f2c14e'),('무슨 소리','대사 · 주변 소리','#b9d6f2'),('하지 마','글자 · 얼굴 변화','#d99a4e')]
for i,(a,c,col) in enumerate(L):
    y=14+i*38; r=18 if i in(0,5) else 7; k=0 if i in (0,5) else 10
    b+=f'<rect x="{28+k}" y="{y}" width="{250-2*k}" height="33" rx="{r}" fill="{col}"/>'+t(153,y+23,a,17)+t(300,y+22,c,15,INK,'start',500)
F['sand']=svg(492,250,b,CREAM)
def cover():
    b=f'<rect width="600" height="860" fill="{BLUE}"/><circle cx="455" cy="250" r="225" fill="#2f67bd"/>'
    b+=f'<path d="M-10 640 Q200 590 330 612 T610 560" fill="none" stroke="#5a3d2b" stroke-width="20" stroke-linecap="round"/><path d="M400 602 Q450 650 470 700" fill="none" stroke="#5a3d2b" stroke-width="9" stroke-linecap="round"/><path d="M120 612 Q110 650 92 676" fill="none" stroke="#5a3d2b" stroke-width="8"/>'
    b+=gam(474,728,38)+gam(88,702,30)+magpie(290,492,1.95)
    b+=f'<g transform="translate(452 418) rotate(8)"><rect x="-62" y="-32" width="124" height="84" rx="8" fill="#fff"/><path d="M-62 -34 L58 -58 L62 -38 L-58 -14Z" fill="{INK}"/><path d="M-40 -38 l14 14 M-12 -44 l14 14 M16 -50 l14 14" stroke="#fff" stroke-width="7"/><path d="M-14 -4 L-14 36 L22 16Z" fill="{GAM}"/></g>'
    f='font-family="Jua,Pretendard,sans-serif"'
    b+=f'<text x="46" y="118" font-size="76" fill="#fff" {f}>나도 만든다</text><text x="46" y="206" font-size="76" fill="#ffd9a8" {f}>AI 드라마</text><text x="48" y="256" font-size="25" fill="#fff" {f}>까치와 함께 배우는 열두 걸음</text><text x="48" y="818" font-size="25" fill="#fff" {f}>까치AI스튜디오</text>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 860">{b}</svg>'
F['cover']=cover()
F['bird']=svg(180,130,magpie(98,58,1))
