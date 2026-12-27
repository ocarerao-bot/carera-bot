from shots1 import *
# ================= GOLF 2
@shot("b1_0")
def _(t): return title(t,"1983","MK2","1983-1991","BIGGER","rounder, smarter",("6.3M","BUILT"),("1ST","GOLF WITH\nABS + 4WD"),"mk2",980,1390,430,(0,215,200),WH,0,YE)
def arm(c,x,y,a1,a2,L1,L2,col=(255,140,20),open_=0):
    x1,y1=x+L1*math.cos(a1),y+L1*math.sin(a1); x2,y2=x1+L2*math.cos(a2),y1+L2*math.sin(a2); poly(c,[(x-80,y+70),(x+80,y+70),(x+52,y-10),(x-52,y-10)],(46,48,54),8)
    for p,q,w in(((x,y),(x1,y1),50),((x1,y1),(x2,y2),38)): ln(c,[p,q],K,w+16); ln(c,[p,q],col,w)
    for X,Y,R in((x,y,36),(x1,y1,30),(x2,y2,20)): circ(c,X,Y,R,(58,60,68),7); circ(c,X,Y,R*.35,(200,200,205),0.1)
    b=a2+.5; ln(c,[(x2,y2),(x2+44*math.cos(a2-.35),y2+44*math.sin(a2-.35))],(190,192,200),13); ln(c,[(x2,y2),(x2+44*math.cos(a2+.35),y2+44*math.sin(a2+.35))],(190,192,200),13); return x2+44*math.cos(a2),y2+44*math.sin(a2)
@shot("b1_1")
def _(t):
    s=Shot(2,t.D,bgimg(2,1),pan=(-1,0)); o=t.l(2)+.25; brk=t.w("breaking"); s.a(haz(2100,64,YE),W/2,812,0,"cut",idle=0); s.a(car("mk2",1000),W/2,505,0,"cut",idle=0); tip={}
    def rob(f,q,_):
        k=cl((q-o)/.5); wob=math.sin(q*40)*.05*(o<q<o+.5)
        def d(c):
            for i,(x,m) in enumerate(((250,1),(W-250,-1))):
                a1=-1.25+.22*math.sin(q*3.1+i)*(1-k)+wob; a2=.45+.30*math.sin(q*4.3+i*2)*(1-k)+k*.95; A=(lambda a:a if m>0 else math.pi-a); tip[i]=arm(c,x,700,A(a1),A(a2),330,360,(255,140,20) if q<o+.4 else (150,120,96))
        blit(f,cw(W,800,d),0,0)
        for i in(0,1):
            if q<o and math.sin(q*9+i*2)>-.2: sparks(f,*tip[i],q+i*.17,i+1)
            if q>o+.25: smoke(f,tip[i][0]+(-70 if i==0 else 70),tip[i][1]-190,q-o-.25,14,i+2,(60,60,66),26)
    s.fn(rob); s.a(lab("HALL 54, WOLFSBURG",56,K,YE,1),W/2,110,.15,"slideD",out=brk-.1); im=Image.new("RGBA",(960,230),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle([8,8,952,222],18,fill=(250,248,240,255),outline=RED+(255,),width=16); d.text((480,115),"OUT OF ORDER",font=F(118),fill=RED+(255,),anchor="mm"); s.a(Sp(rotim(hs(im),-5)),W/2,170,brk-.05,"stamp"); s.fx("weld",.1); s.fx("power",o); return s
@shot("b2_0")
def _(t):
    s=Shot(2,t.D,bgimg(2,2)); a,b=t.l(1),t.l(2); s.a(photo("p_pikes",1040,2),W/2,420,0,"pop",.35,out=a-.16,grow=.012); s.a(lab("NEVER IN A SHOWROOM",56,K,YE,-3),520,90,.35,"stamp",out=a-.16)
    s.a(photo("p_pikes",860,3,(520,120,1560,1010)),475,430,a-.05,"slideL",.34); s.a(photo("p_rear",860,-3),1440,440,b-.05,"slideR",.34); s.a(lab("ENGINE 1: FRONT",58,WH,K,3),480,95,a+.2,"pop"); s.a(lab("ENGINE 2: REAR",58,K,YE,-3),1440,95,b+.2,"pop"); s.fx("rev",a); s.fx("rev",b,1.2); return s
@shot("b3_0")
def _(t):
    s=Shot(2,t.D,bgimg(2,0),pan=(-1,0)); a=min(t.l(1)-.30,t.D-3.75); s.a(photo("p_pikes",920,3),500,455,0,"slideL",.34); s.a(lab("GOLF BIMOTOR  1987",48,K,YE,3),430,110,.3); s.fn(lambda f,q,_:num(f,f"{int(cnt(q,1.3,643))}",1430,225,290,WH,18),.1); s.a(spray("HORSEPOWER",120,YE,seed=3,rot=2),1430,405,t.w("horse")-.05,"pop"); s.a(lab("2 x 1.8 TURBO",44),1430,500,.6)
    def sp(f,q,_):
        u=min(q,3.4); v=100*(1-(1-u/3.4)**1.35); x0,x1=1010,1850; cv2.rectangle(f,(x0-8,600),(x1+8,680),K,-1); cv2.rectangle(f,(x0,608),(int(x0+(x1-x0)*v/100),672),RED if v>=99.5 else YE,-1); num(f,f"{int(round(v))} KM/H",x0,745,96,WH,10,"l"); num(f,f"{u:.1f} s",x1,745,96,YE,10,"r")
    s.fn(sp,a); s.fx("launch",a); s.shake(a+3.4,9); return s
RP=[(180,790),(560,742),(860,770),(1010,712),(760,668),(620,640),(900,612),(1080,580),(900,540),(800,512),(1010,478),(1130,446),(1000,408),(960,384),(1080,352),(1150,322),(1090,286),(1112,250),(1140,214)]
def _cr(P,n=14):
    o=[]
    for i in range(len(P)-1):
        p=[np.array(P[max(0,min(len(P)-1,i+k))],float) for k in(-1,0,1,2)]
        for j in range(n): u=j/n; o.append(tuple(.5*((2*p[1])+(-p[0]+p[2])*u+(2*p[0]-5*p[1]+4*p[2]-p[3])*u*u+(-p[0]+3*p[1]-3*p[2]+p[3])*u**3)))
    return o+[P[-1]]
RD=_cr(RP); RL=np.cumsum([0]+[math.dist(a,b) for a,b in zip(RD,RD[1:])]); RL/=RL[-1]
def rpt(u): return np.interp(u,RL,[p[0] for p in RD]),np.interp(u,RL,[p[1] for p in RD])
@memo
def mount():
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,1012); c=cairo.Context(s)
    for i,(bx,by,h,col) in enumerate(((200,1012,480,(96,84,140)),(1750,1012,550,(84,74,128)))): poly(c,[(bx-520,by),(bx-160,by-h*.7),(bx,by-h),(bx+190,by-h*.6),(bx+560,by)],col)
    M=[(-260,1012),(90,860),(330,700),(520,640),(640,520),(800,420),(900,300),(1010,230),(1140,150),(1240,215),(1330,330),(1460,430),(1560,570),(1730,680),(1880,860),(2200,1012)]; poly(c,M,(150,96,70),12,(250,246,236)); poly(c,[(1140,150),(1240,215),(1330,330),(1460,430),(1560,570),(1730,680),(1880,860),(2200,1012),(1330,1012),(1230,640),(1290,480),(1200,340),(1190,240)],(116,70,54))
    poly(c,[(1140,150),(1240,215),(1300,290),(1240,300),(1200,262),(1160,310),(1110,262),(1060,296),(1020,262),(1010,230)],(250,250,252)); ln(c,RD,K,30); ln(c,RD,(236,226,200),19); s.flush(); q=np.frombuffer(s.get_data(),np.uint8).reshape(1012,-1,4)[:,:W]; return Sp.raw(cv2.cvtColor(q,cv2.COLOR_BGRA2RGB),cv2.merge([255-q[...,3]]*3))
def trail(f,u,oy=0,sc=1,ox=0):
    P=[(x,y) for (x,y),l in zip(RD,RL) if l<=u]+[rpt(u)]; q=np.array([(x*sc+ox,y*sc+oy) for x,y in P],np.float32); cv2.polylines(f,[(q*8).astype(np.int32)],False,RED,int(11*sc),cv2.LINE_AA,3); return q[-1]
@shot("b4_0")
def _(t):
    s=Shot(2,t.D,bgimg(2,1),pan=(0,.5)); a,b,h=t.l(1),t.l(2),t.w("half"); s.a(mount(),W/2,506,0,"slideU",.45,idle=0); go=.8
    def U_(q): return .52*sm((q-go)/(h+.35-go)) if q<h+.35 else .52+.10*cl((q-h-.35)/(t.D-h-.35))
    def mv(f,q,_):
        if q<.45: return
        u=U_(q); x,y=trail(f,u); cv2.circle(f,(int(x),int(y)),24,WH,-1,cv2.LINE_AA); cv2.circle(f,(int(x),int(y)),16,RED,-1,cv2.LINE_AA); num(f,f"{int(2862+(4300-2862)*u):,} M",330,330,110,WH,12)
    s.fn(mv); s.a(lab("ALTITUDE",42,K,YE,2),330,235,.6); s.a(spray("PIKES PEAK",160,WH,seed=3,rot=3,maxw=860),420,110,t.w("pike")-.05,"stamp"); s.a(lab("1987",56),1500,90,.2); s.a(haz(26,150,WH),1144,110,.5,"drop",idle=0,snd=False); f4=t.w("four"); s.a(lab("FINISH  4,300 M",50,WH,RED,-2),1420,215,f4,"pop"); s.a(spray("FASTEST TIME?",125,YE,seed=6,rot=4,maxw=760),1500,470,t.w("fastest")-.08,"stamp"); s.fx("rally",go); return s
@shot("b5_0")
def _(t):
    s=Shot(2,t.D,bgimg(2,1),pan=(0,.5)); br=t.l(1); B2=t.w("breaks"); z=2.15; m=mount(); big=Sp.raw(cv2.resize(m.rgb,None,fx=z,fy=z),cv2.resize(m.ia,None,fx=z,fy=z)); oy=-255; ox=-1500
    def mv(f,q,_):
        u=.62+.345*sm(q/(br-.1)) if q<br else .965; blit(f,big,ox,oy); x,y=trail(f,u,oy,z,ox); x,y=int(x),int(y); cv2.circle(f,(x,y),40,WH,-1,cv2.LINE_AA); cv2.circle(f,(x,y),28,RED if q<B2 else (60,60,60),-1,cv2.LINE_AA)
        if q>B2: smoke(f,x,y-20,q-B2,26,4,(40,40,44),34,1.2,80)
        if q>B2-.05:
            k=eo((q-B2+.05)/.12); r=random.Random(8)
            for i in range(9): th=i*.7+.3; L=(150+r.random()*190)*k; p=[(x,y)]; [p.append((p[-1][0]+math.cos(th+r.uniform(-.5,.5))*L/4,p[-1][1]+math.sin(th+r.uniform(-.5,.5))*L/4)) for _ in range(4)]; cv2.polylines(f,[np.array(p,np.int32)],False,K,9,cv2.LINE_AA)
    s.fn(mv); fx,fy=rpt(1.); s.a(lab("FINISH",50,WH,RED,-3),1180,86,0,"cut"); s.a(spray("400 M",250,YE,seed=5,rot=3),420,200,t.w("four")-.05,"stamp"); s.a(spray("TO GO",130,WH,seed=6,rot=3),420,390,t.w("meters")-.05,"pop"); s.a(spray("SO CLOSE.",230,WH,seed=2,rot=-3,maxw=960),560,620,B2+.42,"stamp",snd=False)
    def grey(f,q):
        if q<B2: return f
        k=cl((q-B2)/.3); g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB); return cv2.addWeighted(f,1-k,g,k*.8,0)
    s.post.append(grey); s.shake(B2,30); s.fx("break",B2); return s
# ================= GOLF 3
@shot("c1_0")
def _(t): return title(t,"1991","MK3","1991-1997","THE NINETIES","airbags, techno, six cylinders",("4.8M","BUILT"),("1ST","GOLF WITH\nAIRBAGS"),"mk3",820,1390,430,YE,(0,215,200),0,YE)
@shot("c1_1")
def _(t):
    s=Shot(3,t.D,bgimg(3,1),pan=(-1,0)); a=t.l(1)
    def six(f,q,_): 
        for i in range(6): k=eb((q-.05-i*.09)/.2); cv2.circle(f,(330+i*252,180),int(98*k),K,-1,cv2.LINE_AA); cv2.circle(f,(330+i*252,180),int(82*k),(255,int(130+90*abs(math.sin(q*8+i*1.05))),30),-1,cv2.LINE_AA)
    s.fn(six,0,a-.15); s.a(spray("6 CYLINDERS",230,WH,seed=3,rot=3,maxw=1300),W/2,470,.45,"stamp",out=a-.15)
    def head(f,q,_):
        sq=sm((q-.6)/.8)
        def d(c):
            gap=230-120*sq; H0=250+gap; box(c,20,300-H0/2,1080,H0,44,(196,200,208),12)
            for i in range(6): x=150+i*164; y=300+(-1 if i%2 else 1)*(gap/2); circ(c,x,y,104,(58,60,68),9); circ(c,x,y,80,(255,150+int(70*abs(math.sin(q*7+i*1.05))),40),6); circ(c,x-26,y,20,(210,212,218),4); circ(c,x+26,y,20,(210,212,218),4)
            for x in(52,1068): [circ(c,x,300+y,13,(90,92,100),4) for y in(-H0/2+34,H0/2-34)]
        mid(f,cw(1120,600,d),700,400,eb(q/.3))
    s.fn(head,a-.05); s.a(spray("VR6",290,YE,seed=6,rot=4),1590,190,a+.1,"stamp"); s.a(lab("ONLY 15 DEGREES APART",50,K,YE,-2),700,95,t.w("narrow")-.1,"pop"); s.a(disc("172","HP",112,YE,K,-6),1480,480,a+.7); s.a(disc("225","KM/H",112,WH,K,6),1720,610,a+.95); s.a(lab("1 CYLINDER HEAD",54,WH,K,1),700,750,t.w("one")-.05,"stamp"); s.fx("rev",.2); s.fx("squeeze",a+.55); return s
@shot("c2_0")
def _(t):
    s=Shot(3,t.D,bgimg(3,2)); o=t.w("looked")-.05; h=t.l(1); c=car("harl5",900)
    s.fn(lambda f,q,_:mid(f,c,W/2,480,.96+.02*q+.10*max(0,1-abs(q-o)/.3),math.sin(q*6)*1.2*(q>o))); s.fn(lambda f,q,_:confetti(f,q),o)
    def cur(f,q,_):
        u=ei((q-o)/.42); 
        for m in(-1,1):
            sp_=curtain(); X=W/2+m*(sp_.w/2+u*1050)-sp_.w/2; blit(f,sp_,X,0)
    s.fn(cur,0,o+.5); s.a(spray("THE CRAZIEST",150,YE,seed=3,rot=3),W/2,280,.1,"pop",out=o); s.a(spray("90s GOLF?",190,WH,seed=4,rot=3),W/2,500,.35,"pop",out=o); s.a(spray("HARLEQUIN",240,WH,seed=8,rot=3,maxw=1100),W/2,120,h-.05,"stamp"); s.a(tag("DIGITAL RECREATION"),180,975,o,"fade",idle=0); s.fx("drumroll",.1); s.fx("tada",o+.1); return s
@memo
def curtain():
    w=W//2+30; x=np.arange(w)/w; v=.62+.38*np.sin(x*math.pi*2*7)**2; c=np.array([176,20,32])[None]*v[:,None]; a=np.repeat(c[None],1012,0); a[985:1012]=np.array([232,184,60])*v[:,None][None]; a[960:966]=np.array([232,184,60])*v[:,None][None]; return Sp(np.dstack([np.clip(a,0,255),np.full((1012,w),255)]).astype(np.uint8))
@shot("c3_0")
def _(t):
    s=Shot(3,t.D,bgimg(3,0),pan=(1,0)); a=t.l(1)-.05; 
    for i,(k,x) in enumerate((("red",300),("blue",740),("yellow",1180),("green",1620))): s.a(car("hq_"+k,400,b=7),x,430,.02+i*.16,"drop",.36,out=a-.02)
    s.a(spray("4 COLORS",190,WH,seed=3,rot=3),W/2,150,t.w("four")-.1,"stamp",out=a-.02); st=[car(f"harl{i}",860) for i in range(6)]; dr,ho,bu=t.w("doors"),t.w("hood"),t.w("bump"); T_=[a,dr-.12,dr+.12,ho-.05,ho+.22,bu-.05]
    def c(f,q,_): i=max(j for j,x in enumerate(T_) if q>=x-1e-6) if q>=a else 0; k=q-T_[i]; mid(f,st[i],760,450,(eb((q-a)/.28) if q-a<.28 else 1)*(1+.05*max(0,1-k/.18)))
    s.fn(lambda f,q,tt:c(f,tt,0),a); X=1560
    for w_,x,y,c1,c2 in(("DOORS",dr,250,WH,(40,120,60)),("HOODS",ho,430,K,(250,210,20)),("BUMPERS",bu,610,WH,K)): s.a(lab(w_,86,c1,c2,2),X,y,x-.08,"stamp"); s.fx("ratchet",x-.1)
    s.a(tag("DIGITAL RECREATION"),180,975,a,"fade",idle=0); return s
@shot("c4_0")
def _(t):
    s=Shot(3,t.D,bgimg(3,1),pan=(0,0)); m=bare("harl5",72); p=t.w("two")-.1
    def g(f,q,_):
        n=int(264*sm(q/1.35))
        for i in range(n): blit(f,m,58+(i%24)*76,50+(i//24)*70)
        f[:]=f
        if q>.25: num(f,f"{n}",W/2,420,360,WH,26)
    s.fn(g); s.a(spray("ONLY",150,YE,seed=4,rot=4),W/2-330,190,.1,"stamp"); s.fx("count",.05); return s
@shot("c4_1")
def _(t):
    s=Shot(3,t.D,bgimg(3,2),pan=(-1,0)); a,b=raws("harl5"),raws("hq_red"); w=980; A=car("harl5",w); C=car("hq_red",w); q0=t.w("swapped")-.05; q1=t.w("back")+.45
    def wipe(f,q,_):
        u=sm((q-q0)/(q1-q0)); x=int(A.w*(1-u)); X,Y=720-A.w/2,440-A.h/2; blit(f,Sp.raw(A.rgb[:,:max(1,x)],A.ia[:,:max(1,x)]),X,Y); blit(f,Sp.raw(C.rgb[:,min(A.w-1,x):],C.ia[:,min(A.w-1,x):]),X+min(A.w-1,x),Y)
        if 0<u<1: cv2.rectangle(f,(int(X+x)-7,60),(int(X+x)+7,820),YE,-1)
    s.fn(wipe); s.a(spray("BACK TO",150,WH,seed=3,rot=3),1560,250,t.w("back")-.05,"stamp"); s.a(spray("ONE COLOR",130,YE,seed=5,rot=3,maxw=640),1560,400,t.w("back")+.25,"pop"); s.a(lab("JUST TO SELL THEM",46,WH,K,-2),1560,560,t.w("sell")-.1,"pop"); s.a(tag("DIGITAL RECREATION"),180,975,0,"cut",idle=0); s.fx("ratchet",q0); s.fx("ratchet",q0+.4); s.fx("cash",t.w("sell")); return s
# ================= GOLF 4
@shot("d1_0")
def _(t): return title(t,"1997","MK4","1997-2003","GROWN UP","solid and clean",("4.9M","BUILT"),("1ST","GOLF WITH\nESP"),"r32",900,1390,440,YE,WH,0,WH)
@shot("d2_0")
def _(t):
    s=Shot(4,t.D,bgimg(5,0),pan=(-1,0)); s.a(car("r32",1080),1260,470,0,"slideR",.32,grow=.006); s.a(spray("R32",370,(70,130,255),seed=3,rot=4),420,230,t.w("r")-.05 if False else 1.35,"stamp"); a=t.l(1); s.a(disc("3.2 L","SIX CYLINDERS",128,YE,K,-6),230,610,a+.1); s.a(disc("AWD","ALL FOUR WHEELS",128,WH,K,6),520,650,t.w("all")-.1)
    def tq(f,q,_):
        for x,y in((800,650),(1035,735)): k=(q*1.6)%1; cv2.circle(f,(x,y),int(60+90*k),YE,max(1,int(14*(1-k))),cv2.LINE_AA)
    s.fn(tq,t.w("all")); s.fx("rev",.1); return s
@shot("d2_2")
def _(t):
    s=Shot(4,t.D,bgimg(4,2)); b=t.l(3); s.fn(lambda f,q,_:mid(f,dial(330,252*eo(q/1.45)-(2*math.sin(q*24)*(q>1.45)),280,20),540,420,eb(q/.28)),.0); s.fn(lambda f,q,_:num(f,f"{int(cnt(q,1.45,250))}",540,560,120,WH,8),.05)
    def bars(f,q,_):
        for i,(h,cc,lb,x) in enumerate(((180,WH,"PLAN",1130),(540,(70,130,255),"SOLD",1400))): k=eo((q-i*.35)/.5); cv2.rectangle(f,(x-105,800),(x+125,int(800-h*k)+8),K,-1); cv2.rectangle(f,(x-115,790),(x+115,int(790-h*k)),cc,-1)
    s.fn(bars,b-.05); s.a(lab("PLAN",46),1130,560,b+.1); s.a(lab("SOLD",46,K,YE),1400,200,b+.5); s.a(spray("3x",260,YE,seed=5,rot=5),1690,330,t.w("three",0)+.4,"stamp"); s.fx("launch",0); s.fx("cash",b+.6); return s
@shot("d3_0")
def _(t):
    s=Shot(4,t.D,bgimg(4,1),pan=(1,0)); s.a(photo("p_badge",1160,2),690,470,0,"slideL",.36,grow=.014); s.a(spray("2003",235,WH,seed=4,rot=4),1600,150,t.w("two")-.0 if False else .45,"stamp"); a=t.l(1); im=Image.new("RGBA",(520,520),(0,0,0,0)); d=ImageDraw.Draw(im); P_=[(260+(250 if i%2 else 214)*math.cos(i*math.pi/20),260+(250 if i%2 else 214)*math.sin(i*math.pi/20)) for i in range(40)]; d.polygon(P_,fill=RED+(255,)); d.ellipse([70,70,450,450],outline=(255,255,255,255),width=7); d.text((260,190),"WORLD'S",font=F(62),fill=WH,anchor="mm"); d.text((260,285),"1ST",font=F(140),fill=YE,anchor="mm"); s.a(Sp(rotim(hs(im,(8,10)),10)),1590,560,a,"stamp"); s.a(scrib(74,YE,12),510,398,t.w("dual")-.1,"pop",idle=0); s.a(lab("DUAL-CLUTCH GEARBOX",60,K,YE,2),730,130,t.w("dual")-.05,"slideL",snd=False); return s
def clutch(q,tsh,sz=1.):
    g=int(q/tsh); u=sm((q/tsh-g-.72)/.28); cur=g%5+1
    def d(c):
        for r0 in(1,): pass
        for j,(R,col) in enumerate((((235),(70,130,255)),((150),(255,196,30)))):
            on=(1-u if (cur%2==1)==(j==0) else u); circ(c,290,300,R,tuple(int(60+(v-60)*(.35+.65*on)) for v in col),12)
            for i in range(12): a=i*math.pi/6+q*(4 if j==0 else -4)*(.4+on); ln(c,[(290+(R-46)*math.cos(a),300+(R-46)*math.sin(a)),(290+(R-14)*math.cos(a),300+(R-14)*math.sin(a))],K,9)
        circ(c,290,300,58,(200,202,210),10)
        for i in range(6):
            x=700+(i//2)*190; y=175 if i%2==0 else 425; a=(1-u if i+1==cur else (u if i+1==cur+1 else 0)); nx=i+1==cur+1; col=(70,130,255) if i%2==0 else (255,196,30); box(c,x-78,y-78,156,156,26,tuple(int(40+(v-40)*a) for v in col),12 if nx else 8,WH if (nx or a>.5) else (110,112,120)); tx(c,str(i+1),x,y,96,K if a>.5 and i%2 else WH)
        ln(c,[(530,300),(1160,300)],(150,152,160),12)
    return cw(1200,600,d)
@shot("d4_0")
def _(t): s=Shot(4,t.D,bgimg(5,2),pan=(0,0)); s.fn(lambda f,q,_:mid(f,clutch(q,.62),W/2,430,eb(q/.3)*1.12)); s.a(spray("2 CLUTCHES",140,YE,seed=3,rot=2),W/2,92,t.w("two")-.05 if False else .12,"stamp"); [s.fx("shift",.45+i*.62) for i in range(4)]; return s
@shot("d4_1")
def _(t):
    s=Shot(4,t.D,bgimg(5,2),pan=(0,0)); s.fn(lambda f,q,_:mid(f,clutch(q+3.0,.5),W/2,235,.70)); s.a(spray("FERRARI",190,RED,seed=4,rot=4),480,690,t.w("ferrari")-.05,"stamp"); s.a(spray("BUGATTI",190,(90,150,255),seed=5,rot=-2),1430,690,t.w("bugatti")-.05,"stamp"); s.a(spray("SAME IDEA",115,WH,seed=6,rot=2),W/2,505,t.w("same")-.05,"pop"); [s.fx("shift",.3+i*.5) for i in range(6)]; return s
# ================= GOLF 5
@shot("e1_0")
def _(t): return title(t,"2003","MK5","2003-2008","SENSIBLE","calm, clean, very grown up",("35%","STIFFER"),("8","AIRBAGS"),"mk5",900,1390,430,YE,WH,0,WH)
@shot("e1_2")
def _(t):
    s=Shot(5,t.D,bgimg(5,1),pan=(0,0)); L=t.w("lost"); s.a(car("mk5",980),W/2,470,0,"cut"); s.a(spray("LOST THEIR",190,WH,seed=3,rot=3),W/2,230,L-.05,"stamp"); s.a(spray("MINDS",330,RED,seed=5,rot=-3),W/2,520,t.w("minds")-.08,"stamp"); s.shake(L+.3,24); s.shake(L+.6,30)
    def gl(f,q):
        if q<L-.12: return f
        r=random.Random(int(q*15)); k=int(8+22*cl((q-L)/.8)); g=f.copy(); g[...,0]=np.roll(f[...,0],k,1); g[...,2]=np.roll(f[...,2],-k,1)
        for _ in range(7): y=r.randint(0,960); h=r.randint(12,60); g[y:y+h]=np.roll(g[y:y+h],r.randint(-150,150),1)
        g[1012:]=f[1012:]; return g
    s.post.append(gl); s.fx("glitch",L-.1); return s
@memo
def w12block():
    def d(c):
        box(c,40,170,640,250,30,(70,74,84),12); 
        for i in range(6):
            for j,(y,a) in enumerate(((92,-1),(92,1))): x=95+i*94+j*40; poly(c,[(x,170),(x+38,170),(x+38+a*18,70),(x+a*18,70)],(190,194,204) if j==0 else (150,154,166),7)
        box(c,30,40,660,46,16,RED,10); box(c,90,250,540,96,14,(240,240,236),8); tx(c,"W12  6.0",360,298,72,K); [circ(c,x,430,44,(120,124,134),10) for x in(170,550)]; circ(c,360,430,34,(90,94,104),8)
    s=cw(720,500,d); return s
@shot("e2_0")
def _(t):
    s=Shot(5,t.D,bgimg(5,2),pan=(-1,.2)); a,b=t.l(1),t.l(2); p=t.w("put"); X,Y,w=1150,450,1160; s.a(car("w12r",w),X,Y,0,"slideR",.34); tx_,ty=X-w/2+785*w/1606,Y-w*911/1606/2+165*w/1606
    def en(f,q,tt): 
        u=sm((tt-p)/.75); x=430+(tx_-430)*u; y=430+(ty-430)*u-150*math.sin(math.pi*u); mid(f,w12block(),x,y,eb(q/.3)*(.86-.50*u),math.sin(tt*30)*.8*(1-u)+u*3)
    s.fn(en,.3); s.a(spray("BENTLEY",190,WH,seed=4,rot=3,maxw=720),400,150,t.w("bentley")-.08,"stamp",out=p-.05); s.a(lab("6.0 LITER BITURBO",50,K,YE,1),400,690,.9,"slideL",out=p-.1,snd=False); s.a(scrib(150,YE,15),tx_,ty,p+.8,"pop",idle=0); s.a(lab("ENGINE = BACK SEATS",56,K,YE,-2),1050,70,p+.75,"pop",out=b-.1)
    rx,ry=X-w/2+735*w/1606,Y-w*911/1606/2+735*w/1606; s.a(scrib(190,(255,220,60),16),rx,ry-20,t.w("rear")-.05,"pop",idle=0); s.a(spray("LAMBORGHINI",150,YE,seed=6,rot=3,maxw=800),440,190,t.w("lambo")-.08,"stamp"); s.a(lab("GALLARDO REAR AXLE",50,WH,K,2),430,320,t.w("lambo")+.35,"slideL",snd=False); s.fx("crane",.3); s.fx("thud",p+.75,1.3); s.shake(p+.78,14); return s
@shot("e3_0")
def _(t):
    s=Shot(5,t.D,bgimg(5,0),pan=(-1.5,0),zoom=.05); a,b=t.l(1),t.l(2); s.a(car("w12f",1050),1290,480,0,"slideR",.32,grow=.01); s.fn(lambda f,q,_:num(f,f"{int(cnt(q,1.2,641))}",420,240,300,WH,18),.08,a-.1); s.a(spray("HORSEPOWER",120,RED,seed=3,rot=2),420,440,t.w("horse")-.05,"pop",out=a-.1)
    s.fn(lambda f,q,_:mid(f,dial(300,328*eo(q/1.7)-(2.5*math.sin(q*26)*(q>1.7)),360,30),400,390,eb(q/.28)),a-.05); s.fn(lambda f,q,_:num(f,f"{int(cnt(q,1.7,325))}",400,520,110,WH,8),a); s.a(spray("IN A GOLF.",260,YE,seed=6,rot=3,maxw=1000),W/2+300,125,b-.04,"stamp"); s.shake(b+.1,22); s.fx("launch",a-.05,1.2); return s
@shot("e4_0")
def _(t): s=Shot(5,t.D,dark(5,1),pan=(0,0)); s.a(car("w12f",860),W/2,570,0,"cut",grow=.02); s.a(spray("1 OF 1",400,WH,seed=3,rot=3),W/2,215,t.w("one")-.08,"stamp"); return s
@shot("e4_1")
def _(t):
    s=Shot(5,t.D,bgimg(5,2),pan=(1,0)); s.post.append(flash(t.w("brought") if False else .0)); s.a(car("w12red",1000),1330,480,.02,"drop",.45,grow=.006); s.a(spray("2026",290,WH,seed=4,rot=4),420,205,.35,"stamp"); s.a(lab("REPAINTED: TORNADO RED",50,WH,RED,1),430,400,1.0,"slideL",snd=False); s.a(mark("back on the road",74,YE,rot=2,maxw=700),430,530,t.w("back")-.05,"pop"); s.a(tag("RECOLORED PHOTO"),160,975,.3,"fade",idle=0); s.fx("rev",.2,1.2); return s
