import re
files=['produits/chatgpt-pro-maroc/index.html','fr/produits/chatgpt-pro-maroc/index.html','en/products/chatgpt-pro/index.html','prix-abonnements-maroc/index.html','fr/prix-abonnements-maroc/index.html','en/prices/index.html','produits/grok-maroc/index.html']
L=[]
for f in files:
 s=open(f,encoding='utf-8').read(); o=s
 for d in ['29','30','31']:
  for pat in [d+' دجنبر 2026',d+' décembre 2026',d+' December 2026','December '+d+', 2026',d+'-12-2026','2026-12-'+d]:
   c=s.count(pat)
   if c: L.append(f+' '+pat+' x'+str(c)); s=s.replace(pat,'2027-01-01')
 if s!=o: open(f,'w',encoding='utf-8').write(s)
 L.append(f+' changed='+str(s!=o))
open('seo-batch54-fix-results.txt','w',encoding='utf-8').write('\n'.join(L))
