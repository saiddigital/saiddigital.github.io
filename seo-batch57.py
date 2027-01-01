import re,json,glob,collections,html
files={
 'claude-ar':'produits/claude-max-5x-maroc/index.html','claude-fr':'fr/produits/claude-max-5x-maroc/index.html','claude-en':'en/products/claude-max-5x/index.html',
 'gplus-ar':'produits/google-ai-plus-maroc/index.html','gplus-fr':'fr/produits/google-ai-plus-maroc/index.html','gplus-en':'en/products/google-ai-plus/index.html',
 'gpro-ar':'produits/google-ai-pro-maroc/index.html','gpro-fr':'fr/produits/google-ai-pro-maroc/index.html','gpro-en':'en/products/google-ai-pro/index.html'}
for k,p in files.items():
    s=open(p,encoding='utf-8').read()
    print('==',k,p,len(s))
    print('H2',re.findall(r'<h2[^>]*>(.*?)</h2>',s,re.S))
    print('details',s.count('<details'),'dateModified',re.findall(r'dateModified[^,}]*',s))
    print('updated',re.findall(r'(?:Last updated|Dernière mise à jour|آخر تحديث)[^<]{0,40}',s))
    print('storage',re.findall(r'.{0,50}\b\d+\s*(?:GB|TB|Go|To)\b.{0,50}',html.unescape(re.sub(r'<[^>]+>',' ',s))))
    print('links',[x for x in re.findall(r'href="([^"]+)"',s) if any(t in x for t in ['chatgpt-pro','google-ai','claude-max','claude.com','one.google'])])
    blocks=re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S)
    print('ldblocks',len(blocks),[json.loads(b).get('@type') for b in blocks])
    faq=[json.loads(b) for b in blocks if json.loads(b).get('@type')=='FAQPage']
    print('faqcount',[len(f.get('mainEntity',[])) for f in faq])
allf=sorted(glob.glob('**/*.html',recursive=True))
print('htmlfiles',len(allf))
titles=[];h1s=[];metas=[];ld=0;invalid=0;counts=collections.Counter()
for p in allf:
    s=open(p,encoding='utf-8',errors='ignore').read()
    m=re.search(r'<title>(.*?)</title>',s,re.S); titles.append(m.group(1).strip() if m else '')
    m=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S); h1s.append(re.sub(r'<[^>]+>','',m.group(1)).strip() if m else '')
    m=re.search(r'<meta name="description" content="([^"]*)"',s); metas.append(m.group(1) if m else '')
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
        ld+=1
        try: json.loads(b)
        except Exception: invalid+=1
    for n in ['30','120','500','700','349']:
        counts[n]+=len(re.findall(r'(?<!\d)'+n+r'(?!\d)',s))
for name,arr in [('titles',titles),('h1',h1s),('meta',metas)]:
    c=collections.Counter(arr); print(name,'total',len(arr),'unique',len(c),'dupgroups',sum(1 for v in c.values() if v>1))
print('jsonld',ld,'invalid',invalid,'digitcounts',dict(counts))
sm=open('sitemap.xml',encoding='utf-8').read(); print('sitemap urls',sm.count('<loc>'))
def toks(p):
    s=open(p,encoding='utf-8').read()
    s=re.sub(r'<script.*?</script>',' ',s,flags=re.S); s=re.sub(r'<style.*?</style>',' ',s,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>',' ',s)).lower()
    return set(re.findall(r'[^\W_]+',t,flags=re.UNICODE))
for a,b in [('gpro-ar','gplus-ar'),('gpro-fr','gplus-fr'),('gpro-en','gplus-en'),('claude-ar','gpro-ar'),('claude-fr','gpro-fr'),('claude-en','gpro-en'),('claude-en','gplus-en')]:
    A,B=toks(files[a]),toks(files[b]); print('sim',a,b,round(len(A&B)/len(A|B),4),len(A),len(B))
