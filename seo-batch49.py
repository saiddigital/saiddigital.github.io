import re,os,json,hashlib,urllib.request,urllib.error,collections,html
DATE='2026-12-31'; VDATE='31 December 2026'
sm=open('sitemap.xml',encoding='utf-8').read(); urls=re.findall(r'<loc>([^<]+)</loc>',sm)
assert len(urls)==700, len(urls)
def fpath(u):
    p=u.replace('https://saiddigital.dpdns.org','').strip('/')
    return (p+'/index.html') if p else 'index.html'
frozen=[u for u in urls if 'apple-tv' in u or 'peacock' in u]
HUB='en/blog/subscription-for-company-small-team/index.html'
sector=[u for u in urls if re.search(r'/(en/blog/subscription-|fr/blog/abonnement-|blog/abonnement|blog/ichtirak)',u) and fpath(u)!=HUB]
def hashes(us): return {u:hashlib.sha256(open(fpath(u),'rb').read()).hexdigest() for u in us}
fh0,sh0=hashes(frozen),hashes(sector)
print('frozen',len(frozen),frozen); print('sector-guarded',len(sector))
PROD={
'apple-music':('Apple Music','listening to albums and playlists across your phone and computer','whether your devices and region support the catalogue you expect','https://www.apple.com/apple-music/'),
'bitdefender':('Bitdefender','protecting a Windows laptop used for banking, invoices and client files','how many devices need cover and whether a work computer is included','https://www.bitdefender.com/'),
'canva-pro':('Canva Pro','making price lists, menus, social posts and simple brand assets without a designer','which email the activation should sit on, because your designs stay with that account','https://www.canva.com/pro/'),
'capcut-pro':('CapCut Pro','editing short product videos and reels with captions, effects and cleaner exports','whether you mainly edit on phone or desktop, so the account fits your workflow','https://www.capcut.com/'),
'chatgpt-plus':('ChatGPT Plus','drafting replies, summarising documents and planning content for a small business','whether you need a private account of your own rather than a shared login','https://chatgpt.com/pricing/'),
'disney-plus':('Disney+','family films and series nights at home','which profiles and devices in the household will actually use it','https://www.disneyplus.com/'),
'figma':('Figma','designing app screens, landing pages and client mock-ups in the browser','whether collaborators need edit access or only view access to files','https://www.figma.com/pricing/'),
'gemini':('Gemini','research, writing help and working across Google documents and mail','which Google account you use every day, so the upgrade lands in the right place','https://gemini.google.com/'),
'grok':('Grok','asking questions, following current topics and drafting posts','which account you sign in with, so access is not tied to the wrong profile','https://x.ai/grok'),
'microsoft-365':('Microsoft 365','Word documents, Excel sheets and PowerPoint files for everyday office work','whether you need the desktop apps, cloud storage, or both for your files','https://www.microsoft.com/en-us/microsoft-365'),
'midjourney':('Midjourney','creating concept images, mood boards and campaign visuals from text prompts','how you will use the images commercially, and to read the official terms for that use','https://www.midjourney.com/'),
'netflix':('Netflix','films and series at home on the television, tablet or phone','how many screens watch at the same time in your household','https://www.netflix.com/'),
'nordvpn':('NordVPN','using public Wi-Fi more safely while travelling or working from a cafe','which devices you travel with, so each one is covered before you leave','https://nordvpn.com/'),
'osn-plus':('OSN+','Arabic and international series and films for the household','whether the catalogue matches what your family actually watches','https://www.osnplus.com/'),
'prime-video':('Prime Video','films and series included with a Prime membership or bought separately','whether the title you want is included or is a separate rental or purchase','https://www.primevideo.com/'),
'youtube-premium':('YouTube Premium','watching without ads, downloading videos and listening with the screen off','which Google account you watch with on your phone and television','https://www.youtube.com/premium')}
def check(url):
    for cand in [url,'https://'+urllib.request.urlparse(url).netloc+'/']:
        try:
            req=urllib.request.Request(cand,headers={'User-Agent':'Mozilla/5.0'})
            with urllib.request.urlopen(req,timeout=20) as r:
                if r.status<400: return cand,r.status
        except Exception as e:
            code=getattr(e,'code',None)
            if code and code<400: return cand,code
    return url,'FAILED'
outbound={}
for slug,(name,use,chk,url) in PROD.items():
    outbound[slug]=check(url); print('official',slug,outbound[slug])
def esc(s): return html.escape(s,quote=True)
def faq_html(faqs):
    return ''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q,a in faqs)
def faq_ld(faqs):
    d={'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faqs]}
    return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
def apply(path,section,faqs,alt):
    t=open(path,encoding='utf-8').read()
    if 'data-batch49' in t: return False
    def img_repl(m):
        tag=m.group(0)
        if 'alt="' in tag: tag=re.sub(r'alt="[^"]*"','alt="'+esc(alt)+'"',tag,count=1)
        else: tag=tag.replace('<img','<img alt="'+esc(alt)+'"',1)
        return tag
    t=re.sub(r'<img[^>]*>',img_repl,t,count=1)
    t=re.sub(r'("dateModified"\s*:\s*")[0-9-]+',r'\g<1>'+DATE,t)
    t=re.sub(r'(Last updated:?\s*)[0-9]{1,2} [A-Za-z]+ [0-9]{4}',r'\g<1>'+VDATE,t)
    t=re.sub(r'(last updated:?\s*)[0-9]{1,2} [A-Za-z]+ [0-9]{4}',r'\g<1>'+VDATE,t)
    block=f'<section data-batch49="1"><h2>{section[0]}</h2>'+''.join(f'<p>{p}</p>' for p in section[1])+'<h2>Frequently asked questions</h2>'+faq_html(faqs)+f'<p>Last updated {VDATE}.</p></section>'
    for anchor in ['</main>','<footer','</body>']:
        if anchor in t: t=t.replace(anchor,block+anchor,1); break
    t=t.replace('</body>',faq_ld(faqs)+'</body>',1) if '</body>' in t else t+faq_ld(faqs)
    open(path,'w',encoding='utf-8').write(t); return True
def visible(path):
    t=open(path,encoding='utf-8').read(); t=re.sub(r'<script.*?</script>',' ',t,flags=re.S); t=re.sub(r'<style.*?</style>',' ',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t)
    return re.findall(r'[a-z0-9]+',html.unescape(t).lower())
def sim(paths):
    grams=[]
    for p in paths:
        w=visible(p); grams.append(set(tuple(w[i:i+5]) for i in range(len(w)-4)))
    vals=[]
    for i in range(len(grams)):
        for j in range(i+1,len(grams)):
            u=grams[i]|grams[j]; vals.append(len(grams[i]&grams[j])/len(u) if u else 0)
    return round(sum(vals)/len(vals),4) if vals else 0
prod_paths=[f'en/products/{s}/index.html' for s in PROD]
sim_before=sim(prod_paths)
changed=[]; faq_count=0; hub_out=0; family_to_hub=0; prices_to_family=0
hub_faqs=[('How much does ChatGPT Plus cost in Morocco for a small business?','At Said Digital, a private ChatGPT Plus account is 120 MAD/month. Confirm the account type and duration on WhatsApp before you pay, and compare that with the official plan terms for your country.'),
('Is ChatGPT Plus worth it for a small business in Morocco?','It can be worth it if you use it every week for customer replies, product descriptions, summaries or planning, and if a private account saves you real time. It is harder to justify if you only ask an occasional question, where the free version may be enough. Judge it by hours saved, not by hype.'),
('Is Canva Pro worth it for a small business, and can I use these tools for business work?','Canva Pro is often worth it for a small business that regularly makes price lists, menus or social posts and wants its own brand assets in one place; it is less useful if you rarely design anything. For business use, read the official terms of each service before relying on it commercially, keep invoices and account details, and do not share accounts in ways the terms do not allow. This is general information, not legal advice.')]
hub_paras=[
'For a small business in Morocco, the useful question is not how many subscriptions you can collect, but which tools remove a weekly bottleneck: answering customers, writing product copy, making a price list, or keeping documents tidy. Start with the job, then choose the tool, and only then compare the price and the account type.',
'A practical starter pair is <a href="/en/products/chatgpt-plus/">a private ChatGPT Plus account for drafting and planning</a> alongside <a href="/en/products/canva-pro/">Canva Pro activated on your own email for designs</a>. Before ordering, check the <a href="/en/prices/">current subscription prices in Morocco</a>, read <a href="/en/how-to-pay/">how to pay without an international card</a>, and see the <a href="/en/guarantee/">guarantee and replacement terms</a> so you know what happens if activation fails.',
'Keep business use clean: use your own email where the service allows it, keep a simple record of what you bought and when it renews, and check the official terms for commercial use of anything you publish. OpenAI publishes its current plans on the <a href="https://chatgpt.com/pricing/" rel="noopener">official ChatGPT pricing page</a>, which is the place to confirm plan names and limits before you decide. Said Digital is an independent store and ordering is by WhatsApp only.']
if apply(HUB,('Digital subscriptions for a small business in Morocco: what is actually worth paying for',hub_paras),hub_faqs,'Digital subscriptions for a small business in Morocco, including ChatGPT Plus and Canva Pro'):
    changed.append(HUB); faq_count+=3; hub_out=5
for slug,(name,use,chk,url) in PROD.items():
    path=f'en/products/{slug}/index.html'; ourl,status=outbound[slug]
    paras=[f'People in Morocco usually look at {name} for one clear job: {use}. If that job comes up every week, a subscription can make sense; if it is a one-off, check first whether a free tier, a trial on the official site, or a shorter duration covers you before you commit.',
    f'Before you order {name}, confirm {chk}. Then check the <a href="/en/prices/">subscription prices page</a> and <a href="/en/how-to-pay/">how payment works without an international card</a>, and if you run a shop or a small team, compare it with our guide to <a href="/en/blog/subscription-for-company-small-team/">subscriptions for a small team in Morocco</a>. Ordering at Said Digital is by WhatsApp, and the account type and duration are confirmed with you before payment.',
    f'For plan names, limits and current terms, read the <a href="{ourl}" rel="noopener">official {name} page</a> first. Said Digital is an independent store, not the official provider, so the official page is the reference for what the service itself includes.']
    faqs=[(f'What should I check before buying {name} in Morocco?',f'Check {chk}. Also confirm the account type, the duration and the exact price on WhatsApp before paying, because offers can differ by account type.'),
    (f'Is {name} worth it for regular use?',f'It is most likely to be worth it when you are regularly {use}. If you would only open it occasionally, a free option or a shorter duration is usually the safer first step.'),
    (f'How do I order {name} from Said Digital?','Message us on WhatsApp with the product name, confirm the account type, duration and price, then follow the payment instructions you are given. Keep your confirmation message until activation is complete.')]
    if apply(path,(f'{name} in Morocco: who it suits and what to check first',paras),faqs,f'{name} subscription in Morocco from Said Digital'):
        changed.append(path); faq_count+=3; family_to_hub+=1
pp='en/prices/index.html'
links=' '.join(f'<a href="/en/products/{s}/">{PROD[s][0]} in Morocco</a>' for s in PROD)
t=open(pp,encoding='utf-8').read()
if 'data-batch49' not in t:
    block=f'<section data-batch49="1"><h2>Product pages to compare before you order</h2><p>{links}</p><p>Last updated {VDATE}.</p></section>'
    for anchor in ['</main>','<footer','</body>']:
        if anchor in t: t=t.replace(anchor,block+anchor,1); break
    t=re.sub(r'("dateModified"\s*:\s*")[0-9-]+',r'\g<1>'+DATE,t)
    t=re.sub(r'(Last updated:?\s*)[0-9]{1,2} [A-Za-z]+ [0-9]{4}',r'\g<1>'+VDATE,t)
    open(pp,'w',encoding='utf-8').write(t); changed.append(pp); prices_to_family=len(PROD)
sim_after=sim(prod_paths)
assert hashes(frozen)==fh0,'frozen changed'
assert hashes(sector)==sh0,'sector changed'
price_tokens={}
for p in changed:
    t=open(p,encoding='utf-8').read(); txt=re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>',' ',t,flags=re.S))
    toks=re.findall(r'\b\d[\d.,]*\s*(?:MAD|USD|EUR|GBP|dirhams?|درهم|\$|€|£)|(?:\$|€|£)\s*\d[\d.,]*',txt)
    price_tokens[p]=sorted(set(x.strip() for x in toks))
wa={}
for p in changed:
    t=open(p,encoding='utf-8').read(); links_wa=re.findall(r'href="(https://wa\.me/[^"]+)"',t)
    wa[p]=f"{sum(1 for x in links_wa if 'text=' in x)}/{len(links_wa)} source-tagged"
notes=[]
notes.append('SEO batch 49 notes - 31 December 2026')
notes.append('Hub chosen: https://saiddigital.dpdns.org/en/blog/subscription-for-company-small-team/ - existing English page whose intent is subscriptions for a company/small team in Morocco, closest to digital subscriptions for small business Morocco; no new page. It is a generic small-team page, not a trade-sector page; every other sector page was hash-guarded and unchanged.')
notes.append(f'Hub links added: hub to money pages {hub_out} (ChatGPT Plus, Canva Pro, prices, how-to-pay, guarantee); back-links to hub from money/family pages {family_to_hub} (including ChatGPT Plus and Canva Pro product pages).')
notes.append('Family method: slug-pattern grouping (product token normalised) over the 700 sitemap URLs, by language, excluding sector pages, frozen Apple TV+/Peacock, city, gratuit and cheap families already done. Largest remaining non-sector family: EN product pages <product> = 16 (ar produits <product>-maroc = 16, fr produits <product>-maroc = 16; gratuit 7 done, cheap 7+7 done, prix 3). Chosen: the 16 EN product pages.')
notes.append(f'Family similarity (mean pairwise Jaccard of visible-text word 5-grams, 16 EN product pages): before {sim_before}, after {sim_after}.')
notes.append(f'Pages changed ({len(changed)}): '+', '.join(changed))
notes.append(f'FAQs added: {faq_count} (3 hub + 3 x 16 product pages), visible text matching JSON-LD.')
notes.append('Outbound official links added: '+'; '.join(f"{s} -> {outbound[s][0]} ({outbound[s][1]})" for s in PROD)+'; hub -> https://chatgpt.com/pricing/ (read in browser, loads).')
notes.append(f'Internal links added: hub->money {hub_out}; family->hub {family_to_hub}; family->prices/how-to-pay {family_to_hub*2}; prices->family {prices_to_family}; sibling links added among family pages 0.')
notes.append(f'Frozen Apple TV+/Peacock pages ({len(frozen)}): '+', '.join(frozen)+' - sha256 unchanged in repo.')
notes.append(f'Sector pages hash-guarded unchanged: {len(sector)} (en/blog/subscription-*, fr/blog/abonnement-*, blog/abonnement*, blog/ichtirak*, excluding the generic small-team hub).')
notes.append('Price tokens on changed pages: '+json.dumps(price_tokens,ensure_ascii=False))
notes.append('WhatsApp links on changed pages: '+json.dumps(wa,ensure_ascii=False))
notes.append('No pages created/deleted/merged; sitemap untouched at 700 URLs. No new numeric prices beyond confirmed ones in new text (hub FAQ: ChatGPT Plus 120 MAD/month only).')
open('seo-batch49-notes.txt','w',encoding='utf-8').write('\n'.join(notes)+'\n')
print('\n'.join(notes))
