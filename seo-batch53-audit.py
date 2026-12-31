import re,os,json,html,glob,itertools
src=open('seo-batch52-verify.py',encoding='utf-8').read()
m=re.search(r"^STOP = .*$",src,re.M)
STOP=eval(m.group(0).split('=',1)[1].strip())
def visible(h):
    h=re.sub(r'<script.*?</script>',' ',h,flags=re.S|re.I)
    h=re.sub(r'<style.*?</style>',' ',h,flags=re.S|re.I)
    return html.unescape(re.sub(r'<[^>]+>',' ',h))
def toks(h):
    return set(t for t in re.findall(r'[^\W_]+',visible(h).lower(),flags=re.UNICODE) if len(t)>2 and t not in STOP)
def grab(pat,h):
    x=re.search(pat,h,re.S|re.I)
    return html.unescape(re.sub(r'<[^>]+>',' ',x.group(1))).strip() if x else ''
prods=sorted(glob.glob('produits/*/index.html'))
ed=[p for p in prods if any(k in p for k in ['coursera','edx','duolingo','grammarly'])]
targets=ed+['produits/grok-maroc/index.html']
lines=[]
lines.append('produits count '+str(len(prods)))
lines.append('produits '+' '.join(p.split('/')[1] for p in prods))
lines.append('education '+' '.join(targets))
data={}
for p in targets:
    h=open(p,encoding='utf-8').read(); data[p]=toks(h)
    lines.append(p+' words='+str(len(visible(h).split()))+' tokens='+str(len(data[p])))
    lines.append(' title='+grab(r'<title>(.*?)</title>',h))
    lines.append(' h1='+grab(r'<h1[^>]*>(.*?)</h1>',h))
    lines.append(' meta='+grab(r'<meta name="description" content="([^"]*)"',h))
    lines.append(' h2='+' | '.join(html.unescape(re.sub(r'<[^>]+>',' ',x)).strip() for x in re.findall(r'<h2[^>]*>(.*?)</h2>',h,re.S)))
    lines.append(' imgs='+' ;; '.join(re.findall(r'<img[^>]*>',h)[:3]))
    lines.append(' wa='+' ;; '.join(re.findall(r'href="(https://wa\.me/[^"]*)"',h)[:2]))
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,re.S):
        try:
            j=json.loads(b); lines.append(' ld type='+str(j.get('@type'))+' keys='+','.join(j.keys())+' name='+str(j.get('name',''))[:120]+' offers='+json.dumps(j.get('offers'),ensure_ascii=False)[:200]+' dateModified='+str(j.get('dateModified')))
        except Exception as e: lines.append(' ld INVALID '+str(e))
    lines.append(' main_open='+str(bool(re.search(r'<main',h)))+' footer='+str(bool(re.search(r'<footer',h))))
for a,b in itertools.combinations(targets,2):
    j=len(data[a]&data[b])/len(data[a]|data[b]) if data[a]|data[b] else 0
    lines.append('SIM %.4f %s %s'%(j,a,b))
alldata={p:toks(open(p,encoding='utf-8').read()) for p in prods}
pairs=sorted(((len(alldata[a]&alldata[b])/len(alldata[a]|alldata[b]),a,b) for a,b in itertools.combinations(prods,2)),reverse=True)
lines.append('TOP10 all produits')
for j,a,b in pairs[:10]: lines.append(' %.4f %s %s'%(j,a,b))
# sitemap + contradictions baseline
sm=open('sitemap.xml',encoding='utf-8').read()
urls=re.findall(r'<loc>([^<]+)</loc>',sm)
lines.append('sitemap urls '+str(len(urls)))
open('seo-batch53-audit-before.txt','w',encoding='utf-8').write('\n'.join(lines)+'\n')
print('\n'.join(lines))
