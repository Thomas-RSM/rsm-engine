"""Fifteen postings for Dec 7, 2026: five problems, five queries, five questions. Keywords from Google Suggest (evidence/google-suggest-content-2026-12-07.json); news facts from Google's own pages, checked Dec 2.
Run to write the CSV and check every keyword against live pages, the blog plan, the landing plan and each other."""
import csv, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
R = [  # kind, slug, lead, s1, s2, source of facts, nearest live page and why it differs
 ('Problem', 'crawled-currently-not-indexed', 'crawled currently not indexed', 'crawled currently not indexed how to fix', 'crawled currently not indexed meaning', 'Search Console Help: Page indexing report', '/problems/not-showing-up-on-google/ covers a business missing from Google; this is one Search Console status'),
 ('Problem', 'google-reviews-not-showing-up', 'google reviews not showing up', 'google reviews not showing up for my business', 'google business profile not showing reviews', 'Google Business Profile Help and Maps user-contributed content policy', 'The reviews posts cover getting and answering reviews; this is reviews that vanish'),
 ('Problem', 'fake-google-reviews', 'fake google reviews', 'fake google reviews how to remove', 'fake google reviews report', 'Google Maps user-contributed content policy; FTC rule on fake reviews', 'The negative-reviews post covers replying; this covers reviews that break policy'),
 ('Problem', 'page-with-redirect-search-console', 'page with redirect', 'page with redirect google search console how to fix', 'google search console page with redirect error', 'Search Console Help: Page indexing report', 'The 301 post explains redirects; this explains one report status'),
 ('Problem', 'soft-404', 'soft 404', 'soft 404 google search console', 'soft 404 vs 404', 'Search Console Help; Google Search Central on soft 404s', 'No live page covers it'),
 ('Query', 'google-business-profile-verification', 'google business profile verification', 'google business profile verification status', 'google business profile verification video', 'Google Business Profile Help: verification', 'The suspended-profile post covers suspensions; this covers verifying'),
 ('Query', 'service-area-business', 'service area business', 'service area business google business profile', 'service area business examples', 'Google Business Profile Help: guidelines and service areas', '/services/local-seo/ sells the work; this defines one kind of listing'),
 ('Query', 'seo-for-new-website', 'seo for new website', 'seo steps for new website', 'basic seo for new website', 'Google Search Central: SEO starter guide', '/services/web-design/ sells sites; this is what to do after launch'),
 ('Query', 'branded-search', 'branded search', 'what is branded search traffic', 'branded search volume', 'Search Console performance report', 'Brand mentions post covers other sites; this covers people searching your name'),
 ('Query', 'seo-for-home-services', 'seo for home services', 'seo for home service businesses', 'local seo for home service businesses', 'Our trade pages; Google Business Profile Help', '/industries/ lists trades one by one; this covers the home-service group'),
 ('Question', 'how-much-does-google-business-profile-cost', 'how much does google business profile cost', 'how much does it cost to create a google business profile', 'is google business profile free', 'Google Business Profile Help', 'No live page covers it; no prices of ours are given'),
 ('Question', 'do-i-need-a-website-for-google-business-profile', 'do i need a website for google business profile', 'do you need a website for google business profile', 'do i need a website to create a google business profile', 'Google Business Profile Help', 'No live page covers it'),
 ('Question', 'can-you-pay-google-to-rank-higher', 'can you pay google to rank higher', 'pay google to be top search', 'pay for google search ranking', 'Google Search help: how results are ranked; ads labelling', 'SEO vs Google Ads compares the two; this answers whether ranking can be bought'),
 ('Question', 'how-do-i-get-my-business-on-apple-maps', 'how do i get my business on apple maps', 'how do i get my business listed on apple maps', 'how do i get my business on iphone maps', 'Apple Business Connect documentation', 'Local citations post mentions Apple once; this is the how-to'),
 ('Question', 'how-to-rank-higher-on-google-maps', 'how to rank higher on google maps', 'how to rank better on google maps', 'how to rank top 3 on google maps', 'Google Business Profile Help: local ranking', '/problems/not-showing-up-on-google/ is for businesses missing; this is for ones already shown'),
]
def norm(s): return ' '.join(sorted(re.sub(r"[^a-z0-9 ]", ' ', s.lower()).split()))
live = {}
for x in csv.DictReader(open(os.path.join(H, '../../wordpress/qa/site-records.csv'))):
    for k in [x['Lead keyword (one page only)']] + x['Supporting keywords'].split(';'):
        if k.strip(): live.setdefault(norm(k), []).append(x['Page'])
for f, cols, u in (('../13-blog/blog-map.csv', ('Primary keyword (this post only)', 'Supporting keyword 1', 'Supporting keyword 2'), 'URL'), ('../14-landing/landing-map.csv', ('Lead keyword (this page only)', 'Supporting keyword 1', 'Supporting keyword 2'), 'URL')):
    for x in csv.DictReader(open(os.path.join(H, f))):
        for c in cols: live.setdefault(norm(x[c]), []).append(x[u])
seen, bad = {}, []
for r in R:
    for k in r[2:5]:
        n = norm(k)
        if n in live and '/blog/%s/' % r[1] not in live[n]: bad.append((r[1], k, 'already on ' + live[n][0]))
        if n in seen: bad.append((r[1], k, 'also in plan for ' + seen[n]))
        seen[n] = r[1]
with open(os.path.join(H, 'plan-2026-12-07.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['#', 'Kind', 'URL', 'Primary keyword', 'Supporting 1', 'Supporting 2', 'Where the facts come from', 'Nearest live page, and why this differs', 'Status'])
    for i, r in enumerate(R, 1): w.writerow([i, r[0], '/blog/%s/' % r[1], r[2], r[3], r[4], r[5], r[6], 'Planned'])
print(len(R), 'posts ·', len(seen), 'keywords · clashes:', bad); sys.exit(1 if bad else 0)
