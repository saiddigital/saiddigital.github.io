import re,json,collections,urllib.request,time
def get(u):
    req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req,timeout=30) as r:
        return r.status,r.read().decode('utf-8','ignore')
for attempt in range(12):
    st,sm=get('https://saiddigital.dpdns.org/sitemap.xml?b57='+str(int(time.time())))
    urls=re.findall(r'<loc>([^<]+)</loc>',sm)
    st2,probe=get('https://saiddigital.dpdns.org/en/products/claude-max-5x/?b57='+str(int(time.time())))
    print('probe',attempt,st,len(urls),'marker','seo-batch57' in probe)
    if 'seo-batch57' in probe: break
    time.sleep(20)
print('sitemap',len(urls))
repo=open('sitemap.xml',encoding='utf-8').read(); rurls=re.findall(r'<loc>([^<]+)</loc>',repo)
print('sitemap_same_set_order',urls==rurls)
print('lastmod_2027',sm.count('<lastmod>2027-01-01</lastmod>'))
titles=[];h1s=[];metas=[];ld=0;invalid=0;counts=collections.Counter();bad=[];faqitems=0;edited=[]
for u in urls:
    try:
        st,s=get(u)
    except Exception as e:
        bad.append((u,str(e))); continue
    if st!=200: bad.append((u,st))
    m=re.search(r'<title>(.*?)</title>',s,re.S); titles.append(m.group(1).strip() if m else '')
    m=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S); h1s.append(re.sub(r'<[^>]+>','',m.group(1)).strip() if m else '')
    m=re.search(r'<meta name="description" content="([^"]*)"',s); metas.append(m.group(1) if m else '')
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
        ld+=1
        try:
            d=json.loads(b)
            if d.get('@type')=='FAQPage': faqitems+=len(d.get('mainEntity',[]))
        except Exception: invalid+=1
    for n in ['30','120','500','700','349']: counts[n]+=len(re.findall(r'(?<!\d)'+n+r'(?!\d)',s))
    if 'seo-batch57' in s: edited.append((u,s.count('<details'),'dateModified":"2027-01-01"' in s))
print('bad',bad[:20],'ok',len(urls)-len(bad))
for name,arr in [('titles',titles),('h1',h1s),('meta',metas)]:
    c=collections.Counter(arr); print(name,len(arr),'unique',len(c),'dupgroups',sum(1 for v in c.values() if v>1),[k for k,v in c.items() if v>1][:5])
print('jsonld_blocks',ld,'invalid',invalid,'faqitems',faqitems,'digits',dict(counts))
print('edited_live',len(edited))
for e in edited: print(e)
