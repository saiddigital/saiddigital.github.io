import os,re,json,html,sys,collections
FILES=['produits/google-ai-plus-maroc/index.html','produits/google-ai-pro-maroc/index.html','fr/produits/google-ai-plus-maroc/index.html','fr/produits/google-ai-pro-maroc/index.html','en/products/google-ai-plus/index.html','en/products/google-ai-pro/index.html']
LANG=['ar','ar','fr','fr','en','en']; PLAN=['plus','pro','plus','pro','plus','pro']
SIB={'ar':['/produits/google-ai-pro-maroc/','/produits/google-ai-plus-maroc/'],'fr':['/fr/produits/google-ai-pro-maroc/','/fr/produits/google-ai-plus-maroc/'],'en':['/en/products/google-ai-pro/','/en/products/google-ai-plus/']}
SEC={
('en','plus'):('''<h2>Who Google AI Plus is enough for, and who should not upgrade</h2><p>Start with the inbox, not the model name. Plus pairs 400 GB of cloud storage with Gemini Helium for everyday help and Gemini in Gmail, so the daily win is concrete: summarise a long thread before replying, draft a polite follow-up, and keep Drive, Gmail and Photos under one roomier allowance. If your account is mainly personal mail, family photos and documents you open occasionally, that combination already covers the job.</p><p>Do not upgrade just because a bigger tier exists. Stay on Plus while 400 GB leaves comfortable headroom and your questions are everyday ones. Move up only when a named bottleneck appears: storage repeatedly full, or work that needs Gemini across the wider Workspace apps rather than Gmail alone. That is the point where <a href="SIB">the larger Google AI Pro plan</a> starts earning its keep.</p>''','Where does Gemini work with Google AI Plus?','The official Google AI plans page lists Gemini in Gmail for Google AI Plus, together with Gemini Helium for everyday help and 400 GB of cloud storage. The wider Workspace scope belongs to Google AI Pro.'),
('en','pro'):('''<h2>Who actually needs Google AI Pro</h2><p>Pro is for accounts that have outgrown tidy-up mode. Its 5 TB of cloud storage suits creators and professionals keeping large video, photo and project archives, while Gemini Neon is positioned by Google for deeper analysis rather than quick everyday prompts. Gemini also works in Docs, Sheets, Drive and Slides, so help sits inside the document or spreadsheet you are already editing.</p><p>Choose Pro when those wider Workspace apps are part of your working day, when long documents and code need the expanded context, or when 5 TB prevents constant storage housekeeping. YouTube Premium Lite is included only in select countries, so treat it as a bonus rather than the reason to buy. If none of that sounds like your week, <a href="SIB">stepping down to Google AI Plus</a> keeps Gmail help and 400 GB without paying for capacity you will not open.</p>''','Is YouTube Premium Lite included everywhere with Google AI Pro?','No. Google states that the YouTube Premium Lite individual plan included with Google AI Pro is available in select countries, so availability depends on the account country.'),
('fr','plus'):('''<h2>Pour qui Google AI Plus suffit, et qui ne devrait pas passer au niveau supérieur</h2><p>Partez de votre boîte mail, pas du nom du modèle. Plus associe 400 Go de stockage cloud à Gemini Helium pour l’aide quotidienne et à Gemini dans Gmail : résumer un long fil avant de répondre, préparer un suivi poli et garder Drive, Gmail et Photos sous une même enveloppe plus confortable. Pour un compte surtout personnel, avec des photos de famille et des documents ouverts de temps en temps, cette combinaison couvre déjà le besoin.</p><p>Ne montez pas en gamme simplement parce qu’une offre plus grande existe. Restez sur Plus tant que les 400 Go laissent une marge confortable et que vos demandes restent quotidiennes. Changez seulement quand un blocage précis apparaît : stockage régulièrement plein, ou travail exigeant Gemini dans les applications Workspace plus larges plutôt que dans Gmail seul. C’est là que <a href="SIB">l’offre Google AI Pro au Maroc</a> commence à se justifier.</p>''','Où Gemini fonctionne-t-il avec Google AI Plus ?','La page officielle des offres Google AI indique Gemini dans Gmail pour Google AI Plus, avec Gemini Helium pour l’aide quotidienne et 400 Go de stockage cloud. La portée Workspace plus large relève de Google AI Pro.'),
('fr','pro'):('''<h2>Qui a réellement besoin de Google AI Pro</h2><p>Pro vise les comptes qui ont dépassé le simple rangement. Ses 5 To de stockage cloud conviennent aux créateurs et aux professionnels qui conservent de grandes archives vidéo, photo et de projets, tandis que Google positionne Gemini Neon pour une analyse plus approfondie que les demandes quotidiennes rapides. Gemini fonctionne aussi dans Docs, Sheets, Drive et Slides : l’aide se trouve donc dans le document ou le tableau que vous modifiez déjà.</p><p>Choisissez Pro si ces applications Workspace plus larges font partie de votre journée de travail, si de longs documents et du code exigent le contexte élargi, ou si les 5 To évitent un ménage permanent du stockage. YouTube Premium Lite n’est inclus que dans certains pays : considérez-le comme un bonus, pas comme la raison d’achat. Si rien de tout cela ne ressemble à votre semaine, <a href="SIB">revenir à Google AI Plus</a> conserve l’aide dans Gmail et 400 Go sans payer une capacité que vous n’ouvrirez pas.</p>''','YouTube Premium Lite est-il inclus partout avec Google AI Pro ?','Non. Google indique que le forfait individuel YouTube Premium Lite inclus avec Google AI Pro est disponible dans certains pays seulement, donc la disponibilité dépend du pays du compte.'),
('ar','plus'):('''<h2>لمن يكفي Google AI Plus، ومن لا ينبغي له الترقية</h2><p>ابدأ من صندوق البريد، لا من اسم النموذج. تجمع خطة Plus بين 400 GB من التخزين السحابي وGemini Helium للمساعدة اليومية وGemini داخل Gmail، فتكون الفائدة اليومية ملموسة: تلخيص سلسلة رسائل طويلة قبل الرد، وصياغة متابعة مهذبة، وإبقاء Drive وGmail وPhotos ضمن مساحة واحدة أوسع. إذا كان حسابك شخصيا في الغالب، مع صور عائلية ومستندات تفتحها أحيانا، فهذه التركيبة تغطي الحاجة أصلا.</p><p>لا ترقِّ خطتك لمجرد وجود مستوى أكبر. ابقَ على Plus ما دامت 400 GB تترك هامشا مريحا وطلباتك يومية. انتقل فقط عندما تظهر عقبة محددة: تخزين يمتلئ باستمرار، أو عمل يحتاج Gemini عبر تطبيقات Workspace الأوسع بدل Gmail وحده. عندها تبدأ <a href="SIB">خطة Google AI Pro الأكبر في المغرب</a> في إثبات قيمتها.</p>''','أين يعمل Gemini مع Google AI Plus؟','تذكر صفحة خطط Google AI الرسمية Gemini داخل Gmail لخطة Google AI Plus، مع Gemini Helium للمساعدة اليومية و400 GB من التخزين السحابي. أما نطاق Workspace الأوسع فيخص Google AI Pro.'),
('ar','pro'):('''<h2>من يحتاج فعلا إلى Google AI Pro</h2><p>خطة Pro للحسابات التي تجاوزت مرحلة الترتيب البسيط. تناسب مساحة 5 TB من التخزين السحابي صناع المحتوى والمهنيين الذين يحتفظون بأرشيفات كبيرة من الفيديو والصور والمشاريع، بينما تضع Google نموذج Gemini Neon للتحليل الأعمق لا للطلبات اليومية السريعة. يعمل Gemini أيضا داخل Docs وSheets وDrive وSlides، فتكون المساعدة داخل المستند أو الجدول الذي تحرره أصلا.</p><p>اختر Pro إذا كانت تطبيقات Workspace الأوسع جزءا من يوم عملك، أو احتاجت المستندات الطويلة والبرمجة إلى السياق الموسع، أو منعتك 5 TB من تنظيف التخزين باستمرار. أما YouTube Premium Lite فمضمّن في بلدان مختارة فقط، فاعتبره ميزة إضافية لا سبب الشراء. وإذا لم يشبه أي من ذلك أسبوعك، فإن <a href="SIB">النزول إلى Google AI Plus</a> يبقي مساعدة Gmail و400 GB دون دفع مقابل سعة لن تفتحها.</p>''','هل YouTube Premium Lite مضمّن في كل مكان مع Google AI Pro؟','لا. تذكر Google أن خطة YouTube Premium Lite الفردية المضمّنة مع Google AI Pro متاحة في بلدان مختارة فقط، لذا يعتمد التوفر على بلد الحساب.')}
UPD={'en':'Last updated: 2027-01-01','fr':'Dernière mise à jour : 2027-01-01','ar':'آخر تحديث: 2027-01-01'}
def allhtml():
 out=[]
 for r,d,fs in os.walk('.'):
  if '.git' in r: continue
  for f in fs:
   if f.endswith('.html'): out.append(os.path.join(r,f)[2:])
 return sorted(out)
def vis(s):
 s=re.sub(r'<script.*?</script>',' ',s,flags=re.S|re.I); s=re.sub(r'<style.*?</style>',' ',s,flags=re.S|re.I)
 return html.unescape(re.sub(r'<[^>]+>',' ',s))
def disclaimer(s):
 t=re.sub(r'\s+',' ',vis(s))
 for sent in re.split(r'(?<=[.!؟])\s+',t):
  if any(k in sent for k in ['independent','indépendante','مستقل']): return sent.strip()
 return ''
def toks(s):
 d=disclaimer(s); t=vis(s)
 if d: t=t.replace(d,' ')
 return set(re.findall(r'[^\W_]+',t.lower(),flags=re.UNICODE))
def metrics(contents,label):
 print(label,'HTML',len(contents))
 for n in ['30','120','500','700','349']:
  print(label,'DIGITRUN',n,sum(len(re.findall(r'(?<!\d)'+n+r'(?!\d)',s)) for s in contents.values()))
 ld=inv=0; T=collections.Counter(); H=collections.Counter(); M=collections.Counter()
 for s in contents.values():
  for m in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',s,re.S|re.I):
   ld+=1
   try: json.loads(m)
   except Exception: inv+=1
  t=re.search(r'<title>(.*?)</title>',s,re.S|re.I); T[t.group(1).strip() if t else '']+=1
  h=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S|re.I); H[re.sub('<[^>]+>','',h.group(1)).strip() if h else '']+=1
  me=re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']',s,re.S|re.I) or re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]+name=["\']description["\']',s,re.S|re.I)
  M[me.group(1).strip() if me else '']+=1
 print(label,'LD',ld,'INVALID',inv)
 for nm,c in [('TITLE',T),('H1',H),('META',M)]: print(label,nm,'DUPVALUES',sum(1 for v in c.values() if v>1),'EMPTY',c.get('',0))
 for i in (0,2,4):
  A,B=toks(contents[FILES[i]]),toks(contents[FILES[i+1]])
  print(label,'SIM',LANG[i],round(len(A&B)/len(A|B),4),len(A),len(B))
 link=sum(len(re.findall(r'3\.[56][^<]{0,40}(?:Helium|Neon)',s)) for s in contents.values())
 outside=sum(len(re.findall(r'3\.[56][^<]{0,40}(?:Helium|Neon)',s)) for p,s in contents.items() if p not in FILES)
 print(label,'LINKAGE_TOTAL',link,'LINKAGE_OUTSIDE6',outside)
 return ld
contents={p:open(p,encoding='utf-8',errors='ignore').read() for p in allhtml()}
orig=dict(contents); sm0=open('sitemap.xml',encoding='utf-8').read()
ld0=metrics(contents,'BEFORE')
print('BEFORE SITEMAPLOCS',sm0.count('<loc>'))
for i,p in enumerate(FILES):
 s=contents[p]; print('BEFORE FILE',p,'Helium',s.count('Helium'),'Neon',s.count('Neon'),'Docs',s.count('Docs'),'officialanchors',len(re.findall(r'href="https://one\.google\.com[^"]*"',s)),'disclaimer',repr(disclaimer(s)[:160]))
errors=[]
for i,p in enumerate(FILES):
 s=contents[p]
 s=s.replace('Gemini 3.5 Flash (Helium)','Gemini Helium').replace('Gemini 3.6 Flash (Neon)','Gemini Neon')
 s=re.sub(r'3\.5\s*Flash\s*\(Helium\)','Helium',s); s=re.sub(r'3\.6\s*Flash\s*\(Neon\)','Neon',s)
 if PLAN[i]=='plus':
  s=re.sub(r'\s+(?:and|et)\s+Docs\b','',s); s=re.sub(r'\s*و\s*Docs\b','',s); s=re.sub(r',\s*Docs\b','',s)
 sec,q,a=SEC[(LANG[i],PLAN[i])]; sec=sec.replace('SIB',SIB[LANG[i]][0 if PLAN[i]=='plus' else 1])
 if '2027-01-01' not in vis(s): sec=sec+'<p>'+UPD[LANG[i]]+'</p>'
 if q not in s:
  heads=[m for m in re.finditer(r'<h2[^>]*>.*?</h2>',s,re.S|re.I) if any(k in m.group(0).lower() for k in ['faq','question','الأسئلة','اسئلة'])]
  pos=heads[0].start() if heads else s.find('<details')
  if pos<0: errors.append(p+' no faq anchor')
  else: s=s[:pos]+sec+s[pos:]
  det='<details><summary>'+q+'</summary><p>'+a+'</p></details>'
  j=s.rfind('</details>')
  if j<0: errors.append(p+' no details')
  else: s=s[:j+10]+det+s[j+10:]
  done=[False]
  def repl(m):
   pass
   try: data=json.loads(m.group(1))
   except Exception: return m.group(0)
   if isinstance(data,dict) and data.get('@type')=='FAQPage' and not done[0]:
    if q not in [e.get('name') for e in data.get('mainEntity',[])]:
     data['mainEntity'].append({'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}})
    done[0]=True; return '<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False,separators=(',',':'))+'</script>'
   return m.group(0)
  s=re.sub(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',repl,s,flags=re.S|re.I)
  if not done[0]: errors.append(p+' no FAQPage')
 s=re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}',r'\g<1>2027-01-01',s)
 contents[p]=s
sm=sm0
for p in FILES:
 loc='https://saiddigital.dpdns.org/'+p.replace('index.html','')
 sm2=re.sub(r'(<loc>'+re.escape(loc)+r'</loc>\s*<lastmod>)[^<]+',r'\g<1>2027-01-01',sm)
 if sm2==sm and loc not in sm: errors.append('sitemap missing '+loc)
 sm=sm2
if re.findall(r'<loc>([^<]+)</loc>',sm)!=re.findall(r'<loc>([^<]+)</loc>',sm0): errors.append('sitemap loc set/order changed')
for i,p in enumerate(FILES):
 s=contents[p]
 if re.search(r'3\.[56][^<]{0,40}(?:Helium|Neon)',s): errors.append(p+' linkage remains')
 if PLAN[i]=='plus' and 'Docs' in s: errors.append(p+' Docs remains in Plus')
 if disclaimer(s)!=disclaimer(orig[p]): errors.append(p+' disclaimer changed')
 if len(re.findall(r'href="https://one\.google\.com[^"]*"',s))!=1: errors.append(p+' official anchor count')
 if '2027-01-01' not in vis(s): errors.append(p+' no visible date')
 if '"dateModified":"2027-01-01"' not in s.replace(' ',''): errors.append(p+' dateModified')
 q,a=SEC[(LANG[i],PLAN[i])][1],SEC[(LANG[i],PLAN[i])][2]
 vt=re.sub(r'\s+',' ',vis(s))
 if q not in vt or a not in vt: errors.append(p+' visible FAQ mismatch')
 faq=None
 for m in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',s,re.S|re.I):
  d=json.loads(m)
  if isinstance(d,dict) and d.get('@type')=='FAQPage': faq=d
 pairs={e.get('name'):e.get('acceptedAnswer',{}).get('text') for e in faq.get('mainEntity',[])} if faq else {}
 if pairs.get(q)!=a: errors.append(p+' JSON FAQ mismatch')
 print('FAQSYNC',p,'jsonquestions',len(pairs),'visibleqa_exact',q in vt and a in vt)
ld1=metrics(contents,'AFTER')
if ld1!=ld0: errors.append('LD count changed')
for n in ['30','120','500','700','349']:
 b=sum(len(re.findall(r'(?<!\d)'+n+r'(?!\d)',x)) for x in orig.values()); a=sum(len(re.findall(r'(?<!\d)'+n+r'(?!\d)',x)) for x in contents.values())
 if a!=b: errors.append('digitrun '+n+' '+str(b)+'->'+str(a))
changed=[p for p in contents if contents[p]!=orig[p]]
print('CHANGED_HTML',changed)
print('SITEMAP_CHANGED',sm!=sm0,'SITEMAPLOCS',sm.count('<loc>'))
for p in FILES: print('AFTER FILE',p,'Helium',contents[p].count('Helium'),'Neon',contents[p].count('Neon'),'Docs',contents[p].count('Docs'),'Gmail',contents[p].count('Gmail'))
if errors:
 print('FAIL',errors); sys.exit(1)
for p in FILES: open(p,'w',encoding='utf-8').write(contents[p])
open('sitemap.xml','w',encoding='utf-8').write(sm)
print('APPLIED OK')
