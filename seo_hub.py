#!/usr/bin/env python3
"""Hub-and-spoke linking for hand2handhandyman.com. Run from the repo root. Safe to run again after new pages or posts."""
import re,glob,json,os
HUB='home-repair-humble-tx'
SITE='https://hand2handhandyman.com/'
N={'restoration':'Water &amp; Storm Damage Repair','rot-repair':'Wood Rot Repair','soffits-fascia':'Soffit &amp; Fascia Repair','bathrooms':'Bathroom Remodeling &amp; Repair','kitchens':'Kitchen Remodeling','cabinets':'Custom Cabinets &amp; Built-ins','drywall':'Drywall Repair','painting':'Interior &amp; Exterior Painting','flooring':'Flooring &amp; Tile Installation','stairwells':'Stair &amp; Railing Repair','doors':'Door Repair &amp; Installation','decks':'Deck Repair &amp; Sheds','fences':'Fence &amp; Gate Repair','pool-chemical-service':'Pool Services','concrete':'Concrete Repair','countertops':'Countertop Installation','epoxy-floors':'Epoxy Garage Floors','epoxy-tables':'Custom Epoxy Tables','senior-home-repair':'Senior Home Repair','wallpaper':'Wallpaper Hanging &amp; Removal','building-maintenance':'Building Maintenance'}
TOWN={'humble-tx':'Humble, TX','atascocita-tx':'Atascocita, TX','kingwood-tx':'Kingwood, TX','spring-tx':'Spring, TX','northeast-houston':'Northeast Houston','the-woodlands-tx':'The Woodlands, TX'}
AREA={'humble-tx':'area-humble','atascocita-tx':'area-atascocita','kingwood-tx':'area-kingwood','spring-tx':'area-spring','northeast-houston':'area-northeast-houston','the-woodlands-tx':'area-the-woodlands'}
REL={'restoration':['drywall','rot-repair','painting','flooring'],'rot-repair':['soffits-fascia','doors','decks','painting'],'soffits-fascia':['rot-repair','painting','restoration'],'bathrooms':['flooring','cabinets','countertops','senior-home-repair'],'kitchens':['cabinets','countertops','flooring','painting'],'cabinets':['kitchens','bathrooms','countertops'],'drywall':['painting','restoration','wallpaper'],'painting':['drywall','wallpaper','rot-repair'],'flooring':['bathrooms','stairwells','restoration'],'stairwells':['senior-home-repair','flooring','decks'],'doors':['rot-repair','painting','senior-home-repair'],'decks':['fences','rot-repair','concrete'],'fences':['decks','rot-repair','concrete'],'pool-chemical-service':['decks','concrete','fences'],'concrete':['epoxy-floors','decks','fences'],'countertops':['kitchens','bathrooms','cabinets'],'epoxy-floors':['concrete','flooring','painting'],'epoxy-tables':['cabinets','countertops','epoxy-floors'],'senior-home-repair':['bathrooms','stairwells','doors'],'wallpaper':['drywall','painting','building-maintenance'],'building-maintenance':['painting','doors','drywall']}
# post -> services it supports (first one is the main service)
POSTS={'blog-after-the-storm-walk-around':['restoration','soffits-fascia','fences'],'blog-bathroom-update-without-full-remodel':['bathrooms','countertops','cabinets'],'blog-do-it-right-the-first-time':['building-maintenance','kitchens'],'blog-garage-into-usable-space':['epoxy-floors','cabinets','concrete'],'blog-getting-a-home-ready-to-sell':['painting','doors','flooring','kitchens','wallpaper'],'blog-houston-humidity-home-checklist':['rot-repair','drywall','soffits-fascia','decks'],'blog-photos-for-a-faster-estimate':['drywall','flooring','doors','painting','countertops'],'blog-safer-home-for-aging-parents':['senior-home-repair','stairwells','bathrooms'],'blog-soft-wood-around-door-frame':['rot-repair','doors','decks'],'blog-veteran-owned-handyman-humble':['building-maintenance','epoxy-tables','fences','concrete'],'blog-water-and-storm-damage-restoration':['restoration','drywall','flooring'],'blog-cloudy-pool-water-fix-humble':['pool-chemical-service'],'blog-green-pool-cleanup-humble-tx':['pool-chemical-service'],'blog-how-to-balance-pool-chemicals-humble':['pool-chemical-service'],'blog-how-to-shock-a-pool-humble-tx':['pool-chemical-service'],'blog-pool-cleaning-service-humble-tx':['pool-chemical-service']}
PT={'blog-after-the-storm-walk-around':'Storm Damage Repair in Humble, TX: What to Check First','blog-bathroom-update-without-full-remodel':'Bathroom Remodel in Humble, TX Without a Full Tear-Out','blog-do-it-right-the-first-time':'Handyman in Humble, TX: Do It Right the First Time','blog-garage-into-usable-space':'Turn a Cluttered Garage into Usable Space in Humble, TX','blog-getting-a-home-ready-to-sell':'Home Repairs to Do Before You Sell in Humble, TX','blog-houston-humidity-home-checklist':'Houston Humidity: Wood Rot, Drywall and Soffit Checklist','blog-photos-for-a-faster-estimate':'Get a Faster Handyman Estimate: Send the Right Photos','blog-safer-home-for-aging-parents':'Senior Home Repair in Humble, TX: Small Safety Changes','blog-soft-wood-around-door-frame':'Wood Rot Repair in Humble, TX: Soft Wood at Your Door','blog-veteran-owned-handyman-humble':'Veteran-Owned Handyman in Humble, Kingwood &amp; Atascocita','blog-water-and-storm-damage-restoration':'Water Damage Repair in Humble, TX: How We Rebuild','blog-cloudy-pool-water-fix-humble':'Cloudy Pool Water? Causes and Fixes in Humble, TX','blog-green-pool-cleanup-humble-tx':'Green Pool Cleanup in Humble, TX: How It Works','blog-how-to-balance-pool-chemicals-humble':'How to Balance Pool Chemicals: A Humble, TX Guide','blog-how-to-shock-a-pool-humble-tx':'How to Shock a Pool and When Your Pool Needs It','blog-pool-cleaning-service-humble-tx':'Pool Cleaning Service in Humble, TX: Weekly Care'}
BR=' | Hand 2 Hand Handyman'
OTHER={'home-care-plan':'Home Care Plan in Humble, TX: From $549 a Year'}
A,B='<!--hub-->','<!--/hub-->'
rd=lambda p:open(p,encoding='utf8').read()
def wr(p,s): open(p,'w',encoding='utf8').write(s)
def ttl(h,t):
    h=re.sub(r'<title>.*?</title>',lambda m:'<title>'+t+'</title>',h,count=1,flags=re.S)
    return re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+t,h,count=1)
def desc(h,d):
    h=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+d,h,count=1)
    return re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m.group(1)+d,h,count=1)
def crumbs(items):
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n.replace('&amp;','&'),"item":SITE+u} for i,(n,u) in enumerate(items)]})+'</script>'
def L(u,t): return f'<a href="{u}">{t}</a>'
def fit(t): return t+BR if len(re.sub('&amp;','&',t+BR))<=65 else t
def h1(p): 
    m=re.search(r'<h1[^>]*>(.*?)</h1>',rd(p+'.html'),re.S); return re.sub('<.*?>','',m.group(1))
posts=[p[:-5] for p in glob.glob('blog-*.html')]
# posts added later by the weekly run: attach them to the first service page they link to in the article
for p in posts:
    if p not in POSTS:
        s=re.search(r'<section class="art">(.*?)</section>',rd(p+'.html'),re.S)
        POSTS[p]=[x for x in dict.fromkeys(re.findall(r'href="([a-z-]+?)(?:\.html)?"',s.group(1) if s else '')) if x in N][:3] or ['building-maintenance']
def postlinks(s): return [(p,h1(p)) for p in POSTS if p in posts and s in POSTS[p]][:4]
def block(title,links,intro=''): return f'{A}<section><h2>{title}</h2>{intro}<div class="links2">'+''.join(links)+f'</div></section>{B}'
exec(rd(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hub_page.py')))
make_hub()
for f in sorted(glob.glob('*.html')):
    p=f[:-5]; h=rd(f)
    h=re.sub(re.escape(A)+'.*?'+re.escape(B),'',h,flags=re.S)
    svc=town=None
    if p in N: svc=p
    else:
        for t in TOWN:
            if p.endswith('-'+t) and p[:-len(t)-1] in N: svc,town=p[:-len(t)-1],t
    if svc:
        if town:
            h=ttl(h,fit(f'{N[svc]} in {TOWN[town]}'))
            twin=lambda s:(s+'-'+town) if os.path.exists(f'{s}-{town}.html') else s
            ls=[L(svc,'All about '+N[svc].lower().replace('&amp;','&amp;')),L(HUB,'Home repair in Humble: every service')]
            ls+=[L(twin(r),f'{N[r]}') for r in REL[svc][:3]]+[L(AREA[town],'Our work in '+TOWN[town].replace(', TX',''))]
            ls+=[L(a,b) for a,b in postlinks(svc)[:1]]
            c=crumbs([('Home',''),('Home Repair in Humble, TX',HUB),(N[svc],svc),(TOWN[town],p)])
        else:
            t=f'{N[svc]} | Humble, Kingwood &amp; Atascocita'
            h=ttl(h,t if len(t.replace('&amp;','&'))<=68 else f'{N[svc]} in the Humble, TX Area')
            d=re.search(r'<meta name="description" content="([^"]*)',h).group(1)
            d=re.sub(r'^.*? from Hand 2 Hand Handyman\. ','',d)
            d=re.sub(r' Serving Humble, Kingwood, Atascocita.*$','',d)
            h=desc(h,d+' Serving Humble, Kingwood, Atascocita, Spring and Northeast Houston.')
            ls=[L(HUB,'Home repair in Humble: every service')]+[L(r,N[r]) for r in REL[svc]]+[L(a,b) for a,b in postlinks(svc)]
            c=crumbs([('Home',''),('Home Repair in Humble, TX',HUB),(N[svc],p)])
        b=block('Related home repairs and tips',ls)
        i=h.index('</main>'); k=h.rfind('</div>',0,i)
        j=h.rfind('<section><h2>More on the guide</h2>',0,i)
        h=h[:j]+b+h[j:] if j>0 else h[:k]+b+h[k:]
        h=h.replace('</head>',A+c+B+'</head>',1)
    elif p in posts:
        if p in PT: h=ttl(h,PT[p])
        ss=POSTS[p]
        ls=[L(ss[0],N[ss[0]]+' service')]+[L(s,N[s]) for s in ss[1:]]+[L(HUB,'Home repair in Humble: every service'),L('area-humble','Humble'),L('area-kingwood','Kingwood'),L('area-atascocita','Atascocita')]
        sib=[q for q in POSTS if q!=p and q in posts and set(POSTS[q])&set(ss)][:3]
        ls+=[L(q,h1(q)) for q in sib]
        b=block('Need this done at your house?',ls,'<p>Call 281-827-8048 or pick a service to see how we do it.</p>')
        i=h.index('</section>',h.index('class="art"'))+10
        h=h[:i]+b+h[i:]
    elif re.match('area-',p):
        i=h.index('</main>'); k=h.rfind('</div>',0,i)
        h=h[:k]+block('Start with the full list',[L(HUB,'Home repair in Humble: every service'),L('rot-repair',N['rot-repair']),L('drywall',N['drywall']),L('restoration',N['restoration'])])+h[k:]
        nm=re.search(r'<title>.*? in (.*?)(?: \||<)',h).group(1)
        h=ttl(h,fit(f'Handyman in {nm}'))
    if p in OTHER: h=ttl(h,OTHER[p])
    if f'href="{HUB}"><b>' not in h:
        h=re.sub(r'(<a href="services(?:\.html)?"><b>The full channel guide</b></a>)',lambda m:m.group(1)+f'<a href="{HUB}"><b>Home repair in Humble</b></a>',h)
    # clean addresses, so Google sees one version of each page
    def cl(m):
        u=m.group(2)
        return m.group(1)+('/' if u=='index' else u)+m.group(3)
    h=re.sub(r'(<a\b[^>]*?href=")(?:https://(?:www\.)?hand2handhandyman\.com/|/)?([a-z0-9-]+)\.html(["#?])',cl,h)
    wr(f,h)
j=rd('assets/wall.js'); j2=re.sub(r'href="([a-z-]+)\.html',r'href="\1',j)
if j2!=j:
    wr('assets/wall.js',j2)
    for f in glob.glob('*.html'): wr(f,rd(f).replace('assets/wall.js?v=3','assets/wall.js?v=4'))
s=rd('sitemap.xml')
if HUB not in s: wr('sitemap.xml',s.replace('</urlset>',f'<url><loc>{SITE}{HUB}</loc><lastmod>2026-12-22</lastmod><priority>0.9</priority></url>\n</urlset>'))
l=rd('llms.txt')
if HUB not in l: l=l.replace('- [All services]',f'- [Home Repair in Humble, TX]({SITE}{HUB}): the main page for every repair service\n- [All services]')
l=l.replace('Monday to Friday 6 am to 6 pm, Saturday 7 am to 5 pm','Monday to Friday 8 am to 5 pm, Saturday 9 am to 3 pm, closed Sunday').replace('free written itemized estimates','written itemized estimates')
wr('llms.txt',l)
