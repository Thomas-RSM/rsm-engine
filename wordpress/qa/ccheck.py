"""ccheck.py -> local checks on city pages before publishing: lengths, keyword placement, word share, and 8-word overlap between city pages."""
import sys, re, os, collections, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cities import CITY_PAGES
def texts(d):
    out = [d['h1'], d['answer'], d['subline'], d['search_h2']] + d['search_p'] + [c for r in d['searches'] for c in r] + [d['market_h2']] + d['market_p'] + [d['trades_h2']] + d['trades_p'] + [d['work_h2']] + d['work_p'] + [d['remote_h2'], d['remote_p'][0], d['choose_h2']] + d['choose_p'] + [c for r in d['checks'] for c in r] + [d['example_p'], d['rule_h2']] + d['rule_p'] + [d['faq_h2']]
    for q, a in d['faqs']: out += [q, a]
    return out + [re.sub('<[^>]+>', '', d['closing_h2']), d['closing_p']]
w = lambda s: len(re.findall(r"[A-Za-z0-9’'-]+", s)); bad = 0; sh = {}
for d in CITY_PAGES:
    e = []; t = texts(d); txt = ' '.join(t); low = txt.lower(); kws = d['kw'].split(';')
    if not 110 <= len(d['desc']) <= 155: e.append('desc %d chars' % len(d['desc']))
    n = w(d['answer']); s = len(re.findall(r'[.!?](\s|$)', d['answer']))
    if not 40 <= n <= 62 or s > 3: e.append('answer %d words %d sentences' % (n, s))
    for q, a in d['faqs']:
        if not 44 <= w(a) <= 60: e.append('faq %d words: %s' % (w(a), q))
        if re.search(r"[’']", q[:40]): e.append('apostrophe early in faq q: ' + q)
    for p in t:
        if len(re.findall(r'[.!?](\s|$)', p)) > 3 and p not in [a for q, a in d['faqs']]: e.append('over 3 sentences: ' + p[:40])
    for where, x in (('title', d['title']), ('desc', d['desc']), ('h1', d['h1']), ('answer', d['answer'])):
        if kws[0] not in x.lower(): e.append('lead keyword not in ' + where)
    h2s = [d[k] for k in d if k.endswith('_h2')]
    if not any(kws[0] in x.lower() for x in h2s): e.append('lead keyword in no H2')
    for k in kws[1:]:
        if k not in low: e.append('support keyword missing: ' + k)
    if d['example'] not in low: e.append('example missing')
    for x in d['trade'].split(';'):
        if x not in low: e.append('trade word missing: ' + x)
    for b in re.findall(r'\b(best|leading|top-rated|number one|guarantee\w*|cheap\w*|largest|biggest|unlock\w*|elevat\w*|game-changer|cutting-edge|seamless\w*|best-in-class|world-class)\b', low): e.append('word to avoid: ' + b)
    c = collections.Counter(re.findall(r"[a-z0-9]+", low)); tot = sum(c.values()) + 450   # the page also carries about 450 standing words
    for k in [d['city'].lower().split()[-1], 'seo', 'search']:
        if c[k] / tot > 0.026: e.append('word share high: %s %d of %d' % (k, c[k], tot))
    ws = re.findall(r"[a-z0-9’]+", low); sh[d['slug']] = {' '.join(ws[i:i + 8]) for i in range(len(ws) - 7)}
    print(d['slug'], 'OK' if not e else e, '· words', w(txt)); bad += len(e)
for a, b in itertools.combinations(sh, 2):
    o = len(sh[a] & sh[b]) / max(1, min(len(sh[a]), len(sh[b]))) * 100
    if o > 3: print('overlap %s ~ %s: %.1f%%' % (a, b, o)); bad += o > 6
sys.exit(1 if bad else 0)
