"""Blog plan: one row per post. Run to write blog-map.csv and check every keyword against the live site records."""
import csv, re, os, sys
H = os.path.dirname(os.path.abspath(__file__))
# topic, slug, primary keyword, supporting 1, supporting 2, links up to (the money page it supports), nearest live page and why this post is different
R = [
 ('AEO', 'featured-snippets', 'featured snippets', 'how to get a featured snippet on google', 'featured snippet optimization', '/services/answer-engine-optimization/', '/services/answer-engine-optimization/ sells the service; this post explains one result type'),
 ('AEO', 'people-also-ask', 'people also ask', 'people also ask google', 'people also ask tool', '/services/answer-engine-optimization/', '/searches/ lists searches; this post explains the question box itself'),
 ('AEO', 'faq-schema', 'faq schema', 'faq schema markup', 'faq schema example', '/services/technical-seo/', '/services/technical-seo/ covers all markup as a service; this post is one markup type'),
 ('AEO', 'zero-click-searches', 'zero click search', 'zero click searches meaning', 'zero click search statistics', '/dsouza-equation/law-of-search/', '/dsouza-equation/law-of-search/ asks if SEO is dead; this post defines one term'),
 ('AEO', 'how-to-write-for-ai-search', 'how to write for ai search', 'how to write content for ai search', 'how to make website ai searchable', '/services/content-marketing/', '/services/content-marketing/ sells writing; this post is the how-to'),
 ('AEO', 'schema-markup-for-local-business', 'schema markup for local business', 'what is schema markup', 'how does schema markup work', '/services/technical-seo/', 'service page sells markup; this post explains the local business type'),
 ('AEO', 'brand-mentions-seo', 'brand mentions seo', 'unlinked brand mentions', 'what is brand mentions', '/dsouza-equation/confirm/', '/dsouza-equation/confirm/ covers all off-page work; this post is mentions without links'),

 ('AI Overviews', 'ai-overview-traffic-drop', 'ai overview traffic drop', 'ai overviews traffic impact', 'ai overviews click through rate', '/services/ai-overview-optimization/', '/problems/traffic-dropped/ covers every cause of a drop; this post is the AI Overview cause only'),
 ('AI Overviews', 'how-to-track-ai-overview-traffic', 'how to track ai overview traffic', 'how to track ai overviews in ga4', 'how to check ai overview traffic', '/services/ai-overview-optimization/', 'service page is about appearing; this post is about measuring'),
 ('AI Overviews', 'featured-snippets-vs-ai-overview', 'featured snippets vs ai overview', 'ai overview vs featured snippet', 'difference between featured snippet and ai overview', '/services/ai-overview-optimization/', 'comparison only; neither service page compares the two'),
 ('AI Overviews', 'how-to-appear-in-google-ai-mode', 'how to appear in google ai mode', 'google ai mode seo', 'google ai mode seo impact', '/services/ai-seo/', 'no live page leads on AI Mode'),
 ('AI Overviews', 'what-is-llms-txt', 'what is llms txt', 'llms.txt file', 'llms.txt vs robots.txt', '/services/ai-seo/', 'no live page leads on llms.txt'),
 ('AI Overviews', 'how-to-rank-in-perplexity', 'how to rank in perplexity', 'perplexity seo', 'perplexity ai seo', '/services/generative-engine-optimization/', '/services/chatgpt-seo/ leads on ChatGPT; this post is Perplexity only'),
 ('AI Overviews', 'how-to-rank-in-gemini', 'how to rank in gemini', 'how to rank in google gemini', 'gemini seo', '/services/generative-engine-optimization/', '/services/chatgpt-seo/ leads on ChatGPT; this post is Gemini only'),
 ('AI Overviews', 'copilot-seo', 'copilot seo', 'bing copilot seo', 'how to rank in copilot', '/services/generative-engine-optimization/', '/services/chatgpt-seo/ leads on ChatGPT; this post is Copilot and Bing only'),
 ('AI Overviews', 'should-i-block-gptbot', 'should i block gptbot', 'block gptbot robots txt', 'ai crawlers robots txt', '/services/technical-seo/', 'no live page leads on AI crawlers'),
 ('AI Overviews', 'ai-search-visibility', 'ai search visibility', 'ai search visibility metrics', 'ai search visibility checker', '/ai-recommendation-index/', '/ai-recommendation-index/ explains how ChatGPT picks; this post is how to measure being seen'),

 ('E-E-A-T', 'google-business-profile-suspended', 'google business profile suspended', 'google business profile suspended how to fix', 'google business profile suspended for no reason', '/services/google-business-profile-optimization/', 'service page sells profile work; this post is one emergency'),
 ('E-E-A-T', 'what-is-ymyl', 'what is ymyl', 'what is ymyl content', 'what does ymyl stand for', '/guides/what-is-eeat/', 'guide mentions it in passing; this post defines it'),
 ('E-E-A-T', 'author-bio-seo', 'author bio seo', 'author bio examples', 'how to write an author bio', '/guides/what-is-eeat/', 'no live page leads on author bios'),
 ('E-E-A-T', 'about-us-page-seo', 'about us page seo', 'about us page examples', 'what to put on an about us page', '/guides/what-is-eeat/', 'no live page leads on About pages'),
 ('E-E-A-T', 'quality-rater-guidelines', 'quality rater guidelines', 'search quality rater guidelines', 'google quality rater guidelines', '/guides/what-is-eeat/', 'guide cites the document; this post explains the document'),
 ('E-E-A-T', 'helpful-content-update', 'helpful content update', 'helpful content system', 'google helpful content', '/services/content-marketing/', 'no live page leads on the helpful content system'),
 ('E-E-A-T', 'how-to-get-more-google-reviews', 'how to get more google reviews', 'how to get more google reviews for my business', 'how to get more google reviews from customers', '/services/reputation-management/', 'service page sells review management; this post is the owner how-to'),
 ('E-E-A-T', 'how-to-respond-to-negative-reviews', 'how to respond to negative reviews', 'how to respond to negative reviews on google', 'negative review response examples', '/services/reputation-management/', 'service page sells review management; this post is replying only'),
 ('E-E-A-T', 'nap-consistency', 'nap consistency', 'nap consistency meaning', 'nap consistency seo', '/services/local-seo/', 'service page sells local work; this post defines one term'),
 ('E-E-A-T', 'local-citations', 'local citations', 'local citations meaning', 'local citations list', '/services/local-seo/', 'service page sells local work; this post explains listings'),

 ('SEO basics', 'google-business-profile-categories', 'google business profile categories', 'google business profile categories list', 'google business profile category options', '/services/google-business-profile-optimization/', 'service page sells profile work; this post is choosing categories only'),
 ('SEO basics', 'keyword-cannibalization', 'keyword cannibalization', 'keyword cannibalization meaning', 'keyword cannibalization example', '/guides/seo-keyword-research/', 'guide covers choosing keywords; this post is one fault'),
 ('SEO basics', 'duplicate-content-seo', 'duplicate content seo', 'does duplicate content hurt seo', 'duplicate content issue in seo', '/services/technical-seo/', 'service page sells fixes; this post explains one fault'),
 ('SEO basics', '301-redirect-seo', '301 redirect seo', '301 vs 302 redirect seo', 'does 301 redirect affect seo', '/services/technical-seo/', 'service page sells fixes; this post explains redirects'),
 ('SEO basics', 'canonical-tags', 'canonical tags', 'canonical tags seo', 'canonical tag example', '/services/technical-seo/', 'service page sells fixes; this post explains one tag'),
 ('SEO basics', 'internal-linking-seo', 'internal linking seo', 'internal linking seo strategy', 'internal links seo example', '/dsouza-equation/read/', '/dsouza-equation/read/ covers all on-page work; this post is links between your own pages'),
 ('SEO basics', 'title-tag-length', 'title tag length', 'ideal title tag length', 'title tag length seo', '/dsouza-equation/read/', '/dsouza-equation/read/ covers all on-page work; this post is one number'),
 ('SEO basics', 'meta-description-length', 'meta description length', 'meta description length for seo', 'meta description length limit', '/dsouza-equation/read/', '/dsouza-equation/read/ covers all on-page work; this post is one number'),
 ('SEO basics', 'core-web-vitals', 'core web vitals', 'core web vitals metrics', 'core web vitals seo', '/services/technical-seo/', 'service page sells fixes; this post explains the three measures'),
 ('SEO basics', 'seo-vs-google-ads', 'seo vs google ads', 'seo vs ppc', 'seo vs ppc for small business', '/problems/seo-cost/', '/problems/seo-cost/ is about what SEO costs; this post compares it with paid ads'),
 ('SEO basics', 'submit-sitemap-to-google', 'submit sitemap to google', 'submit sitemap to google search console', 'add sitemap to google search console', '/services/technical-seo/', 'service page sells fixes; this post is one task an owner can do'),
 ('SEO basics', 'image-alt-text-seo', 'image alt text seo', 'does image alt text help seo', 'image alt text seo example', '/dsouza-equation/read/', '/dsouza-equation/read/ covers all on-page work; this post is image descriptions only'),
 ('SEO basics', 'does-blogging-help-seo', 'does blogging help seo', 'how often should i blog for seo', 'how long should a blog post be for seo', '/services/content-marketing/', 'service page sells writing; this post answers whether to blog at all'),
 # Dec 3, 2026 set (plan/15-daily/plan-2026-12-02.py; facts from Google's own pages, checked Dec 2 and 3)
 ('Search updates', 'what-is-a-google-core-update', 'what is a google core update', 'how to recover from a google core update', 'google core update history', '/problems/traffic-dropped/', '/problems/traffic-dropped/ covers every cause of a drop; this explains one'),
 ('Search updates', 'google-november-2026-core-update', 'google november 2026 core update', 'latest google core update', 'google core update 2026', '/problems/traffic-dropped/', 'No live page covers a named update'),
 ('Search updates', 'google-december-2026-core-update', 'google december 2026 core update', 'next google core update', 'google core update status', '/problems/traffic-dropped/', 'Announced, not released; the November post covers a finished update'),
 ('AI Overviews', 'search-console-generative-ai-report', 'search console generative ai report', 'search console ai mode', 'google search console generative ai performance report', '/services/ai-overview-optimization/', 'The tracking post covers every way to measure; this covers one report'),
 ('AI Overviews', 'google-ai-optimization-guide', 'google ai optimization guide', 'google ai search optimization guide', 'google search central ai optimization guide', '/services/ai-seo/', 'Our writing method is a separate post; this reports Google’s own guide'),
 ('Trust', 'does-google-penalize-ai-content', 'does google penalize ai content', 'does ai generated content hurt seo', 'is ai generated content good for seo', '/services/content-marketing/', 'The helpful content post mentions it in one FAQ; this answers it fully'),
 ('Answer engines', 'will-ai-replace-seo', 'will ai replace seo', 'does ai replace seo', 'will ai replace seo experts', '/services/ai-seo/', '/dsouza-equation/law-of-search/ asks if SEO is dead; this asks who does the work'),
 ('SEO basics', 'google-business-profile-holiday-hours', 'google business profile holiday hours', 'holiday hours google maps', 'update holiday hours google', '/services/google-business-profile-optimization/', 'Service page sells the work; this is one seasonal task'),
 ('SEO basics', 'google-business-profile-posts', 'google business profile posts', 'google business profile posts examples', 'google business profile posts not showing', '/services/google-business-profile-optimization/', 'Service page sells the work; this is one feature'),
 ('SEO basics', 'local-seo-checklist', 'local seo checklist', 'local seo checklist for small businesses', 'local seo list', '/services/local-seo/', 'Service page sells the work; this is the do-it-yourself list'),
 # Dec 7, 2026 set: five problems, five queries, five questions (plan/15-daily/plan-2026-12-07.py)
 ('Problems and fixes', 'crawled-currently-not-indexed', 'crawled currently not indexed', 'crawled currently not indexed how to fix', 'crawled currently not indexed meaning', '/problems/not-showing-up-on-google/', 'One Search Console status'),
 ('Problems and fixes', 'google-reviews-not-showing-up', 'google reviews not showing up', 'google reviews not showing up for my business', 'google business profile not showing reviews', '/services/reputation-management/', 'Reviews that vanish'),
 ('Problems and fixes', 'fake-google-reviews', 'fake google reviews', 'fake google reviews how to remove', 'fake google reviews report', '/services/reputation-management/', 'Reviews that break policy'),
 ('Problems and fixes', 'page-with-redirect-search-console', 'page with redirect', 'page with redirect google search console how to fix', 'google search console page with redirect error', '/services/technical-seo/', 'One report status'),
 ('Problems and fixes', 'soft-404', 'soft 404', 'soft 404 google search console', 'soft 404 vs 404', '/services/technical-seo/', 'No live page covers it'),
 ('Google Business Profile', 'google-business-profile-verification', 'google business profile verification', 'google business profile verification status', 'google business profile verification video', '/services/google-business-profile-optimization/', 'Verifying a profile'),
 ('Google Business Profile', 'service-area-business', 'service area business', 'service area business google business profile', 'service area business examples', '/services/local-seo/', 'One kind of listing'),
 ('SEO basics', 'seo-for-new-website', 'seo for new website', 'seo steps for new website', 'basic seo for new website', '/services/web-design/', 'What to do after launch'),
 ('SEO basics', 'branded-search', 'branded search', 'what is branded search traffic', 'branded search volume', '/dsouza-equation/confirm/', 'People searching your name'),
 ('SEO basics', 'seo-for-home-services', 'seo for home services', 'seo for home service businesses', 'local seo for home service businesses', '/industries/', 'The home-service group'),
 ('Google Business Profile', 'how-much-does-google-business-profile-cost', 'how much does google business profile cost', 'how much does it cost to create a google business profile', 'is google business profile free', '/services/google-business-profile-optimization/', 'The cost question'),
 ('Google Business Profile', 'do-i-need-a-website-for-google-business-profile', 'do i need a website for google business profile', 'do you need a website for google business profile', 'do i need a website to create a google business profile', '/services/web-design/', 'Website or not'),
 ('Answer engines', 'can-you-pay-google-to-rank-higher', 'can you pay google to rank higher', 'pay google to be top search', 'pay for google search ranking', '/services/seo/', 'Whether ranking can be bought'),
 ('SEO basics', 'how-do-i-get-my-business-on-apple-maps', 'how do i get my business on apple maps', 'how do i get my business listed on apple maps', 'how do i get my business on iphone maps', '/services/local-seo/', 'Apple Maps how-to'),
 ('Google Business Profile', 'how-to-rank-higher-on-google-maps', 'how to rank higher on google maps', 'how to rank better on google maps', 'how to rank top 3 on google maps', '/services/local-seo/', 'For businesses already shown'),
 # Dec 9, 2026 set: one news, four problems, three queries, two questions (plan/15-daily/plan-2026-12-09.py)
 ('Google Business Profile', 'how-to-change-business-name-on-google', 'how to change business name on google', 'how to change business name on google maps', 'how to change business name on google business profile', '/services/google-business-profile-optimization/', 'The name edit how-to'),
 ('SEO basics', 'google-local-services-ads', 'google local services ads', 'google local services ads sign up', 'google local services ads cost', '/blog/seo-vs-google-ads/', 'The pay-per-lead product'),
 ('SEO basics', 'google-search-console-vs-google-analytics', 'google search console vs google analytics', 'google search console account', 'google search console url inspection tool', '/problems/traffic-dropped/', 'Two tools compared'),
 ('Google Business Profile', 'how-many-google-reviews-do-i-need', 'how many google reviews do i need', 'how many google reviews do i have', 'how many google reviews to get 5 stars', '/blog/how-to-get-more-google-reviews/', 'How many, not how to ask'),
 ('Google Business Profile', 'google-keeps-changing-my-business-hours', 'google keeps changing my business hours', 'google business profile update hours', 'google business profile hours', '/blog/google-business-profile-holiday-hours/', 'Changes Google or others make'),
 ('Search updates', 'google-december-2026-spam-update', 'google spam update', 'december 2026 spam update', 'google spam update 2026', '/blog/what-is-a-google-core-update/', 'Spam updates, not core updates'),
 ('Google Business Profile', 'google-business-profile-not-updating', 'google business profile not updating', 'google business profile edit status', 'google business profile edit not approved', '/services/google-business-profile-optimization/', 'Edits after verification'),
 ('Problems and fixes', 'website-not-secure', 'website not secure', 'website not secure fix', 'website not secure warning', '/services/technical-seo/', 'The browser warning'),
 ('Google Business Profile', 'duplicate-google-business-profile', 'duplicate google business profile', 'remove duplicate google business profile', 'merge duplicate google business profiles', '/services/google-business-profile-optimization/', 'Two profiles for one business'),
 ('Google Business Profile', 'google-business-profile-photos-rejected', 'google business profile photos rejected', 'google business profile photos pending', 'google business profile photos not showing', '/services/google-business-profile-optimization/', 'Photos not approved'),
]
sys.path.insert(0, os.path.join(H, '../../wordpress'))
from posts import POSTS
LIVE = {d['key'] for d in POSTS}  # posts written; each is gated when published
PK = {d['key']: d['kw'].split(';') for d in POSTS}
def norm(s): return ' '.join(sorted(re.sub(r"[^a-z0-9 ]", ' ', s.lower().replace('e-e-a-t', 'eeat')).split()))
live = {}
for x in csv.DictReader(open(os.path.join(H, '../../wordpress/qa/site-records.csv'))):
    for k in [x['Lead keyword (one page only)']] + x['Supporting keywords'].split(';'):
        if k.strip(): live.setdefault(norm(k), []).append(x['Page'])
seen, bad = {}, []
for t, slug, p, s1, s2, up, why in R:
    for i, k in enumerate((p, s1, s2)):
        n = norm(k)
        if n in live and live[n][0] != '/blog/%s/' % slug: bad.append((slug, k, 'already on ' + live[n][0]))
        if n in seen: bad.append((slug, k, 'also in plan for ' + seen[n]))
        seen[n] = slug
with open(os.path.join(H, 'blog-map.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['#', 'Topic', 'URL', 'Primary keyword (this post only)', 'Supporting keyword 1', 'Supporting keyword 2', 'Links up to', 'Nearest live page, and why this post is different', 'Status'])
    for i, r in enumerate(R, 1): w.writerow([i, r[0], '/blog/%s/' % r[1], r[2], r[3], r[4], r[5], r[6], 'Live, gate passed' if r[1] in LIVE else 'Planned'])
for t, slug, p_, s1, s2, up, why in R:
    if slug in PK and [norm(x) for x in PK[slug]] != [norm(p_), norm(s1), norm(s2)]: bad.append((slug, 'post keywords differ from the plan', PK[slug]))
for k in PK:
    if k not in [r[1] for r in R]: bad.append((k, 'post is not in the plan', ''))
print(len(R), 'posts ·', len(seen), 'keywords · clashes:', bad)
sys.exit(1 if bad else 0)
