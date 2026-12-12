"""Fifty postings for Dec 12, 2026: 13 truth (myth or fact), 21 problems, 16 queries. Keywords from Google Suggest (evidence/google-suggest-batch-2026-12-12-1..6.json, fetched Dec 12); facts from Google, Bing, Nextdoor, browser and Census-grade official pages only.
Run to write the CSV and check every keyword against live pages, the blog plan, the landing plan and each other."""
import csv, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
R = [  # kind, slug, lead, s1, s2, page it links up to, nearest live page and why it differs
 ('Truth', 'do-backlinks-still-matter', 'do backlinks still matter', 'do backlinks work', 'do backlinks still matter in 2026', '/services/link-building/', 'up: /services/link-building/'),
 ('Truth', 'does-domain-age-matter', 'does domain age matter', 'is domain age a ranking factor', 'does domain age affect seo', '/services/technical-seo/', 'up: /services/technical-seo/'),
 ('Truth', 'does-bounce-rate-affect-seo', 'does bounce rate affect seo', 'is bounce rate bad', 'is bounce rate a good metric', '/blog/google-search-console-vs-google-analytics/', 'up: /blog/google-search-console-vs-google-analytics/'),
 ('Truth', 'do-google-reviews-help-seo', 'do google reviews help seo', 'does responding to google reviews help seo', 'do more google reviews help seo', '/blog/how-to-get-more-google-reviews/', 'up: /blog/how-to-get-more-google-reviews/'),
 ('Truth', 'keyword-stuffing', 'keyword stuffing', 'keyword stuffing example', 'keyword stuffing in seo', '/blog/keyword-cannibalization/', 'up: /blog/keyword-cannibalization/'),
 ('Truth', 'seo-myths', 'seo myths', 'seo myths vs facts', 'common seo myths', '/services/seo/', 'up: /services/seo/'),
 ('Truth', 'does-google-crawl-javascript', 'does google crawl javascript', 'can google index javascript generated content', 'does google crawler execute javascript', '/services/technical-seo/', 'up: /services/technical-seo/'),
 ('Truth', 'is-wordpress-good-for-seo', 'is wordpress good for seo', 'is wordpress better for seo than wix', 'is wix or wordpress better for seo', '/services/web-design/', 'up: /services/web-design/'),
 ('Truth', 'does-google-use-ai-to-answer-questions', 'does google use ai to answer questions', 'does google use ai in search', 'does google use ai for every search', '/blog/how-to-appear-in-google-ai-mode/', 'up: /blog/how-to-appear-in-google-ai-mode/'),
 ('Truth', 'does-https-mean-safe', 'does https mean safe', 'does https mean secure', 'does https mean encrypted', '/blog/website-not-secure/', 'up: /blog/website-not-secure/'),
 ('Truth', 'do-yelp-reviews-help-seo', 'do yelp reviews help seo', 'does yelp help with seo', 'do facebook reviews help seo', '/services/reputation-management/', 'up: /services/reputation-management/'),
 ('Truth', 'does-google-index-pdf-content', 'does google index pdf content', 'does google index pdfs', 'does google crawl pdfs', '/services/technical-seo/', 'up: /services/technical-seo/'),
 ('Truth', 'subdomain-vs-subfolder', 'subdomain vs subfolder', 'subdomain vs subfolder seo', 'subdomain vs subdirectory for seo', '/services/technical-seo/', 'up: /services/technical-seo/'),
 ('Problem', 'discovered-currently-not-indexed', 'discovered currently not indexed', 'discovered currently not indexed how to fix', 'discovered currently not indexed meaning', '/blog/crawled-currently-not-indexed/', 'up: /blog/crawled-currently-not-indexed/'),
 ('Problem', 'excluded-by-noindex-tag', 'excluded by noindex tag', 'excluded by noindex tag how to fix', 'excluded by noindex tag google search console', '/services/technical-seo/', 'up: /services/technical-seo/'),
 ('Problem', 'alternate-page-with-proper-canonical-tag', 'alternate page with proper canonical tag', 'alternate page with proper canonical tag meaning', 'alternate page with proper canonical tag how to fix', '/blog/canonical-tags/', 'up: /blog/canonical-tags/'),
 ('Problem', 'duplicate-without-user-selected-canonical', 'duplicate without user-selected canonical', 'duplicate without user-selected canonical meaning', 'duplicate without user-selected canonical how to fix', '/blog/canonical-tags/', 'up: /blog/canonical-tags/'),
 ('Problem', 'blocked-by-robots-txt', 'blocked by robots.txt', 'blocked by robots.txt how to fix', 'blocked by robots.txt meaning', '/services/technical-seo/', 'up: /services/technical-seo/'),
 ('Problem', 'server-error-5xx', 'server error 5xx', 'server error 5xx google search console', 'server error 5xx how to fix', '/services/technical-seo/', 'up: /services/technical-seo/'),
 ('Problem', 'sitemap-could-not-be-read', 'sitemap could not be read', 'sitemap could not be read general http error', 'sitemap could not be read google search console', '/blog/submit-sitemap-to-google/', 'up: /blog/submit-sitemap-to-google/'),
 ('Problem', 'not-found-404-google-search-console', 'not found 404 google search console', 'how to fix not found 404 error in google search console', '404 not found meaning', '/blog/soft-404/', 'up: /blog/soft-404/'),
 ('Problem', 'this-site-may-be-hacked', 'this site may be hacked', 'this site may be hacked google', 'this site may be hacked meaning', '/services/technical-seo/', 'up: /services/technical-seo/'),
 ('Problem', 'website-hacked-what-to-do', 'website hacked what to do', 'what to do if website hacked', 'wordpress website hacked what to do', '/services/web-development/', 'up: /services/web-development/'),
 ('Problem', 'google-penalty-check', 'google penalty check', 'google penalty checker free', 'manual action report', '/problems/traffic-dropped/', 'up: /problems/traffic-dropped/'),
 ('Problem', 'google-search-console-errors', 'google search console errors', 'google search console errors list', 'google search console problem', '/services/technical-seo/', 'up: /services/technical-seo/'),
 ('Problem', 'ai-overviews-not-showing-up', 'ai overviews not showing up', 'ai overview not showing up on google', 'ai overviews not working', '/services/ai-overview-optimization/', 'up: /services/ai-overview-optimization/'),
 ('Problem', 'google-maps-pin-wrong-location', 'google maps pin wrong location', 'google maps change pin location', 'how to remove wrong location on google maps', '/services/google-business-profile-optimization/', 'up: /services/google-business-profile-optimization/'),
 ('Problem', 'google-business-profile-phone-number', 'google business profile phone number', 'google business profile phone number not showing', 'google business profile phone number verification', '/services/google-business-profile-optimization/', 'up: /services/google-business-profile-optimization/'),
 ('Problem', 'temporarily-closed-google-maps', 'temporarily closed google maps', 'temporarily closed google business profile', 'temporarily closed google maps meaning', '/services/google-business-profile-optimization/', 'up: /services/google-business-profile-optimization/'),
 ('Problem', 'permanently-closed-google-maps', 'permanently closed google maps', 'remove permanently closed google maps', 'how to change permanently closed on google maps', '/services/google-business-profile-optimization/', 'up: /services/google-business-profile-optimization/'),
 ('Problem', 'ssl-certificate-expired', 'ssl certificate expired', 'ssl certificate expired how to fix', 'ssl certificate expired meaning', '/blog/website-not-secure/', 'up: /blog/website-not-secure/'),
 ('Problem', 'domain-expired', 'domain expired', 'domain expired meaning', 'domain expired check', '/services/web-development/', 'up: /services/web-development/'),
 ('Problem', 'google-analytics-not-tracking', 'google analytics not tracking', 'google analytics not showing data', 'google analytics not working', '/blog/google-search-console-vs-google-analytics/', 'up: /blog/google-search-console-vs-google-analytics/'),
 ('Problem', 'why-is-my-website-slow', 'why is my website slow', 'why is my website slow on mobile', 'why is my website slow to load', '/blog/core-web-vitals/', 'up: /blog/core-web-vitals/'),
 ('Query', 'google-business-profile-address-change', 'google business profile address change', 'google business profile address requirements', 'google business profile address', '/blog/service-area-business/', 'up: /blog/service-area-business/'),
 ('Query', 'google-business-profile-ownership-request', 'google business profile ownership request', 'google business profile owner vs manager', 'google business profile ownership transfer', '/blog/duplicate-google-business-profile/', 'up: /blog/duplicate-google-business-profile/'),
 ('Query', 'delete-google-business-profile-permanently', 'delete google business profile permanently', 'delete google business profile', 'disable google business profile', '/services/google-business-profile-optimization/', 'up: /services/google-business-profile-optimization/'),
 ('Query', 'google-business-profile-description', 'google business profile description', 'google business profile description example', 'google business profile description character limit', '/services/google-business-profile-optimization/', 'up: /services/google-business-profile-optimization/'),
 ('Query', 'google-business-profile-multiple-locations', 'google business profile multiple locations', 'google business profile add multiple locations', 'can a google business profile have multiple locations', '/services/local-seo/', 'up: /services/local-seo/'),
 ('Query', 'how-long-does-it-take-google-to-index-a-new-website', 'how long does it take google to index a new website', 'how long does it take google to index a page', 'how long does it take google to index', '/blog/seo-for-new-website/', 'up: /blog/seo-for-new-website/'),
 ('Query', 'bing-places-for-business', 'bing places for business', 'bing places for business sign up', 'bing places for business listing', '/services/local-seo/', 'up: /services/local-seo/'),
 ('Query', 'nextdoor-business-page', 'nextdoor business page', 'nextdoor business page free', 'nextdoor business page verification', '/services/local-seo/', 'up: /services/local-seo/'),
 ('Query', 'google-business-profile-q-a', 'google business profile q&a', 'google business profile q&a section', 'add q&a to google business profile', '/services/google-business-profile-optimization/', 'up: /services/google-business-profile-optimization/'),
 ('Query', 'how-to-show-up-in-near-me-searches', 'how to show up in near me searches', 'near me searches', 'google near me searches', '/services/local-seo/', 'up: /services/local-seo/'),
 ('Query', 'google-guaranteed', 'google guaranteed', 'google guaranteed badge', 'google guaranteed business', '/blog/google-local-services-ads/', 'up: /blog/google-local-services-ads/'),
 ('Query', 'how-to-remove-a-page-from-google-search', 'how to remove a page from google search', 'how to remove old website from google search', 'outdated content removal tool', '/services/technical-seo/', 'up: /services/technical-seo/'),
 ('Query', 'google-knowledge-panel', 'google knowledge panel', 'how to get a knowledge panel on google', 'google knowledge panel claim', '/blog/brand-mentions-seo/', 'up: /blog/brand-mentions-seo/'),
 ('Query', 'google-business-profile-performance', 'google business profile performance', 'google business profile performance report', 'google business profile performance metrics', '/services/google-business-profile-optimization/', 'up: /services/google-business-profile-optimization/'),
 ('Query', 'google-business-profile-booking-link', 'google business profile booking link', 'google business profile add booking link', 'google business profile reservation link', '/services/google-business-profile-optimization/', 'up: /services/google-business-profile-optimization/'),
 ('Query', 'google-business-profile-products', 'google business profile products', 'google business profile products and services', 'google business profile add products', '/services/google-business-profile-optimization/', 'up: /services/google-business-profile-optimization/'),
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
with open(os.path.join(H, 'plan-2026-12-12.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['#', 'Kind', 'URL', 'Primary keyword', 'Supporting 1', 'Supporting 2', 'Where the facts come from', 'Nearest live page, and why this differs', 'Status'])
    for i, r in enumerate(R, 1): w.writerow([i, r[0], '/blog/%s/' % r[1], r[2], r[3], r[4], r[5], r[6], 'Planned'])
print(len(R), 'posts ·', len(seen), 'keywords · clashes:', bad); sys.exit(1 if bad else 0)
