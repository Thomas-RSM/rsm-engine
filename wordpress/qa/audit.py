"""audit.py -> fetch every page in the live sitemap and check the factors a search engine reads on each one.
Writes qa/audit.csv (one row per page) and prints every finding."""
import re, json, csv, os, sys, urllib.request, concurrent.futures as cf
from bs4 import BeautifulSoup
D = 'https://relevantsearchmedia.com'; H = os.path.dirname(os.path.abspath(__file__))
def get(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (site audit)'}), timeout=60); return r.status, r.geturl(), r.read().decode('utf-8', 'replace'), dict(r.headers)
    except Exception as e: return getattr(e, 'code', 0), u, '', {}
locs = re.findall(r'<loc>([^<]+)', get(D + '/sitemap.xml')[2]); S = set(locs)
def check(u):
    st, final, html, hd = get(u); f = []; path = u[len(D):]
    if st != 200: return u, {'status': st}, ['status %s' % st]
    if final != u: f.append('redirects to ' + final)
    s = BeautifulSoup(html, 'html.parser'); row = {'status': st}
    parts = [p for p in path.strip('/').split('/') if p]
    t = s.title.get_text().strip() if s.title else ''; row['title'] = len(t)
    if not 25 <= len(t) <= 65: f.append('title length %d' % len(t))
    m = s.find('meta', attrs={'name': 'description'}); d = m['content'].strip() if m else ''; row['description'] = len(d)
    if not 70 <= len(d) <= 160: f.append('description length %d' % len(d))
    c = s.find('link', rel='canonical'); row['canonical'] = 'self' if c and c['href'] == u else (c['href'] if c else 'missing')
    if row['canonical'] != 'self': f.append('canonical ' + row['canonical'])
    rb = ' '.join(x.get('content', '') for x in s.find_all('meta', attrs={'name': 'robots'}))
    if 'noindex' in rb or 'noindex' in hd.get('X-Robots-Tag', ''): f.append('noindex on a sitemap page')
    h1 = s.find_all('h1'); row['h1'] = len(h1)
    if len(h1) != 1: f.append('%d h1' % len(h1))
    if s.html.get('lang', '') not in ('en-US', 'en'): f.append('lang ' + s.html.get('lang', ''))
    if not s.find('meta', attrs={'name': 'viewport'}): f.append('no viewport')
    for p in ('og:title', 'og:description', 'og:image', 'og:url'):
        if not s.find('meta', property=p): f.append('missing ' + p)
    # headings in order
    lv = [int(x.name[1]) for x in s.find_all(re.compile('^h[1-6]$'))]
    if any(b - a > 1 for a, b in zip(lv, lv[1:])): f.append('heading level skipped')
    # images
    noalt = [i.get('src', '')[-40:] for i in s.find_all('img') if i.get('alt') is None]
    if noalt: f.append('%d images with no alt attribute' % len(noalt))
    # structured data
    types = []; bc = None
    for sc in s.find_all('script', type='application/ld+json'):
        try: g = json.loads(sc.string)
        except Exception: f.append('structured data does not parse'); continue
        for n in g.get('@graph', [g]):
            ty = n.get('@type'); types += ty if isinstance(ty, list) else [ty]
            if ty == 'BreadcrumbList': bc = n
    row['schema'] = ' '.join(sorted(set(x for x in types if x)))
    nodes = [n for sc in s.find_all('script', type='application/ld+json') for n in (json.loads(sc.string).get('@graph', []) if sc.string else [])]
    ids = [n['@id'] for n in nodes if n.get('@id')]
    if len(ids) != len(set(ids)): f.append('structured data repeats an @id')
    known = set(ids)
    def refs(o):
        if isinstance(o, dict):
            if list(o.keys()) == ['@id']: yield o['@id']
            for v in o.values(): yield from refs(v)
        elif isinstance(o, list):
            for v in o: yield from refs(v)
    for r in set(refs(nodes)):
        if r not in known: f.append('structured data points to a node that is not on the page: ' + r)
    for n in nodes:
        ty = n.get('@type')
        if ty in ('Article', 'BlogPosting'):
            for k in ('headline', 'datePublished', 'dateModified', 'author', 'publisher', 'image', 'mainEntityOfPage'):
                if not n.get(k): f.append('%s has no %s' % (ty, k))
            if len(n.get('headline', '')) > 110: f.append('headline over 110 characters')
        if ty == 'FAQPage':
            qs = [q['name'] for q in n['mainEntity']]; shown = s.get_text(' ', strip=True)
            for q in n['mainEntity']:
                if q['name'] not in shown: f.append('FAQ question in structured data is not on screen: ' + q['name'][:50])
                if not q.get('acceptedAnswer', {}).get('text'): f.append('FAQ question with no answer')
            if len(qs) != len(set(qs)): f.append('FAQ question repeated')
        if ty == 'Service' and not (n.get('name') and n.get('provider')): f.append('Service has no name or provider')
        if ty == 'WebPage':
            if n.get('url') != u: f.append('WebPage url is not this address')
            if n.get('description') != d: f.append('WebPage description differs from the meta description')
    if 'FAQPage' not in types and s.select('.faq, .rsm-faq, details'): f.append('FAQ on screen with no FAQPage data')
    if path.startswith('/blog/') and len(parts) == 2 and 'BlogPosting' not in types: f.append('post with no BlogPosting')
    if path.startswith('/services/') and len(parts) == 2 and 'Service' not in types: f.append('service page with no Service data')
    if re.search(r'\{\{[a-z:_-]+\}\}', html): f.append('unfilled placeholder on page')
    for wd in ('Pranay', 'Handa', 'lorem ipsum'):
        if wd.lower() in html.lower(): f.append('forbidden text on page: ' + wd)
    og = s.find('meta', property='og:url')
    if og and og['content'] != u: f.append('og:url is not this address')
    for need in ('Organization', 'WebSite', 'WebPage'):
        if need not in types: f.append('no %s in structured data' % need)
    # breadcrumbs: on screen and in structured data, and both must match the address
    if parts:
        nav = s.find('nav', attrs={'aria-label': 'Breadcrumb'})
        want = [D + '/'] + [D + '/' + '/'.join(parts[:i]) + '/' for i in range(1, len(parts) + 1)]
        if not nav: f.append('no breadcrumb trail on screen'); row['crumbs'] = 'missing'
        else:
            hrefs = [a['href'] if a['href'].startswith('http') else D + a['href'] for a in nav.find_all('a')]; cur = nav.find(attrs={'aria-current': 'page'})
            row['crumbs'] = ' > '.join(x.get_text(strip=True) for x in nav.find_all(['a', 'span']) if x.get('aria-hidden') != 'true')
            if hrefs != want[:-1]: f.append('breadcrumb on screen does not match address: %s' % [h[len(D):] for h in hrefs])
            if not cur: f.append('breadcrumb has no current page marker')
            for h in hrefs:
                if h not in S: f.append('breadcrumb links to a page not in the sitemap: ' + h)
        if not bc: f.append('no BreadcrumbList in structured data')
        else:
            items = [i.get('item') for i in sorted(bc['itemListElement'], key=lambda i: i['position'])]
            if items != want: f.append('BreadcrumbList does not match address: %s' % [str(i)[len(D):] for i in items])
            if [i['position'] for i in bc['itemListElement']] != list(range(1, len(items) + 1)): f.append('BreadcrumbList positions wrong')
            if any(not i.get('name') for i in bc['itemListElement']): f.append('BreadcrumbList item with no name')
            if nav:
                seen = [x.get_text(strip=True) for x in nav.find_all(['a', 'span']) if x.get('aria-hidden') != 'true']
                named = [i['name'] for i in sorted(bc['itemListElement'], key=lambda i: i['position'])]
                if [x.lower() for x in seen] != [x.lower() for x in named]: f.append('breadcrumb names differ: screen %s, data %s' % (seen, named))
    else: row['crumbs'] = 'home'
    # dates and author
    txt = s.get_text(' ', strip=True)
    if parts and not re.search(r'Last reviewed \w+ \d{1,2}, \d{4}', txt) and parts[0] not in ('privacy', 'terms'): f.append('no review date on screen')
    row['words'] = len(txt.split())
    # internal links on the page resolve to sitemap pages
    for a in s.find_all('a', href=True):
        h = a['href'].split('#')[0].split('?')[0]
        if h.startswith('/') : h = D + h
        if h.startswith(D) and h not in S and not re.search(r'\.(xml|txt|png|webp|pdf|jpg)$|/wp-|/feed', h) and h.rstrip('/') != D: f.append('links to a page not in the sitemap: ' + h[len(D):]); break
    return u, row, f
bad = 0; rows = []
with cf.ThreadPoolExecutor(6) as ex:
    for u, row, f in ex.map(check, locs):
        rows.append((u, row, f))
        if f: bad += 1; print(u[len(D):], '|', '; '.join(f))
keys = ['status', 'title', 'description', 'canonical', 'h1', 'crumbs', 'schema', 'words']
with open(os.path.join(H, 'audit.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['Page', 'Status', 'Title length', 'Description length', 'Canonical', 'H1 count', 'Breadcrumb on screen', 'Structured data types', 'Words', 'Findings'])
    for u, row, f in rows: w.writerow([u[len(D):]] + [row.get(k, '') for k in keys] + ['; '.join(f) or 'none'])
print(len(locs), 'pages ·', bad, 'with findings')
