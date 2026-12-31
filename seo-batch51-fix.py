import os
s=open('seo-batch51.py',encoding='utf-8').read()
old="arfiles={s:'produits/'+s+'-maroc/index.html' for s in AR}"
new='''dirs=sorted(os.listdir('produits'))
print('PRODUITS DIRS',dirs)
def resolve(x):
 for cand in (x+'-maroc',x):
  if cand in dirs:return cand
 m=[d for d in dirs if x.split('-')[0] in d]
 if x=='gemini-pro':m=[d for d in dirs if 'google' in d or 'gemini' in d]
 assert m,(x,dirs)
 return m[0]
arfiles={s:'produits/'+resolve(s)+'/index.html' for s in AR}'''
assert old in s
s=s.replace(old,new)
exec(compile(s,'seo-batch51.py','exec'))
