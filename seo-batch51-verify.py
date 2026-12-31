import re,json,html,time,hashlib,collections,itertools,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
BASE='https://saiddigital.dpdns.org'
OUT=[]
def log(*a):
 s=' '.join(str(x) for x in a);print(s);OUT.append(s)
def fetch(u):
 req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 seo-batch51-verify','Cache-Control':'no-cache'})
 try:
  with urllib.request.urlopen(req,timeout=30) as r:return r.status,r.read()
 except Exception as e:
  return getattr(e,'code',0),str(e).encode()
SLUGS=['abonnement-pas-cher','abonnement-pas-cher-maroc','acheter-chatgpt-plus','chatgpt-plus-pas-cher-maroc','compte-prive-chatgpt-plus','abonnements-europe-francophone']
# wait for deployment of corrected pages
for attempt in range(24):
 ok=0
 for s in SLUGS:
  st,b=fetch(BASE+'/fr/blog/'+s+'/?v=51')
  t=b.decode('utf-8','ignore')
  if st==200 and '31 décembre 2026' in t and 'wa.me/212726634456' in t and '(from%20/fr/blog/'+s+'/))' in t:ok+=1
 log('deploy wait attempt',attempt,'pages ready',ok,'/6')
 if ok==6:break
 time.sleep(15)
repo_sm=open('sitemap.xml',encoding='utf-8').read()
repo_urls=re.findall(r'<loc>(.*?)</loc>',repo_sm)
st,b=fetch(BASE+'/sitemap.xml?v=51')
live_sm=b.decode('utf-8','ignore');live_urls=re.findall(r'<loc>(.*?)</loc>',live_sm)
log('SITEMAP live status',st,'count',len(live_urls),'unique',len(set(live_urls)),'same set as repo',set(live_urls)==set(repo_urls),'same order',live_urls==repo_urls)
def fileof(u):
 p=urllib.parse.urlparse(u).path.strip('/')
 p=urllib.parse.unquote(p)
 return (p+'/index.html') if p else 'index.html'
def get(u):
 st,b=fetch(u);return u,st,b
with ThreadPoolExecutor(max_workers=24) as ex:results=list(ex.map(get,live_urls))
status=collections.Counter(st for _,st,_ in results)
log('HTTP status counts',dict(status))
titles={};metas={};h1s={};jsonld_total=0;jsonld_invalid=[];c349=0;byte_same=0;byte_diff=[];pages500=[];meta700=[];schema700=[]
for u,st,b in results:
 h=b.decode('utf-8','ignore')
 def one(pat):
  m=re.search(pat,h,flags=re.S|re.I);return re.sub(r'<[^>]+>',' ',html.unescape(m.group(1))).strip() if m else None
 titles[u]=one(r'<title>(.*?)</title>');metas[u]=one(r'<meta name="description" content="([^"]*)"');h1s[u]=one(r'<h1[^>]*>(.*?)</h1>')
 for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,flags=re.S):
  jsonld_total+=1
  if '700' in blk:schema700.append(u)
  try:json.loads(blk)
  except Exception as e:jsonld_invalid.append((u,str(e)[:80]))
 c349+=h.count('349')
 if '500 MAD' in h or '500 درهم' in h:pages500.append(u)
 if metas[u] and '700' in metas[u]:meta700.append(u)
 f=fileof(u)
 try:
  rb=open(f,'rb').read()
  if hashlib.sha256(rb).hexdigest()==hashlib.sha256(b).hexdigest():byte_same+=1
  else:byte_diff.append(u)
 except Exception as e:byte_diff.append(u+' missing repo file '+f)
def dup(d,name):
 c=collections.Counter(v for v in d.values() if v)
 missing=[u for u,v in d.items() if not v]
 dups={k:v for k,v in c.items() if v>1}
 log(name,'present',len(d)-len(missing),'missing',len(missing),missing[:10],'duplicate values',len(dups),'pages in duplicates',sum(dups.values()))
 if dups:log(name,'dup examples',list(dups.items())[:10])
dup(titles,'TITLES');dup(metas,'META');dup(h1s,'H1')
log('JSONLD total',jsonld_total,'invalid',len(jsonld_invalid),jsonld_invalid[:10])
log('349 occurrences site-wide (700 sitemap pages)',c349)
log('live bytes identical to repo file',byte_same,'/',len(results),'diff',len(byte_diff),byte_diff[:20])
log('500 MAD pages',pages500)
log('700 in meta pages',meta700,'700 in schema pages count',len(schema700),schema700[:10])
FROZEN=['produits/apple-tv-plus-maroc/index.html','fr/produits/apple-tv-plus-maroc/index.html','en/products/apple-tv-plus/index.html','produits/peacock-maroc/index.html','fr/produits/peacock-maroc/index.html','en/products/peacock/index.html']
resmap={u:b for u,st,b in results}
for f in FROZEN:
 u=BASE+'/'+f.replace('index.html','')
 log('FROZEN live==repo',f,u in resmap and hashlib.sha256(resmap.get(u,b'')).hexdigest()==hashlib.sha256(open(f,'rb').read()).hexdigest())
log('sector note: all-pages byte identity above covers sector 325 + city 5 (unchanged in repo per notes hash check)')
REQ=['/fr/prix-abonnements-maroc/','/fr/comment-payer/','/fr/garantie/','/fr/produits/chatgpt-plus-maroc/','/fr/faq/']
STOP=set('''le la les de des du un une et est sont dans que qui quoi dont où ou au aux en sur sous par pour avec sans chez entre vers depuis pendant avant après comme mais donc car ni ne pas plus moins très trop peu beaucoup tout tous toute toutes même aussi alors ainsi afin ceci cela celui celle ceux celles il elle ils elles nous vous je tu on se sa son ses leur leurs mon ma mes ton ta tes notre nos votre vos y être avoir fait faire peut peuvent doit doivent va vont the and for with you your are this that from have has will can our all any more about into than then them they their what when where which while who how not but في من إلى على أن إن ما لا لم لن هو هي كان كانت يكون تكون هذا هذه ذلك تلك الذي التي الذين مع عن عند لدى بين غير كل أي أيضا بعد قبل عندئذ لكن بل أو ثم إذا لو حتى كي لكي ذات نفس نحو دون خلف أمام فوق تحت'''.split())
def visible(h):
 h=re.sub(r'<script.*?</script>',' ',h,flags=re.S|re.I);h=re.sub(r'<style.*?</style>',' ',h,flags=re.S|re.I);h=re.sub(r'<[^>]+>',' ',h)
 return re.sub(r'\s+',' ',html.unescape(h)).strip()
sets={}
for s in SLUGS:
 u=BASE+'/fr/blog/'+s+'/';h=resmap[u].decode('utf-8','ignore');t=visible(h)
 w=re.findall(r"[^\W\d_]+",t.lower(),flags=re.UNICODE);sets[s]=set(x for x in w if len(x)>2 and x not in STOP)
 faq=None
 for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,flags=re.S):
  d=json.loads(blk)
  if d.get('@type')=='FAQPage':faq=d
 match=all(q['name'] in t and q['acceptedAnswer']['text'] in t for q in faq['mainEntity']) if faq else False
 log('FRPAGE',s,'title',titles[u],'| h1',h1s[u],'| faq',len(faq['mainEntity']) if faq else 0,'faq_visible_exact',match,'| req_links',all('href="'+r+'"' in h for r in REQ),'| interlinks',sum(1 for o in SLUGS if o!=s and ('/fr/blog/'+o+'/') in h),'| wa_source',('wa.me/212726634456' in h and '(from%20/fr/blog/'+s+'/))' in h),'| date','31 décembre 2026' in t and '2026-12-31' in h)
vals=[]
for a,b in itertools.combinations(SLUGS,2):
 j=len(sets[a]&sets[b])/len(sets[a]|sets[b]);vals.append(j);log(' AFTER PAIR %.4f'%j,a,'vs',b)
log('AFTER live similarity mean %.4f min %.4f max %.4f'%(sum(vals)/len(vals),min(vals),max(vals)))
try:
 st,b=fetch('https://api.github.com/repos/saiddigital/saiddigital.github.io/actions/runs?per_page=30')
 d=json.loads(b)
 for r in d.get('workflow_runs',[]):
  if r['name']=='pages-build-deployment':log('PAGES deployment run_number',r['run_number'],'status',r['status'],'conclusion',r['conclusion'],'head_sha',r['head_sha'][:7],'created',r['created_at']);break
 log('recent runs',[(r['name'],r['run_number'],r['conclusion']) for r in d.get('workflow_runs',[])[:8]])
except Exception as e:log('deployment api error',e)
open('seo-batch51-verify.txt','w',encoding='utf-8').write('\n'.join(OUT)+'\n')
print('DONE verify')
