import re,json
rd=lambda f:open(f,encoding='utf8').read()
def wr(f,s): open(f,'w',encoding='utf8').write(s)
S='https://prohandymanshop.net/'
def H(t): return f'<h2 style="margin: 28px 0 10px; font-family: \'Bricolage Grotesque\', sans-serif; font-weight: 800; font-size: 26px; line-height: 1.2; color: #3A3B3D">{t}</h2>'
def G(*a): return ''.join(f'<p style="margin: 0 0 18px">{x}</p>' for x in a)
def U(*a): return '<ul style="margin: 0 0 18px; padding-left: 22px; display: flex; flex-direction: column; gap: 8px">'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def I(f,alt,cap): return f'<figure class="post-photo" style="margin: 6px 0 26px"><img src="images/{f}" alt="{alt}" loading="lazy" style="width: 100%; max-height: 520px; object-fit: cover; border-radius: 18px; display: block; border: 1px solid #E7E7E2"><figcaption style="margin-top: 8px; font-size: 14px; color: #5F6062">{cap}</figcaption></figure>'
A=lambda u,t:f'<a href="{u}" style="color: #A50F16; font-weight: 700">{t}</a>'
P=[
dict(slug='blog-commercial-handyman-houston-who-to-call',img='0943230627f968045f649cd0f0e9b47c.jpg',alt='New drywall going up in a commercial space near a drinking fountain',title='Commercial Handyman in Houston, TX: Who to Call for What',h='Commercial Handyman or Contractor? Who to Call for What',
 d='When a commercial handyman is the right call for your Houston building, when you need a licensed trade, and what to have ready before you call.',
 body=G("Something breaks at your building and the first question is who to call. Call a big contractor about one bad door and you may wait weeks for a call back. Call the wrong person about a breaker panel and you have a bigger problem. Here is how we would sort it.")
 +H('Call a commercial handyman for')+U('<b>Walls and ceilings:</b> holes, dents, water spots, ceiling tiles and paint','<b>Doors:</b> sticking, sagging, worn closers, hinges, locks and weather-stripping','<b>Floors:</b> loose tile, worn thresholds, torn transitions','<b>Restrooms:</b> partitions, dispensers, grab bars and hardware','<b>Punch lists:</b> the last twenty small things that hold up a move-in')
 +I('0943230627f968045f649cd0f0e9b47c.jpg','New drywall going up in a commercial space near a drinking fountain','New drywall in a commercial space, one of our jobs.')
 +H('Call a licensed trade for')+G("Electrical panels, gas lines, main plumbing and air conditioning belong to licensed trades. So does anything that needs a permit in their name. A good handyman will tell you that right away. We can still open the wall for them and close it back up when they finish.")
 +H('Call a general contractor for')+G("Moving walls that hold up the building, adding square footage, or a full build-out with plans and several trades. If you already have a contractor, we take on their warranty calls and punch lists too.")
 +I('b0b7ed73d38079c524570718a1881a59.jpg','Drywall seams taped and coated in a commercial space','Seams taped and coated. Two more steps before paint.')
 +H('Have this ready before you call')+U('A photo of each problem, one from a few steps back and one close up','The address, plus gate codes or who has the key','Hours when we can work and make noise','Who approves the price','Any insurance paperwork your building needs from us')
 +H('One call for the whole list')+G(f"Big or small, put it on one list and send it over. We are bonded and insured, we price each item in writing, and our labor is guaranteed for a year. See {A('building-maintenance.html','building maintenance across Houston')}, or our {A('drywall.html','drywall')} and {A('doors.html','door repair')} pages.")),
dict(slug='blog-apartment-turnover-checklist',img='22003f4a8388575c3c2d7892697936a5.jpg',alt='Empty living room covered and prepped for paint',title='Apartment Turnover Checklist: Make-Ready Room by Room',h='Apartment Turnover Checklist: A Make-Ready, Room by Room',
 d='A room-by-room apartment turnover checklist for Houston landlords and property managers, in the order that keeps a make-ready moving.',
 body=G("An empty unit earns nothing. The fastest make-readies are not rushed. They are done in the right order, so nobody paints a wall that still has a hole in it or walks across a floor that was just cleaned. Use this apartment turnover checklist on your next one.")
 +H('First, walk it with your phone')+G("Take a photo of everything that is broken before anyone touches it. You need the pictures for the deposit, and we can price from them.")
 +H('Whole unit')+U('Change or rekey the locks','Test every smoke and CO detector','Open and close every door and window','Try every light, switch and outlet','Look for water stains on ceilings and around windows')
 +I('22003f4a8388575c3c2d7892697936a5.jpg','Empty living room covered and prepped for paint','Everything covered and prepped before the paint comes out.')
 +H('Kitchen')+U('Tighten cabinet hinges and handles','Run the sink and look underneath with a flashlight','Pull out the stove and refrigerator and clean behind them','Fix loose or chipped counter edges and caulk')
 +I('j-whole-house-paint-refresh-02.jpg','Checking the drain pipes under a sink during a make-ready','Look under every sink. A dry cabinet floor is what you want to see.')
 +H('Bathrooms')+U('Re-caulk the tub and shower','Check the toilet for rocking and leaks at the base','Tighten towel bars and grab bars','Make sure the fan runs')
 +H('Walls, doors and floors')+U('Patch holes and let them dry fully','Match the texture before you paint','Rehang or replace doors that stick','Fix floors last, after paint')
 +I('j-whole-house-paint-refresh-13.jpg','Freshly painted wall and trim above finished floors','Paint first, floors last, and the trim stays clean.')
 +H('The order that saves days')+G("Leaks, then drywall, then paint, then fixtures and hardware, then floors, then cleaning. Every time that order gets mixed up, something is done twice.")
 +H('Got a unit coming empty?')+G(f"Send us the move-out photos and the date you need it back. We do make-readies for landlords and property managers as part of our {A('building-maintenance.html','building maintenance')} work, including {A('painting.html','painting')}, {A('drywall.html','drywall')} and {A('flooring.html','floors')}.")),
dict(slug='blog-commercial-door-repair-houston',img='door-install-drill.jpg',alt='Technician fastening hardware on a door frame with a drill',title='Commercial Door Repair in Houston: What Is Wrong and Why',h='Commercial Door Repair: What Your Door Is Trying to Tell You',
 d='Commercial door repair for Houston businesses: why doors slam, stick, sag or will not latch, what you can check yourself and when to call.',
 body=G("Your front door may open hundreds of times a day. When it starts to slam, stick or hang open, customers notice before you do. Most door problems come from a short list of causes. Here is how to read yours.")
 +H('It slams, or it never quite closes')+G("That is usually the closer, the arm at the top of the door. Many closers have small adjustment screws for speed. If you see oil on the closer or running down the door, the seal inside has failed and adjusting will not help. It needs to be replaced.")
 +I('door-install-drill.jpg','Technician fastening hardware on a door frame with a drill','Loose screws in the frame cause more trouble than people expect. <span style="color:#8A8B8D">Example photo</span>')
 +H('It drags or sticks')+G("Look at the gap along the top of the door. If it is wide on one side and tight on the other, the door is sagging. Tighten the hinge screws first. If they just spin, the holes are stripped and need a proper repair, not a longer screw and a prayer.")
 +I('door-hinge-repair.jpg','Close-up of a hinge being fastened with a drill','A hinge repair, up close. <span style="color:#8A8B8D">Example photo</span>')
 +H('It will not latch or lock')+G("When the door sags, the latch misses the strike plate. People start lifting the handle or kicking the bottom to lock up at night. Fix the sag and the lock often works again.")
 +H('The bottom is soft or you can see daylight')+G("Rain and mop water rot wood doors and frames from the bottom up. Daylight under the door means a worn sweep, and you are paying to cool the parking lot.")
 +I('door-rotted-bottom-rail.jpg','Rotted bottom rail on a door before repair','The bottom of a door from one of our jobs. We rebuilt it with new wood.')
 +H('Exit doors and fire doors are different')+G("Never prop, chain or block an exit door. If a door has a fire label on its edge, it can only take certain parts, so tell us about the label before any work is done.")
 +H('Check these before you call')+U('Which side it drags on, and a photo of the gap','Whether it is wood, metal or glass','Any oil on the closer','Whether it still locks. If it does not, say so first')
 +G(f"We fix doors for offices, stores and rentals as part of {A('building-maintenance.html','building maintenance in the Houston area')}. See more of our {A('doors.html','door work')}, or send a photo and we will tell you what we see."))]
T=rd('blog-building-maintenance.html'); ot=re.search('<title>(.*?)</title>',T)[1]
for p in P:
    s=T.replace('blog-building-maintenance"',p['slug']+'"')
    s=re.sub('<title>.*?</title>',f"<title>{p['title']}</title>",s); s=re.sub(r'(og:title" content=")[^"]*',lambda m:m[1]+p['title'],s)
    for a in ('name="description"','property="og:description"'): s=re.sub(f'(<meta {a} content=")[^"]*',lambda m:m[1]+p['d'],s)
    s=re.sub(r'(name="keywords" content=")[^"]*',lambda m:m[1]+p['title'].lower().split(':')[0]+', building maintenance houston, commercial handyman',s)
    s=re.sub(r'(og:image" content=")[^"]*',lambda m:m[1]+S+'images/'+p['img'],s)
    s=re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "BlogPosting".*?</script>','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"BlogPosting","headline":p['h'],"description":p['d'],"datePublished":"2026-12-22","author":{"@type":"Organization","name":"Pro Handyman Shop"},"publisher":{"@type":"Organization","name":"Pro Handyman Shop"},"image":S+'images/'+p['img'],"mainEntityOfPage":S+p['slug']})+'</script>',s,flags=re.S)
    i=s.index('<h1 '); i2=s.index('</h1>',i); s=s[:s.index('>',i)+1]+p['h']+s[i2:]
    j=s.index('<p style="margin: 0 0 18px">',i); k=s.index('<div style="margin-top: 34px; padding: 28px')
    s=s[:j]+p['body']+s[k:]
    k=s.index('<div style="margin-top: 34px; padding: 28px'); e=s.index('</article>',k)
    s=s[:k]+f'<div style="margin-top: 34px; padding: 28px; border-radius: 20px; background: linear-gradient(135deg, #EEF3FF 0%, #FFF3D6 100%); border: 1px solid #D9E2F7">{H("Send us your list")}'+G('Email photos and a short note to prohandymanshop@gmail.com, or call 281-608-1595. We look it over and call you back. Larger commercial jobs start with a paid site visit, and it comes off your bill if you hire us.','Pro Handyman Shop is fully bonded and insured, at 7937 Farmingham Rd, Suite G in Humble.')+'<a class="btn" href="building-maintenance.html" style="background: linear-gradient(90deg, #E3262E 0%, #A50F16 100%); color: #FFFFFF; text-decoration: none; font-weight: 800; padding: 14px 22px; border-radius: 12px; display: inline-flex; align-items: center; min-height: 44px">See building maintenance</a></div>\n'+s[e:]
    # the other new posts come first under "more stories"
    m=re.search(r'(id="more-stories".*?<div style="display:grid[^>]*>)(.*?)(</div></div>)',s,re.S)
    card=lambda q:f'<a class="lift" href="{q["slug"]}.html" style="text-decoration:none;color:#3A3B3D;border-radius:20px;border:1px solid #E7E7E2;background:#FFFFFF;overflow:hidden;display:flex;flex-direction:column"><img alt="{q["alt"]}" loading="lazy" src="images/{q["img"]}" style="width:100%;height:170px;object-fit:cover;display:block"><span style="padding:18px 20px;font-family:\'Bricolage Grotesque\',sans-serif;font-weight:800;font-size:19px;line-height:1.2">{q["h"]}</span><span style="padding:0 20px 20px;color:#D8121C;font-weight:800;font-size:15px">Read the story →</span></a>'
    s=s[:m.start(2)]+''.join(card(q) for q in P if q is not p)+card(dict(slug='blog-building-maintenance',img='4b6c19b1e7fe40695d56ea539d7b1e3e.jpg',alt='Commercial space with new drywall',h='Building Maintenance: The Apartment Turnover That Beat the Clock'))+s[m.end(2):]
    wr(p['slug']+'.html',s)
b=rd('blog.html')
c=re.search(r'<a href="blog-building-maintenance\.html" class="lift rise".*?</a>',b,re.S)[0]
fst=b.index('class="lift rise"'); fst=b.rindex('<a ',0,fst)
new=''
for p in P:
    if p['slug'] in b: continue
    x=c.replace('blog-building-maintenance.html',p['slug']+'.html'); x=re.sub(r'<img src="[^"]*" alt="[^"]*"',f'<img src="images/{p["img"]}" alt="{p["alt"]}"',x); x=re.sub(r'(<h3[^>]*>).*?</h3>',lambda m:m[1]+p['h']+'</h3>',x,flags=re.S); x=re.sub(r'(<p style[^>]*>).*?</p>',lambda m:m[1]+p['d']+'</p>',x,flags=re.S); new+=x+'\n'
wr('blog.html',b[:fst]+new+b[fst:])
# building maintenance pages link down to the posts
L='<div class="x x-sec" id="bm-posts"><h2 class="x-h">Tips for property managers.</h2><div class="x-links">'+''.join(f'<a href="{p["slug"]}.html"><img alt="{p["alt"]}" loading="lazy" src="images/{p["img"]}"><span class="bt">{p["h"]}</span></a>' for p in P)+'</div></div>'
import glob
for f in glob.glob('building-maintenance*.html'):
    s=rd(f)
    if 'id="bm-posts"' not in s: wr(f,s.replace('</main>',L+'</main>',1))
m=rd('sitemap.xml')
for p in P:
    if p['slug'] not in m: m=m.replace('</urlset>',f'<url><loc>{S}{p["slug"]}</loc><lastmod>2026-12-22</lastmod></url>\n</urlset>')
wr('sitemap.xml',m)
