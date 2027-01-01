import re,json,html,urllib.parse,itertools,collections,math,os
L=[]
def log(*a): L.append(' '.join(str(x) for x in a))
DATE='2027-01-01'
pro={
 'produits/chatgpt-pro-maroc/index.html':dict(lang='ar',url='/produits/chatgpt-pro-maroc/',price='ثمن ChatGPT Pro عند Said Digital هو 500 درهم لشهر واحد فقط. للتوضيح: 120 درهم هو ثمن ChatGPT Plus، و30 درهم هو ثمن Canva Pro، وليسا ثمن ChatGPT Pro.',q='كم هو ثمن ChatGPT Pro في المغرب؟',a='ثمن ChatGPT Pro عند Said Digital هو 500 درهم لشهر واحد فقط. أما 120 درهم فهو ثمن ChatGPT Plus، و30 درهم هو ثمن Canva Pro.',wa='سلام، بغيت ChatGPT Pro بـ500 درهم لشهر واحد فقط. (from /produits/chatgpt-pro-maroc/)'),
 'fr/produits/chatgpt-pro-maroc/index.html':dict(lang='fr',url='/fr/produits/chatgpt-pro-maroc/',price="Le prix de ChatGPT Pro chez Said Digital est de 500 MAD pour un mois seulement. Pour être clair : 120 MAD est le prix de ChatGPT Plus et 30 MAD celui de Canva Pro, pas celui de ChatGPT Pro.",q='Quel est le prix de ChatGPT Pro au Maroc ?',a='Le prix de ChatGPT Pro chez Said Digital est de 500 MAD pour un mois seulement. Les 120 MAD concernent ChatGPT Plus et les 30 MAD concernent Canva Pro.',wa='Bonjour, je veux ChatGPT Pro à 500 MAD pour un mois seulement. (from /fr/produits/chatgpt-pro-maroc/)'),
 'en/products/chatgpt-pro/index.html':dict(lang='en',url='/en/products/chatgpt-pro/',price='ChatGPT Pro at Said Digital costs 500 MAD for one month only. To be clear: 120 MAD is the price of ChatGPT Plus and 30 MAD is the price of Canva Pro, not ChatGPT Pro.',q='How much is ChatGPT Pro in Morocco?',a='ChatGPT Pro at Said Digital costs 500 MAD for one month only. The 120 MAD price is for ChatGPT Plus and the 30 MAD price is for Canva Pro.',wa='Hello, I want ChatGPT Pro for 500 MAD for one month only. (from /en/products/chatgpt-pro/)')}
prices={
 'prix-abonnements-maroc/index.html':'ChatGPT Pro في المغرب: 500 درهم لشهر واحد فقط عند Said Digital. (120 درهم = ChatGPT Plus، و30 درهم = Canva Pro.)',
 'fr/prix-abonnements-maroc/index.html':'ChatGPT Pro au Maroc : 500 MAD pour un mois seulement chez Said Digital. (120 MAD = ChatGPT Plus, 30 MAD = Canva Pro.)',
 'en/prices/index.html':'ChatGPT Pro in Morocco: 500 MAD for one month only at Said Digital. (120 MAD = ChatGPT Plus, 30 MAD = Canva Pro.)'}
files={}
def load(f):
 assert os.path.exists(f),f
 files[f]=open(f,encoding='utf-8').read()
for f in list(pro)+list(prices)+['produits/grok-maroc/index.html']: load(f)
def dates(f,s):
 old=s
 for pat in ['31 دجنبر 2026','31 décembre 2026','31 December 2026','2026-12-29','2026-12-31','2026-12-30']:
  c=s.count(pat)
  if c: log(f,'date replace',pat,c); s=s.replace(pat,DATE)
 s,n=re.subn(r'("dateModified"\s*:\s*")[^"]+(")',r'\g<1>'+DATE+r'\g<2>',s)
 log(f,'dateModified replaced',n)
 if n==0:
  s,n2=re.subn(r'("@type"\s*:\s*"FAQPage")',r'\1,"dateModified":"'+DATE+'"',s,count=1)
  log(f,'dateModified inserted into FAQPage',n2)
  assert n2==1,f
 return s
for f,d in pro.items():
 s=files[f]
 assert '500' not in re.sub(r'<script.*?</script>','',s,flags=re.S),f+' already 500 body'
 para='<p class="price-line"><strong>'+d['price']+'</strong></p>'
 s,n=re.subn(r'(<a class="btn" href=")https://wa\.me/[^"]+(")',para+r'\1https://wa.me/212669855751?text='+urllib.parse.quote(d['wa'])+r'\2',s,count=1)
 log(f,'price para + WA CTA',n); assert n==1
 s,n=re.subn(r'<details([^>]*)><summary>.*?</summary><p>.*?</p></details>','<details\\1><summary>'+d['q']+'</summary><p>'+d['a']+'</p></details>',s,count=1,flags=re.S)
 log(f,'visible FAQ1',n); assert n==1
 s,n=re.subn(r'("@type"\s*:\s*"Question"\s*,\s*"name"\s*:\s*")[^"]+("\s*,\s*"acceptedAnswer"\s*:\s*\{\s*"@type"\s*:\s*"Answer"\s*,\s*"text"\s*:\s*")[^"]+(")',lambda m:m.group(1)+d['q']+m.group(2)+d['a']+m.group(3),s,count=1)
 log(f,'JSON FAQ1',n); assert n==1
 files[f]=dates(f,s)
for f,line in prices.items():
 s=files[f]
 assert '500' not in re.sub(r'<script.*?</script>','',s,flags=re.S),f
 s,n=re.subn(r'(<h2)', '<p class="price-line"><strong>'+line+'</strong></p>\\1',s,count=1)
 log(f,'prices line before first h2',n); assert n==1
 files[f]=dates(f,s)
f='produits/grok-maroc/index.html'; s=files[f]
bad='ما كنبيعوش حسابات جاهزة ولا كنطلبو كلمة السر ديالك'
log(f,'bad sentence count',s.count(bad)); assert s.count(bad)>=1
s=s.replace(bad,'ما كنطلبوش كلمة السر ديالك')
files[f]=dates(f,s)
for f,s in files.items():
 open(f,'w',encoding='utf-8').write(s); log('WROTE',f,len(s))
# audit security/VPN AR (read-only)
sec=['produits/bitdefender-maroc/index.html','produits/malwarebytes-maroc/index.html','produits/nordvpn-maroc/index.html','produits/surfshark-vpn-maroc/index.html']
def strip(s,main_only=False):
 if main_only:
  m=re.search(r'<main.*?</main>',s,re.S); s=m.group(0) if m else s
 s=re.sub(r'<script.*?</script>',' ',s,flags=re.S); s=re.sub(r'<style.*?</style>',' ',s,flags=re.S)
 s=re.sub(r'<[^>]+>',' ',s); return html.unescape(s)
def toks(t): return [w for w in re.findall(r'[^\W_]+',t.lower(),flags=re.UNICODE) if len(w)>2]
def jac(a,b): return len(a&b)/len(a|b) if a|b else 0
def metrics(f):
 s=open(f,encoding='utf-8').read()
 full=toks(strip(s)); main=toks(strip(s,True))
 h2=[re.sub(r'\s+',' ',strip(x)).strip().lower() for x in re.findall(r'<h2[^>]*>(.*?)</h2>',s,re.S)]
 return s,full,main,h2
data={f:metrics(f) for f in sec}
log('\nAUDIT security/VPN AR pages')
for f in sec:
 s,full,main,h2=data[f]
 log('PAGE',f,'H2count',len(h2),'tokens_full_set',len(set(full)),'tokens_main_set',len(set(main)))
 for x in h2: log(' H2',x)
 lines=[x.strip() for x in strip(s).splitlines() if x.strip()]
 body=[re.sub(r'\s+',' ',x) for x in re.split(r'(?<=[.!؟])\s+',strip(s)) if re.search(r'\b\d{2,4}\b',x)]
 for x in body[:20]: log(' NUMLINE',x[:220])
log('shared H2 all4',len(set.intersection(*[set(data[f][3]) for f in sec])),sorted(set.intersection(*[set(data[f][3]) for f in sec])))
for a,b in itertools.combinations(sec,2):
 _,fa,ma,ha=data[a]; _,fb,mb,hb=data[b]
 sh=lambda t,n:{tuple(t[i:i+n]) for i in range(len(t)-n+1)}
 ca,cb=collections.Counter(fa),collections.Counter(fb)
 cos=sum(ca[w]*cb[w] for w in ca.keys()&cb.keys())/math.sqrt(sum(v*v for v in ca.values())*sum(v*v for v in cb.values()))
 log('PAIR',a.split('/')[1],b.split('/')[1],'full_jac %.4f'%jac(set(fa),set(fb)),'main_jac %.4f'%jac(set(ma),set(mb)),'full_dice %.4f'%(2*len(set(fa)&set(fb))/(len(set(fa))+len(set(fb)))),'containment_min %.4f'%(len(set(fa)&set(fb))/min(len(set(fa)),len(set(fb)))),'cosine %.4f'%cos,'shingle5_full %.4f'%jac(sh(fa,5),sh(fb,5)),'shingle5_main %.4f'%jac(sh(ma,5),sh(mb,5)),'h2_jac %.4f'%jac(set(ha),set(hb)),'h2_shared',len(set(ha)&set(hb)))
for a,b in [('produits/coursera-maroc/index.html','produits/edx-maroc/index.html'),('produits/duolingo-maroc/index.html','produits/grammarly-maroc/index.html')]:
 if os.path.exists(a) and os.path.exists(b):
  _,fa,ma,ha=metrics(a); _,fb,mb,hb=metrics(b)
  sh=lambda t,n:{tuple(t[i:i+n]) for i in range(len(t)-n+1)}
  log('RECONCILE',a,b,'full_jac %.4f'%jac(set(fa),set(fb)),'main_jac %.4f'%jac(set(ma),set(mb)),'dice %.4f'%(2*len(set(fa)&set(fb))/(len(set(fa))+len(set(fb)))),'containment %.4f'%(len(set(fa)&set(fb))/min(len(set(fa)),len(set(fb)))),'shingle5 %.4f'%jac(sh(fa,5),sh(fb,5)),'h2_jac %.4f'%jac(set(ha),set(hb)),'h2_shared',len(set(ha)&set(hb)),len(ha),len(hb))
open('seo-batch54-results.txt','w',encoding='utf-8').write('\n'.join(L))
print('ok')
