import re,json,html,collections,subprocess,urllib.request,concurrent.futures
EDITED=['https://saiddigital.dpdns.org/produits/google-ai-plus-maroc/','https://saiddigital.dpdns.org/produits/google-ai-pro-maroc/','https://saiddigital.dpdns.org/fr/produits/google-ai-plus-maroc/','https://saiddigital.dpdns.org/fr/produits/google-ai-pro-maroc/','https://saiddigital.dpdns.org/en/products/google-ai-plus/','https://saiddigital.dpdns.org/en/products/google-ai-pro/']
print('DIFF_SINCE_84f5101')
print(subprocess.run(['git','diff','--name-only','84f5101','HEAD'],capture_output=True,text=True).stdout)
def fetch(u):
 req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 batch58-verify'})
 try:
  with urllib.request.urlopen(req,timeout=30) as r: return u,r.status,r.read().decode('utf-8','ignore')
 except Exception as e: return u,getattr(e,'code',0),''
_,st,sm=fetch('https://saiddigital.dpdns.org/sitemap.xml')
locs=re.findall(r'<loc>([^<]+)</loc>',sm)
print('LIVE SITEMAP',st,'LOCS',len(locs))
for u in EDITED:
 m=re.search(re.escape(u)+r'</loc>\s*<lastmod>([^<]+)',sm); print('LASTMOD',u,m.group(1) if m else 'MISSING')
with concurrent.futures.ThreadPoolExecutor(24) as ex: res=list(ex.map(fetch,locs))
print('STATUS',collections.Counter(r[1] for r in res))
print('NON200',[r[0] for r in res if r[1]!=200][:20])
pages={r[0]:r[2] for r in res if r[1]==200}
for n in ['30','120','500','700','349']:
 print('LIVE DIGITRUN',n,sum(len(re.findall(r'(?<!\d)'+n+r'(?!\d)',s)) for s in pages.values()))
ld=inv=0; T=collections.Counter(); H=collections.Counter(); M=collections.Counter()
for s in pages.values():
 for m in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',s,re.S|re.I):
  ld+=1
  try: json.loads(m)
  except Exception: inv+=1
 t=re.search(r'<title>(.*?)</title>',s,re.S|re.I); T[t.group(1).strip() if t else '']+=1
 h=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S|re.I); H[re.sub('<[^>]+>','',h.group(1)).strip() if h else '']+=1
 me=re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']',s,re.S|re.I) or re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]+name=["\']description["\']',s,re.S|re.I)
 M[me.group(1).strip() if me else '']+=1
print('LIVE LD',ld,'INVALID',inv)
for nm,c in [('TITLE',T),('H1',H),('META',M)]: print('LIVE',nm,'DUPVALUES',sum(1 for v in c.values() if v>1),'DUPPAGES',sum(v for v in c.values() if v>1),'EMPTY',c.get('',0))
print('LIVE LINKAGE',sum(len(re.findall(r'3\.[56][^<]{0,40}(?:Helium|Neon)',s)) for s in pages.values()))
for i,u in enumerate(EDITED):
 s=pages.get(u,'')
 print('EDITED',u,'len',len(s),'Helium',s.count('Helium'),'Neon',s.count('Neon'),'Docs',s.count('Docs'),'Gmail',s.count('Gmail'),'officialanchors',len(re.findall(r'href="https://one\.google\.com[^"]*"',s)),'visdate','2027-01-01' in re.sub(r'<script.*?</script>',' ',s,flags=re.S),'datemod','"dateModified":"2027-01-01"' in s.replace(' ',''))
_,st2,body=fetch('https://one.google.com/about/google-ai-plans/')
print('OFFICIAL LINK STATUS',st2,'len',len(body))
print('VERIFYDONE')
