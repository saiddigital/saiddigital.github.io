import re,json,html,itertools,collections,urllib.request,concurrent.futures
src=open('seo-batch52-verify.py',encoding='utf-8').read()
STOP=eval(re.search(r'^STOP = .*$',src,re.M).group(0).split('=',1)[1].strip())
BASE='https://saiddigital.dpdns.org'
def fetch(u):
    req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req,timeout=30) as r:
            return u,r.status,r.read().decode('utf-8','replace')
    except Exception as e:
        return u,getattr(e,'code',0),''
def visible(h):
    h=re.sub(r'<script.*?</script>',' ',h,flags=re.S|re.I)
    h=re.sub(r'<style.*?</style>',' ',h,flags=re.S|re.I)
    return html.unescape(re.sub(r'<[^>]+>',' ',h))
def toks(h):
    return set(t for t in re.findall(r'[^\W_]+',visible(h).lower(),flags=re.UNICODE) if len(t)>2 and t not in STOP)
def grab(pat,h):
    x=re.search(pat,h,re.S|re.I)
    return html.unescape(re.sub(r'<[^>]+>',' ',x.group(1))).strip() if x else ''
_,code,sm=fetch(BASE+'/sitemap.xml')
urls=re.findall(r'<loc>([^<]+)</loc>',sm)
lines=['live sitemap status '+str(code)+' urls '+str(len(urls))]
with concurrent.futures.ThreadPoolExecutor(max_workers=20) as ex:
    res=list(ex.map(fetch,urls))
ok=sum(1 for _,c,_ in res if c==200)
lines.append('live 200 '+str(ok)+'/'+str(len(urls)))
lines.append('non200 '+str([(u,c) for u,c,_ in res if c!=200][:10]))
pages={u:h for u,c,h in res}
titles={u:grab(r'<title>(.*?)</title>',h) for u,h in pages.items()}
h1s={u:grab(r'<h1[^>]*>(.*?)</h1>',h) for u,h in pages.items()}
metas={u:grab(r'<meta name="description" content="([^"]*)"',h) for u,h in pages.items()}
for name,dd in [('title',titles),('h1',h1s),('meta',metas)]:
    c=collections.Counter(v for v in dd.values() if v)
    lines.append(name+' dup groups '+str(sum(1 for v in c.values() if v>1))+' empty '+str(sum(1 for v in dd.values() if not v)))
ld=0;bad=0;c349=0;contra=[]
for u,h in pages.items():
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,re.S):
        ld+=1
        try: json.loads(b)
        except Exception: bad+=1
    c349+=h.count('349')
    nums=set(re.findall(r'\d+',titles[u]+' '+metas[u]))
    miss=nums-set(re.findall(r'\d+',visible(h)))
    if miss: contra.append(u+' '+','.join(sorted(miss)))
lines.append('jsonld blocks '+str(ld)+' invalid '+str(bad))
lines.append('349 occurrences '+str(c349))
lines.append('title/meta number contradictions '+str(len(contra))+'/'+str(len(urls)))
for x in contra[:10]: lines.append(' contra '+x)
ed=[BASE+'/produits/'+s+'/' for s in ['coursera-maroc','edx-maroc','duolingo-super-maroc','grammarly-maroc','grok-maroc']]
d={u:toks(pages[u]) for u in ed}
for a,b in itertools.combinations(ed,2):
    lines.append('LIVE SIM %.4f %s %s'%(len(d[a]&d[b])/len(d[a]|d[b]),a,b))
for u in [ed[0],ed[1],ed[4]]:
    h=pages[u]
    faq=None
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,re.S):
        j=json.loads(b)
        if j.get('@type')=='FAQPage': faq=j
    vis=[(html.unescape(re.sub(r'<[^>]+>',' ',q)).strip(),html.unescape(re.sub(r'<[^>]+>',' ',a)).strip()) for q,a in re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>',h,re.S)]
    ldq=[(x['name'],x['acceptedAnswer']['text']) for x in faq['mainEntity']] if faq else []
    lines.append(u+' title='+titles[u])
    lines.append(' words='+str(len(visible(h).split()))+' faq_visible='+str(len(vis))+' faq_ld='+str(len(ldq))+' faq_equal='+str(vis==ldq)+' dateModified='+str('2026-12-31' in h)+' visible_date='+str('31 دجنبر 2026' in visible(h))+' has120='+str('120' in visible(h))+' wa='+str('wa.me' in h))
open('seo-batch53-verify-results.txt','w',encoding='utf-8').write('\n'.join(lines)+'\n')
print('\n'.join(lines))
