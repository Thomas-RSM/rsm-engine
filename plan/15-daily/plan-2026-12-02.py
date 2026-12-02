"""Ten postings for Dec 2, 2026. Keywords from Google Suggest (evidence/google-suggest-daily-2026-12-02.json); news facts from Google's own pages, checked Dec 2.
Run to write the CSV and check every keyword against live pages, the blog plan, the landing plan and each other."""
import csv, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
R = [  # kind, slug, lead, s1, s2, source of facts, nearest live page and why it differs
 ('SEO update', 'google-november-2026-core-update', 'google november 2026 core update', 'latest google core update', 'google core update 2026', 'Google Search Status Dashboard: Nov 10 to Nov 24, 2026, global, all languages', 'No live page covers a named update'),
 ('SEO update', 'google-december-2026-core-update', 'google december 2026 core update', 'next google core update', 'google core update status', 'Status Dashboard: preannounced Nov 24, 2026, scheduled for December; longer and complex questions, personalization', 'November post covers a finished update; this one is announced, not released'),
 ('SEO answer', 'what-is-a-google-core-update', 'what is a google core update', 'how to recover from a google core update', 'google core update history', 'Google core updates documentation; Status Dashboard history', '/problems/traffic-dropped/ covers every cause of a drop; this explains one'),
 ('AI update', 'search-console-generative-ai-report', 'search console generative ai report', 'search console ai mode', 'google search console generative ai performance report', 'Search Central blog, Jun 2026 and Dec 1, 2026; Search Console Help', 'Corrects and replaces what our tracking post said'),
 ('AI update', 'google-ai-optimization-guide', 'google ai optimization guide', 'google ai search optimization guide', 'google search central ai optimization guide', 'Search Central AI optimization guide; Dec 1, 2026 post by Danny Sullivan', '/blog/how-to-write-for-ai-search/ is our method; this reports Google’s own'),
 ('AI answer', 'does-google-penalize-ai-content', 'does google penalize ai content', 'does ai generated content hurt seo', 'is ai generated content good for seo', 'Google Search guidance on AI-generated content; rater guidelines', '/blog/helpful-content-update/ mentions it in one FAQ; this answers it fully'),
 ('AI answer', 'will-ai-replace-seo', 'will ai replace seo', 'does ai replace seo', 'will ai replace seo experts', 'Dec 1, 2026 Search Central post: AI features built on core ranking systems', '/dsouza-equation/law-of-search/ asks if SEO is dead; this asks who does the work'),
 ('Suggestion', 'google-business-profile-holiday-hours', 'google business profile holiday hours', 'holiday hours google maps', 'update holiday hours google', 'Google Business Profile Help: special hours', '/services/google-business-profile-optimization/ sells the work; this is one seasonal task'),
 ('Suggestion', 'google-business-profile-posts', 'google business profile posts', 'google business profile posts examples', 'google business profile posts best practices', 'Google Business Profile Help: posts', 'Service page sells profile work; this is one feature'),
 ('Suggestion', 'local-seo-checklist', 'local seo checklist', 'local seo checklist for small businesses', 'local seo list', 'Our own method; Google Business Profile Help', '/services/local-seo/ sells the work; this is the do-it-yourself list'),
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
with open(os.path.join(H, 'plan-2026-12-02.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['#', 'Kind', 'URL', 'Primary keyword', 'Supporting 1', 'Supporting 2', 'Where the facts come from', 'Nearest live page, and why this differs', 'Status'])
    for i, r in enumerate(R, 1): w.writerow([i, r[0], '/blog/%s/' % r[1], r[2], r[3], r[4], r[5], r[6], 'Planned'])
print(len(R), 'posts ·', len(seen), 'keywords · clashes:', bad); sys.exit(1 if bad else 0)
