import re, markdown, sys, json
D='/home/user/exam/writing-final/'
def fix(s):
    L=s.split('\n');o=[]
    kind=lambda x:'t' if x.lstrip().startswith('|') else ('l' if re.match(r'\s*(- |\d+\. )',x) else ('b' if x.startswith('>') else ''))
    for x in L:
        if o and o[-1].strip() and kind(x) and kind(o[-1])!=kind(x) and not (kind(x)=='l' and o[-1].startswith('  ')):
            o.append('')
        o.append(x)
    return '\n'.join(o)
def md(s):
    s=re.sub(r'^  (?=- )','    ',s.replace('<','&lt;'),flags=re.M)
    s=fix(s)
    h=markdown.markdown(s,extensions=['tables'])
    h=re.sub(r'<table>',r'<div class="scroll"><table>',h)
    h=h.replace('</table>','</table></div>')
    return h
q=open(D+'예상문제.md').read()
probs=q.split('## 문제',1)[1].split('## 모범답안 · 채점 포인트')[0]
ans=q.split('## 모범답안 · 채점 포인트',1)[1]
def parts(s):
    out=re.split(r'^### 【문제 (\d)】(.*)$',s,flags=re.M)
    res={}
    for i in range(1,len(out),3):
        body=out[i+2].strip().strip('-').strip()
        body=re.sub(r'\n---\s*$','',body).strip()
        res[int(out[i])]=(out[i+1].strip(),body)
    return res
P=parts(probs); A=parts(ans)
cards=[]
for n in sorted(P):
    title,body=P[n]
    m=re.match(r'(.*?)\s*\((\d+)점\)',title)
    name,pts=m.group(1),m.group(2)
    cards.append(f'''<article class="q" id="q{n}"><header><span class="no">{n}</span><h2>{name}</h2><span class="pts">{pts}점</span></header>
<div class="body">{md(body)}</div>
<details class="ans"><summary>모범답안 · 채점 포인트</summary><div class="body">{md(A[n][1])}</div></details></article>''')
s=open(D+'요약집.md').read()
s=s.split('\n---\n',1)[1]
secs=re.split(r'^## (.*)$',s,flags=re.M)
toc=[];sh=[]
for i in range(1,len(secs),2):
    t=secs[i].strip(); k=(i+1)//2
    body=secs[i+1].strip()
    body=re.sub(r'\n---\s*$','',body).strip()
    star='★' in t; t2=t.replace('★','').strip()
    toc.append(f'<button type="button" data-go="s{k}" class="{"hot" if star else ""}">{t2}</button>')
    sh.append(f'<section class="sum{" hot" if star else ""}" id="s{k}"><h2>{t2}{"<span class=must>무조건 출제</span>" if star else ""}</h2>{md(body)}</section>')
r=open(D+'요약연습.md').read()
chk=r.split('## 요약문 답안 작성 체크리스트',1)[1]
ps=re.split(r'^## 연습 (\d)\. (.*)$',r.split('## 요약문 답안 작성 체크리스트')[0],flags=re.M)
prac=[]
for i in range(1,len(ps),3):
    n=ps[i];t=ps[i+1].strip();b=ps[i+2]
    ji=b.split('### 지문',1)[1].split('### 모범 풀이')[0].strip()
    so=b.split('### 모범 풀이',1)[1].strip()
    prac.append(f'''<article class="q pr" id="p{n}"><header><span class="no">{n}</span><h2>{t}</h2></header>
<div class="body">{md(ji)}</div>
<label class="lab" for="my{n}">내 요약문 <span class="cnt" data-for="my{n}"></span></label>
<textarea id="my{n}" rows="6" placeholder="6단계를 거쳐 4~5문장으로 써 보세요."></textarea>
<details class="ans"><summary>모범 풀이 (6단계)</summary><div class="body">{md(so)}</div></details></article>''')
tpl=open(''+D+'template.html').read()
out=tpl.replace('%%CARDS%%','\n'.join(cards)).replace('%%TOC%%',''.join(toc)).replace('%%SUM%%','\n'.join(sh)).replace('%%PRAC%%','\n'.join(prac)).replace('%%CHK%%',md(chk.strip()))
open(D+'index.html','w').write(out)
print(len(out))
