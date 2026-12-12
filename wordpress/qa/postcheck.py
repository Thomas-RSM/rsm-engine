"""postcheck.py [key] -> quick local checks on blog posts before publishing (lengths, keyword placement, word share)."""
import sys, re, os, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from posts import POSTS
STOP = set('the a an and or of to in on for is it that this with as by be are at from your you not one each does do can what how its if than then when have has was will page pages'.split())
bad = 0
def flat(d):
    out = [d['h1'], d['answer'], d['subline'], d['keys_h2']] + d['keys_p'] + list(d['keys_heads']) + [d['keys_caption']] + [c for r in d['keys'] for c in r]
    for x in d['explain']: out += [x[1]] + x[2]
    out += [d['check_h2']] + d['check_p'] + [c for r in d['checks'] for c in r] + [d['example_p'], d['verdict_h2']] + d['verdict_p'] + [d['rsm_h2']] + d['rsm_p'] + [d['faq_h2']]
    for q, a in d['faqs']: out += [q, a]
    out += [re.sub('<[^>]+>', '', d['closing_h2']), d['closing_p'], d['card']]
    return ' '.join(out)
for d in POSTS:
    if len(sys.argv) > 1 and d['key'] not in sys.argv[1:]: continue
    e = []
    w = lambda s: len(re.findall(r"[A-Za-z0-9’'-]+", s))
    if not 110 <= len(d['desc']) <= 155: e.append('desc %d chars' % len(d['desc']))
    if not 40 <= len(d['title']) <= 60: e.append('title %d chars' % len(d['title']))
    n = w(d['answer']); s = len(re.findall(r'[.!?](\s|$)', d['answer']))
    if not 40 <= n <= 62 or s > 3: e.append('answer %d words %d sentences' % (n, s))
    for q, a in d['faqs']:
        if not 44 <= w(a) <= 60: e.append('faq %d words: %s' % (w(a), q))
        if re.search(r"[’']", q[:40]): e.append('apostrophe early in faq q: ' + q)
    paras = [d['answer'], d['subline']] + d['keys_p'] + [q for x in d['explain'] for q in x[2]] + d['check_p'] + [d['example_p']] + d['verdict_p'] + d['rsm_p'] + [d['closing_p']]
    for pp in paras:
        if len(re.findall(r'[.!?][”"]?(\s|$)', pp)) > 3: e.append('over 3 sentences: ' + pp[:50])
    kws = d['kw'].split(';'); txt = flat(d); low = txt.lower(); h2s = [d['keys_h2']] + [x[1] for x in d['explain']] + [d['check_h2'], d['verdict_h2'], d['rsm_h2'], d['faq_h2']]
    lead = kws[0]
    for where, t in (('title', d['title']), ('desc', d['desc']), ('h1', d['h1']), ('answer', d['answer'])):
        if lead not in t.lower(): e.append('lead keyword not in ' + where)
    if not any(lead in x.lower() for x in h2s): e.append('lead keyword in no H2')
    for k in kws[1:]:
        if k not in low: e.append('support keyword missing: ' + k)
        if not any(k in x.lower() for x in h2s + [q for q, _ in d['faqs']]): e.append('support keyword in no heading or FAQ question: ' + k)
    if d['example'] not in low: e.append('example missing: ' + d['example'])
    for t in d['trade'].split(';'):
        if t not in low: e.append('trade word missing: ' + t)
    for b in re.findall(r'\b(best|leading|top-rated|number one|#1|guarantee\w*|cheap\w*|unlock\w*|elevat\w*|game-changer|cutting-edge|seamless\w*|best-in-class|world-class)\b', low.replace('google guaranteed', 'google program')):  # the product's own name is not a promise
        e.append('word to avoid: ' + b)
    words = [x for x in re.findall(r"[a-z0-9]+", low) if x not in STOP]; c = collections.Counter(words)
    for k, v in c.most_common(4):
        if v / (len(re.findall(r"[a-z0-9]+", low)) + 450) > 0.028: e.append('word share high: %s %d of %d' % (k, v, len(words)))
    lw = re.findall(r'[a-z0-9]+', lead); allw = re.findall(r'[a-z0-9]+', low.replace('’', ''))
    hits = sum(1 for i in range(len(allw)) if allw[i:i + len(lw)] == lw); dens = 100.0 * hits * len(lw) / (len(allw) + 450)
    if dens > 1.85: e.append('lead keyword density %.2f%% (%d uses)' % (dens, hits))
    if d['desc'].count('.') < 2: e.append('description needs two full stops (complete sentences, Standard 112)')
    if len(d['fig'][1].split()) > 20 or d['fig'][1].count(',') > 4: e.append('figure alt over 20 words or a list (Standard 138)')
    if d['name'].strip().endswith('?') or d['card'].strip().endswith('?'): e.append('card name or line ends with a question mark (counted as a visible FAQ question on the hub)')
    for r in d['checks']:
        if r[1].strip().endswith('?'): e.append('check title is a question: ' + r[1])
    if re.search(r'\[[^\]]+\]', txt + ' '.join(' '.join(i) for i in (d['fig'][0].get('items') or [])) + d['fig'][0].get('title', '')): e.append('bracketed placeholder')
    if not all(len(x) > 3 for x in d['explain']): e.append('an explain section has no onward link')
    print(d['key'], 'OK' if not e else e, '· words', w(txt)); bad += len(e)
sys.exit(1 if bad else 0)
