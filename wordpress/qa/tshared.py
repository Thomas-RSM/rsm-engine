#!/usr/bin/env python3
"""tshared.py TRADE1 city TRADE2 city -> the 8-word runs two city specs share (for rewriting before publication)."""
import re, sys, os
s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pages.py')).read()
def blk(t, c):
    i = s.index("tcity(dict(%s, slug='%s'" % (t, c)); j = s.find('tcity(dict(', i + 10); b = s[i:j if j > 0 else s.rindex('\n    return P')]
    b = re.sub(r"(desc|kw|example|trade|near|title|closing_h2|closing_p)=.*?\n", ' ', b); return re.sub(r"(ai_p=\['[^\n]*?',)\n[^\n]*\n", r'\1\n', b)
W = lambda t: re.findall(r"[a-z0-9']+", t.lower().replace('’', "'"))
KEYS = {'search', 'p', 'h2', 'caption', 'fig', 'alt', 'cap', 'local', 'rank', 'work', 'leads', 'ai', 'check', 'checks', 'faq', 'faqs', 'example'}
a, b = W(blk(sys.argv[1], sys.argv[2])), W(blk(sys.argv[3], sys.argv[4])); n = 8
sa = {' '.join(a[i:i + n]) for i in range(len(a) - n + 1)}; cur = []
for i in range(len(b) - n + 1):
    if ' '.join(b[i:i + n]) in sa: cur.append(i)
    elif cur:
        run = b[cur[0]:cur[-1] + n]; cur = []
        if sum(1 for w in run if w in KEYS) < 2: print('-', ' '.join(run)[:230])
