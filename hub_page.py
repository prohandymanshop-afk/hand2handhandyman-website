def make_hub():
    h=rd('services.html')
    h=re.sub(re.escape(A)+'.*?'+re.escape(B),'',h,flags=re.S)
    h=ttl(h,'Home Repair in Humble, TX | Hand 2 Hand Handyman')
    h=desc(h,'Home repair in Humble, TX from one veteran-owned crew: drywall, wood rot, doors, bathrooms, decks, water damage and more. Bonded and insured.')
    h=h.replace(f'{SITE}services"',f'{SITE}{HUB}"')
    h=re.sub(r'<div class="cap">.*?</div>','<div class="cap"><small>Home repair · Humble, TX</small><h1>Home Repair in Humble, TX</h1><p>One veteran-owned crew for every repair on your list.</p></div>',h,count=1,flags=re.S)
    G=[
     ('Water damage and wood rot',"Small leaks turn into big repairs in our climate. We find where the water came from, take out what it ruined and rebuild it, so you are not patching the same spot next year.",[
      ('restoration','Wet ceilings, walls and floors opened, dried and put back together after a leak or a storm.'),
      ('rot-repair','Soft door frames, sills, trim and siding cut back to solid wood and rebuilt.'),
      ('soffits-fascia','Rotted roofline boards replaced and sealed, which also keeps animals out of the attic.')]),
     ('Walls, doors and floors',"These are the repairs you look at every day. A crew that handles the drywall and the paint together means one visit to plan, not two companies to line up.",[
      ('drywall','Holes, cracks and water spots patched with the texture matched to the wall around it.'),
      ('painting','Walls patched and prepped first, then two full coats with straight trim lines.'),
      ('doors','Doors that stick, sag or let in air, plus new interior and entry doors hung.'),
      ('flooring','Tile, plank and laminate set on a base that has been leveled and repaired.'),
      ('stairwells','Loose treads and shaky railings made solid again.'),
      ('wallpaper','Old paper stripped and walls smoothed, or new paper hung with the seams lined up.')]),
     ('Kitchens and bathrooms',"Start with the budget and the problem you want solved. Sometimes that is a full remodel, and sometimes it is a new vanity and a shower that stops leaking.",[
      ('bathrooms','Showers, tubs, vanities and tile, with leaks and soft subfloors fixed first.'),
      ('kitchens','Cabinets, backsplash, tops and lighting designed around what you want to spend.'),
      ('cabinets','Cabinets, vanities and shelves measured and built in our own shop.'),
      ('countertops','Granite, quartz and laminate tops, with the sink and backsplash set to match.')]),
     ('Outside the house',"Sun, rain and shifting soil are hard on anything built outdoors around Humble.",[
      ('decks','Rotted boards, loose railings and wobbly steps repaired, and new decks and sheds built.'),
      ('fences','Leaning sections straightened, posts and pickets replaced, gates rehung.'),
      ('concrete','Walkways, patios and slabs poured or repaired.'),
      ('epoxy-floors','Garage and shop floors coated so oil and stains wipe up.'),
      ('pool-chemical-service','Home pools tested, balanced and kept clear.')]),
     ('Seniors, businesses and custom work',"",[
      ('senior-home-repair','Grab bars, railings and safer showers. Seniors save 10%.'),
      ('building-maintenance','Repairs, paint and make-ready work for shops, offices and rentals.'),
      ('epoxy-tables','One-of-a-kind tables made in our shop.')])]
    G=[g for g in G]
    b='<section><span class="eyebrow">Every service, one crew</span><h2>What needs fixing at your house?</h2><p>Most homes do not have one problem. They have a list: a door that sticks, a stain on the ceiling, a railing that moves when you lean on it. Hand 2 Hand Handyman handles the whole list with one crew, from our office on Will Clayton Parkway in Humble.</p><p>Find your repair below. Each page shows our job photos, what the work includes and answers to common questions.</p></section>'
    for t,intro,items in G:
        b+=f'<section><h2>{t}</h2>'+(f'<p>{intro}</p>' if intro else '')+'<div class="guide"><div class="gr" style="display:block"><div class="gc">'+''.join(f'<a href="{u}">{N[u]}<small>{d}</small></a>' for u,d in items)+'</div></div></div></section>'
    b+='<section><h2>Which repair comes first?</h2><p>If you cannot do everything at once, this order usually saves the most money:</p><ul class="ticks"><li>Anything letting water in: roofline, windows, doors, plumbing leaks</li><li>Anything someone could trip on or fall from</li><li>Soft or rotted wood, before it spreads</li><li>Doors and locks that do not close right</li><li>Drywall, then paint, then floors</li><li>The upgrades you have been wanting</li></ul><p class="note">Not sure what you are looking at? <a href="book-online">Send a photo or short video</a> and we will tell you what we see.</p></section>'
    b+='<section><h2>How a job goes</h2><div class="flow"><div><b>1 · Photos or a call</b>A few phone pictures and a line about the problem.</div><div><b>2 · Written price</b>Line by line, before any work starts.</div><div><b>3 · The work</b>We check with you before fixing anything unexpected.</div><div><b>4 · Walk-through</b>We clean up and walk the job with you.</div></div></section>'
    b+='<section><h2>Where we work</h2><p>There is no trip fee within 30 miles of our Humble office. Past 30 miles, a $125 trip fee is listed on your estimate.</p><div class="links2">'+''.join(L(u,t) for u,t in [('area-humble','Humble'),('area-atascocita','Atascocita'),('area-kingwood','Kingwood'),('area-spring','Spring'),('area-the-woodlands','The Woodlands'),('area-northeast-houston','Northeast Houston'),('area-lake-houston','Lake Houston'),('area-crosby','Crosby'),('area-huffman','Huffman'),('area-summerwood','Summerwood'),('area-fall-creek','Fall Creek'),('area-aldine','Aldine')])+'</div></section>'
    ps=[p for p in POSTS if p in posts and 'pool' not in p]+[p for p in POSTS if p in posts and 'pool' in p]
    b+='<section><h2>Repair advice from the crew</h2><div class="links2">'+''.join(L(p,h1(p)) for p in ps)+'</div></section>'
    q=[('Do you take small jobs?','Yes. One door, one patch or one railing is fine. If you have several small things, put them on one list and we price them together.'),
       ('Are you bonded and insured?','Yes, both. Our labor is also guaranteed for one year.'),
       ('Do you offer discounts?','Seniors save 10%. Military save 10%. Police and first responders save 5%. Mention it when you call.'),
       ('When are you open?','Monday to Friday 8 AM to 5 PM and Saturday 9 AM to 3 PM. We are closed Sunday.')]
    b+='<section><h2>Questions</h2><div class="qa">'+''.join(f'<details><summary>{x}</summary><p>{y}</p></details>' for x,y in q)+'</div></section>'
    i=h.index('<section><h2>The channel guide</h2>'); j=h.index('<section class="break',i)
    h=h[:i]+b+h[j:]
    c=crumbs([('Home',''),('Home Repair in Humble, TX',HUB)])
    h=h.replace('</head>',A+c+B+'</head>',1)
    wr(HUB+'.html',h)
