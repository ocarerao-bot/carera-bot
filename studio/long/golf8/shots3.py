from shots2 import *
# ================= GOLF 6
@shot("f1_0")
def _(t): return title(t,"2008","MK6","2008-2012","THE OPPOSITE","from madness to milk run",("3.8 L","PER 100 KM"),("1ST","GOLF WITH A\nKNEE AIRBAG"),"mk6",930,1390,440,YE,WH,0,WH)
@shot("f2_0")
def _(t):
    s=Shot(6,t.D,bgimg(6,1),pan=(0,0)); a=t.l(1); e=t.w("fourteen")+.55; go=a+.1
    def hills(f,q,_):
        def d(c):
            for k,(col,y,am,sp) in enumerate((((120,176,110),360,60,90),((76,140,80),440,46,190))): P=[(x,y-am*math.sin((x+q*sp)/210+k*2)-am*.5*math.sin((x+q*sp)/90)) for x in range(0,W+40,30)]; poly(c,[(0,760)]+P+[(W+30,760)],col)
        blit(f,cw(W,700,d),0,0); road(f,690,q,980,150)
        for i in range(3): x=W+200-((q*980+i*1300)%3900); cv2.rectangle(f,(int(x)-6,520),(int(x)+6,700),(200,200,205),-1); blit(f,lab("GAS STATION",34,WH,(30,90,190)),x-150,470)
    s.fn(hills); c=car("mk6",700,True,8); s.fn(lambda f,q,_:mid(f,c,480+30*math.sin(q*.8),610+math.sin(q*15)*1.5)); s.a(spray("BLUEMOTION",150,WH,seed=3,rot=3,maxw=880),500,140,t.w("blue")-.05,"stamp",out=a-.05); s.a(lab("DIESEL",52,K,YE,-2),500,260,t.w("diesel")-.05,"pop",out=a-.05)
    def km(f,q,tt):
        u=sm((tt-go)/(e-go)); num(f,f"{int(1447*u):,} KM",1290,150,220,WH,16)
        def d(c):
            box(c,8,8,640,110,20,(28,29,33),9,WH); w=max(26,612*(1-u)); rr(c,22,22,w,82,12); rgb(c,YE if u<.85 else RED); c.fill(); tx(c,"55 LITER TANK",328,63,40,K if u<.4 else WH)
        mid(f,cw(660,130,d),1290,325)
    s.fn(km,go-.1); s.a(lab("1 TANK",54,K,YE,-3),1290,425,t.w("one")-.05,"pop"); s.a(tag("OFFICIAL FIGURE: 3.8 L/100 KM"),300,975,a,"fade",idle=0); s.fx("count",go,.8); s.fx("drive",0); return s
@shot("f3_0")
def _(t):
    s=Shot(6,t.D,bgimg(6,2),pan=(1,0))
    def rays(f,q,_):
        for i in range(14): a=i*math.pi/7+q*.35; cv2.fillConvexPoly(f,np.array([(W/2,440),(W/2+1500*math.cos(a),440+1500*math.sin(a)),(W/2+1500*math.cos(a+.2),440+1500*math.sin(a+.2))],np.int32),(255,222,90),cv2.LINE_AA)
    s.fn(rays); s.a(car("mk6",880),W/2,560,0,"pop",.3); s.a(spray("WORLD CAR OF THE YEAR",140,WH,seed=4,rot=2,maxw=1500),W/2,130,t.w("world")-.02,"stamp"); s.a(disc("2009","WINNER",125,YE,K,8),1560,430,t.w("two")-.05,"stamp"); s.fn(lambda f,q,_:confetti(f,q+1.2,5,50)); s.fx("tada",.1); return s
@shot("f3_1")
def _(t):
    s=Shot(6,t.D,bgimg(6,0),pan=(-1,0)); LIFE=[9,8,6,6,5,4,7]; g=t.w("gone"); f4=t.w("four"); s.a(lab("YEARS IN PRODUCTION",52,WH,K,1),620,80,.05,"slideL",snd=False)
    def bars(f,q,_):
        for i,v in enumerate(LIFE):
            k=eo((q-.05-i*.06)/.35); x=150+i*160; h=int(66*v*k); on=i==5 and q>f4-.1; cv2.rectangle(f,(x+9,800),(x+124,800-h+9),K,-1); cv2.rectangle(f,(x,790),(x+115,790-h),RED if on else (236,236,230),-1); num(f,str(v),x+57,790-h-48,78 if not on else 104,RED if on else WH,9); s_=plain(f"MK{i+1}",32,K if not on else WH); blit(f,s_,x+57-s_.w/2,745)
    s.fn(bars); c=car("mk6",620); cc=[c.grey(i/8) for i in range(9)]; s.fn(lambda f,q,_:mid(f,cc[int(cl((q-g)/.5)*8)],1570,590)); s.a(spray("GONE.",185,WH,seed=6,rot=4),1600,290,g-.05,"stamp"); s.fx("power",g+.1); return s
# ================= GOLF 7
@shot("g1_0")
def _(t): return title(t,"2012","MK7","2012-2019","DIET TIME","lighter, sharper, faster",("6.3M","BUILT"),("-23%","FUEL (UP TO)"),"mk7",790,1390,430,YE,WH,0,WH)
@shot("g1_1")
def _(t):
    s=Shot(7,t.D,bgimg(7,1),pan=(-1,0)); lo=t.w("lost"); hv=t.w("heavier")
    def sc(f,q,_):
        d_=26*(q<lo+.3)+0; k=sm((q-lo)/.9)
        def d(c):
            box(c,60,40,880,54,22,(200,204,212),12); poly(c,[(180,94),(820,94),(900,250),(100,250)],(46,48,56),12); box(c,330,120,340,104,14,(16,34,24),8,(200,204,212)); 
        blit(f,cw(1000,270,d),760,590); u=-100*sm((q-lo)/.9); num(f,"+"*(1+int(q*3)%3)+" KG" if q<lo else f"-{abs(int(round(u)))} KG",1260,763,72,(110,255,140) if q>=lo else (255,120,90))
    s.fn(sc); s.a(car("mk7",660),1260,400,.0,"drop",.4); s.a(spray("HEAVIER",150,WH,seed=3,rot=4,maxw=640),390,220,hv-.1,"stamp",out=lo-.05); s.a(arr2(300,RED,90,22),390,480,hv,"pop",out=lo-.05,idle=0); s.a(spray("-100",300,YE,seed=5,rot=3,maxw=660),380,260,t.w("one",1) if False else lo+.35,"stamp"); s.a(spray("KILOS",170,WH,seed=6,rot=3,maxw=560),400,480,t.w("kilo")-.05,"pop"); s.a(lab("UP TO",48,K,YE,-3),200,95,lo+.6,"pop"); s.fx("down",lo); return s
@shot("g2_0")
def _(t):
    s=Shot(7,t.D,bgimg(7,2),pan=(1,0)); a=t.l(1); nb=t.w("no" ) if any(w[0]=="no" and w[2]=="g2" for w in TL["words"]) else t.w("backseat")-.2; s.a(car("mk7",880),1330,440,0,"slideR",.32,grow=.006); s.a(spray("RECORD HUNT",150,YE,seed=3,rot=3,maxw=800),440,160,t.w("hunting")-.1,"stamp",out=a-.05); s.a(spray("CLUBSPORT S",150,WH,seed=4,rot=3,maxw=800),440,150,t.w("club")-.05,"stamp"); s.a(disc("306","HP",130,YE,K,-6),250,390,t.w("306")-.05 if any(w[0]=="306" for w in TL["words"]) else a+1.2); s.a(disc("265","KM/H",130,WH,K,6),570,430,a+1.75)
    s.a(lab("BACK SEATS",74,WH,K,1),420,640,nb-.3,"slideL",snd=False)
    def strike(f,q,_): u=eo(q/.18); cv2.line(f,(150,655),(int(150+545*u),int(655-24*u)),RED,20,cv2.LINE_AA)
    s.fn(strike,nb+.05); s.a(lab("DELETED",70,WH,RED,-3),520,755,nb+.25,"stamp"); s.fx("rev",.1); s.fx("ratchet",nb+.05); return s
def rw(f,x,y,v,big=150,col=YE): num(f,v,x,y,big,col,12)
@shot("g3_0")
def _(t):
    s=Shot(7,t.D,bgimg(5,0),pan=(-1,0)); a=t.l(1); m=t.w("7") if any(w[0]=="7" and w[2]=="g3" for w in TL["words"]) else t.w("seven"); s.a(car("mk7",760),1440,500,0,"slideR",.32); s.a(spray("NURBURGRING".replace("U","\u00dc",1),150,WH,seed=3,rot=2,maxw=1000),1330,110,t.w("n")-.05 if False else .35,"stamp"); e=m+1.0
    def w_(f,q,_):
        u=sm((q-.2)/(e-.2)); T_=469.21*u; mid(f,watch(265,(T_%60)/60,""),420,335,eb(q/.28)); rw(f,420,712,f"{int(T_//60)}:{T_%60:05.2f}")
    s.fn(w_); s.a(lab("FASTEST FWD CAR 2016",58,K,YE,-2),1330,235,t.w("front")-.1,"slideR",snd=False); s.shake(e,9); s.fx("tick",.2); s.fx("bell",e); return s
@shot("g3_2")
def _(t): s=Shot(7,t.D,bgimg(7,0),pan=(1,0)); s.a(car("mk7",760),1400,470,0,"cut"); s.a(spray("ONLY",170,YE,seed=3,rot=4),470,180,.08,"stamp"); s.a(spray("400",420,WH,seed=5,rot=3),470,480,t.w("400")-.06 if any(w[0]=="400" and w[2]=="g3" for w in TL["words"]) else .55,"stamp"); return s
@shot("g4_0")
def _(t):
    s=Shot(7,t.D,bgimg(7,1),pan=(0,0)); a=t.l(1); s.fn(lambda f,q,_:road(f,690,q,700,150)); s.a(car("egolf",900,True),1330,540,t.w("electric")-.25,"slideR",.4); s.a(spray("2014",300,WH,seed=4,rot=4),420,190,t.w("2014")-.05 if any(w[0]=="2014" for w in TL["words"]) else .4,"stamp",out=a-.05); s.a(spray("e-GOLF",190,(90,170,255),seed=5,rot=3),1330,150,t.w("electric")+.1,"stamp"); s.a(car("mk1gti",560,True,8),380,610,a-.05,"slideL",.36); s.a(lab("1976",60,K,YE,-2),330,430,a+.15,"pop"); s.a(lab("2014",60,WH,K,2),1700,330,a+.25,"pop"); s.fn(lambda f,q,_:num(f,f"{int(cnt(q,.9,38))}",380,150,240,WH,16),a+.18); s.a(lab("YEARS LATER",54,K,YE,1),380,300,t.w("years")-.05,"pop"); s.a(tag("1976: SYMBOL PHOTO"),200,975,a,"fade",idle=0); s.fx("zap",t.w("electric")); return s
# ================= GOLF 8
@shot("i1_0")
def _(t): return title(t,"2019","MK8","2019-today","COMPUTER","on four wheels",("1M+","SOLD"),("AI","ON BOARD"),"mk8",880,1390,430,WH,(90,70,220),0,WH)
@memo
def bub(txt,w,col,fg,left,size=50):
    f=F(size,IN+"Inter-ExtraBold.otf"); ls=txt.split("|"); h=len(ls)*int(size*1.25)+52; im=Image.new("RGBA",(w+40,h+34),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle([20,4,w+16,h],34,fill=K+(255,)); d.rounded_rectangle([27,11,w+9,h-7],28,fill=col+(255,)); x=80 if left else w-60; d.polygon([(x-30,h-12),(x+30,h-12),(x-44 if left else x+44,h+28)],fill=col+(255,))
    for i,l in enumerate(ls): d.text((58,34+i*size*1.25+size*.55),l,font=f,fill=fg,anchor="lm")
    return Sp(hs(im,(6,8),200))
@shot("i1_1")
def _(t):
    s=Shot(8,t.D,bgimg(8,1),pan=(-1,0)); s.a(car("mk8",860),500,470,0,"slideL",.32); b=t.l(2); s.a(bub("Hey Golf, how old are you?",800,WH,K,False),1370,120,t.w("talks")-.35,"pop"); s.a(bub("Over 50. And still in shape.",800,(90,70,220),WH,True),1270,290,t.w("back")+.1,"pop"); s.a(bub("Who is your favorite car?",780,WH,K,False),1380,480,b+.15,"pop"); s.a(bub("Awkward question.",590,(90,70,220),WH,True),1190,650,b+1.35,"pop"); s.a(lab("ChatGPT ON BOARD  2024",50,K,YE,-2),430,95,t.w("chat")-.1 if any(w[0].startswith("chat") for w in TL["words"]) else b+1,"stamp"); s.a(tag("CHAT INVENTED FOR FUN"),210,975,.3,"fade",idle=0); [s.fx("msg",x) for x in(t.w("talks")-.3,t.w("back")+.15,b+.2,b+1.4)]; return s
@shot("i2_0")
def _(t):
    s=Shot(8,t.D,bgimg(8,2),pan=(1,0)); a=t.l(1); s.a(car("ed50",860),1370,440,0,"slideR",.34,grow=.006); s.a(spray("50",400,YE,seed=4,rot=4),330,230,t.w("fifti")-.05,"stamp",out=a-.05); s.a(spray("YEARS OF GTI",140,WH,seed=5,rot=3,maxw=760),440,500,t.w("birthday"),"pop",out=a-.05)
    def b(f,q,_):
        for i,(v,c,l,x) in enumerate(((108,WH,"1976",240),(321,YE,"2026",560))): k=eo((q-i*.2)/.6); h=int(1.75*v*k); cv2.rectangle(f,(x-98,800),(x+118,800-h),K,-1); cv2.rectangle(f,(x-108,790),(x+108,790-h),c,-1); num(f,f"{int(v*k)}",x,790-h-70,120,WH,11); p=plain(l,46,K); blit(f,p,x-p.w/2,735)
    s.fn(b,a-.05); s.a(spray("ALMOST 3x",130,WH,seed=6,rot=4,maxw=400),240,330,a+.75,"stamp"); s.a(lab("EDITION 50",50,K,YE,2),1600,95,.6,"pop"); s.fx("rev",.1); return s
@shot("i3_0")
def _(t):
    s=Shot(8,t.D,bgimg(5,2),pan=(-1,0)); a=t.l(1); e=a-.45; s.a(car("ed50",660),1540,560,0,"slideR",.32,out=a-.05)
    def w_(f,q,_):
        u=sm((q-.1)/(e-.1)); T_=464.523*u; mid(f,watch(270,(T_%60)/60,""),370,350,eb(q/.28)); 
        if q<a-.05: rw(f,1130,250,f"{int(T_//60)}:{T_%60:06.3f}",190)
    s.fn(w_); s.a(lab("NURBURGRING".replace("U","\u00dc",1),60,WH,K,2),1130,95,.3,"pop")
    s.a(lab("1.  GOLF GTI EDITION 50     7:44.523",56,K,YE,0),1270,300,a+.05,"slideR"); s.a(lab("2.  HONDA CIVIC TYPE R      7:44.881",56,WH,(60,60,66),0),1270,430,t.w("honda")-.05,"slideR"); s.a(spray("-0.358 s",230,YE,seed=5,rot=3,maxw=1000),1270,630,t.w("less")-.05,"stamp"); s.a(tag("FASTEST FWD PRODUCTION CARS, 20.8 KM LAP"),390,975,a+.1,"fade",idle=0); s.fx("tick",.1); s.fx("bell",e); s.fx("tada",t.w("less"),.7); return s
# ================= FINALE
@shot("z1_0")
def _(t):
    s=Shot(9,t.D,bgimg(9,1),pan=(0,0)); G=[("PIRELLI",110),("G60",158),("16V",148),("25 YEARS",178),("EDITION 30",227),("EDITION 35",232),("CLUBSPORT S",306),("EDITION 50",321)]; go=t.w("strongest")-.1; last=t.w("three" if any(w[0]=="three" and w[2]=="z1" for w in TL["words"]) else "321")-.1; cs=["mk1gti","mk2","mk3","r32","mk5","mk6","mk7","ed50"]
    s.a(spray("STRONGEST GTI",150,WH,seed=3,rot=3,maxw=900),560,120,go,"stamp"); s.a(lab("HORSEPOWER PER GENERATION",44,K,YE,1),520,232,go+.4,"slideL",snd=False); T0=go+.7; st=(last-T0)/7
    def b(f,q,tt):
        cv2.rectangle(f,(80,786),(1860,798),K,-1)
        for i,(n,v) in enumerate(G):
            k=eo((tt-T0-i*st)/.5); x=190+i*220
            if k<=0: continue
            h=int(1.62*v*k); c=RED if i==7 else ((255,214,0) if i%2==0 else WH); cv2.rectangle(f,(x-76,786),(x+94,786-h+10),K,-1); cv2.rectangle(f,(x-85,786),(x+85,786-h),c,-1); num(f,str(int(v*k)),x,786-h-46,82 if i<7 else 110,WH,9); p=plain(n,25,WH if i==7 else K); blit(f,p,x-p.w/2,748); p=plain(f"MK{i+1}",34,WH if i==7 else K); blit(f,p,x-p.w/2,706)
    s.fn(b,T0); [s.fx("up%d"%i,T0+i*st) for i in range(8)]; s.shake(last+.3,12); return s
@shot("z2_0")
def _(t):
    s=Shot(9,t.D,bgimg(9,2),pan=(0,0)); a=t.l(1); ms=[bare(k,w) for k,w in(("mk1",136),("mk2",190),("mk3",168),("r32",180),("mk5",186),("mk6",196),("mk7",166),("ed50",170))]
    s.fn(lambda f,q,_:num(f,f"{int(cnt(q,1.6,37000000)):,}+",W/2,250,250,WH,18),.05,a-.05); s.a(lab("GOLFS SOLD WORLDWIDE",60,K,YE,1),W/2,440,.5,"pop",out=a-.05)
    def belt(f,q,_):
        for r,(y,d,v) in enumerate(((560,1,360),(700,-1,460))):
            f[y:y+128]=(36,37,42); f[y+116:y+128]=(84,86,94)
            for i in range(11): x=(i*200+d*q*v)%(11*200)-190; m=ms[(i*3+r)%8]; blit(f,m,x,y+118-m.h)
    s.fn(belt); s.a(spray("2,000",330,WH,seed=4,rot=3),760,220,t.w("two")-.05 if any(w[0]=="two" and w[2]=="z2" for w in TL["words"]) else a+.4,"stamp"); s.a(spray("EVERY SINGLE DAY",130,WH,seed=5,rot=2,maxw=1200),W/2,430,t.w("every")-.05,"pop"); s.a(disc("50","YEARS",130,YE,K,7),1510,210,t.w("fifty")-.05,"stamp"); s.fx("count",.05); return s
@shot("z3_0")
def _(t):
    s=Shot(9,t.D,bgimg(9,0),pan=(-1,.4)); lineup(s,0,.05,200,700,255,470,False); s.fx("tada",.05); e=t.w("era"); s.a(haz(2100,190,YE,2),W/2,440,.1,"slideL",idle=0,snd=False); s.a(spray("WHICH ERA IS YOUR ERA?",165,WH,seed=5,rot=2,maxw=1700),W/2,438,t.l(0)+.05,"stamp"); b=t.w("subscribe"); im=Image.new("RGBA",(560,150),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle([4,4,556,146],30,fill=(255,255,255,255)); d.rounded_rectangle([12,12,548,138],24,fill=(225,20,20,255)); d.text((280,75),"SUBSCRIBE",font=F(76),fill=WH,anchor="mm"); B_=Sp(hs(im,(8,10)))
    s.fn(lambda f,q,_:mid(f,B_,W/2,885,eb(q/.3)*(1+.045*math.sin(q*7))-.10*max(0,1-abs(q-1.0)/.13)),b-.05)
    def cur(f,q,_): u=eo(q/.75); k=1-.18*max(0,1-abs(q-.9)/.12); mid(f,hand(),W/2+520-205*u,1080-95*u,k)
    s.fn(cur,b+.05); s.fx("click",b+.95); s.fx("pop",b-.05); return s
@memo
def hand():
    im=Image.new("RGBA",(150,190),(0,0,0,0)); d=ImageDraw.Draw(im); P_=[(20,8),(20,150),(55,118),(80,176),(108,164),(84,108),(132,104)]; d.polygon(P_,fill=WH+(255,)); d.line(P_+[P_[0]],fill=K+(255,),width=9,joint="curve"); return Sp(hs(im,(5,7)))
