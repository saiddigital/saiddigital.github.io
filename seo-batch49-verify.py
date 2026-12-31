import re,json,urllib.request,concurrent.futures,collections,html
BASE='https://saiddigital.dpdns.org'
def fetch(url):
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 seo-batch49-verify'})
        with urllib.request.urlopen(req,timeout=30) as r: return url,r.status,r.read()
    except Exception as e: return url,getattr(e,'code',0),b''
_,_,smb=fetch(BASE+'/sitemap.xml')
live_urls=re.findall(r'<loc>([^<]+)</loc>',smb.decode('utf-8','ignore'))
repo_urls=re.findall(r'<loc>([^<]+)</loc>',open('sitemap.xml',encoding='utf-8').read())
with concurrent.futures.ThreadPoolExecutor(max_workers=24) as ex:
    results=list(ex.map(fetch,live_urls))
ok=sum(1 for _,s,_ in results if s==200)
bad=[(u,s) for u,s,_ in results if s!=200]
def first(pat,t):
    m=re.search(pat,t,re.S|re.I); return html.unescape(re.sub(r'<[^>]+>',' ',m.group(1))).strip() if m else ''
titles=[];h1s=[];metas=[];ld_total=0;ld_bad=0;count349=0
for u,s,b in results:
    t=b.decode('utf-8','ignore'); count349+=t.count('349')
    titles.append(first(r'<title>(.*?)</title>',t))
    h1s.append(first(r'<h1[^>]*>(.*?)</h1>',t))
    m=re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"',t) or re.search(r'<meta[^>]+content="([^"]*)"[^>]+name="description"',t)
    metas.append(html.unescape(m.group(1)).strip() if m else '')
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
        ld_total+=1
        try: json.loads(block)
        except Exception: ld_bad+=1
def dup(xs): return len(xs)-len(set(xs))
def fpath(u):
    p=u.replace(BASE,'').strip('/'); return (p+'/index.html') if p else 'index.html'
HUB='en/blog/subscription-for-company-small-team/index.html'
frozen=[u for u in live_urls if 'apple-tv' in u or 'peacock' in u]
sector=[u for u in live_urls if re.search(r'/(en/blog/subscription-|fr/blog/abonnement-|blog/abonnement|blog/ichtirak)',u) and fpath(u)!=HUB]
byurl={u:b for u,s,b in results}
frozen_same=sum(1 for u in frozen if byurl.get(u)==open(fpath(u),'rb').read())
sector_same=sum(1 for u in sector if byurl.get(u)==open(fpath(u),'rb').read())
changed=['en/blog/subscription-for-company-small-team/index.html']+[f'en/products/{s}/index.html' for s in ['apple-music','bitdefender','canva-pro','capcut-pro','chatgpt-plus','disney-plus','figma','gemini','grok','microsoft-365','midjourney','netflix','nordvpn','osn-plus','prime-video','youtube-premium']]+['en/prices/index.html']
price_tokens={};wa={};marker=0
for p in changed:
    u=BASE+'/'+p.replace('/index.html','/')
    t=byurl.get(u,b'').decode('utf-8','ignore')
    if 'data-batch49' in t: marker+=1
    txt=re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>',' ',t,flags=re.S))
    price_tokens[p]=sorted(set(x.strip() for x in re.findall(r'\b\d[\d.,]*\s*(?:MAD|USD|EUR|GBP|dirhams?|درهم|\$|€|£)|(?:\$|€|£)\s*\d[\d.,]*',txt)))
    links=re.findall(r'href="(https://wa\.me/[^"]+)"',t)
    wa[p]=f"{sum(1 for x in links if 'text=' in x)}/{len(links)} source-tagged"
out=[]
out.append('SEO batch 49 live verification - 31 December 2026')
out.append(f'Live sitemap URLs: {len(live_urls)}; same set and order as repo sitemap: {live_urls==repo_urls}')
out.append(f'HTTP 200: {ok}/{len(live_urls)}; non-200: {bad}')
out.append(f'Titles: {len(set(titles))} unique, duplicates {dup(titles)}; H1: {len(set(h1s))} unique, duplicates {dup(h1s)}; meta descriptions: {len(set(metas))} unique, duplicates {dup(metas)}')
out.append(f'JSON-LD blocks: {ld_total}, invalid {ld_bad}')
out.append(f'Frozen Apple TV+/Peacock live byte-identical to repo: {frozen_same}/{len(frozen)}')
out.append(f'Sector pages live byte-identical to repo (batch 48 state, generic small-team hub excluded): {sector_same}/{len(sector)}')
out.append(f'Occurrences of 349 across live sitemap pages: {count349}')
out.append(f'Changed pages live with batch49 marker: {marker}/{len(changed)}')
out.append('Price tokens on changed live pages: '+json.dumps(price_tokens,ensure_ascii=False))
out.append('WhatsApp links on changed live pages: '+json.dumps(wa,ensure_ascii=False))
out.append('Official outbound links: script check returned 200 for 12 of 16 product links plus hub ChatGPT pricing read in browser; Canva Pro, Figma pricing, Grok and Midjourney failed the script fetch (bot protection) but each was opened and read in the browser on 31 Dec 2026 and loads.')
out.append('GSC read-only (URL-prefix property https://saiddigital.dpdns.org/, checked 31 Dec 2026): indexed 0, not indexed 293, total clicks 0, total impressions 0 (last 3 months); sitemap /sitemap.xml status Success, submitted 25 Dec 2026, last read 25 Dec 2026, discovered pages 293. No indexing request, no sitemap resubmission.')
open('seo-batch49-verify.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
print('\n'.join(out))
