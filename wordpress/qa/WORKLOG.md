# Work log: building the site page by page

Updated 28 Nov 2026. Read this first when picking the work up.

## Where things stand
- Live site: https://relevantsearchmedia.com (WordPress, Elementor Free, theme `rsm-theme`, plugin `rsm-elements`).
- 20 of 67 planned pages are live and pass the gate: home; `/problems/` and its five pages; `/ask/`; `/book/`;
  `/dsouza-equation/` with read, confirm, choose, standard, method, engines, law-of-search, how-search-works,
  seo-vs-aeo-vs-geo; `/elements/`.
- Next, in order: Services (24 service pages, then the `/services/` hub), Guides (5 + hub), Mirrors
  (ai-recommendation-index, open-board, open-log, searches, your-plan), `/industries/` and `/cities/` hubs,
  Identity (about, thomas-dsouza, commitments, results, editorial-policy, corrections, contact), privacy, terms.
  After those: the 113 element pages listed in `plan/04-architecture/elements.csv`.

## Source of truth
`plan/` (brought in from branch `claude/wizardly-bell-fs4zov`). For each page use:
`04-architecture/site-map.csv` (address, parent), `05-keywords/keyword-map-v2.csv` (lead and same-intent keywords),
`05-keywords/woven-keywords-v2.csv` (section keywords and the FAQ questions to use), `08-blueprints/heroes.csv`
(title, H1, subline), `08-blueprints/blueprints.md` (order of sections), `07-messaging/messaging.md`,
`02-facts/fact-register.md` (the only facts allowed), `02-facts/engine-register.md`.

## How a page is made
1. Add a spec to `wordpress/pages.py` (helpers: hero, sec, steps, terms, table, faq, trust, closing) and a row to `GATE`.
2. `python3 -I build.py` then `bash qa/deploy.sh <page-key>` (add `theme` or `plugin` if their files changed).
3. `./qa/run.sh /the/path/` until it prints `GATE PASS`. `bash qa/all.sh` re-checks every live page after a shared change.
4. `python3 -I qa/records.py`, commit, push.

## Rules the gate enforces that are easy to trip over
- Title and H1 come from `heroes.csv`. Title 60 characters or fewer. H1 must carry the lead keyword (singular/plural both count).
- Description: 110 to 155 characters, at least two sentences ending in a full stop, containing the lead keyword.
- The hero answer: 40 to 60 words (90 ceiling), at most three sentences, lead keyword in the first 100 words.
- At least five H2s that end with a question mark; one H2 must contain the lead keyword.
- Each same-intent keyword appears word for word in an H2 or FAQ question.
- Every paragraph is three sentences or fewer. FAQ answers are 40 to 60 words; split them with `\n`.
- No "best", "leading", "#1", "top-rated" in our own prose (allowed inside a question heading).
- A link to `/book/` must read exactly "Book a discovery call". Each section needs one onward link.
- The page needs a table, numbered steps ("Step 1" / "Check 1" / "Day 1"), one concrete example (the `example` string
  in `GATE`) and a dated figure of our own (`original`).
- Lead keyword density at or under 2%; under 12% of wording shared with any other page (the trust block is exempt).
- Step-card titles must not end with "?" (they would be counted as unanswered FAQ questions).

## Facts and quotes
- Nothing invented. Only Thomas's signed line may be quoted; it sits in the trust block. No client names, no prices.
- Do not call the discovery call "free" and do not promise a reply time: the register says neither.
- The engine list is never given as a fixed public count.
- Only "Thomas D'Souza, Founder" is named publicly (owner's instruction in this project).

## Site-wide behaviour worth knowing
- One sitemap at `/sitemap.xml` (core sitemaps off), one JSON-LD block per page, `llms.txt` rebuilt from published pages.
- LiteSpeed Cache combines and minifies CSS and defers JS. `deploy.sh` warms every page after each deploy.
- Enquiry form posts to `/wp-json/rsm/v1/lead`; enquiries appear under "Enquiries" in wp-admin and are emailed to the admin address.
- The Calendly link from the register is on `/book/`.

## Open items for the owner
- Fact register says the site address is `www.`; the live site answers without `www`. Decide and redirect one to the other.
- Engine names should be checked at source before launch (register note).
- FAQ questions on the first twelve inner pages were written before the plan was found; align them to the woven list.
- Paint times are measured from a test machine. Real-visitor Core Web Vitals need Search Console.

## Nov 28, 2026 — trade-in-city pages (plan: plan/05-keywords/trade-city-map.csv)

- Owner's instruction: plan first, then page by page. Plan written first (120 URLs: 12 trades x 10 launch cities, one lead keyword each, no clash with existing leads), then pages built and gated singly.
- URL pattern used: `/industries/<trade>/<city>/` (the plan's earlier `/new-york/plumbers/seo/` needs parent pages that do not exist; flagged to the owner).
- One page per trade and city holds the owner's questions as headings ("How do I rank my ... in ...?", "How do I get more ... leads in ... from SEO?"), so no two pages compete.
- Each page's searches table is real Google suggestion data for that city and trade, collected Nov 28, 2026 (raw files in plan/05-keywords/evidence/google-suggest-*-cities-2026-11-28.json). No business names from the suggestions are published.
- No measured AI results are claimed on any city page; each says so.
- Gate records: gates must run one at a time. Parallel runs overwrote each other's entries in pages.json; the affected pages were re-gated serially.
- Found by the serial re-gate: two same-city pages of different trades shared 12.9% (limit 12%). Cause: city-specific phrases reused across trades. Fixes: qa/tcheck.py and qa/tshared.py check specs before publishing; the standing "no measured results" paragraph, the other-cities row and the repeated read-next links on city pages are marked rs-boiler (standard blocks); reused passages rewritten.
- Ask page: third-level pages are no longer listed one by one (they are reached through their trade page), which also keeps the page readable as the site grows.
- After a theme install the cache is purged; for a short time cached pages can reference script files that are being rebuilt. Gates run in that window fail on 404s and pass when re-run. Worth a proper fix (warm before purge, or purge selectively).

## Nov 29, 2026: blog opened

- Plan first: `plan/13-blog/plan.py` writes `blog-map.csv` (40 posts in four topics: AEO, AI Overviews, E-E-A-T, SEO basics). Each post has one primary keyword and two supports, taken from Google Suggest (evidence: `plan/05-keywords/evidence/google-suggest-blog-2026-11-29.json`). The script fails if any of the 120 keywords matches a lead or supporting keyword of a live page, or repeats inside the plan. Two ideas were dropped by hand because the intent matched a live page although the words differed (how to optimize for voice search; how to get cited by ChatGPT).
- Posts are WordPress pages under `/blog/`, built by `post()` in `pages.py`, marked up as BlogPosting. They are not WordPress "posts", so no category, tag, author or date archive can copy them.
- Redirects (plugin 1.7.4): author, category, tag, date and attachment archives 301 to `/blog/`; `rsm-elements/data/redirects.json` is the register for any retired address (old path -> new path). WordPress already 301s a page whose slug or parent changes.
- Plugin 1.7.5: table cells allow links. Before this, links written into table cells were shown as raw code on /guides/, /contact/, /industries/, /guides/service-vs-ecommerce-vs-b2b-seo/ and /blog/. Found by looking at a screenshot; the gate did not catch it.
- Live and gated: /blog/ (lead: seo blog) and /blog/keyword-cannibalization/. Blog linked from the footer, the Guides hub and the keyword research guide.
- Each post is checked three ways: the gate, the site-wide duplication run (`qa/unique.py`), and a full-page screenshot read by eye.

## Nov 29 to 30, 2026: audit, city pages, new trades, the rest of the blog

- **Audit of every page** (`qa/audit.py`, writes `qa/audit.csv`): status, canonical, title and description length, one H1, heading order, lang, viewport, og tags, alt attributes, breadcrumb trail on screen against the address and against BreadcrumbList, structured data (ids unique, references resolve, Article/BlogPosting fields, FAQPage against the visible questions, WebPage url and description, Service on service pages), forbidden text, review date, links to pages outside the sitemap. Findings fixed: five pages showed a breadcrumb parent the address did not have; breadcrumb names in structured data now use the on-screen label (plugin 1.7.6, `_rsm_crumb`).
- **Removed `alternateName` from the founder's Person data.** It carried a name that must not be public. It was on every page. Gone from `site/index.html` and from the live site; the audit now fails any page containing it.
- **jQuery deferred** (theme `functions.php`). It was the only render-blocking script. First paint in the gate browser fell from about 2.5 s to about 2.0 s. Checked: no console errors on seven page kinds, menus open, FAQ is native `details`.
- **City pages** (`cities.py`, `citypage()`; plan `plan/14-landing/`): ten pages at `/cities/<city>/`, lead "seo company in <city>". Each has a table of the twelve trade pages for that city, drawn from those pages' own data, and states plainly that we have no office there. Cities hub links each city name.
- **New trades** (`trades2.py`, built by the existing `trade()`): chiropractors, pest control, med spas, painters, cleaning companies, moving companies, veterinarians, locksmiths, tree services, garage door companies. Customer searches in each table are Google suggestions (evidence files dated Nov 29). Restaurants were dropped from the plan: one business per trade per city does not fit them.
- **Blog**: all 40 planned posts written (`posts.py`). Two plan changes before writing: the AEO checklist and the E-E-A-T checklist were replaced (intent too close to live pages) by Google Business Profile suspended and Google Business Profile categories. `qa/postcheck.py` checks each post before it is published; `qa/pub.sh` publishes named pages and gates them one at a time.
- **Gate lessons**: check titles in a step list must not end in a question mark (counted as FAQ questions); "unlock" is treated as a filler word even when literal; a supporting keyword must be in a heading or FAQ question, not only in a paragraph; right after a theme install the first paint can read slow, so warm the page and gate again.
- Invented people or businesses are not used even as examples: placeholders such as [full name] are used instead.

## Dec 2 to 3, 2026: corrections and ten posts

- **Correction:** three posts said Search Console does not report AI Overview or AI Mode traffic separately. Google added a generative AI performance report on June 3, 2026 (all sites from August 31) and clicks and CTR on December 1. The three posts were corrected and the change listed on /about/corrections/. Posts can now carry a separate review date (`date` with four parts).
- **Ten posts, Dec 3** (plan `plan/15-daily/plan-2026-12-02.py`, added to `plan/13-blog/plan.py`): what is a Google core update; November 2026 core update; December 2026 core update (announced Nov 24, not released as of Dec 3; update the post when Google logs the start); Search Console generative AI report; Google's AI optimization guide; does Google penalize AI content; will AI replace SEO; Google Business Profile holiday hours; Google Business Profile posts; local SEO checklist. Facts from Google's own pages (Search Status Dashboard, Search Central, Business Profile Help), read Dec 2 and 3. One supporting keyword changed before writing: "google business profile posts best practices" became "...posts not showing", because "best" fails the superlative check in body text.
- **Blog page** is now a title-only directory grouped by topic (Search updates, AI Overviews, Answer engines, Trust, SEO basics). Cards with descriptions pushed it past the hub word limit at 50 posts. When a topic passes about 25 posts it should get a page of its own.
- **Redirects** (plugin 1.7.7): upper-case paths 301 to lower case (query kept); `/page/N/`, `/feed/` and `/comment-page-N/` under any page 301 to the page. Already in place: no trailing slash, www and http each 301 once; author, category, tag, date archives 301 to /blog/; `rsm-elements/data/redirects.json` for retired addresses.
- Gate lesson: table headings are checked too ("Best used for" failed the superlative check). `qa/postcheck.py` now reads them.

## Dec 7, 2026: strategy written down; 15 posts; US English on every page file

- Strategy and limits recorded in `plan/16-strategy/strategy-2026-12-07.md` (hyperlocal as data, no ZIP pages, suburb pages only past an evidence bar; we cannot hold a US map listing).
- Fifteen posts planned in `plan/15-daily/plan-2026-12-07.py`: five problems (crawled not indexed, reviews not showing, fake reviews, page with redirect, soft 404), five queries (profile verification, service area business, SEO for a new website, branded search, SEO for home services), five questions (profile cost, website for a profile, paying Google, Apple Maps, ranking higher on Maps). Exact clash check and a near-match check both run; three supporting keywords replaced.
- Facts from Google Business Profile Help, Search Console Help, Google's "How Search works", Apple's business pages and launch note, and the FTC (rule in force Oct 21, 2024; penalty figure from the Dec 22, 2025 press release).
- Menu label "All 49 industries" corrected to "All industries".
- `qa/us_english.py` now covers `posts.py`, `cities.py`, `trades2.py`; 40 live pages converted and republished.
- Gate lesson: the gate matches keywords as exact substrings, so punctuation inside a phrase ("Fake Google reviews: how to remove") breaks the match. `qa/postcheck.py` already mirrors this.

## Dec 7, 2026 (afternoon): gate run on the 15 new posts and 48 changed pages

- Content: 5 new posts were just over the keyword-density limits (2.02% to 2.44%, one word at 3.01% to 3.23%). Reworded or given one practical sentence each. Every other content check passed on all 64 pages.
- Speed: 13 pages failed the 2.5 s lab paint check by 0 to 260 ms. Traced: the stylesheet arrives by about 1.8 s, then a 615 ms paint step. Cause: the page's background gradients were set on `body`, so the browser painted them across the full page height before first paint. Moved the same gradients to `html` (body transparent). Full-page screenshots before and after: no pixel differs by more than 4 of 255. Lab first paint on /cities/arizona/ fell from about 2.4–2.9 s to about 1.95 s.
- The 16 failed pages are republished and re-gated one at a time.
- Correction: the first attempt edited the built copy (wordpress/rsm-theme/assets/site.css), which build.py overwrites from site/assets/site.css, so the change did not reach the site and 8 pages failed again on speed. The change is now made in site/assets/site.css and the 8 pages are republished.
- Site checks after the run: audit 303 pages, 0 findings; unique: highest overlap 10.7%, no repeated lead, title, description or H1; sheet 303 rows, 303 pass. Crawl: the http finding is a false alarm (http answers 301 to https in one step, checked by hand); 9 state and city pages had only 1–2 body links.
- Internal links: the 14 city pages that a state page lists now link up to that state in their market section ("SEO company in Texas: the cities we cover"). Seattle has no state page, so it keeps its current links.
- 14 city pages republished and gated: 13 passed first time; /cities/atlanta/ answered 500 once at gate time (the gate stopped there), answered 200 on every check after, and passed all 42 on a solo re-gate. Crawl after: no state page has fewer than 2 body links.

## Dec 9, 2026

- Owner asked for postings back-dated to the past four days. Not done: a publish date is a statement of fact in the page and its structured data, and Google asks for the real date. Today's work is dated Dec 9.
- Ten postings (plan/15-daily/plan-2026-12-09.py; 30 keywords, no clashes): December 2026 spam update (news; Google Search Status Dashboard: released Dec 8 08:29 UTC, complete Dec 9), profile not updating, website not secure, duplicate profile, photos rejected, change business name, Local Services Ads, Search Console vs Analytics, how many reviews, Google keeps changing my hours. Facts spot-checked against Google help pages (30-day edit review, 4-day suggested edits, duplicate profiles not shown, 3-day ownership response).
- December core update post reviewed: not started as of Dec 9.
- Plano, Frisco and McKinney city pages (strategy priority 5). Census 2024 estimates checked against sub-est2024.csv. Two example searches that carried business names from Google Suggest were replaced.
- Gate: a 502 outage during the first run; re-gated. Three posts failed Standard 112 (description needs two sentences) and 138 (alt at most 20 words); fixed, and postcheck now checks both. All pages pass.
- Site after: 316 pages, audit 0 findings, highest overlap 10.7%, no repeated lead, title, description or H1; sheet 316 pass.

## Dec 12, 2026
- Google's How Search Works read in full (15 pages; notes and actions in plan/16-strategy/google-how-search-works-2026-12-12.md).
- Fifty postings (plan/15-daily/plan-2026-12-12.py; 13 truth, 21 problems, 16 queries; 150 keywords, no clashes against live pages, the blog plan or the landing plan). New blog topic: Myths and facts. Written in five parallel batches from official pages read Dec 12; where Google says nothing, the post says so. Postcheck allows the product name "Google Guaranteed" (the program is now Google Verified; the post says so).
- Gate: 11 pages failed by a hair (one word just over 3%, one lead at 2.05%, phone paint 2.50 to 2.95 s). Posts reworded; all 50 posts and every page they link up to pass.
- Checker (site/tools/check_page.py): a list item, table cell or heading now ends its own sentence for the reading level. The blog directory of 125 titles had been read as one sentence.
- Speed: the separate stylesheet request was most of the phone paint time in the gate (lab test: about 1.9 s to 0.75 s with the styles in the page). The theme now puts LiteSpeed's combined stylesheet in the page when the page stays under 245 KB, and serves a trimmed copy of Elementor's general stylesheet to visitors (55 KB to 12 KB; qa/purge/README.md). First trim hid a rule Elementor's script needs (the word "desktop" showed at the page foot on three pages for a few minutes); fixed by keeping every class the scripts add. Before and after screenshots of six pages at two sizes match, apart from animation.
- Site after: 366 pages, audit 0 findings, highest overlap 10.7%, no repeats; sheet 366 rows. Crawl: the same three city pages with two body links and the known http false alarm. /ask/ is 322 KB of HTML on its own (not from today's change).
- Search Console: service account rsm-reader@rsm-search-console created, key works, but Search Console's Add user returns "email not found"; owner route pending with the owner. The key passed through chat and is kept outside the repo; it should be replaced once access works.
