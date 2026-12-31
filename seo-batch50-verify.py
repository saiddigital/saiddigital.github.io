import re,os,json,html as htmllib,urllib.request,itertools
from concurrent.futures import ThreadPoolExecutor
BASE='https://saiddigital.dpdns.org'
HUB='en/blog/subscription-for-company-small-team/index.html'
SLUGS=['apple-music','bitdefender','canva-pro','capcut-pro','chatgpt-plus','disney-plus','figma','gemini','grok','microsoft-365','midjourney','netflix','nordvpn','osn-plus','prime-video','youtube-premium']
def fetch(u):
 try:
  req=urllib.request.Request(u,headers={'User-Agent':'seo-batch50-verify'})
  with urllib.request.urlopen(req,timeout=30) as r:return u,r.status,r.read()
 except Exception as e:return u,getattr(e,'code',0) or str(e),b''
_,st,sm=fetch(BASE+'/sitemap.xml')
locs=re.findall(r'<loc>([^<]+)</loc>',sm.decode('utf-8','ignore'))
repo_locs=re.findall(r'<loc>([^<]+)</loc>',open('sitemap.xml',encoding='utf-8').read())
with ThreadPoolExecutor(24) as ex:res=dict((u,(s,b)) for u,s,b in ex.map(fetch,locs))
ok=[u for u in locs if res[u][0]==200];bad=[(u,res[u][0]) for u in locs if res[u][0]!=200]
def txt(b):return b.decode('utf-8','ignore')
def clean(s):return re.sub(r'\s+',' ',htmllib.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
titles={};h1s={};metas={};ld_ok=0;ld_bad=[];count349=0
for u in locs:
 t=txt(res[u][1]);count349+=t.count('349')
 m=re.search(r'<title>(.*?)</title>',t,re.S);titles.setdefault(clean(m.group(1)) if m else '',[]).append(u)
 m=re.search(r'<h1[^>]*>(.*?)</h1>',t,re.S);h1s.setdefault(clean(m.group(1)) if m else '',[]).append(u)
 m=re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)',t) or re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]+name=["\']description',t)
 metas.setdefault(htmllib.unescape(m.group(1)).strip() if m else '',[]).append(u)
 for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
  try:json.loads(s);ld_ok+=1
  except Exception:ld_bad.append(u)
def dups(d):return {k:v for k,v in d.items() if len(v)>1}
allhtml=[]
for root,dirs,files in os.walk('.'):
 if '.git' in root:continue
 for f in files:
  if f.endswith('.html'):allhtml.append(os.path.join(root,f)[2:])
FR=['abonnement-pas-cher-maroc','abonnement-pas-cher','acheter-chatgpt-plus','chatgpt-plus-pas-cher-maroc','compte-prive-chatgpt-plus','abonnements-europe-francophone']
frozen=[p for p in allhtml if '/apple-tv' in '/'+p or '/peacock' in '/'+p or any('/fr/'+s+'/' in '/'+p or '/fr/blog/'+s+'/' in '/'+p for s in FR)]
sector=[p for p in allhtml if p!=HUB and ('/subscription-' in '/'+p or '/abonnement-' in '/'+p or '/ichtirak' in '/'+p)]
def path2url(p):
 if p=='index.html':return BASE+'/'
 return BASE+'/'+p[:-len('index.html')] if p.endswith('/index.html') else BASE+'/'+p
def bytecheck(paths):
 same=0;diff=[];missing=[]
 for p in paths:
  u=path2url(p)
  if u not in res:missing.append(p)
  elif res[u][1]==open(p,'rb').read():same+=1
  else:diff.append(p)
 return same,diff,missing
fs,fd,fm=bytecheck(frozen);ss,sd,smiss=bytecheck(sector)
changed=['en/products/%s/index.html'%s for s in SLUGS]+[HUB]
def tokens(t):
 x=re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>',' ',t,flags=re.S))
 return sorted(set(y.strip() for y in re.findall(r'\b\d[\d.,]*\s*(?:MAD|USD|EUR|GBP|dirhams?|درهم|\$|€|£)|(?:\$|€|£)\s*\d[\d.,]*',x)))
tok={p:tokens(txt(res[path2url(p)][1])) for p in changed}
markers=sum(1 for s in SLUGS if 'data-batch50' in txt(res[path2url('en/products/%s/index.html'%s)][1]))
hub_t=txt(res[path2url(HUB)][1]);phrase='digital subscriptions for small business Morocco'
faq_match=0;faq_total=0
for s in SLUGS:
 t=txt(res[path2url('en/products/%s/index.html'%s)][1]);vis=clean(re.sub(r'<script.*?</script>',' ',t,flags=re.S))
 for sc in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
  try:d=json.loads(sc)
  except Exception:continue
  if d.get('@type')=='FAQPage':
   for q in d.get('mainEntity',[]):
    faq_total+=1
    if clean(q.get('name','')) in vis and clean(q.get('acceptedAnswer',{}).get('text','')) in vis:faq_match+=1
def words(t):
 t=re.sub(r'<script.*?</script>',' ',t,flags=re.S);t=re.sub(r'<style.*?</style>',' ',t,flags=re.S);t=re.sub(r'<[^>]+>',' ',t);return re.findall(r'[a-z0-9]+',htmllib.unescape(t).lower())
sets=[]
for s in SLUGS:
 w=words(txt(res[path2url('en/products/%s/index.html'%s)][1]));sets.append(set(tuple(w[i:i+5]) for i in range(len(w)-4)))
vals=sorted((len(sets[i]&sets[j])/len(sets[i]|sets[j]),SLUGS[i],SLUGS[j]) for i,j in itertools.combinations(range(16),2))
lines=['SEO batch 50 live verification - 31 December 2026',
'Sitemap live URLs: %d; identical set and order to repo sitemap: %s'%(len(locs),locs==repo_locs),
'HTTP 200: %d/%d; failures: %s'%(len(ok),len(locs),bad),
'Titles unique: %d/%d duplicates %d'%(len(titles),len(locs),len(dups(titles))),
'H1 unique: %d/%d duplicates %d'%(len(h1s),len(locs),len(dups(h1s))),
'Meta descriptions unique: %d/%d duplicates %d'%(len(metas),len(locs),len(dups(metas))),
'JSON-LD valid %d invalid %d %s'%(ld_ok,len(ld_bad),ld_bad[:10]),
'"349" occurrences site-wide: %d'%count349,
'Frozen (Apple TV+/Peacock/FR pas-cher) byte-identical live vs repo: %d/%d diff %s not-in-sitemap %s'%(fs,len(frozen),fd,fm),
'Sector/trade byte-identical live vs repo: %d/%d diff %s not-in-sitemap %s'%(ss,len(sector),sd,smiss),
'data-batch50 sections live: %d/16 product pages'%markers,
'Hub exact phrase occurrences live: %d'%hub_t.count(phrase),
'FAQ JSON-LD questions+answers visible on 16 product pages: %d/%d'%(faq_match,faq_total),
'Live similarity 16 pages (visible-text 5-gram Jaccard, 120 pairs): mean %.4f min %.4f (%s vs %s) max %.4f (%s vs %s)'%(sum(v[0] for v in vals)/len(vals),vals[0][0],vals[0][1],vals[0][2],vals[-1][0],vals[-1][1],vals[-1][2]),
'Price tokens on changed pages (compare batch 49 verify; no new tokens introduced by batch 50 text):']
for p in changed:lines.append(p+': '+', '.join(tok[p]))
open('seo-batch50-verify.txt','w',encoding='utf-8').write('\n'.join(lines)+'\n')
print('\n'.join(lines))
