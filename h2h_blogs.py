import re,html,os
rd=lambda f:open(f,encoding='utf8').read()
def wr(f,s): open(f,'w',encoding='utf8').write(s)
S='https://hand2handhandyman.com/'
C='call <a href="tel:+12818278048">281-827-8048</a> or <a href="book-online">send us photos</a>'
def img(f,alt,cap): return f'<figure style="margin:18px 0"><img loading="lazy" src="images/{f}" alt="{alt}" style="width:100%;max-height:520px;object-fit:cover;border-radius:6px"/><figcaption style="font-size:15px;color:#5E6873;margin-top:6px">{cap}</figcaption></figure>'
P=[
dict(slug='blog-building-maintenance-checklist-humble-tx',tag='BUILDING CARE',title='Building Maintenance Checklist for Humble, TX Owners',h='Building Maintenance Checklist: What to Look At and When',
 d='A building maintenance checklist for offices, stores and rentals around Humble, TX: what to check each month, each season and once a year.',
 pics=['h2h-zios-rotted-window-sill.jpg','h2h-gym-bollard-painting.jpg','h2h-office-repairs-14.jpg'],
 body=f'''<p>Most expensive repairs on a building started out small. A gap in the caulk, a door that drags, a brown spot on a ceiling tile. This building maintenance checklist is for owners and managers of offices, stores, churches and rentals around Humble. Print it, walk the property, and write down what you find.</p>
<h2>Every month: 20 minutes inside</h2><ul class="ticks"><li>Open and close every outside door. It should latch without a push</li><li>Look up. A stained ceiling tile means water is getting in somewhere</li><li>Check under each sink for drips and soft cabinet floors</li><li>Shake the handrails and grab bars</li><li>Look for trip hazards: lifted carpet, loose tile, worn stair edges</li></ul>
{img('h2h-office-repairs-14.jpg','Water-stained ceiling tile and an open ceiling in an office, Hand 2 Hand Handyman job photo','A stained tile from one of our office jobs. Changing the tile is easy. Find out what is dripping on it first.')}
<h2>Every season: walk the outside</h2><ul class="ticks"><li>Press on window sills, door frames and trim. Soft wood is rot</li><li>Look for cracked caulk around windows and doors</li><li>Check gutters and the boards along the roofline after big storms</li><li>Look at fences, gates and railings for loose posts</li><li>Clear leaves and dirt away from sills and siding so they can dry</li></ul>
{img('h2h-zios-rotted-window-sill.jpg','Rotted window sill on a commercial building, Hand 2 Hand Handyman job photo','This sill sat under wet leaves until the wood gave out. Our <a href="rot-repair">wood rot repair</a> starts by cutting back to solid wood.')}
<h2>Once a year: plan the bigger items</h2><ul class="ticks"><li>Touch up or repaint high-traffic walls and trim</li><li>Repaint parking lot bollards and curbs</li><li>Go through door closers, locks and hinges</li><li>Set next year's repair budget from this year's list</li></ul>
{img('h2h-gym-bollard-painting.jpg','Repainting decorative bollards outside a gym, Hand 2 Hand Handyman job photo','Bollards being repainted outside a gym. Customers see the parking lot before they see anything else.')}
<h2>What to fix first</h2><p>Put the list in this order: anything letting water in, anything a person could trip on or fall from, doors that will not lock, then everything that is only about looks. You do not have to do it all at once.</p>
<h2>Send us the list</h2><p>We handle <a href="building-maintenance">building maintenance in Humble</a>, Kingwood, Atascocita, Spring and Northeast Houston. Each item gets its own written price, so you can approve what matters now and hold the rest. To get started, {C}.</p>'''),
dict(slug='blog-restaurant-repair-humble-tx',tag='RESTAURANT REPAIR',title='Restaurant Repair in Humble, TX: Walls, Doors and Rot',h='Restaurant Repair: The Damage We See Most, and How We Fix It',
 d='Restaurant repair from Hand 2 Hand Handyman in Humble, TX. Photos from our own jobs: wet walls, rotted door frames and window sills, and finished repairs.',
 pics=['h2h-restaurant-faux-19.jpg','h2h-restaurant-faux-23.jpg','h2h-zios-crew-rotted-wall-under-sink.jpg'],
 body=f'''<p>A restaurant is hard on a building. Floors get mopped every night, sinks run all day, and the back door never stops moving. We have done repairs inside working restaurants, and the same problems come up again and again. Every photo here is from our own jobs.</p>
<h2>Wet walls behind the sinks</h2><p>Splashing and slow leaks soak into the wall where nobody looks. By the time it shows, the framing can be wet too. We open the wall, take out what is ruined, let it dry, and rebuild it. If a pipe is still leaking, that has to be fixed first or the new wall will go the same way.</p>
{img('h2h-zios-crew-rotted-wall-under-sink.jpg','Crew member clearing out a rotted restaurant wall under a sink, Hand 2 Hand Handyman job photo','Clearing out a rotted wall under a restaurant sink.')}
<h2>Corners and door frames at floor level</h2><p>Mop water sits at the bottom of the wall, and carts hit the corners. The plaster crumbles and the bottom of the door frame goes soft. We cut out the bad part, patch it solid, and then match the finish around it.</p>
{img('h2h-restaurant-faux-23.jpg','Patched restaurant wall and door corner before the finish coat, Hand 2 Hand Handyman job photo','The gray area is the patch, before we matched the painted finish.')}
<h2>Matching the look of the dining room</h2><p>A white patch on a decorated wall looks worse than the damage did. On this job the walls had an aged-plaster finish, so we built the color back up by hand until the repairs blended in.</p>
{img('h2h-restaurant-faux-19.jpg','Finished restaurant dining room wall with arches, Hand 2 Hand Handyman job photo','The finished dining room wall.')}
<h2>Rotted window sills and thresholds outside</h2><p>Storefront windows collect water and leaves at the sill. Press on the wood with a thumb. If it gives, call before it spreads into the framing. See how we handle <a href="rot-repair">wood rot repair</a>.</p>
<h2>How to get ready for the repair</h2><ul class="ticks"><li>Take a photo from a few steps back and one close up</li><li>Tell us your slowest day and your closing time</li><li>Note anything that leaks, and when it leaks</li><li>Put all the repairs on one list so we can price them together</li></ul>
<h2>Need restaurant repairs?</h2><p>We work on restaurants, stores and offices in Humble, Kingwood, Atascocita, Spring and Northeast Houston. See our <a href="building-maintenance">building maintenance</a> page, {C}.</p>'''),
dict(slug='blog-office-repair-humble-tx',tag='OFFICE REPAIR',title='Office Repair in Humble, TX: Walls, Doors and Ceilings',h='Office Repair: Walls, Doors and Ceilings Without Shutting Down',
 d='Office repair in Humble, TX: open walls, stained ceiling tiles, worn doors and scuffed paint. How to plan the work around your staff and what to send for a price.',
 pics=['h2h-office-repairs-13.jpg','h2h-office-repairs-08.jpg','h2h-office-repairs-14.jpg'],
 body=f'''<p>Office repairs get put off because nobody wants dust and noise during the workday. So the hole behind the door stays, the stained tile stays, and clients see all of it. Here is how we look at an office and how to plan the work so people can keep working.</p>
<h2>Open and damaged walls</h2><p>In the office below, part of the wall had been opened down to the metal studs, with insulation showing next to an exit door. Offices often have metal framing and firmer wall details than a house, so the repair starts with what is behind the board. Then it is new <a href="drywall">drywall</a>, tape, sanding and paint.</p>
{img('h2h-office-repairs-13.jpg','Office wall opened to metal studs beside an exit door, Hand 2 Hand Handyman job photo','An office wall opened to the studs next to an exit door.')}
<h2>Ceiling tiles</h2><p>A tile with a brown ring is telling you about a leak. Swap the tile without finding the leak and you will be buying another one. Look above it on a rainy day and again when the air conditioner has been running, and tell us which one was wet.</p>
{img('h2h-office-repairs-14.jpg','Stained and missing ceiling tiles above network equipment, Hand 2 Hand Handyman job photo','Stained and missing tiles above network equipment. This one should not wait.')}
<h2>Doors that drag, slam or will not latch</h2><p>Check that every door closes and latches by itself. Exit doors matter most: keep them clear and make sure they open with one push. If an exit or fire-rated door is damaged, tell us before anyone changes parts on it, because those doors have rules about what can go on them.</p>
{img('h2h-office-repairs-08.jpg','Wall repair beside an office exit door, Hand 2 Hand Handyman job photo','The same exit door area from the other side of the room.')}
<h2>Planning around your staff</h2><ul class="ticks"><li>Group the repairs by room so each room is only closed once</li><li>Do dusty work, like sanding, when the room is empty</li><li>Cover computers and network equipment before we start</li><li>Pick paint colors early and keep the names on file for touch-ups</li></ul>
<h2>Get a price on your office repairs</h2><p>Send one list with a photo of each item. Larger commercial jobs start with a paid site visit, and that comes off your bill if you hire us. We cover Humble, Kingwood, Atascocita, Spring and Northeast Houston. See <a href="building-maintenance">building maintenance</a>, {C}.</p>''')]
T=rd('blog-do-it-right-the-first-time.html')
for p in P:
    f=p['slug']+'.html'; s=re.sub(r'<!--(hub|bm)-->.*?<!--/\1-->','',T,flags=re.S)
    old=re.search(r'"description" content="([^"]*)',s)[1]
    s=s.replace('blog-do-it-right-the-first-time"',p['slug']+'"')
    s=re.sub('<title>.*?</title>',f"<title>{p['title']}</title>",s); s=re.sub(r'(og:title" content=")[^"]*',lambda m:m[1]+p['title'],s)
    s=re.sub(r'<h1>.*?</h1>',f"<h1>{p['h']}</h1>",s); s=re.sub(r'"headline": ".*?", "description"',f'"headline": "{p["h"]}", "description"',s)
    s=s.replace(old,p['d']).replace('<small>HOW WE WORK</small>',f"<small>{p['tag']}</small>")
    s=re.sub(r'(og:image" content=")[^"]*',lambda m:m[1]+S+'images/'+p['pics'][0],s); s=re.sub(r'"image": "[^"]*"',f'"image": "{S}images/{p["pics"][0]}"',s); s=s.replace('"datePublished": "2026-12-21"','"datePublished": "2026-12-22"')
    s=re.sub(r'<div class="ms">.*?</div>','<div class="ms">'+''.join(f'<img src="images/{x}" alt="{p["h"]}, Hand 2 Hand Handyman job photo"'+(' loading="lazy"' if i else '')+'/>' for i,x in enumerate(p['pics']))+'</div>',s,count=1,flags=re.S)
    s=re.sub(r'<section class="art">.*?</section>',lambda m:'<section class="art">'+p['body']+'</section>',s,flags=re.S)
    s=re.sub(r'(<h2>More crew notes</h2><div class="rows">)',lambda m:m[1]+''.join(f'<a class="wt" href="{q["slug"]}"><em class="th" style="background-image:url(\'images/{q["pics"][0]}\')"></em><span>{q["tag"]}</span><b>{q["h"]}</b><i>→</i></a>' for q in P if q is not p),s)
    wr(f,s)
b=rd('blog.html')
for p in reversed(P):
    if p['slug'] not in b: b=b.replace('<h2>Every post</h2><div class="rows">',f'<h2>Every post</h2><div class="rows"><a class="wt" href="{p["slug"]}"><em class="th" style="background-image:url(\'images/{p["pics"][0]}\')"></em><span>{p["tag"]}</span><b>{p["h"]}</b><i>→</i></a>',1)
wr('blog.html',b)
m=rd('sitemap.xml')
for p in P:
    if p['slug'] not in m: m=m.replace('</urlset>',f'<url><loc>{S}{p["slug"]}</loc><lastmod>2026-12-22</lastmod></url>\n</urlset>')
wr('sitemap.xml',m)
