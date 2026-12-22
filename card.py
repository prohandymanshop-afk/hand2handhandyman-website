"""Branded social card, 1080x1350. make(brand, photo, headline, sub, out)"""
from PIL import Image, ImageDraw, ImageFont, ImageOps
F='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
import glob
S=[f for f in glob.glob('/usr/share/fonts/truetype/**/DejaVuSans-Bold.ttf',recursive=True)][0]
B={'h2h':dict(logo='/home/claude/hand2handhandyman-website/images/logo-clean.png',lw=230,c1=(255,199,44),c2=(255,226,110),tx=(10,61,145),bar=(10,61,145),
   phone='281-827-8048',l1='8455 Will Clayton Pkwy, Humble, TX 77338',l2='hand2handhandyman@gmail.com',l3='hand2handhandyman.com'),
 'pro':dict(logo='/home/claude/bespoke-figolla-c2797c/images/logo.png',lw=400,c1=(22,104,227),c2=(10,45,120),tx=(255,255,255),bar=(255,199,44),
   phone='281-608-1595',l1='7937 Farmingham Rd Ste G, Humble, TX 77346',l2='prohandymanshop@gmail.com',l3='prohandymanshop.net')}
def fit(d,t,w,s):
    while d.textlength(t,font=ImageFont.truetype(F,s))>w: s-=2
    return ImageFont.truetype(F,s)
def make(brand,photo,head,sub,out,cy=.5):
    b=B[brand];W,H,P=1080,1350,900
    im=ImageOps.fit(ImageOps.exif_transpose(Image.open(photo)).convert('RGB'),(W,P),Image.LANCZOS,centering=(.5,cy))
    g=Image.new('RGB',(2,1));g.putpixel((0,0),b['c1']);g.putpixel((1,0),b['c2']);o=g.resize((W,H),Image.BILINEAR);o.paste(im,(0,0))
    d=ImageDraw.Draw(o);d.rectangle([0,P,W,P+12],fill=b['bar'] if brand=='pro' else (94,104,115))
    lg=Image.open(b['logo']).convert('RGBA');lg.thumbnail((b['lw'],b['lw']))
    d.rounded_rectangle([24,24,24+lg.width+28,24+lg.height+28],18,fill='white');o.paste(lg,(38,38),lg)
    f=fit(d,head,W-90,92);d.text((45,P+30),head,font=f,fill=b['tx'])
    s=ImageFont.truetype(S,31);d.text((47,P+158),sub,font=s,fill=b['tx'])
    assert d.textlength(sub,font=s)<W-90,sub
    pf=ImageFont.truetype(F,74);t='CALL '+b['phone'];w=d.textlength(t,font=pf)
    d.rounded_rectangle([45,P+218,45+w+60,P+322],20,fill=b['bar']);d.text((75,P+216),t,font=pf,fill=(255,255,255) if brand=='h2h' else (10,45,120))
    s=ImageFont.truetype(S,27);d.text((47,P+344),b['l1'],font=s,fill=b['tx']);d.text((47,P+384),f"{b['l3']}   ·   {b['l2']}",font=s,fill=b['tx'])
    o.save(out,quality=88)
