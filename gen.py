from PIL import Image, ImageDraw, ImageFont
import math, os
W=H=1024
img=Image.new('RGB',(W,H),(246,241,230)); d=ImageDraw.Draw(img,'RGBA')
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s):
    try: return ImageFont.truetype(FD+n,s)
    except: return ImageFont.truetype(FD+'DejaVuSans.ttf',s)
SER=lambda s:F('DejaVuSerif-Bold.ttf',s); SB=lambda s:F('DejaVuSans-Bold.ttf',s)
SN=lambda s:F('DejaVuSans.ttf',s); SC=lambda s:F('DejaVuSansCondensed.ttf',s); SCB=lambda s:F('DejaVuSansCondensed-Bold.ttf',s)
INK=(24,28,32); TEAL=(13,42,48); RED=(178,34,34); GOLD=(201,162,39); CREAM=(246,241,230); MUT=(96,100,104)
def wrap(t,f,mw):
    out=[];cur=''
    for w in t.split():
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: out.append(cur);cur=w
    if cur: out.append(cur)
    return out
def text(x,y,t,f,c=INK,lh=None,mw=None,maxl=9):
    ls=wrap(t,f,mw)[:maxl] if mw else [t]; lh=lh or int(f.size*1.18)
    for i,l in enumerate(ls): d.text((x,y+i*lh),l,font=f,fill=c)
    return y+len(ls)*lh
def pill(x,y,t):
    col={'CONFIRMED':(22,122,72),'REPORTED':(184,118,10),'CLAIM':(178,34,34),'SCHEDULED':(70,80,170)}[t]
    w=d.textlength(t,font=SCB(9))+12
    d.rounded_rectangle([x,y,x+w,y+15],7,fill=col); d.text((x+6,y+2),t,font=SCB(9),fill=(255,255,255))
    return x+w
def badge(x,y,n):
    d.ellipse([x,y,x+26,y+26],fill=RED,outline=(255,255,255),width=2)
    t=str(n); d.text((x+13-d.textlength(t,font=SB(13))/2,y+5),t,font=SB(13),fill=(255,255,255))
def scene(x,y,w,h,kind):
    global d
    tmp=Image.new('RGB',(w,90),(255,255,255)); main_d=d; d=ImageDraw.Draw(tmp,'RGBA')
    _scene(0,0,w,90,kind); d=main_d; img.paste(tmp.resize((w,h),Image.LANCZOS),(int(x),int(y)))
def _scene(x,y,w,h,kind):
    pals={'ballot':((250,214,140),(38,110,90)),'kyiv':((44,52,84),(240,160,60)),'fort':((210,220,232),(90,100,120)),
    'tunnel':((60,54,50),(240,110,30)),'missile':((30,40,70),(240,200,90)),'jet':((150,200,230),(40,70,110)),
    'mine':((226,196,150),(120,84,50)),'btc':((32,34,48),(247,147,26)),'power':((24,28,44),(250,220,90)),
    'doha':((240,220,190),(150,90,60)),'tanker':((140,190,220),(60,70,90)),'sarov':((200,210,200),(200,80,40)),
    'podium':((220,226,240),(50,70,140))}
    sky,acc=pals[kind]
    for i in range(h):
        t=i/max(h-1,1); d.line([x,y+i,x+w,y+i],fill=tuple(int(sky[j]*(1-t*.35)+20*t*.35) for j in range(3)))
    gy=y+h-8
    if kind=='ballot':
        d.ellipse([x+w-52,y+8,x+w-22,y+38],fill=(255,190,60))
        d.rectangle([x+30,gy-34,x+92,gy],fill=(245,245,240),outline=INK,width=2)
        d.rectangle([x+44,gy-40,x+78,gy-34],fill=INK); d.rectangle([x+52,gy-58,x+72,gy-40],fill=(255,255,255),outline=INK)
        for i,c in enumerate([(200,50,50),(50,120,200),(50,170,90)]): d.ellipse([x+118+i*26,gy-20,x+136+i*26,gy-2],fill=c,outline=(255,255,255),width=2)
        d.rectangle([x,gy,x+w,y+h],fill=acc)
    elif kind=='kyiv':
        for i,bh in enumerate([34,52,40,62,46,56,38]):
            bx=x+8+i*(w-16)//7; d.rectangle([bx,gy-bh,bx+22,gy],fill=(18,22,36))
            for r in range(3): d.rectangle([bx+5,gy-bh+8+r*13,bx+11,gy-bh+13+r*13],fill=(255,210,110))
        for i in range(5):
            px=x+30+i*44; py=y+14+(i%2)*10
            d.line([px-9,py,px+9,py],fill=(255,255,255),width=2); d.line([px,py-6,px,py+6],fill=(255,255,255),width=2)
            d.ellipse([px-3,py-3,px+3,py+3],fill=RED)
        d.rectangle([x,gy,x+w,y+h],fill=(12,14,24))
    elif kind=='fort':
        d.polygon([(x+20,gy-52),(x+w//2,gy-78),(x+w-20,gy-52)],fill=acc)
        for i in range(6):
            cx=x+34+i*(w-68)//5; d.rectangle([cx,gy-50,cx+9,gy-6],fill=(245,245,245),outline=acc)
        d.rectangle([x+16,gy-6,x+w-16,gy],fill=acc); d.rectangle([x,gy,x+w,y+h],fill=(110,130,90))
        d.rectangle([x+w-40,y+10,x+w-12,y+26],fill=RED); d.rectangle([x+w-40,y+10,x+w-28,y+18],fill=(40,60,140))
    elif kind=='tunnel':
        d.rectangle([x,gy-58,x+w,gy],fill=(90,86,82))
        d.pieslice([x+w//2-58,gy-62,x+w//2+58,gy+30],180,360,fill=(16,14,14))
        d.rectangle([x+w//2-58,gy-16,x+w//2+58,gy],fill=(16,14,14))
        d.rectangle([x+w//2-34,gy-24,x+w//2+20,gy-6],fill=(200,60,40)); d.ellipse([x+w//2-26,gy-10,x+w//2-14,gy+2],fill=INK); d.ellipse([x+w//2+2,gy-10,x+w//2+14,gy+2],fill=INK)
        for i in range(6): d.polygon([(x+w//2-20+i*9,gy-24),(x+w//2-14+i*9,gy-48-(i%3)*8),(x+w//2-8+i*9,gy-24)],fill=(255,140,30) if i%2 else (255,200,50))
    elif kind=='missile':
        for i,bh in enumerate([26,44,34,54,40,30]):
            bx=x+10+i*(w-20)//6; d.rectangle([bx,gy-bh,bx+20,gy],fill=(16,20,36))
        d.arc([x+20,y+6,x+w-30,gy+30],200,330,fill=(255,220,150),width=3)
        d.polygon([(x+w-58,y+22),(x+w-34,y+30),(x+w-56,y+38)],fill=(255,240,200))
        d.ellipse([x+w-66,y+18,x+w-42,y+42],outline=(255,120,60),width=3)
    elif kind=='jet':
        d.ellipse([x+w-60,y+8,x+w-34,y+34],fill=(255,214,90))
        d.polygon([(x+36,gy-30),(x+120,gy-44),(x+150,gy-36),(x+96,gy-24),(x+120,gy-8),(x+84,gy-16),(x+52,gy-14)],fill=(240,244,248),outline=acc)
        d.polygon([(x+70,gy-38),(x+92,gy-56),(x+104,gy-40)],fill=acc)
        for i in range(4): d.arc([x+8+i*46,gy-4,x+52+i*46,gy+14],0,180,fill=(255,255,255),width=3)
        d.rectangle([x,gy+4,x+w,y+h],fill=(40,110,160))
    elif kind=='mine':
        d.polygon([(x,gy),(x+70,gy-62),(x+130,gy)],fill=acc); d.polygon([(x+90,gy),(x+160,gy-76),(x+w,gy)],fill=(150,110,70))
        d.polygon([(x+148,gy-76),(x+160,gy-76),(x+166,gy-62),(x+142,gy-62)],fill=(255,255,255))
        d.rectangle([x+118,gy-26,x+158,gy],fill=(60,44,30)); d.arc([x+118,gy-40,x+158,gy-12],180,360,fill=(60,44,30))
        d.rectangle([x,gy,x+w,y+h],fill=(170,130,84))
    elif kind=='btc':
        pts=[(x+16,gy-58),(x+60,gy-50),(x+104,gy-62),(x+140,gy-30),(x+w-18,gy-14)]
        d.line(pts,fill=(255,90,80),width=4)
        for px,py in pts: d.ellipse([px-4,py-4,px+4,py+4],fill=(255,255,255))
        d.ellipse([x+w-64,y+8,x+w-18,y+54],fill=acc,outline=(255,210,120),width=3)
        d.text((x+w-50,y+16),'B',font=SB(28),fill=(255,255,255))
    elif kind=='power':
        for px in [x+44,x+w-56]:
            d.line([px,gy,px+14,gy-64],fill=(200,205,215),width=4); d.line([px+28,gy,px+14,gy-64],fill=(200,205,215),width=4)
            d.line([px-8,gy-56,px+36,gy-56],fill=(200,205,215),width=3)
        d.arc([x+50,gy-70,x+w-50,gy-20],15,165,fill=(160,165,180),width=2)
        d.polygon([(x+w//2+6,y+14),(x+w//2-8,y+44),(x+w//2+2,y+44),(x+w//2-4,y+66),(x+w//2+16,y+38),(x+w//2+6,y+38)],fill=acc)
        d.rectangle([x,gy,x+w,y+h],fill=(10,12,20))
    elif kind=='doha':
        d.pieslice([x+w//2-52,gy-70,x+w//2+52,gy+6],180,360,fill=acc)
        d.rectangle([x+w//2-62,gy-34,x+w//2+62,gy],fill=(246,238,222),outline=acc)
        for i in range(5): d.arc([x+w//2-48+i*22,gy-30,x+w//2-30+i*22,gy],180,360,fill=acc,width=3)
        d.line([x+w//2,gy-70,x+w//2,gy-86],fill=acc,width=3); d.ellipse([x+w//2-4,gy-92,x+w//2+4,gy-84],fill=GOLD)
        d.rectangle([x,gy,x+w,y+h],fill=(196,160,110))
    elif kind=='tanker':
        d.rectangle([x,gy-6,x+w,y+h],fill=(36,104,156))
        d.polygon([(x+24,gy-22),(x+w-24,gy-22),(x+w-44,gy-4),(x+44,gy-4)],fill=acc)
        d.rectangle([x+44,gy-36,x+w-70,gy-22],fill=(180,70,50)); d.rectangle([x+w-66,gy-48,x+w-40,gy-22],fill=(240,240,240))
        for i in range(3): d.polygon([(x+70+i*30,gy-36),(x+80+i*30,gy-62-(i%2)*10),(x+90+i*30,gy-36)],fill=(255,140,30) if i%2 else (255,200,50))
        for i in range(4): d.arc([x+10+i*48,gy-2,x+54+i*48,gy+12],0,180,fill=(200,230,250),width=3)
    elif kind=='sarov':
        d.rectangle([x+30,gy-40,x+120,gy],fill=(150,160,150)); d.rectangle([x+132,gy-66,x+146,gy],fill=(170,175,170))
        d.rectangle([x+128,gy-72,x+150,gy-66],fill=RED)
        for i in range(5): d.ellipse([x+52+i*16,gy-78-(i%2)*12,x+84+i*16,gy-46-(i%2)*12],fill=(120,125,120,190))
        d.polygon([(x+66,gy-40),(x+82,gy-66),(x+98,gy-40)],fill=(255,150,40))
        d.rectangle([x,gy,x+w,y+h],fill=(110,140,100))
    elif kind=='podium':
        d.rectangle([x,gy-64,x+w,gy],fill=(52,72,140))
        for i in range(7): d.rectangle([x+12+i*(w-24)//7,gy-64,x+20+i*(w-24)//7,gy],fill=(255,255,255,70))
        d.ellipse([x+w//2-13,gy-58,x+w//2+13,gy-32],fill=(238,196,160))
        d.polygon([(x+w//2-30,gy),(x+w//2-16,gy-34),(x+w//2+16,gy-34),(x+w//2+30,gy)],fill=(36,44,72))
        d.line([x+w//2-24,gy-6,x+w//2-8,gy-30],fill=INK,width=3); d.ellipse([x+w//2-13,gy-36,x+w//2-3,gy-26],fill=INK)
        d.rectangle([x+w//2-44,gy-14,x+w//2+44,gy],fill=(90,64,40))
# masthead (dark teal shade, date right)
d.rectangle([0,0,W,94],fill=TEAL); d.rectangle([0,94,W,98],fill=GOLD)
text(20,12,'THE DAILY LEDGER',SER(40),(255,255,255))
text(22,60,'WORLD  •  POLITICS  •  MARKETS  •  ONE PAGE, EVERY STORY NUMBERED',SCB(12),(190,214,216))
text(566,14,'Saturday',SER(30),(255,224,150)); text(566,50,'5 December 2026',SER(30),(255,255,255))
text(872,18,'29 STORIES',SB(17),(255,255,255)); text(872,42,'13 PICTURED',SB(17),(255,224,150)); text(872,66,'MAP + DATE CHECK',SCB(11),(190,214,216))
# ticker
d.rectangle([0,98,W,122],fill=RED)
text(16,103,'LIVE WIRE:',SB(13),(255,255,255))
text(104,104,'Gambia votes  •  Kyiv barrage kills 4  •  Fujian tunnel fire kills 26  •  Bitcoin below $50k  •  Fort Hood execution set',SCB(14),(255,240,220))
# KPI strip
kpis=[('1.15M','Gambia voters'),('4','killed Kyiv/Kaniv'),('123','drones overnight'),('26','Fujian tunnel dead'),('5+~30','Reko Diq dead/host.'),('1961','last US mil. execution'),('3rd','night over Riyadh')]
d.rectangle([14,128,1010,172],fill=(255,252,244),outline=(210,200,180))
for i,(v,l) in enumerate(kpis):
    x=14+i*142.3
    if i: d.line([x,134,x,166],fill=(220,210,190),width=1)
    text(x+10,132,v,SB(20),RED if i%2 else TEAL); text(x+10,156,l,SC(11),MUT)
# heroes
def hero(x,y,w,h,n,kind,kicker,title,body,why,status,ts=25,sh=90):
    d.rounded_rectangle([x,y,x+w,y+h],8,fill=(255,252,246),outline=(205,195,175),width=1)
    scene(x+6,y+6,w-12,sh,kind); badge(x+12,y+12,n)
    yy=y+sh+11; text(x+12,yy,kicker,SCB(11),RED); pill(x+w-108,yy-2,status)
    yy=text(x+12,yy+15,title,SER(ts),INK,lh=int(ts*1.1),mw=w-24,maxl=2)
    yy=text(x+12,yy+1,body,SC(13),INK,lh=15,mw=w-24,maxl=2 if sh>50 else 1)
    d.rectangle([x+12,y+h-25,x+w-12,y+h-5],fill=(238,242,238))
    text(x+17,y+h-22,'WHY: '+why,SCB(11),(30,90,60),mw=w-34,maxl=1)
hero(14,180,500,240,1,'ballot','AFRICA • ELECTION','Gambia votes as Barrow seeks a third term','1.15M voters cast marbles for 7 candidates in a rare test of incumbency.','A third-term bid tests West African term-limit norms.','CONFIRMED',26,86)
hero(522,180,488,122,2,'kyiv','EUROPE • WAR','Russian barrage hits Kyiv, Kaniv; 4 killed','123 drones, 25 cruise missiles overnight. Kaniv dam hit: CLAIM.','Grid and dam strikes widen winter pressure.','CONFIRMED',18,34)
hero(522,306,488,122,3,'fort','AMERICA • MILITARY JUSTICE','Fort Hood firing squad set for 1pm CST','Hasan killed 13 in 2009; first US military execution since 1961. Scheduled.','A 65-year precedent returns.','SCHEDULED',18,34)
# 10 pictured cards
cards=[(4,'tunnel','ASIA • DISASTER','Fujian tunnel truck fire kills 26','A truck blaze in a tunnel leaves 26 dead.','CONFIRMED'),
(5,'missile','MIDDLE EAST • DEFENCE','Houthi missile downed over Riyadh','Third straight night; Farasan pier hit, limited damage.','REPORTED'),
(6,'jet','GULF • AVIATION','US F-16 down near Hormuz off Oman','Pilot ejected, rescued by drone boat. Cause disputed.','CLAIM'),
(7,'mine','ASIA • SECURITY','Reko Diq mine attack: 5 killed','About 24-30 hostages, incl. foreigners; 950+ secured.','REPORTED'),
(8,'btc','MARKETS • CRYPTO','Bitcoin below $50k','Intraday range about $41-45k amid quantum/AI fears.','REPORTED'),
(9,'power','EUROPE • ENERGY','Ukraine all-day power cuts','Cuts follow strikes on the power grid.','CONFIRMED'),
(10,'doha','DIPLOMACY • FORUM','Doha Forum opens amid stalemate','Iran/US deadlock; Araghchi attends.','REPORTED'),
(11,'tanker','GULF • SHIPPING','Tankers hit, on fire off Fujairah','Vessels struck near Hormuz off the UAE coast.','REPORTED'),
(12,'sarov','EUROPE • INCIDENT','Sarov explosion: 5 dead','Radiation reported normal after the blast.','REPORTED'),
(13,'podium','AMERICA • POLITICS','Waltz named press secretary','Named White House press secretary.','REPORTED')]
for i,(n,kind,kick,title,body,status) in enumerate(cards):
    x=14+(i%5)*199.2; y=436+(i//5)*120; w=193; h=114
    d.rounded_rectangle([x,y,x+w,y+h],7,fill=(255,252,246),outline=(205,195,175))
    scene(x+5,y+5,w-10,32,kind); badge(x+9,y+8,n)
    text(x+8,y+41,kick,SCB(9),RED); pill(x+w-82,y+39,status)
    yy=text(x+8,y+56,title,SB(12.5) if False else SB(13),INK,lh=14,mw=w-16,maxl=2)
    text(x+8,yy+1,body,SC(11),INK,lh=12,mw=w-16,maxl=2)
# map panel (left) + ALSO dark panel (right)
d.rounded_rectangle([14,676,428,986],8,fill=(232,240,244),outline=(180,196,205))
text(26,684,'WHERE IT HAPPENED',SB(15),TEAL); text(268,686,'pins = story numbers',SC(11),MUT)
mx,my,mw,mh=24,712,394,196
d.rectangle([mx,my,mx+mw,my+mh],fill=(196,220,234))
# dotted continents (rough blobs)
blobs=[(0.05,0.18,0.24,0.42),(0.16,0.52,0.10,0.34),(0.44,0.16,0.13,0.22),(0.46,0.40,0.13,0.36),(0.58,0.14,0.34,0.34),(0.78,0.58,0.13,0.20)]
for bx,by,bw,bh in blobs:
    for gx in range(int(bw*mw//9)):
        for gy in range(int(bh*mh//9)):
            px=mx+bx*mw+gx*9+4; py=my+by*mh+gy*9+4
            cx=(gx*9-bw*mw/2)/(bw*mw/2); cy=(gy*9-bh*mh/2)/(bh*mh/2)
            if cx*cx+cy*cy<0.92: d.ellipse([px-2.4,py-2.4,px+2.4,py+2.4],fill=(96,140,96))
pins={1:(0.475,0.47),2:(0.565,0.24),3:(0.13,0.33),4:(0.80,0.40),5:(0.615,0.40),6:(0.65,0.42),7:(0.685,0.38),9:(0.56,0.27),10:(0.635,0.43),11:(0.655,0.40),12:(0.60,0.20),13:(0.20,0.30)}
for n,(fx,fy) in pins.items():
    px,py=mx+fx*mw,my+fy*mh
    d.ellipse([px-9,py-9,px+9,py+9],fill=RED,outline=(255,255,255),width=2)
    t=str(n); d.text((px-d.textlength(t,font=SB(10))/2,py-6),t,font=SB(10),fill=(255,255,255))
text(26,916,'8 Bitcoin is global — no pin.  Pins sit on the region named',SC(11),INK)
text(26,932,'in each kicker; Hormuz pins 6 and 11 cluster by design.',SC(11),INK)
d.rectangle([26,950,416,982],fill=(255,248,225),outline=GOLD)
text(33,953,'DATE CHECK: Bolton, US jobs, Tunisia = 4 Dec finals,',SCB(11),(120,86,10))
text(33,967,'left out of leads. Hormuz cause + Kaniv dam = CLAIM.',SCB(11),(120,86,10))
# ALSO dark
d.rounded_rectangle([436,676,1010,986],8,fill=(26,30,38))
text(450,684,'ALSO TODAY',SB(16),(255,224,150)); text(770,687,'numbered briefs 14-29 • source right',SC(11),(180,190,200))
also=[(14,'Hezbollah: Qassem launches protest campaign','REPORTED'),(15,'China-linked hackers claim Artex; China denies','CLAIM'),
(16,'Gambia votes by marbles, not paper ballots','CONFIRMED'),(17,'Seven candidates contest the Gambia presidency','CONFIRMED'),
(18,'Farasan pier hit; damage reported limited','REPORTED'),(19,'Kaniv dam hit, traffic closed','CLAIM'),
(20,'Hormuz: Iran friendly-fire claim vs US SAM belief','CLAIM'),(21,'Reko Diq: 950+ people secured after attack','REPORTED'),
(22,'Reko Diq hostages include foreigners','REPORTED'),(23,'Bitcoin intraday range about $41-45k','REPORTED'),
(24,'Quantum/AI encryption fears cited in selloff','REPORTED'),(25,'Araghchi at Doha Forum amid Iran/US stalemate','REPORTED'),
(26,'Sarov radiation reported normal','REPORTED'),(27,'Hasan killed 13 at Fort Hood in 2009','CONFIRMED'),
(28,'First US military execution since 1961, set 1pm CST','SCHEDULED'),(29,'1.15M Gambian voters decide Barrow third term','CONFIRMED')]
for i,(n,t,st) in enumerate(also):
    y=712+i*16.6
    d.ellipse([450,y,466,y+16],fill=RED); s=str(n)
    d.text((458-d.textlength(s,font=SB(9))/2,y+2),s,font=SB(9),fill=(255,255,255))
    text(472,y+1,t,SC(12.5) if False else SC(13),(240,242,244),mw=410,maxl=1)
    col={'CONFIRMED':(90,200,140),'REPORTED':(240,190,90),'CLAIM':(255,130,120),'SCHEDULED':(160,175,255)}[st]
    d.text((1000-d.textlength(st,font=SCB(9)),y+3),st,font=SCB(9),fill=col)
    if i<15: d.line([450,y+16,1000,y+16],fill=(52,58,68),width=1)
# footer legend
text(14,992,'Legend: CONFIRMED = verified  •  REPORTED = wire reports  •  CLAIM = disputed  •  SCHEDULED = set, not yet done',SCB(11),MUT)
text(14,1007,'Sources: wire + aggregator consensus, cross-checked 5 Dec. Numbers match pins and KPI strip.',SC(11),MUT)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png')
img.save(out); print(out,img.size)


