import re,html,os,sys,json,zipfile,uuid,subprocess,shutil
from figs import F,INK,BLUE,GAM
FD=sys.argv[1]; WORK=sys.argv[2]; OUT=os.path.abspath('..')
os.makedirs(WORK,exist_ok=True)
TITLE='나도 만든다 AI 드라마'; SUB='까치와 함께 배우는 열두 걸음'; AUTH='까치AI스튜디오'
inl=lambda s:re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',html.escape(s,quote=False))
def fig(n,cap,mode): 
    g=F[n] if mode=='pdf' else f'<img src="img/{n}.png" alt="{html.escape(cap)}"/>'
    return f'<div class="fig">{g}<p class="cap">{inl(cap)}</p></div>'
bird=lambda m:F['bird'] if m=='pdf' else '<img src="img/bird.png" alt=""/>'
def parse(mode):
    ch=[];cur=None;L=open('원고.txt',encoding='utf8').read().split('\n');i=0
    while i<len(L):
        l=L[i]; i+=1
        if not l: continue
        c,r=l[0],l[1:]
        def grab(ch_):
            global_i=[r]; nonlocal i
            while i<len(L) and L[i][:1]==ch_: global_i.append(L[i][1:]); i+=1
            return global_i
        if c=='@': n,t,s=r.split('|'); cur=dict(n=int(n),t=t,s=s,b=[]); ch.append(cur); continue
        if c=='#': o=f'<h2>{inl(r)}</h2>'
        elif c=='~': n,cap=r.split('|'); o=fig(n,cap,mode)
        elif c=='!': o=f'<div class="tip"><div class="bird">{bird(mode)}</div><div class="say"><p class="lab">까치의 한마디</p><p>{inl(r)}</p></div></div>'
        elif c=='?': o=f'<div class="do"><p class="lab">해 보기</p><p>{inl(r)}</p></div>'
        elif c=='=': o=f'<div class="sum"><p class="lab">한 줄 정리</p><p>{inl(r)}</p></div>'
        elif c=='>': o='<div class="note">'+''.join(f'<p>{inl(x)}</p>' for x in grab('>'))+'</div>'
        elif c=='-': o='<ul>'+''.join(f'<li>{inl(x)}</li>' for x in grab('-'))+'</ul>'
        elif c=='+': o='<ol>'+''.join(f'<li>{inl(x)}</li>' for x in grab('+'))+'</ol>'
        elif c=='|':
            R=[x.split('|') for x in grab('|')]
            o='<table><thead><tr>'+''.join(f'<th>{inl(x)}</th>' for x in R[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{inl(x)}</td>' for x in q)+'</tr>' for q in R[1:])+'</tbody></table>'
        else: o=f'<p>{inl(l)}</p>'
        cur['b'].append(o)
    return ch
card=lambda t,k,e:f'<div class="card"><h3>{t}</h3><p>{k}</p><pre>{html.escape(e)}</pre></div>'
CARDS='<h1>바로 쓰는 프롬프트 카드</h1><p>[ ] 안만 내 이야기에 맞게 바꾸세요. 먼저 <strong>카드 1</strong>을 쓰고, 그 아래에 필요한 카드를 하나 붙이면 돼요.</p>'+card('카드 1. 항상 넣는 약속','얼굴, 옷, 자리, 사람 수를 지켜 달라는 말이에요.','''IMAGE 1 is HANGYEOL only: brown shirt, white apron, screen left.
IMAGE 2 is EDEN only: blue coat, screen right.
Exactly two adults in frame. Each person appears once.
Keep each face, hair and outfit the same from start to end.
Never swap or merge the two people.
Place: [small bakery, evening, warm light].
No on-screen text or subtitles.''')+card('카드 2. 말하는 컷','한 사람만 말하고, 다른 사람은 들어요.','''Only [EDEN] speaks, in natural Korean: "[이 빵, 같이 먹을래요?]"
[HANGYEOL] listens with his lips closed.
After the line, hold his quiet reaction for 2 seconds.''')+card('카드 3. 속마음 컷','속마음 문장은 여기에 쓰지 않아요. 편집할 때 넣어요.','''No one speaks. [HANGYEOL]'s lips stay closed the whole time.
He only breathes and lowers his eyes.
No voice in the audio, only soft room sound.''')+card('카드 4. 설레는 10초','손끝, 얼굴, 조용한 시간, 반응 순서예요.','''[0-2s] Close-up of two hands reaching for the same bread. Fingertips touch.
[2-5s] Eye-level close-up of [HANGYEOL]. He holds his breath.
[5-7s] Silence. No one moves or speaks.
[7-10s] Close-up of [EDEN]. He slowly smiles. Camera stays still.
Sound: quiet bakery, a paper bag rustling. No music.''')+card('카드 5. 한 가지만 고치기','이미 만든 영상에서 하나만 바꾸고 싶을 때 써요.','''Change only [EDEN]'s [black coat] to [a blue coat].
Keep everything else exactly the same:
faces, hair, movement, camera, light and background.''')
CHECK='<h1>마지막 확인표</h1><p>컷을 고르기 전에 하나씩 확인하세요.</p><ul class="check">'+''.join(f'<li>{x}</li>' for x in ['주인공 얼굴이 인물 시트와 같나요?','옷과 머리가 앞 컷과 같나요?','화면 속 사람 수가 맞나요?','왼쪽과 오른쪽 자리가 그대로인가요?','말하는 사람의 입만 움직이나요?','속마음 컷에서는 입을 다물고 있나요?','손가락과 물건이 이상하지 않나요?','깨진 글자가 없나요?','중요한 말 뒤에 기다리는 시간이 있나요?','AI로 만들었다고 알렸나요?'])+'</ul>'
WORDS='<h1>쉬운 낱말 사전</h1><dl>'+''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a,b in [('내레이션','화면 속 사람이 입을 움직이지 않고 들려주는 목소리.'),('돌리 인','카메라가 앞으로 다가가는 것.'),('리액션','다른 사람의 말이나 행동에 보이는 반응.'),('인물 시트','한 사람의 앞, 옆, 뒤를 모아 둔 그림.'),('인서트','손이나 물건을 크게 보여 주는 컷.'),('컷','끊지 않고 이어지는 영상 한 조각.'),('콘티','장면을 만화처럼 칸에 그린 계획표.'),('크레딧','AI 프로그램에서 쓰는 포인트.'),('클로즈업','얼굴을 크게 보여 주는 것.'),('트래킹','움직이는 사람을 카메라가 따라가는 것.'),('프롬프트','AI에게 보내는 부탁 글.'),('화면 밖 목소리','말하는 사람이 화면에 보이지 않는 목소리.')])+'</dl>'
TOOLS='<h1>어떤 프로그램을 쓰나요?</h1><p>프로그램은 자주 바뀌어요. 이름을 외우기보다 <strong>무슨 일을 하는지</strong> 알아 두세요. 아래는 2026년 12월에 쓰이는 예시예요.</p><table><thead><tr><th>하는 일</th><th>예시</th></tr></thead><tbody><tr><td>이야기 다듬기</td><td>Claude, ChatGPT</td></tr><tr><td>그림과 영상 만들기</td><td>Kling, Seedance, Veo, Higgsfield</td></tr><tr><td>영상 일부 고치기</td><td>Runway</td></tr><tr><td>목소리와 소리</td><td>ElevenLabs</td></tr><tr><td>자르고 잇기</td><td>CapCut</td></tr></tbody></table><p>처음에는 <strong>영상 하나, 편집 하나</strong>만 골라 연습하세요. 값과 나이 제한, 작품을 팔아도 되는지는 각 프로그램의 안내에서 확인하세요.</p>'
MINE='<h1>나의 드라마 공책</h1><p>여기에 내 이야기를 적어 보세요.</p>'+''.join(f'<div class="blank"><p>{a}</p>{"<div class=ln></div>"*n}</div>'.replace('class=ln','class="ln"') for a,n in [('제목',1),('한 줄 이야기',1),('주인공 1 (머리, 옷, 버릇, 자리)',2),('주인공 2 (머리, 옷, 버릇, 자리)',2),('처음 / 가운데 / 끝',2),('첫 3초에 보여 줄 장면',2)])
COLO=f'<h1>이 책에 대하여</h1><p><strong>{TITLE}</strong><br/>{SUB}</p><p>지은이: {AUTH}<br/>만든 때: 2026년 12월 (초판)</p><p>글과 그림은 AI(Claude)의 도움을 받아 만들었습니다. 〈마지막 빵 하나〉의 인물과 이야기는 지어낸 것입니다.</p><p>글꼴: 배달의민족 주아체, Pretendard (SIL Open Font License)</p><h2>참고한 자료</h2><ul><li>Google Cloud, Veo 3.1 프롬프트 안내</li><li>Kling AI, Kling VIDEO 3.0 Omni 안내</li><li>fal, Seedance 2.5 프롬프트 안내</li><li>Runware, Runway Aleph 2.0 영상 편집 안내</li><li>YouTube 고객센터, 생성형 AI 콘텐츠 사용 공개</li></ul><p>프로그램의 기능, 값, 올리는 규칙은 바뀔 수 있습니다. 쓰기 전에 공식 안내를 확인하세요.</p>'
INTRO='<h1>이 책을 읽는 법</h1><p>안녕하세요! 저는 길잡이 까치예요. 이 책은 AI로 드라마를 만들어 보고 싶은 <strong>모든 초보자</strong>를 위한 책이에요. 어려운 말은 쉬운 말로 풀었어요.</p><p>책에는 세 가지 상자가 나와요.</p><div class="tip"><div class="bird">%s</div><div class="say"><p class="lab">까치의 한마디</p><p>꼭 기억하면 좋은 비법이에요.</p></div></div><div class="do"><p class="lab">해 보기</p><p>직접 해 보는 연습이에요. 종이와 연필만 있으면 돼요.</p></div><div class="sum"><p class="lab">한 줄 정리</p><p>바쁘면 이것만 읽어도 괜찮아요.</p></div><p>하루에 한 걸음씩, 열두 걸음만 걸어 보세요. 마지막에는 나만의 드라마 계획이 생겨요.</p>'
BACK=[('cards','바로 쓰는 프롬프트 카드',CARDS),('check','마지막 확인표',CHECK),('tools','어떤 프로그램을 쓰나요?',TOOLS),('words','쉬운 낱말 사전',WORDS),('mine','나의 드라마 공책',MINE),('about','이 책에 대하여',COLO)]
CSS=f'''
body{{color:{INK};word-break:keep-all;overflow-wrap:break-word;line-height:1.7}}
p{{margin:0 0 .75em}} h1{{font-size:1.75em;line-height:1.3;margin:0 0 .7em;color:{BLUE};font-weight:400}}
h2{{font-size:1.28em;line-height:1.35;margin:1.5em 0 .5em;color:{BLUE};font-weight:400;break-after:avoid;page-break-after:avoid}}
h3{{font-size:1.1em;margin:0 0 .2em;font-weight:400;color:{BLUE};break-after:avoid}}
ul,ol{{margin:0 0 .9em;padding-left:1.4em;break-inside:avoid}} .note{{break-before:avoid}} li{{margin-bottom:.35em}}
.fig{{margin:.9em 0 1em;text-align:center;break-inside:avoid;page-break-inside:avoid}} .fig svg,.fig img{{width:100%;height:auto;display:block}} .cap{{font-size:.82em;color:#5d6677;margin:.3em 0 0}}
.tip,.do,.sum,.note,.card{{border-radius:12px;padding:.8em 1em;margin:1em 0;break-inside:avoid;page-break-inside:avoid}}
.tip p:last-child,.do p:last-child,.sum p:last-child,.note p:last-child{{margin-bottom:0}} .lab{{font-size:.92em;margin:0 0 .15em}}
.tip{{background:#dbe8f7}} .tip .lab{{color:{BLUE}}} .bird{{float:left;width:4.6em;margin:.2em .8em 0 0}} .bird svg,.bird img{{width:100%;display:block}} .say{{overflow:hidden}}
.do{{background:#fde3d3}} .do .lab{{color:#b1450f}} .sum{{background:{INK};color:#fff}} .sum .lab{{color:#ffd9a8}}
.note{{background:#fff8ec;border:1.5px dashed #d9a877}} .note p{{margin:0 0 .3em}}
table{{width:100%;border-collapse:collapse;margin:.6em 0 1.1em;font-size:.93em;line-height:1.5}} tr{{break-inside:avoid}} th{{background:{BLUE};color:#fff;text-align:left;padding:.45em .6em}} td{{padding:.5em .6em;border-bottom:1px solid #c9d3e2;vertical-align:top}}
.card{{border:1.5px solid #b9c9e0;background:#fff}} .card p{{margin:0 0 .5em;font-size:.93em}} pre{{white-space:pre-wrap;word-break:normal;overflow-wrap:anywhere;background:#f0f4fa;border-radius:8px;padding:.7em .8em;margin:0;font-size:.8em;line-height:1.55}}
.check{{list-style:none;padding:0}} .check li{{padding:.5em 0 .5em 1.9em;border-bottom:1px solid #c9d3e2;position:relative;margin:0}} .check li::before{{content:"";position:absolute;left:.2em;top:.75em;width:.9em;height:.9em;border:2px solid {BLUE};border-radius:3px}}
dt{{color:{BLUE};font-weight:700;margin-top:.45em;line-height:1.5}} dd{{margin:0;line-height:1.5}} .blank{{break-inside:avoid;margin-bottom:1em}} .blank p{{margin:0;font-weight:700}} .ln{{border-bottom:1.5px solid #b9c2d0;height:1.9em}}
.lead{{font-size:1.05em;color:#5d6677}}
'''
def pdfhtml(pages):
    ch=parse('pdf'); X=[('intro','이 책을 읽는 법')]+[(f'c{c["n"]}',c) for c in ch]+[(a,b) for a,b,_ in BACK]
    toc='<h1>차례</h1><div class="toc">'+''.join(f'<a href="#{k}"><span class="tn">{v["n"] if isinstance(v,dict) else ""}</span><span class="tt">{v["t"] if isinstance(v,dict) else v}</span><span class="tp">{pages.get(k,"")}</span></a>' for k,v in X)+'</div>'
    b=f'<section class="cover">{F["cover"]}</section><section class="pg" id="intro">{INTRO%F["bird"]}</section><section class="pg">{toc}</section>'
    for c in ch:
        col=[BLUE,'#b8480f','#2f6b45'][(c['n']-1)%3]
        b+=f'<section class="open" id="c{c["n"]}" style="background:{col}"><div class="num">{c["n"]}</div><div class="ot">{c["t"]}</div><div class="os">{c["s"]}</div><div class="ob">{F["bird"]}</div></section><section class="pg">'+''.join(c['b'])+'</section>'
    b+=''.join(f'<section class="pg" id="{a}">{c}</section>' for a,_,c in BACK)
    css=f'''@font-face{{font-family:Pretendard;src:url(file://{FD}/PretendardVariable.ttf);font-weight:100 900}}
@page{{size:148mm 210mm;margin:16mm 15mm 17mm;@bottom-center{{content:counter(page);font:9pt Pretendard;color:#5d6677}}}} @page full{{margin:0;@bottom-center{{content:none}}}}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact}} html{{font-family:Pretendard,sans-serif;font-size:11.2pt}} body{{margin:0}}
h1,h2,h3,.lab,.num,.ot,.os{{font-family:Jua,Pretendard}}
.cover,.open{{page:full;width:148mm;height:210mm;break-after:page;overflow:hidden;position:relative}} .cover svg{{width:148mm;height:212.2mm;display:block}}
.pg{{break-after:page}} .pg:last-child{{break-after:auto}} .open{{color:#fff;padding:26mm 17mm}} .num{{font-size:120pt;line-height:1;opacity:.95}} .ot{{font-size:34pt;line-height:1.25;margin-top:10mm}} .os{{font-size:15pt;line-height:1.55;margin-top:5mm;max-width:100mm}} .ob{{position:absolute;right:12mm;bottom:14mm;width:62mm;background:#ffffff;border-radius:50%;padding:12mm 7mm}}
.toc a{{display:flex;color:{INK};text-decoration:none;padding:.2em 0;border-bottom:1px solid #d7deea;line-height:1.5}} .tn{{width:2.2em;color:{BLUE};font-weight:700}} .tt{{flex:1}} .tp{{color:#5d6677}}'''
    return f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{TITLE}</title><meta name="author" content="{AUTH}"><link rel="stylesheet" href="file://{FD}/jua/index.css"><style>{CSS}{css}</style></head><body>{b}</body></html>', [k for k,_ in X]
JS='''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://%s/b.html');await p.evaluate(()=>document.fonts.ready);await p.pdf({path:'%s/b.pdf',preferCSSPageSize:true,printBackground:true,outline:false,tagged:true});
if(%s){const F=JSON.parse(require('fs').readFileSync('%s/figs.json'));const q=await b.newPage({deviceScaleFactor:2.4});
await q.goto('file://%s/b.html');for(const [k,s] of Object.entries(F)){await q.evaluate(s=>{document.body.innerHTML='<div id=z style="width:'+(s.includes('0 0 600 860')?600:s.includes('0 0 180')?180:500)+'px">'+s+'</div>';document.documentElement.style.background='transparent'},s);await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(80);await (await q.$('#z svg')).screenshot({path:'%s/img/'+k+'.png',omitBackground:k!='cover'})}}
await b.close()})()'''
def run(shots): 
    open(f'{WORK}/r.js','w').write(JS%(WORK,WORK,'true' if shots else 'false',WORK,WORK,WORK)); subprocess.run(['node',f'{WORK}/r.js'],check=True)
os.makedirs(f'{WORK}/img',exist_ok=True); json.dump(F,open(f'{WORK}/figs.json','w'))
h,keys=pdfhtml({}); open(f'{WORK}/b.html','w').write(h); run(True)
txt=subprocess.run(['pdftotext','-layout',f'{WORK}/b.pdf','-'],capture_output=True,text=True).stdout.split('\f')
pg={}; ch=parse('pdf'); norm=lambda s:re.sub(r'\s','',s)
for k in keys:
    name={'intro':'이 책을 읽는 법',**{f'c{c["n"]}':c['s'] for c in ch},**{a:b for a,b,_ in BACK}}[k]
    for i,t in enumerate(txt):
        if '차례' in t[:200]: continue
        if (norm(name) in norm(t)) if k[0]=='c' and k[1:].isdigit() else norm(t).startswith(norm(name)): pg[k]=i+1;break
print(pg); assert len(pg)==len(keys)
h,_=pdfhtml(pg); open(f'{WORK}/b.html','w').write(h); run(False); shutil.copy(f'{WORK}/b.pdf',f'{OUT}/나도_만든다_AI_드라마.pdf')
# EPUB
xh=lambda t,b,c='':f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="ko" lang="ko"><head><title>{t}</title><link rel="stylesheet" type="text/css" href="s.css"/></head><body{c}>{b}</body></html>'
D=[('intro','이 책을 읽는 법',INTRO%bird('e'))]+[(f'c{c["n"]}',f'{c["n"]}. {c["t"]}',f'<h1>{c["n"]}. {c["t"]}</h1><p class="lead">{c["s"]}</p>'+''.join(c['b'])) for c in parse('epub')]+BACK
f={'cover.xhtml':xh(TITLE,f'<div style="text-align:center"><img src="img/cover.png" alt="{TITLE}, {SUB}" style="max-width:100%;max-height:100vh"/></div>'),'s.css':CSS,
'nav.xhtml':xh('차례','<nav epub:type="toc" id="toc"><h1>차례</h1><ol style="list-style:none;padding:0">'+''.join(f'<li><a href="{k}.xhtml">{t}</a></li>' for k,t,_ in D)+'</ol></nav>')}
for k,t,b in D: f[k+'.xhtml']=xh(t,b.replace('<br>','<br/>'))
im=[x for x in F]; uid='urn:uuid:'+str(uuid.uuid5(uuid.NAMESPACE_URL,'kkachi-ai-drama-1'))
man=''.join(f'<item id="{k}" href="{k}.xhtml" media-type="application/xhtml+xml"/>' for k,_,_ in D)+''.join(f'<item id="i-{x}" href="img/{x}.png" media-type="image/png"{" properties=%scover-image%s"%(chr(34),chr(34)) if x=="cover" else ""}/>' for x in im)
f['b.opf']=f'<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="u" xml:lang="ko"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="u">{uid}</dc:identifier><dc:title>{TITLE}: {SUB}</dc:title><dc:creator>{AUTH}</dc:creator><dc:language>ko</dc:language><meta property="dcterms:modified">2026-12-31T00:00:00Z</meta></metadata><manifest><item id="cv" href="cover.xhtml" media-type="application/xhtml+xml"/><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="css" href="s.css" media-type="text/css"/>{man}</manifest><spine><itemref idref="cv"/><itemref idref="nav"/>'+''.join(f'<itemref idref="{k}"/>' for k,_,_ in D)+'</spine></package>'
with zipfile.ZipFile(f'{OUT}/나도_만든다_AI_드라마.epub','w') as z:
    z.writestr('mimetype','application/epub+zip',zipfile.ZIP_STORED)
    z.writestr('META-INF/container.xml','<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="O/b.opf" media-type="application/oebps-package+xml"/></rootfiles></container>',zipfile.ZIP_DEFLATED)
    for n,c in f.items(): z.writestr('O/'+n,c,zipfile.ZIP_DEFLATED)
    for x in im: z.write(f'{WORK}/img/{x}.png',f'O/img/{x}.png',zipfile.ZIP_STORED)
