# -*- coding: utf-8 -*-
"""Batch 52b: remove shared appended blocks after footer on 5 AR pages; add natural 4 to eviter page."""
import re, html as H, itertools, pathlib
STOP = set('إلى على هذا هذه ذلك التي الذي بعد قبل عند بين غير كما لكن إذا لقد تكون يكون ديال باش حيت واش شنو كيفاش هاد هادي اللي غادي كيكون تكونوا عندك عندنا فيه فيها منه منها عليه عليها ليك ليه لينا معاك بلا حتى كلشي شي واحد وحدة جوج دابا فوق تحت حدا'.split())
def visible(s):
    s = re.sub(r'<head.*?</head>', ' ', s, flags=re.S|re.I)
    s = re.sub(r'<(script|style).*?</\1>', ' ', s, flags=re.S|re.I)
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def tokens(s):
    return [t for t in re.findall(r'[^\W_]+', visible(s).lower()) if len(t) > 2 and t not in STOP]
AR = {'adobe':'produits/adobe-creative-cloud-maroc/index.html','gemini':'produits/gemini-maroc/index.html','leonardo':'produits/leonardo-ai-maroc/index.html','cursor':'produits/cursor-pro-maroc/index.html','osn':'produits/osn-plus-maroc/index.html','grok':'produits/grok-maroc/index.html'}
for key in ['adobe','gemini','leonardo','cursor','osn']:
    p = pathlib.Path(AR[key]); s = p.read_text(encoding='utf-8')
    s2, n = re.subn(r'<h2>كيفاش تختار وتأكد قبل ما تخلص؟</h2>.*?(?=<footer)', '', s, count=1, flags=re.S)
    print(key, 'shared block removed:', n)
    assert n == 1, key
    s2 = s2.replace('آخر تحديث: 2026-12-29', 'آخر تحديث: 2026-12-31')
    assert 'كيفاش تختار وتأكد' not in s2
    p.write_text(s2, encoding='utf-8')
EV = pathlib.Path('blog/eviter-arnaque-abonnement-maroc/index.html')
s = EV.read_text(encoding='utf-8')
if 'هاد 4 أسئلة' not in visible(s):
    m = re.search(r'(<h2[^>]*>[^<]*أسئلة قبل ما تبعث الفلوس[^<]*</h2>)', s)
    assert m, 'eviter anchor'
    s = s[:m.end()] + '<p>قبل ما تبعث حتى درهم، طرح هاد 4 أسئلة على أي بائع، وخلي الجواب يكون مكتوب وواضح ماشي غير كلام في مكالمة.</p>' + s[m.end():]
    EV.write_text(s, encoding='utf-8')
    print('eviter: 4 sentence added')
sets = {k: set(tokens(pathlib.Path(v).read_text(encoding='utf-8'))) for k, v in AR.items()}
counts = {k: len(tokens(pathlib.Path(v).read_text(encoding='utf-8'))) for k, v in AR.items()}
pairs = []
for a, b in itertools.combinations(AR, 2):
    inter = len(sets[a] & sets[b]); union = len(sets[a] | sets[b])
    pairs.append((a, b, inter/union, inter/min(len(sets[a]), len(sets[b]))))
ja = [p[2] for p in pairs]; mx = max(pairs, key=lambda p: p[2])
lines = ['', 'BATCH 52b CORRECTION - shared appended blocks after the footer removed from the 5 rewritten AR pages; natural digit 4 sentence added to eviter-arnaque (a stray 4 already existed elsewhere in visible text, so the first pass had skipped it).',
 'Headline similarity = Jaccard (matches Instinct baseline definition: our before mean 0.6259 vs Instinct 0.6310, small stopword-list difference). Overlap coefficient also recorded in the first section.',
 'FINAL AR 6-page similarity AFTER (repo, same definition):',
 'word counts: ' + ', '.join(k+'='+str(v) for k, v in counts.items())]
for a, b, j, o in pairs:
    lines.append(a+' vs '+b+': jaccard='+format(j,'.4f')+' overlap='+format(o,'.4f'))
lines.append('jaccard mean='+format(sum(ja)/len(ja),'.4f')+' min='+format(min(ja),'.4f')+' max='+format(max(ja),'.4f')+' max pair='+mx[0]+' vs '+mx[1])
with open('seo-batch52-notes.txt','a',encoding='utf-8') as f:
    f.write('\n'.join(lines)+'\n')
print('\n'.join(lines))
