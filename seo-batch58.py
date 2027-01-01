import os,re,json,html,hashlib,collections
FILES=['produits/google-ai-plus-maroc/index.html','produits/google-ai-pro-maroc/index.html','fr/produits/google-ai-plus-maroc/index.html','fr/produits/google-ai-pro-maroc/index.html','en/products/google-ai-plus/index.html','en/products/google-ai-pro/index.html']
htmls=[]
for r,d,fs in os.walk('.'):
 if '.git' in r: continue
 for f in fs:
  if f.endswith('.html'): htmls.append(os.path.join(r,f)[2:])
print('HTMLCOUNT',len(htmls))
for n in ['30','120','500','700','349']:
 c=sum(len(re.findall(r'(?<!\d)'+n+r'(?!\d)',open(p,encoding='utf-8',errors='ignore').read())) for p in htmls)
 print('DIGITRUN',n,c)
ld=inv=0; titles=collections.Counter(); h1s=collections.Counter(); metas=collections.Counter()
for p in htmls:
 s=open(p,encoding='utf-8',errors='ignore').read()
 for m in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',s,re.S|re.I):
  ld+=1
  try: json.loads(m)
  except Exception: inv+=1; print('INVALIDLD',p)
 t=re.search(r'<title>(.*?)</title>',s,re.S|re.I); titles[t.group(1).strip() if t else '']+=1
 h=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S|re.I); h1s[re.sub('<[^>]+>','',h.group(1)).strip() if h else '']+=1
 me=re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']',s,re.S|re.I) or re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]+name=["\']description["\']',s,re.S|re.I)
 metas[me.group(1).strip() if me else '']+=1
print('LD',ld,'INVALID',inv)
for nm,c in [('TITLE',titles),('H1',h1s),('META',metas)]:
 print(nm,'DUPVALUES',sum(1 for v in c.values() if v>1),'DUPPAGES',sum(v for v in c.values() if v>1),'EMPTY',c.get('',0))
sm=open('sitemap.xml',encoding='utf-8').read() if os.path.exists('sitemap.xml') else ''
print('SITEMAPLOCS',sm.count('<loc>'))
for p in FILES:
 loc='https://saiddigital.dpdns.org/'+p.replace('index.html','')
 m=re.search(re.escape(loc)+r'</loc>\s*<lastmod>([^<]+)',sm)
 print('SM',loc,m.group(1) if m else 'NOTFOUND')
# error scan site-wide
for p in sorted(htmls):
 s=open(p,encoding='utf-8',errors='ignore').read()
 hits=[]
 for pat in [r'3\.5[^<]{0,40}Helium',r'Helium[^<]{0,40}3\.5',r'3\.6[^<]{0,40}Neon',r'Neon[^<]{0,40}3\.6']:
  hits+=re.findall(pat,s)
 if hits: print('LINKAGE',p,len(hits),hits[:3])
for p in FILES:
 s=open(p,encoding='utf-8').read()
 print('==FILE',p,len(s),hashlib.sha256(s.encode()).hexdigest()[:12])
 for kw in ['Helium','Neon','Docs','one.google.com','dateModified','2026-','2027-','independent','ind\u00e9pendant','\u0645\u0633\u062a\u0642\u0644']:
  for m in re.finditer(re.escape(kw),s):
   print(' CTX',kw,repr(s[max(0,m.start()-140):m.start()+180].replace(chr(10),' ')))
   break
 print(' COUNTS Helium',s.count('Helium'),'Neon',s.count('Neon'),'Docs',s.count('Docs'),'Gmail',s.count('Gmail'),'details',s.count('<details'),'FAQPage',s.count('FAQPage'),'one.google',s.count('one.google.com'))
 m=re.search(r'.{0,80}FAQPage.{0,200}',s,re.S)
 print(' FAQSNIP',repr(m.group(0).replace(chr(10),' ')) if m else None)
 m=re.search(r'<details.{0,300}',s,re.S)
 print(' DETAILSNIP',repr(m.group(0).replace(chr(10),' ')) if m else None)
def vis(p):
 s=open(p,encoding='utf-8').read()
 s=re.sub(r'<script.*?</script>',' ',s,flags=re.S|re.I); s=re.sub(r'<style.*?</style>',' ',s,flags=re.S|re.I)
 s=html.unescape(re.sub(r'<[^>]+>',' ',s))
 return set(re.findall(r'[^\W_]+',s.lower(),flags=re.UNICODE))
for a,b in [(FILES[0],FILES[1]),(FILES[2],FILES[3]),(FILES[4],FILES[5])]:
 A,B=vis(a),vis(b); print('SIM',a,b,round(len(A&B)/len(A|B),4),len(A),len(B))
print('AUDITDONE')
