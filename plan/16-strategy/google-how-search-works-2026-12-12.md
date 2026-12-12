# Google's "How Search Works": what it says, and what it means for us

Read Dec 12, 2026: all 15 pages under google.com/search/howsearchworks/ (overview, our approach, maximize access, ads, creators, information quality, news, family safety, how Search works, organizing information, ranking results, rigorous testing, detecting spam, features, history). The history page rendered no text here. Full text saved in `plan/05-keywords/evidence/howsearchworks-2026-12-12/pages.json`. Parts of the site are dated (2023 test figures; it still names the retired Mobile-Friendly Test).

## What Google says

**Pipeline.** Crawlers follow links on public pages; pages are rendered like a browser; signals "from keywords to website freshness" go into an index of hundreds of billions of pages (over 100,000,000 GB). Crawlers learn how often a page changes and revisit to match. Google never takes payment to crawl more often. Sitemaps, robots.txt and Search Console help. There are several indexes (web, books, transit, public data, feeds, the Knowledge Graph).

**Five ranking signal groups; the weight of each varies by query** (freshness counts more for news than for definitions):
1. *Meaning*: intent, spelling, synonyms ("change" ≈ "adjust"); query words like "pictures" or "cooking" change the result type; local intent ("pizza" → nearby businesses).
2. *Relevance*: the basic signal is the query's keywords in headings or body text; beyond that, whether the page has other relevant content (pictures, lists, video), not the word repeated. Aggregated, anonymized interaction data is turned into relevance signals.
3. *Quality*: signals of expertise, authoritativeness and trustworthiness; named example: whether other prominent websites link to or refer to the content. Rater feedback refines the systems.
4. *Usability*: when other signals are about equal, more accessible content may do better (mobile-friendly, fast).
5. *Context*: location, past Search history, settings. A page you visited several times can be moved to the top for you.

**Testing.** 2023: 4,781 launches, 16,871 live traffic experiments (starting at 0.1% of users; metrics include clicks, abandoned queries and time to click), 719,326 rater tests, 124,942 side-by-side tests. Raters judge expertise, authoritativeness and trustworthiness; their ratings do not directly change rankings.

**Spam.** 40 billion spammy pages found a day. Named tactics: keyword repetition, cloaking, hacked sites. Mostly automated (now with machine learning and large language models finding "subtle patterns" in sites that look legitimate); the rest manual, with reconsideration requests, all processed.

**Honest Results.** No ranking boosts for advertisers or partners; ads labeled "Sponsored" or "Ad"; nobody can pay for organic rank or for inclusion in the index.

**News ranking factors:** relevance, location, prominence (heavy coverage, highly cited, original reporting), authoritativeness (others value the source; prominent sites link to it), freshness, usability (paywalls do not count against), interests (personalized surfaces only). Not used: political leaning, commercial relationships, sensitive personal data. Publishers must be transparent about ownership, authorship and bylines. Top stories and the News tab are not personalized. Readers can add a site as a **preferred source** to see it more often in Top stories.

**Features.** Knowledge Graph: over 5 billion entities and 500 billion facts. Featured snippets: a page's description shown prominently, helpful on mobile and voice. Maps for address queries; licensed data for scores, weather, showtimes; Discover is a personalized feed by followed topics. "About this result" shows a site's description, when Google first indexed it, and what others say about it.

**Other figures.** 15% of daily searches are new. Billions of searches a day; trillions a year.

## What it means for relevantsearchmedia.com

| Google says | Where we stand | Action |
|---|---|---|
| Keywords in headings and body are the basic relevance signal; repetition is spam | One lead keyword in title, H1, answer and an H2; density capped at 2% | Keep. The cap is right. |
| Pages need other relevant content, not the word repeated | Every page has a figure, a table and FAQs | Keep; add real examples and data where we have them. |
| Quality: prominent sites linking to or citing you | We have almost no outside links or mentions | **Biggest gap.** Earn citations: original data (the Open Board, the Google Suggest records we collect), local press, trade associations, podcasts. No paid links. |
| Interaction data feeds relevance | Titles and answers written to be clicked and to satisfy | Keep answer-first; measure clicks once Search Console access exists. |
| Usability is a tie-breaker | All pages gated on paint time, layout shift, phones | Keep. |
| Local intent goes to nearby businesses | We cannot hold a US map listing (New Delhi) | Unchanged: we win ordinary results and AI answers; clients win Maps. |
| Freshness weighs more for news | News posts dated, reviewed and updated (core update post) | Keep news posts updated the day things change. |
| News needs bylines and ownership transparency | Posts carry Thomas D'Souza as author; About page states ownership | Check every post shows the byline on the page, not only in structured data. |
| Preferred sources in Top stories | Not used | Add a line on news posts inviting readers to add us as a preferred source. |
| Spam systems use language models to spot patterns across sites | 120 trade-in-city pages and 23 city pages from templates | Keep the uniqueness checks (unique.py, ccheck.py) strict; no new template pages without new evidence. |
| Crawlers revisit pages that change; sitemaps help | Sitemap live; pages reviewed with dates | Keep the sitemap's last-modified dates true. |
| Knowledge Graph entities | Organization and Person structured data | Keep name, address and founder identical everywhere; add sameAs only for profiles we control. |
| "About this result" shows what others say about a site | Few independent mentions or reviews | Same as the link gap: real reviews on independent platforms (waiting on the owner). |
