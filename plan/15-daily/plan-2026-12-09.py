"""Ten postings for Dec 9, 2026: one news, four problems, three queries, two questions. Keywords from Google Suggest (evidence/google-suggest-daily-2026-12-09a.json and -b.json, fetched Dec 9); facts from Google's and Chrome's own help pages.
Run to write the CSV and check every keyword against live pages, the blog plan, the landing plan and each other."""
import csv, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
R = [  # kind, slug, lead, s1, s2, source of facts, nearest live page and why it differs
 ('News', 'google-december-2026-spam-update', 'google spam update', 'december 2026 spam update', 'google spam update 2026', 'Google Search Status Dashboard incident; Google spam updates page', 'The core update posts cover core updates; this covers spam updates'),
 ('Problem', 'google-business-profile-not-updating', 'google business profile not updating', 'google business profile edit status', 'google business profile edit not approved', 'Google Business Profile Help: edits under review, edit status', 'Verification post covers getting verified; this covers edits after'),
 ('Problem', 'website-not-secure', 'website not secure', 'website not secure fix', 'website not secure warning', 'Chrome Help: connection security; Google Search Central on HTTPS', 'No live page covers it'),
 ('Problem', 'duplicate-google-business-profile', 'duplicate google business profile', 'remove duplicate google business profile', 'merge duplicate google business profiles', 'Google Business Profile Help: duplicate profiles', 'Verification and suspended posts mention duplicates in passing'),
 ('Problem', 'google-business-profile-photos-rejected', 'google business profile photos rejected', 'google business profile photos pending', 'google business profile photos not showing', 'Google Business Profile Help: photo guidelines; Maps user-contributed content policy', 'No live page covers it'),
 ('Query', 'how-to-change-business-name-on-google', 'how to change business name on google', 'how to change business name on google maps', 'how to change business name on google business profile', 'Google Business Profile Help: edit your profile; name guidelines', 'Optimization service page sells the work; this is the how-to'),
 ('Query', 'google-local-services-ads', 'google local services ads', 'google local services ads sign up', 'google local services ads cost', 'Google Local Services Ads Help', 'SEO vs Google Ads post compares search ads; this covers the pay-per-lead product'),
 ('Query', 'google-search-console-vs-google-analytics', 'google search console vs google analytics', 'google search console account', 'google search console url inspection tool', 'Search Console Help; Google Analytics Help', 'Sitemap and status posts use Search Console for one job; this compares the two tools'),
 ('Question', 'how-many-google-reviews-do-i-need', 'how many google reviews do i need', 'how many google reviews do i have', 'how many google reviews to get 5 stars', 'Google Business Profile Help: reviews; Maps policy', 'How to get more reviews covers asking; this covers how many'),
 ('Question', 'google-keeps-changing-my-business-hours', 'google keeps changing my business hours', 'google business profile update hours', 'google business profile hours', 'Google Business Profile Help: Google updates, edits by others', 'Holiday hours post covers special hours; this covers changes Google or others make'),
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
with open(os.path.join(H, 'plan-2026-12-09.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['#', 'Kind', 'URL', 'Primary keyword', 'Supporting 1', 'Supporting 2', 'Where the facts come from', 'Nearest live page, and why this differs', 'Status'])
    for i, r in enumerate(R, 1): w.writerow([i, r[0], '/blog/%s/' % r[1], r[2], r[3], r[4], r[5], r[6], 'Planned'])
print(len(R), 'posts ·', len(seen), 'keywords · clashes:', bad); sys.exit(1 if bad else 0)
