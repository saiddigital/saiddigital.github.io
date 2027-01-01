import urllib.request,re,json,html,collections,concurrent.futures,glob,os
BASE='https://saiddigital.dpdns.org'
L=[]
def log(*a): L.append(' '.join(str(x) for x in a))
def get(u):
 req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Cache-Control':'no-cache'})
 try:
  with urllib.request.urlopen(req,timeout=30) as r: return r.status,r.read().decode('utf-8','ignore')
 except Exception as e: return getattr(e,'code',0),''
st,sm=get(BASE+'/sitemap.xml?b54=1')
urls=re.findall(r'<loc>(.*?)</loc>',sm)
log('sitemap status',st,'urls',len(urls),'unique',len(set(urls)))
def fetch(u):
 s,b=get(u+'?b54=1' if '?' not in u else u)
 return u,s,b
with concurrent.futures.ThreadPoolExecutor(20) as ex: pages=list(ex.map(fetch,urls))
log('live200',sum(1 for _,s,_ in pages if s==200),'/',len(pages),'non200',[(u,s) for u,s,_ in pages if s!=200][:10])
def clean(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x or ''))).strip()
titles=[];h1s=[];metas=[];ld=0;bad=0;c349=0;contra=[]
for u,s,b in pages:
 t=re.search(r'<title>(.*?)</title>',b,re.S); titles.append(clean(t.group(1)) if t else '')
 h=re.search(r'<h1[^>]*>(.*?)</h1>',b,re.S); h1s.append(clean(h.group(1)) if h else '')
 m=re.search(r'<meta name="description" content="([^"]*)"',b) or re.search(r"<meta name='description' content='([^']*)'",b)
 metas.append(html.unescape(m.group(1)).strip() if m else '')
 for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',b,re.S):
  ld+=1
  try: json.loads(x)
  except: bad+=1; log('BADLD',u)
 body=b[b.find('<body'):]
 txt=clean(re.sub(r'<script.*?</script>',' ',body,flags=re.S))
 if re.search(r'\b349\b',txt): c349+=1; log('349',u)
 nums=set(re.findall(r'\b\d+\b',titles[-1]+' '+metas[-1]))
 bnums=set(re.findall(r'\b\d+\b',txt))
 miss=nums-bnums
 if miss: contra.append((u,sorted(miss)))
for name,arr in [('titles',titles),('h1',h1s),('meta',metas)]:
 c=collections.Counter(arr); log(name,'unique',len(c),'dup_values',sum(1 for v in c.values() if v>1),'empty',c.get('',0))
log('jsonld blocks',ld,'invalid',bad)
log('349 pages',c349)
log('title/meta contradictions',len(contra),'/',len(pages),contra[:20])
edited=['/produits/chatgpt-pro-maroc/','/fr/produits/chatgpt-pro-maroc/','/en/products/chatgpt-pro/','/prix-abonnements-maroc/','/fr/prix-abonnements-maroc/','/en/prices/','/produits/grok-maroc/']
pd={u:b for u,s,b in pages}
for p in edited:
 b=pd.get(BASE+p,'')
 txt=clean(re.sub(r'<script.*?</script>',' ',b[b.find('<body'):],flags=re.S))
 log('\nEDITED',BASE+p)
 for sent in re.split(r'(?<=[.!؟])\s+',txt):
  if '500' in sent: log(' 500LINE',sent[:300])
 log(' visible2027-01-01',txt.count('2027-01-01'),'dateModified',re.findall(r'"dateModified"\s*:\s*"([^"]+)"',b))
 log(' wa500',[html.unescape(x)[:220] for x in re.findall(r'href="(https://wa\.me/[^"]*500[^"]*)"',b)])
 if 'grok' in p: log(' grok bad sentence present','ما كنبيعوش حسابات جاهزة' in b,'neutral present','ما كنطلبوش كلمة السر ديالك' in b)
log('\n500 visible repo html files:')
for f in sorted(glob.glob('**/*.html',recursive=True)):
 s=open(f,encoding='utf-8',errors='ignore').read()
 txt=clean(re.sub(r'<script.*?</script>',' ',s[s.find('<body'):],flags=re.S))
 if re.search(r'\b500\b',txt): log(' 500FILE',f)
sec=['produits/bitdefender-maroc/index.html','produits/malwarebytes-maroc/index.html','produits/nordvpn-maroc/index.html','produits/surfshark-vpn-maroc/index.html']
for f in sec:
 s=open(f,encoding='utf-8').read(); log('SECSTRUCT',f,'has_main','<main' in s,'has_footer','<footer' in s,'footer_in_body_text',len(clean(s[s.find('<footer'):])) if '<footer' in s else 0)
open('seo-batch54-verify-results.txt','w',encoding='utf-8').write('\n'.join(L))
print('ok')
