import re,glob,json,sys,os
rd=lambda f:open(f,encoding='utf8').read()
def wr(f,s): open(f,'w',encoding='utf8').write(s)
T={'humble-tx':'Humble, TX','atascocita-tx':'Atascocita, TX','kingwood-tx':'Kingwood, TX','spring-tx':'Spring, TX','northeast-houston':'Northeast Houston'}
pro=os.path.exists('assets/svc.css')
Q='Is building maintenance the same as facility maintenance?'
def ans(p): return (f'Mostly, yes. Facility maintenance, property maintenance and commercial maintenance are names for the same kind of work: keeping a building safe, working and looking good. We handle the repair side of it in {p}. Heating and air, elevators and fire systems go to licensed specialists.' if pro else f'People use both names, along with commercial maintenance and property maintenance. For us it means the repairs that keep a building in {p} open and looking right: walls, doors, floors, trim and restrooms. Heating and air, elevators and fire systems need a licensed specialist.')
for f in glob.glob('building-maintenance*.html'):
    s=rd(f); k=f[21:-5]; p=T.get(k,'Houston, TX' if pro else 'the Humble area')
    if pro:
        t=f'Facility Maintenance &amp; Commercial Handyman, {p}' if k else 'Building &amp; Facility Maintenance Services in Houston, TX'
        d=f'Facility maintenance services in {p} from Pro Handyman Shop: work orders, make-readies, punch lists and commercial handyman repairs for property managers and businesses.'
        s=re.sub(r'(<span class="kw-k">).*?(</span>)',lambda m:m[1]+(f'Facility Maintenance &amp; Commercial Handyman in {p}' if k else 'Building &amp; Facility Maintenance in Houston, TX')+m[2],s,count=1,flags=re.S)
    else:
        t=f'Commercial Maintenance in {p} | Hand 2 Hand Handyman' if k else 'Commercial Property Maintenance | Humble &amp; Kingwood, TX'
        d=f'Commercial property maintenance in {p} from a veteran-owned crew: repair lists, unit turns, doors, drywall, paint and wood rot for offices, stores and rentals.'
        s=re.sub(r'<h1>.*?</h1>',f"<h1>{'Commercial and Building Maintenance' + (' in '+p if k else '')}</h1>",s,count=1)
        s=re.sub(r'(<h2>Your building, kept up\.</h2><p>)(?!Call it)',lambda m:m[1]+'Call it building maintenance, facility maintenance or a commercial handyman. ',s,count=1)
    s=re.sub('<title>.*?</title>',f'<title>{t}</title>',s,flags=re.S); s=re.sub(r'(og:title" content=")[^"]*',lambda m:m[1]+t,s)
    for a in ('name="description"','property="og:description"'): s=re.sub(f'(<meta {a} content=")[^"]*',lambda m:m[1]+d,s)
    if Q not in s:
        s=re.sub(r'<details><summary>',lambda m:f'<details><summary>{Q}</summary><p>{ans(p)}</p></details>'+m[0],s,count=1)
        s=re.sub(r'("@type": "FAQPage", "mainEntity": \[)',lambda m:m[1]+json.dumps({"@type":"Question","name":Q,"acceptedAnswer":{"@type":"Answer","text":ans(p)}})+', ',s,count=1)
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S): json.loads(b)
    print(f,len(t.replace('&amp;','&')),t,len(d),Q in s)
    wr(f,s)
# wording in the ads and menus sitewide
for f in glob.glob('*.html'):
    s=o=rd(f)
    if pro: s=s.replace('<b>Building maintenance</b> across the Houston area for','<b>Building and facility maintenance</b> across Houston for').replace('Make-readies, work orders and punch lists, with a written estimate first.','Facility maintenance, make-readies, work orders and punch lists, with a written estimate first.')
    else: s=s.replace('🏢 Building maintenance · offices, stores and rentals','🏢 Building &amp; facility maintenance · offices, stores, rentals').replace('<small>Building maintenance · Offices, stores, restaurants</small>','<small>Commercial property maintenance · Offices, stores, restaurants</small>')
    if s!=o: wr(f,s)
