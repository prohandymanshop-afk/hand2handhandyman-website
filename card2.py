"""Branded social card, 1080x1350, softer gold, clear logo, QR to the booking page.
make(brand, photo, line1, line2, sub, out, cx, cy)"""
import sys,io
from PIL import Image,ImageDraw,ImageFont,ImageOps
import segno
FB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
R='/home/claude/'
B={'h2h':dict(logo=R+'hand2handhandyman-website/images/badge-1995.png',lw=264,c=((246,212,96),(238,165,62)),tx=(40,40,44),fade=(66,64,68),
  phone='281-827-8048',l1='8455 Will Clayton Pkwy, Humble, TX 77338',l2='hand2handhandyman@gmail.com',l3='hand2handhandyman.com',url='https://hand2handhandyman.com/book-online'),
 'pro':dict(logo=R+'bespoke-figolla-c2797c/images/logo-pro-shop.png',lw=350,c=((28,84,196),(64,146,232)),tx=(255,255,255),fade=(18,49,122),
  phone='281-608-1595',l1='7937 Farmingham Rd Ste G, Humble, TX 77346',l2='prohandymanshop@gmail.com',l3='prohandymanshop.net',url='https://prohandymanshop.net/book-online')}
F=lambda s:ImageFont.truetype(FB,s)
def fit(d,t,w,s):
    while d.textlength(t,font=F(s))>w: s-=1
    return F(s)
def make(brand,photo,l1,l2,sub,out,cx=.5,cy=.5,box=None):
    b=B[brand];W,H,P=1080,1350,1050
    im=ImageOps.exif_transpose(Image.open(photo)).convert('RGB')
    if box: im=im.crop(box)
    im=ImageOps.fit(im,(W,P),Image.LANCZOS,centering=(cx,cy))
    m=Image.new('L',(1,P));[m.putpixel((0,y),0 if y<600 else min(225,int((y-600)*1.55))) for y in range(P)]
    im.paste(Image.new('RGB',(W,P),b['fade']),(0,0),m.resize((W,P)))
    g=Image.new('RGB',(2,1));g.putpixel((0,0),b['c'][0]);g.putpixel((1,0),b['c'][1]);o=g.resize((W,H),Image.BILINEAR);o.paste(im,(0,0))
    d=ImageDraw.Draw(o);lg=Image.open(b['logo']).convert('RGBA');lg.thumbnail((b['lw'],b['lw']),Image.LANCZOS);o.paste(lg,(28,26),lg)
    def mid(t,y,f,c): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=c)
    mid(l1,712,fit(d,l1,W-90,74),'white');mid(l2,800,fit(d,l2,W-90,90),(249,212,112))
    f=F(36);L=['']
    for w in sub.split():
        if d.textlength(L[-1]+' '+w,font=f)<W-110: L[-1]=(L[-1]+' '+w).strip()
        else: L.append(w)
    assert len(L)<3,L
    for i,t in enumerate(L): mid(t,922+i*52,f,'white')
    q=io.BytesIO();segno.make(b['url'],error='m').save(q,kind='png',scale=8,border=2);q=Image.open(q).convert('RGB').resize((222,222),Image.NEAREST)
    o.paste(q,(W-222-36,1070));f=F(24);t='Scan to book';d.text((W-36-111-d.textlength(t,font=f)/2,1298),t,font=f,fill=b['tx'])
    for t,y,s in((b['phone'],1064,84),(b['l1'],1176,30),(b['l2'],1224,30),(b['l3'],1272,34)): d.text((44,y),t,font=fit(d,t,730,s),fill=b['tx'])
    o.save(out,quality=90)
