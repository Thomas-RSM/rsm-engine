"""Landing page plan: 20 city pages, 8 state pages, 3 suburb pages and 10 new trade pages. Run to write landing-map.csv and check every keyword against the live site and the blog plan."""
import csv, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
C = [  # slug, city, lead, support 1, support 2  (all from Google Suggest, evidence/google-suggest-landing-2026-11-29.json; company names in the suggestions are never used)
 ('dallas', 'Dallas', 'seo company in dallas', 'seo services dallas', 'dallas seo agency'),
 ('houston', 'Houston', 'seo company in houston', 'seo services houston tx', 'local seo company houston'),
 ('new-york', 'New York', 'seo company in new york', 'new york seo agency', 'seo services new york city'),
 ('los-angeles', 'Los Angeles', 'seo company in los angeles', 'los angeles seo company', 'local seo services los angeles'),
 ('chicago', 'Chicago', 'seo company in chicago', 'seo services chicago', 'chicago seo agencies'),
 ('miami', 'Miami', 'seo company in miami', 'seo services miami', 'miami seo agency'),
 ('atlanta', 'Atlanta', 'seo company in atlanta', 'atlanta seo agency', 'local seo company atlanta'),
 ('phoenix', 'Phoenix', 'seo company in phoenix', 'seo services phoenix az', 'local seo services phoenix'),
 ('denver', 'Denver', 'seo company in denver', 'denver seo agency', 'seo services denver'),
 ('fresno', 'Fresno', 'seo company in fresno', 'fresno seo agency', 'seo services fresno'),
 # second set, Nov 30, 2026 (evidence/google-suggest-cities2-2026-11-30.json)
 ('philadelphia', 'Philadelphia', 'seo company in philadelphia', 'philadelphia seo services', 'philadelphia seo agency'),
 ('san-diego', 'San Diego', 'seo company in san diego', 'seo services san diego', 'local seo agency san diego'),
 ('san-antonio', 'San Antonio', 'seo company in san antonio', 'seo services san antonio', 'seo agency san antonio'),
 ('austin', 'Austin', 'seo company in austin', 'seo services austin', 'austin seo agency'),
 ('seattle', 'Seattle', 'seo company in seattle', 'seo services seattle', 'seattle seo agency'),
 ('boston', 'Boston', 'seo company in boston', 'boston seo agency', 'boston seo expert'),
 ('las-vegas', 'Las Vegas', 'seo company in las vegas', 'seo agency las vegas', 'las vegas seo services'),
 ('tampa', 'Tampa', 'seo company in tampa', 'seo services tampa fl', 'tampa seo agency'),
 ('charlotte', 'Charlotte', 'seo company in charlotte', 'seo services charlotte nc', 'charlotte seo agency'),
 ('nashville', 'Nashville', 'seo company in nashville', 'seo services nashville', 'nashville seo agency'),
 # states with evidenced demand, Nov 30, 2026 (evidence/google-suggest-states-2026-11-30.json). Each state page is the hub for its city pages.
 ('texas', 'Texas', 'seo company in texas', 'seo services texas', 'seo agency texas'),
 ('california', 'California', 'seo company in california', 'seo services california', 'california seo agency'),
 ('florida', 'Florida', 'seo company in florida', 'florida seo agency', 'florida seo expert'),
 ('georgia', 'Georgia', 'seo company in georgia', 'seo agency georgia', 'georgia seo company'),
 ('arizona', 'Arizona', 'seo company in arizona', 'seo services arizona', 'arizona seo agency'),
 ('colorado', 'Colorado', 'seo company in colorado', 'seo services colorado', 'colorado seo company'),
 ('pennsylvania', 'Pennsylvania', 'seo company in pennsylvania', 'seo services pennsylvania', 'seo agency in pennsylvania'),
 ('north-carolina', 'North Carolina', 'seo company in north carolina', 'seo services in north carolina', 'seo agency north carolina'),
]
T = [  # slug, lead, support 1, support 2
 ('chiropractors', 'chiropractor seo', 'seo for chiropractors', 'chiropractic seo'),
 ('pest-control', 'pest control seo', 'seo for pest control', 'pest control seo company'),
 ('med-spas', 'med spa seo', 'seo for med spas', 'med spa seo services'),
 ('painters', 'painting company seo', 'seo for painting contractors', 'painter seo'),
 ('cleaning-companies', 'cleaning company seo', 'seo for cleaning company', 'cleaning business seo'),
 ('moving-companies', 'moving company seo', 'seo for moving company', 'local seo for moving companies'),
 ('veterinarians', 'veterinary seo', 'seo for veterinarians', 'veterinarian seo'),
 ('locksmiths', 'locksmith seo', 'seo for locksmiths', 'local seo for locksmiths'),
 ('tree-services', 'tree service seo', 'seo for tree services', 'tree removal seo'),
 ('garage-door-companies', 'garage door seo', 'seo for garage door companies', 'garage door repair seo'),
]
SUB = [  # suburbs that passed the bar in plan/16-strategy (Google suggests "seo company <suburb>"), Dec 9, 2026 (evidence/google-suggest-suburbs-2026-12-09.json)
 ('plano', 'Plano', 'seo company in plano', 'seo services in plano', 'marketing agency in plano tx'),
 ('frisco', 'Frisco', 'seo company in frisco', 'frisco seo agency', 'seo service frisco'),
 ('mckinney', 'McKinney', 'seo company in mckinney', 'mckinney seo', 'web design mckinney tx'),
]
R = [('City', '/cities/%s/' % s, l, a, b, '/cities/', 'Trade pages for %s lead on one trade; this page is for any business there choosing a company' % n) for s, n, l, a, b in C] \
  + [('Suburb', '/cities/%s/' % s, l, a, b, '/cities/texas/', 'Owners search %s by name; the Dallas page covers the metroplex as a whole' % n) for s, n, l, a, b in SUB] \
  + [('Trade', '/industries/%s/' % s, l, a, b, '/industries/', 'No live page leads on this trade') for s, l, a, b in T]
def norm(s): return ' '.join(sorted(re.sub(r"[^a-z0-9 ]", ' ', s.lower()).split()))
live = {}
for x in csv.DictReader(open(os.path.join(H, '../../wordpress/qa/site-records.csv'))):
    for k in [x['Lead keyword (one page only)']] + x['Supporting keywords'].split(';'):
        if k.strip(): live.setdefault(norm(k), []).append(x['Page'])
for x in csv.DictReader(open(os.path.join(H, '../13-blog/blog-map.csv'))):
    for k in (x['Primary keyword (this post only)'], x['Supporting keyword 1'], x['Supporting keyword 2']): live.setdefault(norm(k), []).append(x['URL'])
seen, bad = {}, []
for r in R:
    for k in r[2:5]:
        n = norm(k)
        if n in live and r[1] not in live[n]: bad.append((r[1], k, 'already on ' + live[n][0]))
        if n in seen: bad.append((r[1], k, 'also in plan for ' + seen[n]))
        seen[n] = r[1]
done = {x['Page'] for x in csv.DictReader(open(os.path.join(H, '../../wordpress/qa/site-records.csv')))}
with open(os.path.join(H, 'landing-map.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['#', 'Kind', 'URL', 'Lead keyword (this page only)', 'Supporting keyword 1', 'Supporting keyword 2', 'Parent', 'Why it does not compete with a live page', 'Status'])
    for i, r in enumerate(R, 1): w.writerow([i] + list(r) + ['Live, gate passed' if r[1] in done else 'Planned'])
print(len(R), 'pages ·', len(seen), 'keywords · clashes:', bad)
sys.exit(1 if bad else 0)
