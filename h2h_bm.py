import re,glob
rd=lambda f:open(f,encoding='utf8').read()
def wr(f,s): open(f,'w',encoding='utf8').write(s)
A,B='<!--bm-->','<!--/bm-->'
INFO='<div class="fine">Veteran-Owned · Bonded · Insured · Do it right the first time.</div><div class="adinfo"><b>Hand 2 Hand Handyman</b> · 8455 Will Clayton Pkwy, Humble, TX 77338<br><a href="tel:+12818278048">281-827-8048</a> · <a href="mailto:hand2handhandyman@gmail.com">hand2handhandyman@gmail.com</a> · <a href="https://hand2handhandyman.com">hand2handhandyman.com</a><br>Bonded &amp; insured · 1-year labor guarantee</div>'
def ad(cls,img,alt,small,h,p,li):
    return f'{A}<section class="break side{cls} bmad" style="background-image:url(\'images/{img}\')"><img loading="lazy" decoding="async" class="brimg" src="images/{img}" alt="{alt}"/><div class="adribbon"><img loading="lazy" decoding="async" src="images/logo.png" alt="Hand 2 Hand Handyman logo"/><span>BUILDING MAINTENANCE · VETERAN-OWNED · CALL 281-827-8048</span></div><div class="tx"><small>{small}</small><h2>{h}</h2><p>{p}</p><ul>'+''.join(f'<li>{x}</li>' for x in li)+f'</ul><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn y" href="tel:+12818278048">Call now · 281-827-8048</a><a class="btn w" href="building-maintenance">See building maintenance →</a></div>{INFO}</div></section>{B}'
ADS=[ad(' yel','h2h-restaurant-faux-19.jpg','Finished restaurant wall, Hand 2 Hand Handyman job photo','Building maintenance · Offices, stores, restaurants','One crew for your whole building.','Send us the repair list. We price it line by line, do the work and walk it with you.',['Drywall and paint','Doors and locks','Restrooms','Wood rot']),
 ad('','h2h-zios-rotted-window-sill.jpg','Rotted window sill on a restaurant, Hand 2 Hand Handyman job photo','Building maintenance · Storefronts and restaurants','Rot at your business? We rebuild it.','Soft door frames, window sills and trim make a building look neglected. We cut out the bad wood and rebuild it.',['Door frames and thresholds','Window sills','Siding and trim']),
 ad(' yel','h2h-commercial-kitchen-red-cabinets.jpg','Commercial kitchen cabinets, Hand 2 Hand Handyman job photo','Building maintenance · Rentals and property managers','Empty unit? Get it ready to rent.','Walls patched and painted, doors fixed, floors and fixtures repaired. One call instead of five.',['Make-ready repairs','Punch lists','Work orders'])]
BAR=f'{A}<a class="planbar bmbar" href="building-maintenance">🏢 Building maintenance · offices, stores and rentals <i>See how →</i></a>{B}'
SEC=f'''{A}<section><span class="eyebrow">Who we work for</span><h2>If you look after a building, call us.</h2><div class="why"><div><b>Property managers</b><span>Send the open work orders in one list. Each one comes back with its own written price.</span></div><div><b>Landlords</b><span>We fix what the last tenant left, from holes in the walls to doors that will not lock.</span></div><div><b>Offices and stores</b><span>Scuffed walls, sticking doors, loose fixtures and worn floors put right for your customers and staff.</span></div><div><b>Restaurants</b><span>We have repaired walls, rotted door frames and window sills, and commercial kitchens.</span></div><div><b>HOAs and churches</b><span>Shared rooms, railings, fences and entry doors kept safe and looking good.</span></div><div><b>Maintenance companies</b><span>Overloaded? Hand us the repairs you cannot get to.</span></div></div></section><section><span class="eyebrow">Getting started</span><h2>Send us your repair list.</h2><div class="flow"><div><b>1 · Send the list</b>Call, email it, or upload photos of each problem.</div><div><b>2 · Site visit</b>For larger properties we walk the building first. That visit is paid, and comes off your bill if you hire us.</div><div><b>3 · Price by item</b>Approve all of it, or start with what cannot wait.</div><div><b>4 · Done and checked</b>We finish the list and walk it with you.</div></div><div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:16px"><a class="btn g" href="tel:+12818278048">Call 281-827-8048</a><a class="btn l" href="mailto:hand2handhandyman@gmail.com?subject=Building%20maintenance%20repair%20list">Email your repair list</a></div></section>{B}'''
SKIP={'thanks.html','privacy.html','lp-estimate.html'}
n=0
for i,f in enumerate(sorted(glob.glob('*.html'))):
    s=re.sub(re.escape(A)+'.*?'+re.escape(B),'',rd(f),flags=re.S)
    s=s.replace('href="building-maintenance" class="dS-bm"','').replace('<a class="dS-bm" href="building-maintenance" style="font-weight:800;color:#0A3D91">🏢 Building Maintenance · offices, stores, rentals</a>','')
    bm=f.startswith('building-maintenance')
    s=re.sub(r'(<a class="dS-plan".*?</a>)',lambda m:m[1]+'<a class="dS-bm" href="building-maintenance" style="font-weight:800;color:#0A3D91">🏢 Building Maintenance · offices, stores, rentals</a>',s,count=1)
    if f not in SKIP:
        if not bm: s=re.sub(r'(<a class="planbar".*?</a>)',lambda m:m[1]+BAR,s,count=1,flags=re.S)
        x=ADS[i%3]
        if f=='index.html': s=s.replace('<section class="blk"><span class="eyebrow">Tonight’s lineup',ADS[0]+'<section class="blk"><span class="eyebrow">Tonight’s lineup',1)
        elif bm: s=s.replace('<section><h2>From the job site</h2>',SEC+'<section><h2>From the job site</h2>',1)
        elif '<div class="adwrap">' in s: s=s.replace('<div class="adwrap">',x+'<div class="adwrap">',1)
        else: s=s.replace('</main>','</main>'+x,1)
        n+=s.count('bmad"')+('Who we work for' in s)
        if s.count('bmad"')+('Who we work for' in s)!=1: print('CHECK',f)
        if not bm and 'bmbar' not in s: print('nobar',f)
    if '.bmbar{' not in s: s=s.replace('</head>','<style>.bmbar{background:linear-gradient(100deg,#0A3D91,#1668E3)!important;color:#fff!important}.bmbar i{background:#FFC72C!important;color:#0A3D91!important}@media(max-width:700px){.bmbar{font-size:14px!important;padding:7px 10px!important;gap:8px!important}}</style></head>',1)
    if bm:
        t={'building-maintenance.html':'Commercial Building Maintenance | Humble &amp; Kingwood, TX'}.get(f)
        if t: s=re.sub('<title>.*?</title>',f'<title>{t}</title>',s); s=re.sub(r'(og:title" content=")[^"]*',lambda m:m[1]+t,s)
    wr(f,s)
print('H2H pages',n)
