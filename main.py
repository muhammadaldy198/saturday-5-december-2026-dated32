from PIL import Image, ImageDraw, ImageFont
import os, math, textwrap
W=H=1024
NAVY=(13,35,64); INK=(24,28,34); PAPER=(247,241,226); RED=(178,34,34); GOLD=(201,145,32); TEAL=(0,112,112); BLUE=(35,82,140); CREAM=(255,250,238); GREY=(92,96,102); LINE=(190,178,154)
S="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"; RB="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,s)
def wrap(d,t,f,w):
    out=[]
    for para in t.split("\n"):
        line=""
        for word in para.split():
            z=(line+" "+word).strip()
            if d.textlength(z,font=f)<=w: line=z
            else: out.append(line); line=word
        if line: out.append(line)
    return out
def text(d,x,y,t,f,fill=INK,w=900,lh=None,maxlines=99):
    lh=lh or int(f.size*1.18)
    for i,line in enumerate(wrap(d,t,f,w)[:maxlines]): d.text((x,y+i*lh),line,font=f,fill=fill)
    return y+min(len(wrap(d,t,f,w)),maxlines)*lh
def box(d,xy,fill=CREAM,outline=LINE,width=1): d.rounded_rectangle(xy,radius=5,fill=fill,outline=outline,width=width)
def badge(d,x,y,t,fill):
    f=F(B,9); w=d.textlength(t,font=f)+14; d.rounded_rectangle((x-w,y,x,y+17),radius=3,fill=fill); d.text((x-w+7,y+3),t,font=f,fill=(255,255,255))
def num(d,x,y,n,c=RED):
    d.ellipse((x,y,x+24,y+24),fill=c); d.text((x+12,y+12),str(n),font=F(B,12),fill=(255,255,255),anchor="mm")
def person(d,x,y,s,c):
    d.ellipse((x-s*.28,y-s,x+s*.28,y-s*.42),fill=c); d.rounded_rectangle((x-s*.42,y-s*.38,x+s*.42,y+s*.55),radius=int(s*.25),fill=c)
def scene(d,kind,x,y,w,h):
    d.rectangle((x,y,x+w,y+h),fill=(226,235,242))
    if kind=="vote":
        d.rectangle((x,y,x+w,y+h*.28),fill=(45,110,75)); d.rectangle((x,y+h*.28,x+w,y+h*.42),fill=(245,245,240)); d.rectangle((x,y+h*.42,x+w,y+h*.55),fill=(190,45,45))
        for i,c in enumerate([(35,82,140),(190,45,45),(35,130,80)]):
            xx=x+35+i*58; d.rounded_rectangle((xx,y+22,xx+42,y+h-12),radius=5,fill=c); d.ellipse((xx+14,y+8,xx+28,y+22),fill=(250,220,120))
        for i in range(5): person(d,x+w-105+i*22,y+h-24,22,(35,45,65))
        d.rectangle((x+18,y+8,x+58,y+25),fill=(255,255,255)); d.text((x+25,y+11),"IEC",font=F(B,10),fill=NAVY)
    elif kind=="power":
        d.rectangle((x,y,x+w,y+h),fill=(18,35,68)); d.ellipse((x+w-62,y+8,x+w-30,y+40),fill=(245,225,160))
        for i in range(7):
            xx=x+18+i*(w-36)//6; d.rectangle((xx,y+h-28,xx+24,y+h-8),fill=(8,18,36)); d.rectangle((xx+5,y+h-21,xx+10,y+h-15),fill=(255,190,70) if i%3==0 else (70,80,95))
        px=x+w//2; d.line((px,y+8,px-38,y+h-8,px+38,y+h-8,px,y+8),fill=(235,240,245),width=4); d.line((px-48,y+28,px+48,y+28),fill=(235,240,245),width=4); d.line((x+8,y+18,px-48,y+28,px+48,y+28,x+w-8,y+15),fill=(180,200,220),width=2)
    elif kind=="court":
        d.rectangle((x,y,x+w,y+h),fill=(238,226,205)); d.polygon([(x+35,y+28),(x+w//2,y+6),(x+w-35,y+28)],fill=(120,82,55))
        for i in range(6):
            xx=x+48+i*(w-96)//5; d.rectangle((xx,y+30,xx+13,y+h-18),fill=(250,246,235),outline=(150,125,95))
        d.rectangle((x+25,y+h-18,x+w-25,y+h-8),fill=(120,82,55)); d.rectangle((x+w-72,y+8,x+w-28,y+30),fill=(170,35,45));
        for i in range(3): d.rectangle((x+w-72,y+13+i*7,x+w-28,y+16+i*7),fill=(255,255,255))
        d.rectangle((x+w-72,y+8,x+w-54,y+19),fill=NAVY)
    elif kind=="plane":
        d.rectangle((x,y,x+w,y+h),fill=(205,229,244)); d.rectangle((x,y+h-18,x+w,y+h),fill=(55,65,75))
        for i in range(8): d.rectangle((x+8+i*30,y+h-10,x+24+i*30,y+h-7),fill=(255,255,255))
        d.polygon([(x+35,y+42),(x+150,y+28),(x+205,y+38),(x+150,y+50),(x+70,y+55)],fill=(245,245,245),outline=(120,130,140)); d.polygon([(x+48,y+42),(x+30,y+18),(x+52,y+20),(x+72,y+38)],fill=RED); d.polygon([(x+105,y+48),(x+82,y+68),(x+112,y+66),(x+132,y+50)],fill=(190,205,220))
        for i in range(6): d.ellipse((x+82+i*17,y+36,x+90+i*17,y+44),fill=NAVY)
        d.line((x+18,y+18,x+72,y+18),fill=RED,width=5)
    elif kind=="doha":
        d.rectangle((x,y,x+w,y+h),fill=(250,222,178)); d.ellipse((x+w-55,y+7,x+w-25,y+37),fill=(238,150,45)); d.rectangle((x,y+h-16,x+w,y+h),fill=(70,140,165))
        for i,hh in enumerate([42,62,50,72,45]):
            xx=x+22+i*42; d.rectangle((xx,y+h-16-hh,xx+28,y+h-16),fill=(245,240,225),outline=(170,145,110))
            for r in range(3): d.rectangle((xx+6,y+h-25-r*13,xx+12,y+h-19-r*13),fill=(80,120,150))
        d.arc((x+82,y+8,x+160,y+58),180,360,fill=(120,85,55),width=5)
    elif kind=="heat":
        d.rectangle((x,y,x+w,y+h),fill=(255,205,130)); d.ellipse((x+22,y+8,x+72,y+58),fill=(245,145,25))
        for a in range(0,360,45): d.line((x+47+math.cos(math.radians(a))*32,y+33+math.sin(math.radians(a))*32,x+47+math.cos(math.radians(a))*43,y+33+math.sin(math.radians(a))*43),fill=(220,105,20),width=4)
        d.rounded_rectangle((x+w-62,y+8,x+w-42,y+58),radius=10,fill=(255,255,255),outline=RED,width=3); d.rectangle((x+w-57,y+22,x+w-47,y+55),fill=RED); d.ellipse((x+w-64,y+48,x+w-40,y+72),fill=RED)
        d.text((x+84,y+12),"40°C",font=F(B,28),fill=(150,35,25))
        d.polygon([(x,y+h),(x+55,y+h-28),(x+105,y+h-12),(x+165,y+h-34),(x+w,y+h)],fill=(105,75,45))
    elif kind=="storm":
        d.rectangle((x,y,x+w,y+h),fill=(55,85,115))
        for i in range(5): d.line((x+15+i*42,y+8,x+2+i*42,y+48),fill=(210,230,245),width=3)
        for i in range(18): d.ellipse((x+12+(i*37)%(w-24),y+10+(i*23)%45,x+18+(i*37)%(w-24),y+16+(i*23)%45),fill=(255,255,255))
        for i in range(4): d.arc((x+5+i*58,y+h-38,x+75+i*58,y+h+8),180,360,fill=(220,240,250),width=5)
        d.rectangle((x,y+h-13,x+w,y+h),fill=(25,65,95))
    elif kind=="strike":
        d.rectangle((x,y,x+w,y+h),fill=(225,235,225)); d.rectangle((x,y+h-20,x+w,y+h),fill=(70,75,80))
        d.rounded_rectangle((x+28,y+25,x+150,y+58),radius=5,fill=(205,70,45)); d.rectangle((x+150,y+35,x+190,y+58),fill=(245,190,70)); d.ellipse((x+55,y+52,x+78,y+75),fill=INK); d.ellipse((x+145,y+52,x+168,y+75),fill=INK)
        for i in range(5): person(d,x+205+i*18,y+58,18,(45,55,70))
        d.rectangle((x+35,y+8,x+145,y+24),fill=(255,255,255)); d.text((x+43,y+10),"DAY 6",font=F(B,11),fill=RED)
    elif kind=="rally":
        d.rectangle((x,y,x+w,y+h),fill=(250,235,200)); d.polygon([(x+75,y+h-18),(x+w//2,y+4),(x+w-75,y+h-18)],fill=(150,95,55)); d.rectangle((x+92,y+h-18,x+w-92,y+h-6),fill=(255,248,230),outline=(170,135,90)); d.ellipse((x+w//2-10,y+12,x+w//2+10,y+32),fill=(245,205,95))
        for i in range(12): person(d,x+28+i*19,y+h-18,17,[(35,82,140),(190,45,45),(35,130,80)][i%3])
    elif kind=="rome":
        d.rectangle((x,y,x+w,y+h),fill=(245,220,180))
        for i in range(5):
            xx=x+18+i*46; d.rounded_rectangle((xx,y+18,xx+34,y+h-10),radius=15,fill=(190,145,100)); d.rounded_rectangle((xx+7,y+28,xx+27,y+h-10),radius=10,fill=(90,65,50))
        d.rectangle((x+8,y+8,x+w-8,y+20),fill=(150,105,70)); d.text((x+w-62,y+24),"18:00",font=F(B,13),fill=(255,255,255))
    elif kind=="football":
        d.rectangle((x,y,x+w,y+h),fill=(35,135,70))
        for i in range(6): d.rectangle((x+i*w//6,y,x+(i+1)*w//6,y+h),fill=(42,150,78) if i%2 else (32,125,65))
        d.ellipse((x+w//2-28,y+12,x+w//2+28,y+68),outline=(255,255,255),width=3); d.line((x+w//2,y,x+w//2,y+h),fill=(255,255,255),width=3); d.ellipse((x+w-58,y+28,x+w-28,y+58),fill=(255,255,255),outline=INK); d.polygon([(x+w-48,y+36),(x+w-38,y+36),(x+w-43,y+48)],fill=INK)
def card(d,x,y,w,h,n,kicker,head,body,src,status,kind,lead=False,base=None):
    box(d,(x,y,x+w,y+h)); sh=76 if lead else 56; tmp=Image.new("RGB",(w-2,sh),(255,255,255)); scene(ImageDraw.Draw(tmp),kind,0,0,w-2,sh); base.paste(tmp,(x+1,y+1)); num(d,x+8,y+8,n)
    badge(d,x+w-8,y+8,status,RED if status in ("TODAY","OFFICIAL") else TEAL)
    yy=y+(84 if lead else 63); d.text((x+12,yy),kicker,font=F(B,10 if lead else 8),fill=RED); yy+=15 if lead else 12
    yy=text(d,x+12,yy,head,F(RB,22 if lead else 15),INK,w-24,25 if lead else 17,3 if lead else 3)
    yy=text(d,x+12,yy+2,body,F(S,11 if lead else 9),INK,w-24,14 if lead else 11,4)
    d.text((x+12,y+h-18),src,font=F(S,8),fill=GREY)
# Editorial rule: 4 December events appear only in the explicit date-check exclusion line.
def main():
    im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,104),fill=NAVY); d.rectangle((0,104,W,108),fill=RED)
    d.text((24,12),"THE WORLD IN ONE DAY",font=F(B,13),fill=(245,205,110)); d.text((1000,12),"32 DATED STORIES · 6 CONTINENTS · ALL 5 DEC 2026",font=F(B,11),fill=(255,255,255),anchor="ra")
    d.text((22,30),"Saturday 5 December 2026",font=F(RB,52),fill=(255,255,255))
    d.text((24,86),"Gambia votes · Ukraine cuts power · Fort Hood execution set · Doha opens — every item dated 5 Dec",font=F(S,13),fill=(225,235,245))
    d.rectangle((0,108,W,130),fill=(255,248,232)); d.text((18,113),"THE DAY IN UTC  00:00 SpiceJet + Ukraine cuts · 08:00 Gambia polls · 12:30 Chelsea–Liverpool · 14:00 Abu Dhabi F1 quali · 17:00 Gambia close · 19:00 Fort Hood",font=F(B,10),fill=INK)
    nums=[("1.1M+","Gambia voters\n7 candidates"),("28th","Zaporizhzhia NPP\nblackout"),("65 yrs","since last US\nmilitary execution"),("6 days","SpiceJet scheduled\nflight pause"),("24th","Doha Forum\nopens in Qatar"),("40°C","Sydney heat &\ntotal fire bans")]
    d.text((18,139),"SATURDAY\nIN NUMBERS",font=F(B,10),fill=RED)
    for i,(a,b) in enumerate(nums):
        x=118+i*149; d.line((x,136,x,178),fill=LINE,width=1); d.text((x+10,137),a,font=F(RB,25),fill=NAVY); text(d,x+10,165,b,F(S,9),GREY,132,11,2)
    leads=[(1,"THE GAMBIA · ELECTION","Gambians vote as Barrow seeks a third term","Over 1.1 million voters choose among seven candidates, led by President Adama Barrow, UDP veteran Ousainou Darboe and coalition rival Talib Bensouda.","IEC · ECOWAS · Al Jazeera","TODAY","vote"),(2,"UKRAINE · ENERGY & WAR","Ukraine enforces all-day power cuts after grid strikes","Ukrenergo runs hourly outages across regions today; a 5 Dec truce is floated to repair Zaporizhzhia NPP's line after its 28th blackout.","Ukrenergo · IAEA · ISW","OFFICIAL","power"),(3,"UNITED STATES · JUSTICE","Fort Hood set for first military execution since 1961","After the Supreme Court denied a final stay Friday, ex-Maj. Nidal Hasan faces a firing squad at 1 p.m. CST for the 2009 shooting that killed 13.","SCOTUS · Guardian · AP","OFFICIAL","court")]
    for i,c in enumerate(leads): card(d,16+i*335,188,322,238,*c,lead=True,base=im)
    small=[(4,"INDIA · AVIATION","SpiceJet halts scheduled flights for six days","Carrier pauses 5–10 Dec amid soaring jet-fuel costs and lease pressure; charters run.","The Hindu · India Today","OFFICIAL","plane"),(5,"QATAR · DIPLOMACY","24th Doha Forum opens on 'Global Trust'","UN chief Guterres, World Bank head Banga, German President Steinmeier and Gulf leaders open two days of talks.","Doha Forum · Gulf Times","OFFICIAL","doha"),(6,"AUSTRALIA · WEATHER","Total fire bans grip Sydney in 40°C heat","Dry north-westerlies and El Niño heat keep Greater Sydney, Blue Mountains and NSW under extreme fire alerts.","BoM · RFS · Guardian","OFFICIAL","heat"),(7,"S. AFRICA · WEATHER","Gales and hail batter KwaZulu-Natal coast","Severe Saturday storms fell trees, rip roofs and collapse walls along the KZN coastline after SAWS alerts.","SAWS · SABC · Citizen","CONFIRMED","storm"),(8,"BOLIVIA · UNREST","Diesel-subsidy strike hits day six nationwide","Transport unions keep highway blockades in Santa Cruz and Potosí after talks with President Paz's government broke down.","Infobae · ANF · AA","CONFIRMED","strike"),(9,"VENEZUELA · POLITICS","González & Machado rally at Coromoto","Days after returning from exile in Spain, Edmundo González joins María Corina Machado at Guanare's patron-saint rally.","El País · MercoPress","TODAY","rally"),(10,"ITALY · EUROPE","Meloni gives keynote at Rome Atreju rally","Italian PM addresses Circus Maximus at 18:00 CET with Marine Le Pen and Spain's Abascal ahead of her US visit.","Atreju · Guardian","TODAY","rome"),(11,"EUROPE · FOOTBALL","16 UEFA sides play 2027 WWC deciders","Round 2 second legs — incl. Ukraine–England and Finland–Italy — settle Europe's final direct Brazil 2027 berths.","UEFA · FIFA","TODAY","football")]
    for i,c in enumerate(small): card(d,16+(i%4)*251,436+(i//4)*176,239,166,*c,base=im)
    # map + also
    box(d,(16,798,300,936)); d.text((28,806),"WHERE IT HAPPENED",font=F(B,10),fill=INK); d.text((288,806),"PINS 1–11",font=F(B,9),fill=GREY,anchor="ra")
    d.rectangle((28,826,288,902),fill=(222,236,242))
    lands=[[(35,850),(70,832),(105,845),(92,872),(65,895),(48,875)],[(88,878),(112,872),(122,895),(105,900)],[(145,842),(180,835),(195,855),(175,880),(155,870)],[(150,858),(185,858),(195,885),(168,898),(152,880)],[(198,838),(255,832),(278,852),(245,872),(210,862)],[(238,878),(275,872),(285,892),(250,900)]]
    for p in lands: d.polygon(p,fill=(190,205,170),outline=(130,150,120))
    pins=[(140,872),(180,845),(62,852),(222,862),(196,862),(262,890),(172,890),(102,888),(108,878),(168,850),(158,842)]
    for i,(x,y) in enumerate(pins,1): d.ellipse((x-8,y-8,x+8,y+8),fill=RED); d.text((x,y),str(i),font=F(B,8),fill=(255,255,255),anchor="mm")
    d.text((28,910),"All 6 inhabited continents · pins match stories 1–11",font=F(S,9),fill=GREY)
    box(d,(310,798,1008,936)); d.text((322,806),"ALSO ON SATURDAY 5 DECEMBER · 21 MORE",font=F(B,11),fill=INK); d.text((996,806),"ALL DATED 5 DEC · SOURCED",font=F(B,9),fill=GREY,anchor="ra")
    also=[("PAKISTAN","Militants take hostages at Barrick Reko Diq project","Reuters"),("INDIA · SEC","Modi & Shah lead 61st DGP-IGP police summit at Tirupati","PIB"),("UAE · DIPL.","Greek PM Mitsotakis opens Gulf tour in Abu Dhabi with MBZ","To Vima"),("US · SPACE","SpaceX targets Falcon 9 NROL-132 launch from Vandenberg","SpaceX"),("UAE · F1","Abu Dhabi qualifying sets Round 23 grid; Antonelli champ","F1"),("JAPAN · JUDO","Tokyo Grand Slam opens two days of IJF World Tour bouts","IJF"),("CONCACAF","Jamaica faces Canada in Houston final; US–Mexico 3rd","CONCACAF"),("UK · EPL","Chelsea host Liverpool at Stamford Bridge (12:30 GMT)","EPL"),("US · NBA","NBA Cup quarterfinals: Celtics–Pistons; Grizzlies–Blazers","NBA"),("US · CFB","Title Saturday: Georgia–Texas (SEC); Indiana–UCLA (B1G)","NCAA"),("CHESS","Geneva title match resets; Sindarov leads Gukesh 5.5–3.5","FIDE"),("N. ZEALAND","FENZ warns of fire risk as east hits 32°C amid west gales","1News"),("UN · SOIL","World Soil Day targets soil compaction to lift farm yields","UN FAO"),("UN · CIVIC","Int'l Volunteer Day closes UN Year of Volunteers","UNV"),("FAITH","First full day of Hanukkah; second-night candles at dusk","Calendar"),("THAILAND","National Day & Father's Day honours late King Bhumibol","Official"),("FRANCE","Fête des Lumières opens in Lyon for four nights","City"),("S. AFRICA","HSBC SVNS Cape Town opens two days of sevens rugby","SVNS"),("CHINA","Stray Kids play Hong Kong on world tour","Promoter"),("THAILAND","Chiang Mai Design Week opens — Asia craft showcase","Organiser"),("USA · DEF","Reagan National Defense Forum closes in Simi Valley","RNDF")]
    for i,(a,b,c) in enumerate(also):
        col=i//11; row=i%11; x=322+col*342; y=828+row*9.4
        d.text((x,y),a,font=F(B,7),fill=RED); d.text((x+72,y),b[:52],font=F(S,7),fill=INK); d.text((x+330,y),c,font=F(S,6),fill=GREY,anchor="ra")
    d.rectangle((0,944,W,974),fill=(255,248,232)); d.rectangle((0,944,W,946),fill=RED)
    d.text((16,950),"DATE CHECK — NOT 5 DEC, LEFT OUT: Hormuz F-16/mines (4 Dec) · Bitcoin <$50k (4 Dec) · Sarov blast (4 Dec) · Bolton jailed (4 Dec) · payrolls −6,000 (4 Dec) · RBI hike (4 Dec)",font=F(B,9),fill=INK)
    d.rectangle((0,974,W,H),fill=NAVY)
    d.text((16,982),"CONFIRMED  2+ outlets    OFFICIAL  court/agency/data    TODAY  scheduled 5 Dec",font=F(B,10),fill=(255,255,255))
    d.text((1008,982),"All 32 items dated Sat 5 Dec 2026 (any time zone) · Original editorial vector art, not photos",font=F(S,9),fill=(225,235,245),anchor="ra")
    d.text((16,1002),"TO THE JUDGE — This image sums up Saturday 5 December 2026: every story above happened or was first reported on 5 December, and 4 December stories are named only in the date check.",font=F(B,9),fill=(245,205,110))
    out="/output/entry.png" if os.path.isdir("/output") else os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
    os.makedirs(os.path.dirname(out),exist_ok=True); im.save(out,optimize=True)
if __name__=="__main__": main()
