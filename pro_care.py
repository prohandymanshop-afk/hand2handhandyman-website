import re,glob,json
P='home-care-package'; S='https://prohandymanshop.net/'
rd=lambda f:open(f,encoding='utf8').read()
def wr(f,s): open(f,'w',encoding='utf8').write(s)
CSS='''<style id="hc-css">
.hc-t{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:26px}
.hc-c{border-radius:36px 0 36px 0;padding:30px 28px;color:#fff;display:flex;flex-direction:column;gap:14px;box-shadow:0 14px 30px rgba(30,58,158,.18)}
.hc-c.a{background:linear-gradient(150deg,#1E3A9E,#3B6FD8)}.hc-c.b{background:linear-gradient(150deg,#A50F16,#E3262E)}.hc-c.c{background:linear-gradient(150deg,#13235E,#1E3A9E 55%,#A50F16)}
.hc-c h3{font-family:'Bricolage Grotesque',sans-serif;font-size:26px;margin:0;color:#fff}
.hc-c .pr{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:54px;line-height:1;color:#fff}.hc-c .pr small{font-size:18px;font-weight:700}
.hc-c .tg{align-self:flex-start;background:#FFC23D;color:#13235E;font-weight:800;font-size:14px;padding:6px 12px;border-radius:10px 0 10px 0}
.hc-c dl{margin:0;display:grid;gap:0;font-size:16px}.hc-c dl div{display:flex;justify-content:space-between;gap:14px;padding:10px 0;border-top:1px solid rgba(255,255,255,.3)}.hc-c dt{color:#fff}.hc-c dd{margin:0;font-weight:800;text-align:right;color:#fff}
.hc-c a{margin-top:auto;background:#fff;color:#13235E;text-decoration:none;font-weight:800;font-size:17px;text-align:center;padding:14px;border-radius:14px 0 14px 0}
.hc-r{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.hc-r div{border-left:6px solid #FFC23D;background:linear-gradient(120deg,#EEF3FF,#fff);border-radius:0 24px 0 0;padding:20px 22px}
.hc-r b{display:block;font-size:19px;color:#1E3A9E;margin-bottom:6px}.hc-r ul{margin:0;padding-left:18px;font-size:17px;line-height:1.6;color:#3A3B3D}
.hc-w{width:100%;border-collapse:collapse;font-size:17px;margin-top:8px}.hc-w th{background:linear-gradient(90deg,#1E3A9E,#3B6FD8);color:#fff;text-align:left;padding:14px}.hc-w td{padding:14px;border-bottom:1px solid #D9E2F7}.hc-w td:last-child{font-weight:800;color:#A50F16}
#join{scroll-margin-top:170px}
@media(max-width:860px){.hc-t,.hc-r{grid-template-columns:1fr}.hc-w{font-size:15px}.hc-w th,.hc-w td{padding:11px 8px}}
</style>'''
def tier(k,n,p,v,d,x,tag=''):
    return f'<div class="hc-c {k}">'+(f'<span class="tg">{tag}</span>' if tag else '')+f'<h3>{n}</h3><div class="pr">{p}<small> a year</small></div><dl><div><dt>Visits</dt><dd>{v} a year</dd></div><div><dt>Each visit</dt><dd>2 hours, labor included</dd></div><div><dt>Off other work</dt><dd>{d}</dd></div><div><dt>Home inspection</dt><dd>1 free</dd></div>{x}</dl><a href="#join" onclick="document.querySelector(\'select[name=tier]\').value=\'{n} {p}/year\'">Choose {n}</a></div>'
BTN='<div class="x-btns"><a class="x-b1 btn" href="#join">Sign up</a><a class="x-b2" href="tel:+12816081595">Call 281-608-1595</a></div>'
FAQ=[('What does the package cover?','Light upkeep: filters, detector batteries, bulbs, caulk, door seals, loose hardware and a check for leaks. It is not a home warranty and it does not cover big repairs.'),
('Can I pick when you come?','Yes. Use your visits any time in your package year. Call 281-608-1595 and we put you on the schedule.'),
('What if you find something bigger?','We write it down and show you. If you want us to fix it, you get a separate written price with your package discount taken off.'),
('Who supplies the air filters?','You do. Tell us your filter size when you sign up and we will remind you to have them ready when we schedule the visit.'),
('Can I buy it for my parents?','Yes. Sign up with their address and your phone number. We can call you before each visit and tell you what we found.')]
main=f'''<main><nav aria-label="Breadcrumb" class="x x-crumb"><a href="index.html">Home</a> › <a href="services.html">Services</a> › <span>Home Care Package</span></nav><div class="lp-hero"><img class="lp-bg" alt="Pro Handyman Shop crew member fitting an entry door" src="images/wa-x-crew-fit.jpg" fetchpriority="high"><div aria-hidden="true" class="lp-fade"></div><span class="lp-badge">From $549 a year</span><div class="lp-in"><div aria-hidden="true" class="lp-sp"></div><div class="lp-tx up"><span class="x-tag">Home Care Package · Humble and Lake Houston</span><h1 class="x-h"><span class="kw-k">Home Maintenance Plans in Humble, TX</span>Your to-do list, on our calendar.</h1><p class="lead">Two, three or four visits a year from our crew to keep up with the small jobs around your house. You also save on any bigger work you hire us for.</p>{BTN}<p class="lp-note">&#10003; Labor included &nbsp; &#10003; Free home inspection &nbsp; &#10003; Bonded &amp; insured</p></div></div></div>
<div class="x x-sec" id="packages"><h2 class="x-h">Pick your package.</h2><p class="sub">The visits work the same in all three. What changes is how often we come and how much you save on other work.</p><div class="hc-t">{tier('a','Basic','$549',2,'15%','')}{tier('b','Standard','$750',3,'20%','','Most popular')}{tier('c','Premium','$1,000',4,'25%','<div><dt>Scheduling</dt><dd>First in line</dd></div>')}</div></div>
<div class="x x-sec"><h2 class="x-h">What we do on a visit.</h2><p class="sub">You choose what matters most. We work down this list for up to 2 hours.</p><div class="hc-r"><div><b>Air and safety</b><ul><li>Change HVAC air filters</li><li>Test smoke and CO detectors, change the batteries</li><li>Swap in new smoke and CO detectors</li><li>Test and reset GFCI outlets</li></ul></div><div><b>Kitchen and bath</b><ul><li>Touch up caulk at tubs, showers and sinks</li><li>Look for leaks under sinks and around toilets</li><li>Tighten towel bars, handles and hinges</li></ul></div><div><b>Lights and walls</b><ul><li>Replace bulbs, high ceilings too</li><li>Change out light fixtures</li><li>Hang pictures, shelves and small mirrors</li></ul></div><div><b>Doors and outside</b><ul><li>Replace weather-stripping and door sweeps</li><li>Check outside faucets before winter</li><li>Look over gutters, soffit and trim</li></ul></div></div></div>
<div class="x x-sec"><h2 class="x-h">A year with the package.</h2><p class="sub">This is how most homes would use it. Your visits can go anywhere on the calendar.</p><ol class="sx-steps"><li><b>Spring</b><span>New filter, detector batteries, caulk, and a look at the outside before storm season.</span></li><li><b>Summer</b><span>New filter while the AC is working hardest, door seals, and a leak check.</span></li><li><b>Fall and winter</b><span>New filter, bulbs for the darker evenings, and outside faucets ready for a freeze.</span></li></ol></div>
<div class="x x-sec"><h2 class="x-h">What you save on bigger jobs.</h2><p class="sub">Drywall, paint, doors, floors, decks, bathrooms and other repairs are priced separately, with your discount taken off.</p><table class="hc-w"><thead><tr><th>Package</th><th>Discount</th><th>Off a $2,000 job</th></tr></thead><tbody><tr><td>Basic</td><td>15%</td><td>$300</td></tr><tr><td>Standard</td><td>20%</td><td>$400</td></tr><tr><td>Premium</td><td>25%</td><td>$500</td></tr></tbody></table></div>
<div class="x x-sec"><div class="x-two"><div class="x-card"><h3>Good to know before you sign up</h3><ul class="sx-why"><li>One package covers one home address</li><li>It runs 12 months from your first visit</li><li>One free home inspection each package year</li><li>Up to 2 hours of labor per visit</li><li>For upkeep and minor jobs only. Bigger work gets its own written price</li></ul></div><div class="x-card x-grad"><h3>A good fit for</h3><p>Seniors who should stay off the ladder.</p><p>Families whose weekends are already full.</p><p>Grown children looking after a parent's house.</p><p>Landlords with a rental to keep up.</p></div></div></div>
<div class="x x-sec x-faq"><h2 class="x-h">Questions about the package.</h2>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)}</div>
<div class="x x-sec" id="join"><div class="sx-photo"><div class="sx-photo-intro"><h2 class="x-h">Sign up for the Home Care Package.</h2><p>Fill this out and our Humble shop will call you. We go over the package, answer your questions and set your first visit.</p><p><b>No payment on this form.</b></p><p>Rather talk first? Call <a href="tel:+12816081595">281-608-1595</a>.</p></div><form action="/thanks.html" aria-label="Sign up for the Home Care Package" class="sx-form" data-netlify="true" method="POST" name="home-care-package" netlify-honeypot="company"><input name="form-name" type="hidden" value="home-care-package"><p hidden=""><label>Leave this empty <input name="company"></label></p><h3>Start my package</h3><label>Name<input autocomplete="name" name="name" required="" type="text"></label><label>Phone<input autocomplete="tel" name="phone" required="" type="tel"></label><label>Email<input autocomplete="email" name="email" type="email" inputmode="email"></label><label>Home address<input autocomplete="street-address" name="address" required="" type="text" placeholder="Street, city and ZIP"></label><label>Package<select name="tier"><option>Basic $549/year</option><option selected>Standard $750/year</option><option>Premium $1,000/year</option></select></label><label>Type of home<select name="home"><option>One-story house</option><option>Two-story house</option><option>Townhome or condo</option><option>Rental property</option></select></label><label>What would you like done first?<textarea name="message" rows="3" placeholder="e.g., hallway bulbs, tub caulk, back door seal"></textarea></label><button class="x-b1" type="submit">Sign me up</button></form></div></div>
</main>'''
h=rd('building-maintenance.html')
h=h[:h.index('<main')]+main+h[h.index('</main>')+7:]
# drop the photo viewer and its data: this page has no galleries
h=re.sub(r'<dialog class="x-lb".*?</dialog>','',h,flags=re.S)
h=re.sub(r'<script[^>]*id="jobdata".*?</script>\s*<script>\{.*?</script>','',h,flags=re.S)
h=re.sub(r'<style id="bm-blue">.*?</style>',CSS,h,flags=re.S)
T='Home Maintenance Plans in Humble, TX | Pro Handyman Shop'
D='Home Care Package from Pro Handyman Shop in Humble, TX: 2, 3 or 4 maintenance visits a year from $549, a free home inspection and 15% to 25% off other work.'
h=re.sub(r'<title>.*?</title>',f'<title>{T}</title>',h,flags=re.S)
for a in ('name="description"','property="og:description"'): h=re.sub(f'(<meta {a} content=")[^"]*',lambda m:m[1]+D,h)
h=re.sub(r'(og:title" content=")[^"]*',lambda m:m[1]+T,h)
h=re.sub(r'(name="keywords" content=")[^"]*',lambda m:m[1]+'home maintenance plan humble tx, home care package, seasonal home maintenance, handyman membership',h)
h=h.replace(S+'building-maintenance"',S+P+'"').replace('images/ba8f3e159857fa7a7f936bf6fd25547b.jpg','images/wa-x-crew-fit.jpg').replace('building maintenance &amp; commercial handyman in Houston">','home maintenance plans in Humble">').replace('building maintenance &amp; commercial handyman in Houston"','home maintenance plans in Humble"')
h=h.replace('<a aria-current="page" href="building-maintenance.html">','<a href="building-maintenance.html">')
# page-specific structured data belongs to the old page
ld=[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},{"@context":"https://schema.org","@type":"Service","name":"Home Care Package","provider":{"@type":"HomeAndConstructionBusiness","name":"Pro Handyman Shop","telephone":"+1-281-608-1595","address":"7937 Farmingham Rd, Suite G, Humble, TX 77346"},"areaServed":"Humble, TX","offers":[{"@type":"Offer","name":n,"price":p,"priceCurrency":"USD"} for n,p in (('Basic','549'),('Standard','750'),('Premium','1000'))]}]
h=re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
h=h.replace('</head>',''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)+'</head>',1)
h=h.replace('Ready to hand us a work order?','Ready for a shorter to-do list?')
wr(P+'.html',h)
# menu link on every page
for f in glob.glob('*.html'):
    s=rd(f); cur=' aria-current="page"' if f==P+'.html' else ''
    if f'href="{P}.html">Home Care Package' not in s:
        s=s.replace('<a class="dd-all" href="services.html">All services</a>',f'<a class="dd-all" href="services.html">All services</a><a{cur} href="{P}.html">Home Care Package</a>')
        wr(f,s)
# promo on the pages homeowners read most
PR=f'<div class="x x-sec bud-sec" id="care-package"><div class="bud-box"><span class="bud-eb">Home Care Package</span><h2 class="bud-h">Small jobs handled all year, from $549.</h2><p class="bud-p">Two, three or four visits a year for filters, detector batteries, bulbs, caulk, door seals and leak checks. Every package comes with a free home inspection and 15% to 25% off other work.</p><div class="bud-btns"><a class="bud-b1" href="{P}.html">See the packages</a><a class="bud-b2" href="tel:+12816081595">Call 281-608-1595</a></div></div></div>'
for f in ['index.html','services.html','faq.html','area-humble.html']+glob.glob('senior-home-repair*.html'):
    s=rd(f)
    if 'id="care-package"' in s: continue
    for a in ('<div class="x x-sec" id="moving-gallery">','<div class="x x-sec" id="from-our-blog">','</main>','<!-- Contact -->'):
        if s.count(a)==1: s=s.replace(a,PR+a); break
    else: print('NO SPOT',f)
    wr(f,s)
s=rd('sitemap.xml')
if P not in s: wr('sitemap.xml',s.replace('</urlset>',f'<url><loc>{S}{P}</loc><lastmod>2026-12-22</lastmod></url>\n</urlset>'))
s=rd('llms.txt')
if P not in s: wr('llms.txt',s.rstrip()+f'\n- [Home Care Package]({S}{P}): home maintenance visits, $549, $750 or $1,000 a year\n')
f='netlify/functions/submission-created.js'
s=rd(f)
if 'home-care-package' not in s:
    s=s.replace('  timeline: "When",','  tier: "Package", home: "Type of home", timeline: "When",').replace('  let data = {};\n','  let data = {}, formName = "";\n')
    s=s.replace('try { data = (JSON.parse(event.body || "{}").payload || {}).data || {}; } catch (e) {}','try { const p = JSON.parse(event.body || "{}").payload || {}; data = p.data || {}; formName = p.form_name || data["form-name"] || ""; } catch (e) {}\n  const care = formName === "home-care-package" || !!data.tier;\n  const kind = care ? "Home Care Package sign-up" : "estimate request";')
    s=s.replace('`New estimate request: ','`New ${kind}: ').replace('`A new estimate request came in','`A new ${kind} came in').replace('to talk about your estimate.\n\nIf you have more photos to send, just reply to this email with them attached.','${care ? "to go over your Home Care Package and set your first visit." : "to talk about your estimate.\\n\\nIf you have more photos to send, just reply to this email with them attached."}')
    wr(f,s)
