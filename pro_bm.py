import re,glob
rd=lambda f:open(f,encoding='utf8').read()
def wr(f,s): open(f,'w',encoding='utf8').write(s)
CSS='<style id="bm-push">.bm-bar{display:flex;flex-wrap:wrap;gap:4px 16px;align-items:center;justify-content:center;background:linear-gradient(90deg,#1E3A9E,#3B6FD8);color:#fff!important;text-decoration:none;font-weight:700;font-size:16px;padding:11px 18px;text-align:center}.bm-bar b{color:#FFE97A}@media(min-width:1000px){.nav-links{gap:8px 15px!important;font-size:14px!important}.nav-bar{gap:10px 14px!important}}.bm-lg{height:58px;width:auto;align-self:flex-start;background:#fff;padding:5px 9px;border-radius:12px 0 12px 0}.bm-tx p.bm-if{font-size:15px;color:#fff}.bm-if a{color:#fff;font-weight:700}@media(max-width:700px){.bm-bar{font-size:14px;padding:9px 12px}}</style>'
BAR='<a class="bm-bar" href="building-maintenance.html"><span><b>Building maintenance</b> across the Houston area for property managers and businesses</span><u>Send your work orders →</u></a>'
for f in sorted(glob.glob('*.html')):
    s=rd(f); bm=f.startswith('building-maintenance')
    if 'id="bm-push"' not in s: s=s.replace('</head>',CSS+'</head>',1)
    if f not in('thanks.html','privacy.html','lp-estimate.html') and not bm and 'class="bm-bar"' not in s:
        if f=='index.html': s=s.replace('<!-- Hero -->',BAR+'\n<!-- Hero -->',1)
        elif '<main>' in s: s=s.replace('<main>','<main>'+BAR,1)
        else: s=re.sub(r'(<div class="nav-actions".*?</div>\s*</div>\s*</div>)',lambda m:m[1]+BAR,s,count=1,flags=re.S)
        if 'class="bm-bar"' not in s: print('nobar',f)
    # its own spot in the main menu
    if 'id="nav-bm"' not in s:
        cur=' aria-current="page"' if f=='building-maintenance.html' else ''
        s=re.sub(r'(<a [^>]*href="about.html"[^>]*font-weight: 700">About</a>)',lambda m:f'<a class="l" id="nav-bm"{cur} href="building-maintenance.html" style="color: #3A3B3D; font-weight: 700">Building Maintenance</a>\n'+m[1],s,count=1)
        if 'id="nav-bm"' not in s: print('nonav',f)
    s=s.replace('<img src="images/ad-building-maintenance.jpg?v=2" alt="Pro Handyman Shop building maintenance flyer"','<img src="images/maint-crew-entrance.jpg" alt="Two workers in safety vests on a commercial building"')
    # full business info on the ad
    if 'class="bm-if"' not in s and 'class="bm-tx">' in s:
        s=s.replace('<div class="bm-tx">','<div class="bm-tx"><img class="bm-lg" src="images/logo.png" alt="Pro Handyman Shop logo" loading="lazy">',1)
        s=re.sub(r'(<div class="bm-btns">.*?)</div>',lambda m:m[1]+'<a class="bm-b2" href="tel:+12816081595">Call 281-608-1595</a></div><p class="bm-if">7937 Farmingham Rd, Suite G, Humble, TX 77346 · <a href="mailto:prohandymanshop@gmail.com">prohandymanshop@gmail.com</a> · prohandymanshop.net</p>',s,count=1,flags=re.S)
    if f=='index.html' and 'id="bm-home"' not in s:
        k=s.index('PROPERTY MANAGERS &amp; BUSINESSES'); i=s.rindex('<div style="max-width: 1280px; margin: 0 auto; padding: 96px 28px 0',0,k)
        d=0
        for m in re.finditer(r'<div\b|</div>',s[i:]):
            d+=1 if m[0]!='</div>' else -1
            if d==0: j=i+m.end(); break
        sec=s[i:j]; s=s[:i]+s[j:]; s=s.replace('<!-- Our work -->',sec.replace('<div style','<div id="bm-home" style',1)+'\n<!-- Our work -->',1); print('home section moved',len(sec))
    wr(f,s)
