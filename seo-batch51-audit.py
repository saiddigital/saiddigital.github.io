import os,re,json,html,unicodedata,itertools,collections,hashlib
ROOT=os.getcwd()
OUT=[]
def log(*a):
 s=' '.join(str(x) for x in a);print(s);OUT.append(s)
sm=open('sitemap.xml',encoding='utf-8').read()
urls=re.findall(r'<loc>(.*?)</loc>',sm)
log('SITEMAP count',len(urls),'unique',len(set(urls)))
def path(u): return u.replace('https://saiddigital.dpdns.org/','').strip('/')
def fileof(u):
 p=path(u)
 return (p+'/index.html') if p else 'index.html'
paths=[path(u) for u in urls]
seg=collections.Counter('/'.join(p.split('/')[:2]) for p in paths)
log('SEGMENTS',seg.most_common(40))
FR=['abonnement-pas-cher','abonnement-pas-cher-maroc','acheter-chatgpt-plus','chatgpt-plus-pas-cher-maroc','compte-prive-chatgpt-plus','abonnements-europe-francophone']
frurls={}
for s in FR:
 m=[u for u in urls if ('/'+s+'/') in u or u.endswith('/'+s)]
 frurls[s]=m;log('FR slug',s,m)
STOP=set('''le la les de des du un une et est sont dans que qui quoi dont où ou au aux en sur sous par pour avec sans chez entre vers depuis pendant avant après comme mais donc car ni ne pas plus moins très trop peu beaucoup tout tous toute toutes même aussi alors ainsi afin auxquel auxquelles auquel ceci cela celui celle ceux celles il elle ils elles nous vous je tu on se sa son ses leur leurs mon ma mes ton ta tes notre nos votre vos y être avoir fait faire peut peuvent doit doivent va vont aller venir voir savoir vouloir falloir mettre prendre donner demander tenir laisser suivre penser sentir montrer passer regarder aimer croire porter parler montrer continuer penser entendre répondre rendre connaître vivre mourir ouvrir tenir aimer porter parler suivre arrêter regarder mettre montrer répondre dire voir venir passer demander tenir laisser suivre penser sentir aimer croire porter parler montrer continuer entendre répondre rendre connaître vivre mourir ouvrir arrêter regarder mettre montrer répondre the and for with you your are this that from have has will can our all any more about into than then them they their what when where which while who how not but'''.split())
def visible(h,main_only=False):
 h=re.sub(r'<script.*?</script>',' ',h,flags=re.S|re.I)
 h=re.sub(r'<style.*?</style>',' ',h,flags=re.S|re.I)
 if main_only:
  m=re.search(r'<main.*?</main>',h,flags=re.S|re.I)
  if m:h=m.group(0)
 h=re.sub(r'<!--.*?-->',' ',h,flags=re.S)
 h=re.sub(r'<[^>]+>',' ',h)
 return re.sub(r'\s+',' ',html.unescape(h)).strip()
def words(h,main_only=False,fold=False,stop=True):
 t=visible(h,main_only).lower()
 if fold:t=''.join(c for c in unicodedata.normalize('NFKD',t) if not unicodedata.combining(c))
 w=re.findall(r"[^\W\d_]+",t,flags=re.UNICODE)
 return [x for x in w if len(x)>2 and (x not in STOP if stop else True)]
def sims(files,**kw):
 sets={k:set(words(open(v,encoding='utf-8').read(),**kw)) for k,v in files.items()}
 vals=[]
 for a,b in itertools.combinations(files,2):
  j=len(sets[a]&sets[b])/len(sets[a]|sets[b]) if sets[a]|sets[b] else 0
  vals.append((j,a,b))
 return vals,sets
frfiles={s:fileof(frurls[s][0]) for s in FR}
for label,kw in [('whole+stop',{}),('main+stop',{'main_only':True}),('whole+stop+fold',{'fold':True}),('main+stop+fold',{'main_only':True,'fold':True}),('whole-nostop',{'stop':False}),('main-nostop',{'main_only':True,'stop':False})]:
 vals,sets=sims(frfiles,**kw)
 js=[v[0] for v in vals]
 log('SIMVARIANT',label,'mean %.4f min %.4f max %.4f'%(sum(js)/len(js),min(js),max(js)),'maxpair',max(vals)[1],max(vals)[2],'set_sizes',{k:len(v) for k,v in sets.items()})
vals,sets=sims(frfiles)
log('FR BEFORE pairs whole+stop')
for j,a,b in vals:log(' PAIR %.4f'%j,a,'vs',b)
for s,f in frfiles.items():
 h=open(f,encoding='utf-8').read();t=visible(h)
 def one(pat):
  m=re.search(pat,h,flags=re.S|re.I);return re.sub(r'<[^>]+>',' ',html.unescape(m.group(1))).strip() if m else None
 log('PAGE',s,f,'bytes',len(h.encode()),'visible_words',len(t.split()),'content_set',len(sets[s]))
 log(' title:',one(r'<title>(.*?)</title>'))
 log(' meta:',one(r'<meta name="description" content="([^"]*)"'))
 log(' h1:',one(r'<h1[^>]*>(.*?)</h1>'))
 log(' h2:',[re.sub(r'<[^>]+>',' ',html.unescape(x)).strip() for x in re.findall(r'<h2[^>]*>(.*?)</h2>',h,flags=re.S|re.I)])
 log(' canonical:',one(r'<link rel="canonical" href="([^"]*)"'))
 log(' imgs:',re.findall(r'<img[^>]*>',h)[:5])
 log(' wa:',sorted(set(re.findall(r'href="(https://wa\.me/[^"]*)"',h))))
 links=re.findall(r'href="([^"]+)"',h)
 log(' links_internal:',sorted(set(x for x in links if x.startswith('/') or 'saiddigital.dpdns.org' in x)))
 log(' links_external:',sorted(set(x for x in links if x.startswith('http') and 'saiddigital' not in x and 'wa.me' not in x)))
 for i,b in enumerate(re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,flags=re.S)):
  try:
   d=json.loads(b);log(' jsonld',i,'OK type',d.get('@type'),'dateModified',d.get('dateModified'),'faq_q',len(d.get('mainEntity',[])) if isinstance(d.get('mainEntity'),list) else None)
  except Exception as e:log(' jsonld',i,'INVALID',e)
 log(' dates:',sorted(set(re.findall(r'20\d\d-\d\d-\d\d',h))),'updated_text:',re.findall(r'(?:Mis à jour|Dernière mise à jour)[^<]{0,60}',t))
 log(' counts 700/349/500/120/30/15/9:',{x:t.count(x) for x in ['700','349','500','120','30','15','9']},'prices',sorted(set(re.findall(r'\d+(?:[.,]\d+)?\s*(?:MAD|DH|dirhams?|USD|EUR|GBP|€|\$)',t))))
 log(' banks:',[x for x in ['CIH','Attijariwafa','BMCE','Bank of Africa','Banque Populaire','Crédit du Maroc','CFG','Société Générale','BMCI','Al Barid'] if x.lower() in t.lower()])
 log(' faq_visible_qmarks',t.count('?'))
# FR candidate internal pages
for kw in ['prix','tarif','paiement','payer','garantie','faq','chatgpt-plus','canva']:
 log('FR_CANDIDATES',kw,[u for u in urls if '/fr/' in u and kw in u][:40])
# AR family exploration
ar=[p for p in paths if p=='ar' or p.startswith('ar/')]
log('AR total',len(ar),'seg2',collections.Counter('/'.join(p.split('/')[:2]) for p in ar).most_common())
log('AR seg3',collections.Counter('/'.join(p.split('/')[:3]) for p in ar).most_common(30))
log('PATHS containing produit', [p for p in paths if 'produit' in p][:60])
log('AR all paths sample non-blog', [p for p in ar if not p.startswith('ar/blog')][:80])
# sector pattern exploration: segment counts fr/ar/en blog etc
for lang in ['fr','ar','en']:
 lp=[p for p in paths if p.startswith(lang+'/')]
 log(lang,'total',len(lp),'seg2',collections.Counter('/'.join(p.split('/')[:2]) for p in lp).most_common(20))
# frozen hashes
FROZEN=['fr/blog/apple-tv-plus-maroc/index.html','fr/blog/peacock-maroc/index.html','ar/blog/apple-tv-plus-maroc/index.html','ar/blog/peacock-maroc/index.html','en/blog/apple-tv-plus-morocco/index.html','en/blog/peacock-morocco/index.html']
for f in FROZEN:
 log('FROZEN',f,hashlib.sha256(open(f,'rb').read()).hexdigest() if os.path.exists(f) else 'MISSING')
open('seo-batch51-audit.txt','w',encoding='utf-8').write('\n'.join(OUT)+'\n')
print('DONE audit lines',len(OUT))
