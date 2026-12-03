#!/usr/bin/env python3
"""tcheck.py -> shared 8-word runs between trade-in-city specs in pages.py, before anything is published.
An approximation of the gate's shared-copy check (specs only, not the rendered page), used to catch
same-city pages of different trades that reuse each other's sentences."""
import re, sys, os
s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pages.py')).read()
B = {}
for m in re.finditer(r"tcity\(dict\((\w+), slug='([a-z-]+)'", s):
    j = s.find('tcity(dict(', m.end()); j = j if j > 0 else s.rindex('\n    return P')
    t = re.sub(r"(desc|kw|example|trade|near|title|closing_h2|closing_p)=.*?\n", ' ', s[m.start():j])
    t = re.sub(r"(ai_p=\['[^\n]*?',)\n[^\n]*\n", r'\1\n', t)   # the second AI paragraph is rendered as a standard block
    w = re.findall(r"[a-z0-9']+", t.lower().replace('’', "'"))
    B[(m.group(1), m.group(2))] = {' '.join(w[i:i + 8]) for i in range(len(w) - 7)}
lim = float(sys.argv[1]) if len(sys.argv) > 1 else 9.0; out = []
K = list(B)
for i, a in enumerate(K):
    for b in K[i + 1:]:
        sh = len(B[a] & B[b]); p = 100.0 * sh / min(len(B[a]), len(B[b]))
        if p >= lim: out.append((round(p, 1), a, b))
for r in sorted(out, reverse=True)[:40]: print(r)
print(len(K), 'specs ·', len(out), 'pairs at or over', lim, '%')
