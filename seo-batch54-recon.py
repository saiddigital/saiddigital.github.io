import os,re,glob,html
out=[]
def log(*a): out.append(' '.join(str(x) for x in a))
targets=['produits/chatgpt-pro-maroc/index.html','fr/produits/chatgpt-pro-maroc/index.html','en/products/chatgpt-pro-morocco/index.html','prix-abonnements-maroc/index.html','fr/prix-abonnements-maroc/index.html','en/prices/index.html','produits/grok-maroc/index.html']
for f in targets:
 log('\n===FILE',f,'exists',os.path.exists(f))
 if not os.path.exists(f): continue
 s=open(f,encoding='utf-8',errors='ignore').read()
 log('len',len(s))
 for pat in [r'<title>.*?</title>',r'dateModified[^,}]*',r'(?:آخر تحديث|Dernière mise à jour|Last updated)[^<]{0,40}',r'href="(https://wa\.me/[^"]+)"']:
  for m in re.findall(pat,s,re.S)[:6]: log(' MATCH',m[:300])
 body=s[s.find('<body'):]
 txt=re.sub(r'<script.*?</script>',' ',body,flags=re.S)
 txt=re.sub(r'<[^>]+>','\n',txt)
 lines=[html.unescape(x).strip() for x in txt.splitlines()]
 lines=[x for x in lines if x]
 log('---LINES---')
 for i,x in enumerate(lines):
  if re.search(r'\b(500|120|30)\b|ChatGPT Pro|Grok|كلمة السر',x): log(i,x[:240])
 log('---H1/H2---')
 for m in re.findall(r'<h[12][^>]*>(.*?)</h[12]>',s,re.S): log(re.sub(r'<[^>]+>','',m).strip()[:200])
 log('---FAQ details',s.count('<details'))
 for m in re.findall(r'<details.*?</details>',s,re.S)[:8]: log('FAQ',re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m)).strip()[:400])
log('\n===ROOT seo-batch files===')
for f in sorted(glob.glob('seo-batch*')): log(f)
log('\n===AR produits===')
for f in sorted(glob.glob('produits/*/index.html')): log(f)
open('seo-batch54-recon-results.txt','w',encoding='utf-8').write('\n'.join(out))
print('done')
