import re,urllib.request,hashlib,glob
from concurrent.futures import ThreadPoolExecutor
log=[]
sm=open('sitemap.xml',encoding='utf-8').read(); locs=re.findall(r'<loc>(.*?)</loc>',sm)
log.append('sitemap locs='+str(len(locs)))
urls=['https://saidsub.cv/'+u.split('/',3)[3] if u.count('/')>2 else 'https://saidsub.cv/' for u in locs]
def check(u):
 try:
  req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,timeout=20) as r: return u,r.status
 except Exception as e: return u,str(e)
with ThreadPoolExecutor(max_workers=20) as ex: res=list(ex.map(check,urls))
ok=sum(1 for u,s in res if s==200); log.append('reachable 200: %d/%d'%(ok,len(res)))
for u,s in res:
 if s!=200: log.append('NOT200 '+u+' '+str(s))
pages=['en/products/chatgpt-pro/index.html','en/products/claude-max-5x/index.html','fr/produits/chatgpt-pro-maroc/index.html','fr/produits/claude-max-5x-maroc/index.html','produits/chatgpt-pro-maroc/index.html','produits/claude-max-5x-maroc/index.html']
for p in pages:
 u='https://saidsub.cv/'+p.replace('index.html','')
 try:
  req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
  body=urllib.request.urlopen(req,timeout=20).read().decode('utf-8','ignore')
  log.append(u+' live bytes='+str(len(body))+' 200messages='+str('200 messages' in body)+' 349='+str(body.count('349')))
 except Exception as e: log.append(u+' ERROR '+str(e))
gate=open('seo-batch61-gate.txt',encoding='utf-8').read()
for m in re.finditer(r'frozen sha256 (\S+) ([0-9a-f]+)',gate):
 now=hashlib.sha256(open(m.group(1),'rb').read()).hexdigest()
 log.append('frozen '+m.group(1)+' identical='+str(now==m.group(2)))
log.append('note: sitemap loc host is saiddigital.dpdns.org but live host at verify time is saidsub.cv (concurrent domain change); reachability checked on saidsub.cv paths')
open('seo-batch61-verify.txt','w',encoding='utf-8').write('\n'.join(log)+'\n')
print('\n'.join(log))
