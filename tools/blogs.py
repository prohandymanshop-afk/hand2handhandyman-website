#!/usr/bin/env python3
"""Keeps two blog spots on every page of this website.

1. The page's own blog: real text about that page's topic. It is picked once,
   saved in tools/page-blogs.json, and stays on that page for good.
2. Latest blog: the opening of the newest post, whatever it is about.

After writing a new post (add its page, and its card on the blog page), run:
    python3 tools/blogs.py
It refreshes the latest-blog spot on every page. Running it twice changes nothing.
To give a page a different blog of its own, edit tools/page-blogs.json and run it again.
"""
import re, os, sys, glob, json, html, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = os.path.join(ROOT, 'tools', 'page-blogs.json')
EXT = ''
CSS = '<link rel="stylesheet" href="assets/blogs.css?v=3" media="print" onload="this.media=\'all\'">'
SKIP = set()
LATEST_ONLY = {'thanks', 'join-the-crew-thanks', 'privacy', 'blog', 'home-care-blog', 'handyman-blog', 'handyman-chronicles'}
SIGNOFF = re.compile(r'^(Want us to take a look|Follow the directions that came with|Would you rather hand it off|How to$)|8455 Will Clayton', re.I)
OWN = {
 'index': ['blog-do-it-right-the-first-time'], 'about': ['blog-veteran-owned-handyman-humble'], 'handyman': ['blog-what-fits-in-a-half-day-handyman-visit'],
 'home-flippers': ['blog-getting-a-home-ready-to-sell'], 'services': ['blog-how-to-write-a-honey-do-list'], 'book-online': ['blog-photos-for-a-faster-estimate'], 'contact': ['blog-photos-for-a-faster-estimate'],
 'faq': ['blog-is-a-home-care-plan-worth-it'], 'home-care-plan': ['blog-what-happens-on-a-home-care-plan-visit'],
 'home-repair-humble-tx': ['blog-getting-a-home-ready-to-sell'], 'how-to': ['how-to-caulk-a-bathtub'], 'jobs': ['blog-garage-into-usable-space'],
 'crew': ['how-to-frame-a-wall'], 'join-the-crew': ['how-to-replace-an-interior-door'], 'flyer': ['blog-spring-home-checklist-humble-tx'], 'lp-estimate': ['blog-how-to-write-a-honey-do-list'],
}
POOL = {
 'bathrooms': ['blog-bathroom-update-without-full-remodel', 'how-to-caulk-a-bathtub', 'how-to-fix-a-running-toilet', 'how-to-replace-a-faucet'],
 'building-maintenance': ['blog-apartment-make-ready-checklist'],
 'cabinets': ['how-to-paint-kitchen-cabinets', 'blog-slow-leak-under-the-sink'],
 'concrete': ['blog-why-concrete-cracks'], 'countertops': ['blog-how-to-choose-a-countertop'],
 'decks': ['blog-is-your-deck-safe', 'blog-deck-stain-or-paint'],
 'doors': ['blog-why-your-door-sticks-in-summer', 'how-to-replace-an-interior-door'],
 'drywall': ['blog-nail-pops-and-hairline-cracks', 'how-to-patch-a-hole-in-drywall'],
 'epoxy-floors': ['blog-epoxy-garage-floor-prep'], 'epoxy-tables': ['blog-how-an-epoxy-river-table-is-made'],
 'fences': ['how-to-fix-a-sagging-gate'], 'flooring': ['how-to-install-vinyl-plank-flooring'],
 'kitchens': ['blog-kitchen-remodel-what-order', 'blog-slow-leak-under-the-sink', 'how-to-replace-a-faucet', 'how-to-replace-a-garbage-disposal'],
 'painting': ['how-to-paint-a-room', 'how-to-paint-kitchen-cabinets'],
 'pool-chemical-service': ['blog-how-to-balance-pool-chemicals-humble'],
 'pressure-washing': ['blog-green-stuff-on-your-house'],
 'restoration': ['blog-water-and-storm-damage-restoration'],
 'rot-repair': ['blog-soft-wood-around-door-frame', 'blog-houston-humidity-home-checklist'],
 'senior-home-repair': ['blog-safer-home-for-aging-parents', 'blog-wobbly-stair-railing-what-to-check'],
 'soffits-fascia': ['blog-houston-humidity-home-checklist', 'blog-after-the-storm-walk-around'],
 'stairwells': ['blog-wobbly-stair-railing-what-to-check'],
 'wainscoting': ['blog-types-of-wainscoting'], 'wallpaper': ['how-to-remove-wallpaper'],
}
GENERAL = ['blog-what-fits-in-a-half-day-handyman-visit', 'blog-how-to-write-a-honey-do-list', 'blog-spring-home-checklist-humble-tx', 'blog-houston-humidity-home-checklist', 'blog-after-the-storm-walk-around', 'blog-getting-a-home-ready-to-sell', 'blog-garage-into-usable-space', 'blog-why-your-door-sticks-in-summer', 'blog-nail-pops-and-hairline-cracks', 'blog-slow-leak-under-the-sink', 'blog-soft-wood-around-door-frame', 'blog-water-and-storm-damage-restoration', 'blog-bathroom-update-without-full-remodel', 'blog-safer-home-for-aging-parents', 'blog-is-a-home-care-plan-worth-it', 'blog-photos-for-a-faster-estimate', 'blog-veteran-owned-handyman-humble', 'blog-do-it-right-the-first-time', 'how-to-replace-a-faucet', 'how-to-fix-a-running-toilet', 'how-to-replace-a-garbage-disposal', 'how-to-patch-a-hole-in-drywall', 'how-to-fix-a-sagging-gate', 'how-to-frame-a-wall', 'how-to-caulk-a-bathtub']

TEL, CALL, FLYER_FIRST = 'tel:+12818278048', 'Call 281-827-8048', False
HALF = ('images/flyer-honey-do.jpg?v=trim', 'Got a honey-do list?', 'The Honey-Do Half Day Special is $349 for up to 4 hours of labor. Residential only. Materials extra. All projects must be approved in advance.', 'handyman', 'Hand 2 Hand Handyman flyer: Honey-Do Half Day Special, $349 for up to 4 hours of labor, residential only. Call 281-827-8048.')
FLIP = ('images/flyer-home-flippers.jpg', 'Flipping a house?', 'Hand us the list. We patch it, paint it, tile it and trim it, and get the house ready to show.', 'home-flippers', 'Hand 2 Hand Handyman flyer for house flippers: hand us the list. Call or text 281-827-8048.')
MAIN = ('images/flyer.jpg?v=trim', 'Our flyer.', 'Home repairs done right, plus apartment and building maintenance. Save it or send it to a friend.', 'services', 'Hand 2 Hand Handyman flyer with services and phone number 281-827-8048.')
def flyer_pick(slug):
    base = TOWN.sub('', slug)
    if base in ('building-maintenance', 'restoration', 'about', 'crew', 'jobs', 'join-the-crew', 'join-the-crew-thanks', 'services', 'contact', 'privacy', 'thanks', 'pool-chemical-service', 'concrete', 'epoxy-tables') or 'pool' in slug or 'make-ready' in slug: return MAIN
    if base in ('kitchens', 'bathrooms', 'cabinets', 'countertops', 'flooring', 'epoxy-floors', 'decks'): return (FLIP, MAIN)[sum(map(ord, slug)) % 2]
    return (HALF, HALF, MAIN)[sum(map(ord, slug)) % 3]

def article(s):
    i = s.find('<section class="art">'); j = s.find('</section>', i)
    return re.sub(r'<span class="eyebrow">.*?</span>', '', s[i:j], flags=re.S) if i > 0 else ''
def photos(s):
    i = s.find('<div class="media">'); a = s[i:s.find('<div class="body">', i)]; k = s.find('<div class="msr'); return a + (s[k:s.find('</div>', k)] if k > 0 else '')
def place(slug, s):
    for a in ('<section class="say"',) if slug == 'index' else ('<section class="ctab"', '<footer class="sign"', '<footer', '</main>', '</body>'):
        i = s.rfind(a)
        if i > 0: return i
def own_html(p, url, src, alt, first, rest, whole):
    im = '<img src="%s" alt="%s" loading="lazy" decoding="async">' % (src, alt) if src else ''
    more = ''  # short piece only; the full post lives on its own page
    tail = '<p style="margin:12px 0 0"><a href="%s" style="font-weight:700">Read more<span style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%%);white-space:nowrap">: %s</span></a></p>' % (url, p['title']) if rest or not whole else ''
    return '<section class="bspot" aria-label="Blog"><div class="bspot-w"><span>Straight from the crew</span><h2><a href="%s">%s</a></h2>%s<div class="bspot-t">%s</div>%s%s<!--how--></div></section>' % (url, p['title'], im, first, more, tail)
def latest_html(p, url, src, alt, cut):
    im = '<img src="%s" alt="%s" loading="lazy" decoding="async">' % (src, alt) if src else ''
    return '<section class="bnew" aria-label="Newest post"><div class="bspot-w">%s<div><span>New on the blog</span><h2><a href="%s">%s</a></h2><p>%s <a href="%s">Read more<span style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%%);white-space:nowrap">: %s</span></a></p></div></div></section>' % (im, url, p['title'], cut, url, p['title'])

POST = re.compile(r'(blog-|how-to-|handyman-story-|handyman-chronicles-)')
TOWN = re.compile(r'-(atascocita-tx|humble-tx|kingwood-tx|northeast-houston|spring-tx|the-woodlands-tx)$')
S1, E1, S2, E2 = '<!--page-blog-->', '<!--/page-blog-->', '<!--latest-blog-->', '<!--/latest-blog-->'
S3, E3 = '<!--flyer-spot-->', '<!--/flyer-spot-->'

def text(h): return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))).strip()
def words(h): return len(text(h).split())
def link(slug): return slug + EXT

def strip_spots(s):
    s = re.sub(re.escape(S3) + r'.*?' + re.escape(E3) + r'\n?', '', s, flags=re.S)
    s = re.sub(re.escape(S1) + r'.*?' + re.escape(E1) + r'\n?', '', s, flags=re.S)
    return re.sub(re.escape(S2) + r'.*?' + re.escape(E2) + r'\n?', '', s, flags=re.S)

def load_posts(pages):
    posts, seen = {}, collections.Counter()
    for slug, s in pages.items():
        if not POST.match(slug): continue
        d = re.search(r'"datePublished"\s*:\s*"([^"]+)', s); t = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        b = article(s)
        if not (d and t and b): continue
        img = [(m.group(1), html.unescape((re.search(r'alt="([^"]*)"', m.group(0)) or [0, ''])[1])) for m in re.finditer(r'<img[^>]*?src="([^"]+)"[^>]*>', photos(s))]
        b = re.sub(r'<figure.*?</figure>|<(svg|script|style)\b.*?</\1>|<!--.*?-->', '', b, flags=re.S)
        b = re.sub(r'</?(div|section|article)[^>]*>', '', b)
        b = re.sub(r'<a class="btn.*?</a>', '', b, flags=re.S)
        b = re.sub(r'\s(style|class|loading|data-[a-z]+)="[^"]*"', '', b)
        blocks = re.findall(r'<(p|h2|h3|ul|ol|blockquote)\b[^>]*>.*?</\1>', b, re.S)
        blocks = [m.group(0) for m in re.finditer(r'<(p|h2|h3|ul|ol|blockquote)\b[^>]*>.*?</\1>', b, re.S)]
        blocks = [x for x in blocks if text(x)]
        for x in set(text(x) for x in blocks): seen[x] += 1
        posts[slug] = dict(slug=slug, title=t.group(1).strip(), date=d.group(1), imgs=img, blocks=blocks)
    for p in posts.values():                       # drop sign-off lines that repeat from post to post
        keep = [x for x in p['blocks'] if (seen[text(x)] < 3 or x.startswith('<h')) and not SIGNOFF.search(text(x))]
        secs, cur = [], []
        for x in keep:
            if x.startswith('<h2') and cur: secs.append(cur); cur = []
            cur.append(x)
        if cur: secs.append(cur)
        p['secs'] = [c for c in secs if any(not x.startswith('<h') for x in c)]
        p['text'] = ' '.join(text(x) for x in keep)
    return posts

def choose(slug, posts, used):
    base = TOWN.sub('', slug); pool = [x for x in OWN.get(slug, []) + POOL.get(base, []) if x in posts]
    if not pool: pool = [x for x in GENERAL if x in posts]
    main = slug in POOL
    best = None
    for rank, name in enumerate(pool):
        n = len(posts[name]['secs']); opts = [(0, n)]
        for a in range(n):
            w, b = 0, a
            while b < n and w < 170: w += sum(words(x) for x in posts[name]['secs'][b]); b += 1
            if w >= 120: opts.append((a, b))
        for a, b in opts:
            w = [(used[(name, i)], sum(words(x) for x in posts[name]['secs'][i])) for i in range(a, b)]
            rep = sum(u * k for u, k in w) / max(1, sum(k for _, k in w))
            full = (a, b) == (0, n)
            score = (0 if slug in OWN and rank == 0 and full else 1, (rank, not full) if main else (0, 0), used[(name, a, b)], round(rep, 2), not full, rank, a)
            if best is None or score < best[0]: best = (score, name, a, b)
    _, name, a, b = best
    used[(name, a, b)] += 1
    for i in range(a, b): used[(name, i)] += 1
    return {'post': name, 'from': a, 'to': b}

def picture(p, page):
    for src, alt in p['imgs']:
        if os.path.basename(src) not in page and os.path.exists(os.path.join(ROOT, src.split('?')[0])): return src, alt
    return None, None

def inner(blocks, slug):
    o = ''.join(blocks)
    o = re.sub(r'<(/?)h3', r'<\1h4', o); o = re.sub(r'<(/?)h2', r'<\1h3', o)
    return re.sub(r'<a [^>]*href="%s"[^>]*>(.*?)</a>' % re.escape(link(slug)), r'\1', o, flags=re.S)

def page_spot(slug, m, posts, page):
    p = posts[m['post']]; secs = p['secs'][m['from']:m['to']] or p['secs']
    blocks = [x for c in secs for x in c]
    n, k = 0, 0
    while k < len(blocks) and (n < 85 or blocks[k - 1].startswith('<h')): n += words(blocks[k]); k += 1
    if sum(words(x) for x in blocks[k:]) < 40: k = len(blocks)
    src, alt = picture(p, page)
    whole = len(secs) == len(p['secs'])
    return S1 + own_html(p, link(p['slug']), src, html.escape(alt or '', quote=True), inner(blocks[:k], slug), inner(blocks[k:], slug), whole).replace('<!--how-->', how_links(slug, m['post'], posts)) + E1 + '\n'

def how_links(slug, own, posts):
    base = TOWN.sub('', slug); h = [x for x in POOL.get(base, []) if x.startswith('how-to-') and x != own and x in posts][:3]
    return '<p class="bspot-how"><b>Do it yourself:</b> ' + ', '.join('<a href="%s">%s</a>' % (link(x), posts[x]['title']) for x in h) + '</p>' if h else ''

def flyer_spot(slug, page):
    if re.search(r'images/(flyer-(half|honey|home)|pro-handyman-flyer|flyer\.jpg)', page): return ''
    src, h, txt, url, alt = flyer_pick(slug)
    return S3 + '<section class="fspot" aria-label="Our flyer"><div class="fspot-w"><a href="%s"><img src="%s" width="1080" height="1350" loading="lazy" decoding="async" alt="%s"></a><div><h2>%s</h2><p>%s</p><a class="fspot-b" href="%s">%s</a></div></div></section>' % (url, src, alt, h, txt, TEL, CALL) + E3 + '\n'

def latest_spot(p, page):
    t = p['text']; w = t.split()
    cut = ' '.join(w[:42]); m = re.search(r'^.*[.!?](?=\s|$)', cut)
    cut = m.group(0) if m and len(m.group(0).split()) > 14 else cut.rstrip(',;:') + '...'
    src, alt = picture(p, page)
    return S2 + latest_html(p, link(p['slug']), src, html.escape(alt or '', quote=True), html.escape(cut, quote=False)) + E2 + '\n'

def main():
    raw = {os.path.basename(f)[:-5]: open(f, encoding='utf8').read() for f in sorted(glob.glob(os.path.join(ROOT, '*.html')))}
    pages = {k: strip_spots(v) for k, v in raw.items()}
    posts = load_posts(pages)
    order = {}
    for m in re.finditer(r'href="([\w-]+?)(?:\.html)?"', pages['blog']): order.setdefault(m.group(1), len(order))
    newest = sorted(posts, key=lambda k: (posts[k]['date'], -order.get(k, 9999)), reverse=True)
    mp = json.load(open(MAP)) if os.path.exists(MAP) else {}
    mp = {k: v for k, v in mp.items() if k in pages and v['post'] in posts}
    used = collections.Counter((v['post'], i) for v in mp.values() for i in range(v['from'], v['to']))
    used.update((v['post'], v['from'], v['to']) for v in mp.values())
    want = [k for k in pages if not POST.match(k) and k not in SKIP and k not in LATEST_ONLY]
    for k in sorted(want, key=lambda k: (k not in OWN, bool(TOWN.search(k)), k)):
        if k not in mp: mp[k] = choose(k, posts, used)
    changed, missed = 0, []
    for slug, s in pages.items():
        if slug in SKIP: continue
        add = page_spot(slug, mp[slug], posts, s) if slug in mp else ''
        new = next(x for x in newest if x != slug and x != mp.get(slug, {}).get('post'))
        add += latest_spot(posts[new], s + add)
        fl = flyer_spot(slug, s)
        add = fl + add if FLYER_FIRST else add + fl
        at = place(slug, s)
        if at is None: missed.append(slug); continue
        s = s[:at] + add + s[at:]
        if CSS not in s: s = s.replace('</head>', CSS + '</head>', 1)
        if s != raw[slug]: open(os.path.join(ROOT, slug + '.html'), 'w', encoding='utf8').write(s); changed += 1
    json.dump(mp, open(MAP, 'w'), indent=1, sort_keys=True)
    print('posts', len(posts), '| pages with their own blog', len(mp), '| newest:', newest[0], posts[newest[0]]['date'], '| pages changed', changed)
    if missed: print('NO SPOT FOUND ON:', missed); sys.exit(1)

if __name__ == '__main__': main()
