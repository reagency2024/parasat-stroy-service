import re, html, os
from keywords import KW
def norm(t): return re.sub(r'[^a-zа-я0-9 ]',' ',t.lower().replace('ё','е'))
def stem(w): return w if len(w)<=4 else w[:max(4,len(w)-2)]
pages={}
for f in os.listdir('site'):
    if f.endswith('.html'):
        h=open('site/'+f,encoding='utf-8').read()
        h=re.sub(r'<script.*?</script>|<svg.*?</svg>','',h,flags=re.S)
        body=h.split('<main id="main">')[-1].split('</main>')[0]
        title=re.search(r'<title>(.*?)</title>',h).group(1)
        blocks=re.findall(r'<(?:p|li|h1|h2|h3|dd|td|summary|span|b|a|blockquote)[^>]*>(.*?)</',body,flags=re.S)+[title]
        pages[f[:-5]]=[norm(html.unescape(re.sub('<[^>]+>',' ',b))) for b in blocks]
seen=set(); res=[]
for k,t,s in KW:
    if k in seen: continue
    seen.add(k)
    slug=s.replace('blog/','blog-')
    toks=[stem(w) for w in norm(k).split() if w not in ('в','и','на','с','по','за','для','под','до','из','о','от','без','во')]
    exact=any(norm(k) in ' '.join(pages.get(slug,[])) for _ in [0])
    def hit(bl): return all(re.search(r'\b'+re.escape(tk),bl) for tk in toks)
    onpage=any(hit(b) for b in pages.get(slug,[]))
    anywhere=onpage or any(hit(b) for p in pages.values() for b in p)
    res.append((k,t,slug,exact,onpage,anywhere))
from collections import Counter
print('unique',len(res),'tiers',Counter(r[1] for r in res))
print('exact on target',sum(r[3] for r in res),'wordform on target',sum(r[4] for r in res),'anywhere',sum(r[5] for r in res))
miss=[r for r in res if not r[4]]
for r in miss: print('MISS',r[2],'|',r[0])
import csv
with open('/home/claude/parasat/semantic-core.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';'); w.writerow(['Ключевая фраза','Частотность (оценка)','Целевая страница','Точное вхождение','Вхождение в словоформе'])
    order={'ВЧ':0,'СЧ':1,'НЧ':2}
    for k,t,s,ex,op,an in sorted(res,key=lambda r:(order[r[1]],r[2])):
        w.writerow([k,t,s+'.html',('да' if ex else 'нет'),('да' if op else 'нет')])
