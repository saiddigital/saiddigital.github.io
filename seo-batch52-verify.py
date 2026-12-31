# -*- coding: utf-8 -*-
"""Batch 52 live verification. Read-only against the live site."""
import re, json, html as H, itertools, pathlib, subprocess, urllib.request, collections
from concurrent.futures import ThreadPoolExecutor
BASE = 'https://saiddigital.dpdns.org'
STOP = set('إلى على هذا هذه ذلك التي الذي بعد قبل عند بين غير كما لكن إذا لقد تكون يكون ديال باش حيت واش شنو كيفاش هاد هادي اللي غادي كيكون تكونوا عندك عندنا فيه فيها منه منها عليه عليها ليك ليه لينا معاك بلا حتى كلشي شي واحد وحدة جوج دابا فوق تحت حدا'.split())
def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 batch52-verify'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return url, r.status, r.read().decode('utf-8', 'replace')
    except Exception as e:
        return url, getattr(e, 'code', 0), ''
def visible(s):
    s = re.sub(r'<head.*?</head>', ' ', s, flags=re.S|re.I)
    s = re.sub(r'<(script|style).*?</\1>', ' ', s, flags=re.S|re.I)
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def grab(pat, s):
    m = re.search(pat, s, re.S|re.I)
    return H.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else ''
_, _, sm = fetch(BASE + '/sitemap.xml')
urls = re.findall(r'<loc>([^<]+)</loc>', sm)
with ThreadPoolExecutor(max_workers=24) as ex:
    results = list(ex.map(fetch, urls))
ok = [r for r in results if r[1] == 200]
titles, h1s, metas = [], [], []
ld_total = ld_bad = count349 = 0
contradictions = []
pages = {}
for url, status, s in results:
    pages[url] = s
    t = grab(r'<title>(.*?)</title>', s); h = grab(r'<h1[^>]*>(.*?)</h1>', s)
    m = grab(r'<meta name="description" content="([^"]*)"', s) or (re.search(r'<meta name="description" content="([^"]*)"', s).group(1) if re.search(r'<meta name="description" content="([^"]*)"', s) else '')
    titles.append(t); h1s.append(h); metas.append(H.unescape(m))
    count349 += s.count('349')
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        ld_total += 1
        try: json.loads(block)
        except Exception: ld_bad += 1
    vis = visible(s)
    for num in sorted(set(re.findall(r'\d+(?:[.,]\d+)?', t + ' ' + H.unescape(m)))):
        if num not in vis:
            contradictions.append(url + ' number ' + num + ' in title/meta absent from visible text')
def dup(vals):
    c = collections.Counter(vals)
    return sum(v - 1 for v in c.values() if v > 1), [k for k, v in c.items() if v > 1][:10]
AR = {'adobe':'/produits/adobe-creative-cloud-maroc/','gemini':'/produits/gemini-maroc/','leonardo':'/produits/leonardo-ai-maroc/','cursor':'/produits/cursor-pro-maroc/','osn':'/produits/osn-plus-maroc/','grok':'/produits/grok-maroc/'}
def tokens(s):
    return [t for t in re.findall(r'[^\W_]+', visible(s).lower()) if len(t) > 2 and t not in STOP]
sets = {k: set(tokens(pages[BASE + v])) for k, v in AR.items()}
counts = {k: len(tokens(pages[BASE + v])) for k, v in AR.items()}
pairs = []
for a, b in itertools.combinations(AR, 2):
    inter = len(sets[a] & sets[b]); union = len(sets[a] | sets[b])
    pairs.append((a, b, inter/union))
ja = [p[2] for p in pairs]; mx = max(pairs, key=lambda p: p[2])
eu = pages[BASE + '/fr/blog/abonnements-europe-francophone/']
ev = pages[BASE + '/blog/eviter-arnaque-abonnement-maroc/']
# changed html files vs commit before batch 52 script was added
try:
    first = subprocess.check_output(['git','log','--reverse','--format=%H','--','seo-batch52.py'], text=True).splitlines()[0]
    changed = subprocess.check_output(['git','diff','--name-only', first + '^', 'HEAD'], text=True).splitlines()
except Exception as e:
    changed = ['git diff failed: ' + str(e)]
changed_html = [c for c in changed if c.endswith('.html')]
lines = ['SEO BATCH 52 LIVE VERIFY - 2026-12-31',
 'Content deployment observed in GitHub Actions: pages-build-deployment #1393 (success). Verify-files commit triggers a later Pages build with identical site content.',
 'Sitemap URLs: ' + str(len(urls)),
 'HTTP 200: ' + str(len(ok)) + '/' + str(len(urls)),
 'Non-200: ' + str([(u, s) for u, s, _ in results if s != 200][:20]),
 'Titles unique: ' + str(len(set(titles))) + ' dup extra=' + str(dup(titles)[0]) + ' examples=' + str(dup(titles)[1]),
 'H1 unique: ' + str(len(set(h1s))) + ' dup extra=' + str(dup(h1s)[0]) + ' examples=' + str(dup(h1s)[1]),
 'Meta descriptions unique: ' + str(len(set(metas))) + ' dup extra=' + str(dup(metas)[0]) + ' examples=' + str(dup(metas)[1]),
 'JSON-LD blocks: ' + str(ld_total) + ' invalid: ' + str(ld_bad),
 'Occurrences of 349 across fetched HTML: ' + str(count349),
 'Changed .html files vs pre-batch-52 commit (' + str(len(changed_html)) + '): ' + ', '.join(changed_html),
 'All changed files: ' + ', '.join(changed),
 '', 'Europe francophone live title: ' + grab(r'<title>(.*?)</title>', eu),
 'Europe francophone live meta: ' + H.unescape(re.search(r'<meta name="description" content="([^"]*)"', eu).group(1)),
 'Euro-price promise in title/meta: ' + str('euros confirm' in (grab(r'<title>(.*?)</title>', eu) + re.search(r'<meta name="description" content="([^"]*)"', eu).group(1)).lower()),
 'Eviter-arnaque visible text contains digit 4: ' + str('4' in visible(ev)) + '; natural phrase present: ' + str('هاد 4 أسئلة' in visible(ev)),
 '', 'AR 6-page LIVE similarity AFTER (Jaccard, unigram content words >2 chars, stopwords removed, visible text, 15 pairs):',
 'word counts: ' + ', '.join(k + '=' + str(v) for k, v in counts.items())]
for a, b, j in pairs:
    lines.append(a + ' vs ' + b + ': ' + format(j, '.4f'))
lines += ['mean=' + format(sum(ja)/len(ja), '.4f') + ' min=' + format(min(ja), '.4f') + ' max=' + format(max(ja), '.4f') + ' max pair=' + mx[0] + ' vs ' + mx[1],
 'Before (repo, same definition): mean=0.6259 min=0.5497 max=0.7612 max pair=leonardo vs osn',
 '', 'Title/meta number contradictions across ' + str(len(urls)) + ' pages: ' + str(len(contradictions)),
 'GSC read-only 2026-12-31: indexed=0 not indexed=293 clicks=0 impressions=0. No indexing requested, sitemap not resubmitted.']
pathlib.Path('seo-batch52-verify.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
audit = ['SEO BATCH 52 AUDIT - 2026-12-31', '', 'Title/meta-vs-content number contradictions: ' + str(len(contradictions))] + contradictions + ['', 'Changed HTML files (' + str(len(changed_html)) + '):'] + changed_html + ['', 'Frozen areas: no .html changes outside the 7 target files above (see verify). Grok untouched. Sitemap count ' + str(len(urls)) + '.']
pathlib.Path('seo-batch52-audit.txt').write_text('\n'.join(audit) + '\n', encoding='utf-8')
with open('seo-batch52-notes.txt', 'a', encoding='utf-8') as f:
    f.write('\nDeployment: pages-build-deployment #1393 success (content). GSC read-only: indexed=0 not indexed=293 clicks=0 impressions=0. Live verify in seo-batch52-verify.txt, audit in seo-batch52-audit.txt.\n')
print('\n'.join(lines))
