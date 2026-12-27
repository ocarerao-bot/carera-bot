import math,random,json,sys; sys.path.insert(0,"/home/claude/carera-bot/studio/long")
from leng import *
from golf8_script import B
TL=json.load(open(D+"tl.json")); SHOT={s["k"]:s for s in TL["shots"]}; ORDER=[s["k"] for s in TL["shots"]]; FN={}
def shot(k): return lambda fn:FN.__setitem__(k,fn) or fn
class T:
    def __init__(s,k): q=SHOT[k]; s.k=k; s.b=k.split("_")[0]; s.t0=q["t0"]; s.D=q["t1"]-q["t0"]; s.ch=q["ch"]; s.L={l["i"]:l for l in TL["lines"] if l["id"]==s.b}
    def l(s,i): return s.L[i]["a"]-s.t0
    def e(s,i): return s.L[i]["b"]-s.t0
    def w(s,word,n=0): r=[w[1]-s.t0 for w in TL["words"] if w[2]==s.b and w[0].startswith(word)]; assert r,(s.k,word); return max(0,r[n])
def make(k):
    t=T(k); s=FN[k](t); sc=[b for b in B if b[0]==t.b][0][3]
    for l in TL["lines"]:
        a,b=l["a"]-t.t0,l["b"]-t.t0
        if b<=.05 or a>=t.D-.05: continue
        nx=[q["a"] for q in TL["lines"] if q["a"]>l["a"]]; end=min(b+.45,(nx[0]-t.t0) if nx else 1e9); x=[q for q in B if q[0]==l["id"]][0][3][l["i"]]
        if k=="z3_0" and l["i"]==1 and l["id"]=="z3": end=t.w("subscribe")-.1
        if l["id"]==t.b: s.sub(subimg(x[1],x[2]),max(0,a-.04),min(end,t.D+1))
    s.shot=SHOT[k]; return s
# ---------- shared widgets
def pistons(w,h,n,ph,col=(210,214,220)):
    def d(c):
        box(c,8,8,w-16,h-16,22,(58,62,70),8); cwid=(w-50)/n
        for i in range(n):
            x=25+i*cwid; a=ph+i*math.pi*(1 if n<5 else 2/3); y=h*.36+h*.15*math.sin(a); up=cl(-math.sin(a)*2.2-1.1); box(c,x+5,30,cwid-10,h*.62,8,(24,25,29),5)
            if up>0: rr(c,x+9,34,cwid-18,y-h*.12-30,5); rgb(c,(255,150+int(80*up),40),up); c.fill()
            ln(c,[(x+cwid/2,y),(x+cwid/2+cwid*.16*math.cos(a),h*.80)],(150,155,165),13); box(c,x+11,y-h*.11,cwid-22,h*.17,5,col,4); circ(c,x+cwid/2,h*.82,17,(120,124,134),5)
        ln(c,[(20,h*.90),(w-20,h*.90)],(140,144,152),12)
    return cw(int(w),int(h),d)
def dial(R,v,vmax,step,unit="KM/H",col=YE):
    q=2*R+20
    def d(c):
        o=R+10; circ(c,o,o,R,(22,23,27),12,(240,240,240)); a0,a1=math.radians(140),math.radians(400); n=int(vmax/step)
        c.new_sub_path(); c.arc(o,o,R*.80,a0,a0+(a1-a0)*cl(v/vmax)); rgb(c,col); c.set_line_width(R*.10); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke()
        for i in range(n*2+1):
            a=a0+(a1-a0)*i/(n*2); r=.74 if i%2 else .68; ln(c,[(o+R*r*math.cos(a),o+R*r*math.sin(a)),(o+R*.87*math.cos(a),o+R*.87*math.sin(a))],(235,235,235),6 if i%2==0 else 3)
            if i%4==0 and 0<i<n*2: tx(c,str(i//2*step),o+R*.54*math.cos(a),o+R*.54*math.sin(a),R*.125,(235,235,235))
        a=a0+(a1-a0)*cl(v/vmax,0,1.02); ln(c,[(o-R*.12*math.cos(a),o-R*.12*math.sin(a)),(o+R*.72*math.cos(a),o+R*.72*math.sin(a))],(240,50,40),R*.045); circ(c,o,o,R*.09,(240,50,40),4)
        tx(c,unit,o,o+R*.74,R*.15,(200,200,200))
    return cw(q,q,d)
def watch(R,frac,lbl):
    def d(c):
        o=R+20; y=R+70; box(c,o-26,8,52,44,8,(200,200,205),7); poly(c,[(o+R*.62,y-R*.86),(o+R*.80,y-R*.70),(o+R*.70,y-R*.60),(o+R*.52,y-R*.76)],(200,200,205),6); circ(c,o,y,R,(245,244,238),16,(28,28,32))
        for i in range(60): a=i*math.pi/30; ln(c,[(o+R*(.80 if i%5 else .74)*math.cos(a),y+R*(.80 if i%5 else .74)*math.sin(a)),(o+R*.88*math.cos(a),y+R*.88*math.sin(a))],K,7 if i%5==0 else 3)
        a=frac*2*math.pi-math.pi/2; c.move_to(o,y); c.arc(o,y,R*.70,-math.pi/2,a); c.close_path(); rgb(c,YE,.85); c.fill(); ln(c,[(o,y),(o+R*.80*math.cos(a),y+R*.80*math.sin(a))],RED,11); circ(c,o,y,R*.06,K,2)
    return cw(2*R+40,2*R+110,d)
def smoke(f,x,y,q,n=14,seed=1,col=(70,70,76),r0=20,rate=1.,sp=70):
    r=random.Random(seed)
    for i in range(n):
        L=1.6; a=(q*rate+i*L/n)%L
        if a>q*rate: continue
        X=x+r.uniform(-26,26)+math.sin(a*2+i)*18; Y=y-a*sp*2.2; R=r0+a*46; k=.42*(1-a/L); _puff(f,X,Y,R,col,k)
_pf={}
def _puff(f,x,y,R,col,k):
    R=int(R//4*4)+4; q=(R,col)
    if q not in _pf: yy,xx=np.mgrid[-R:R+1,-R:R+1]/R; a=np.clip(1-np.sqrt(xx**2+yy**2),0,1)**1.1*255; _pf[q]=Sp(np.dstack([np.zeros(a.shape+(3,))+np.array(col),a]).astype(np.uint8))
    blit(f,_pf[q].fade(k),x-R,y-R)
def sparks(f,x,y,q,seed=1,n=16,col=(255,220,90),v=420):
    r=random.Random(seed+int(q/.35)*7); a=q%.35
    for _ in range(n): th=r.uniform(-math.pi,.1); s=r.uniform(.3,1)*v; X=x+math.cos(th)*s*a; Y=y+math.sin(th)*s*a+620*a*a; cv2.line(f,(int(X),int(Y)),(int(X-math.cos(th)*16),int(Y-(math.sin(th)*s+1240*a)*.03)),col,4,cv2.LINE_AA)
def confetti(f,q,seed=3,n=70):
    r=random.Random(seed); C=[(222,36,36),(40,120,215),(250,205,20),(60,175,90),(250,250,250)]
    for i in range(n):
        x=r.uniform(0,W); v=r.uniform(260,520); y=-80-r.uniform(0,900)+v*q+r.uniform(0,200); 
        if -40<y<1000: a=q*r.uniform(2,6)+i; w,h=r.uniform(12,24),r.uniform(8,14)*abs(math.cos(a*1.3))+2; p=cv2.boxPoints(((x+math.sin(q*2+i)*30,y),(w,h),math.degrees(a))); cv2.fillConvexPoly(f,p.astype(np.int32),C[i%5],cv2.LINE_AA)
def road(f,y,q,v=900,h=150):
    f[y:y+h]=(52,53,58); f[y:y+6]=(235,235,235); x0=-int(q*v)%260-260
    for x in range(x0,W,260): cv2.rectangle(f,(x,y+h//2+18),(x+140,y+h//2+30),(240,240,240),-1)
def flash(t0,col=255,d=.25):
    def g(f,t): k=1-(t-t0)/d; return cv2.addWeighted(f,1-k*.9,np.full_like(f,col),k*.9,0) if 0<k<=1 else f
    return g
def cnt(q,d,v,p=3.): return v*(1-(1-cl(q/d))**p)
arrow_=memo(lambda L,col=WH,seed=4,rot=0,th=13,flip=False:Sp(rotim(hs((lambda i:i.transpose(Image.FLIP_LEFT_RIGHT) if flip else i)(U.arrow(col,seed=seed,L=L,thick=th)),(5,6)),rot))); arrow_.__name__="arrow_"
@memo
def scrib(R,col=YE,th=13): return Sp(U.scribble_circle(R,col,thick=th))
@memo
def arr2(L,col=WH,rot=0,th=16):
    im=Image.new("RGBA",(L*2+80,200),(0,0,0,0)); d=ImageDraw.Draw(im); y=100; e=L*2+30; d.line([(30,y),(e-20,y)],fill=col+(255,),width=th*2); d.polygon([(e+20,y),(e-62,y-56),(e-62,y+56)],fill=col+(255,)); im=im.resize((im.width//2,100),Image.LANCZOS); return Sp(rotim(hs(im,(5,6)),rot))
@memo
def glyph(ch,size,col=K,out=WH): f=F(size,DJ); im=Image.new("RGBA",(int(size*1.3),int(size*1.3)),(0,0,0,0)); ImageDraw.Draw(im).text((im.width/2,im.height/2),ch,font=f,fill=col+(255,),anchor="mm"); return Sp(stick(im.crop(im.getbbox()),12))
def title(t,year,mk,yrs,word,line,d1,d2,key,cwid,cx=1390,cy=430,c1=YE,c2=WH,v=0,wc=YE):
    s=Shot(t.ch,t.D,bgimg(t.ch,v),pan=(1.2,.2)); o=.28; s.a(haz(1300,70,YE,3),1330,690,o,"slideR",idle=0,snd=False); s.a(car(key,cwid),cx,cy,o+.1,"slideR",.42,mv=(-5,0))
    s.a(spray(year,330,WH,seed=t.ch,rot=3),490,205,o+.42,"stamp"); s.a(lab(f"GOLF {mk}  {yrs}",46),455,408,o+.62,"slideL",snd=False); tv=max(t.l(0)+.45,1.5)
    s.a(spray(word,130,wc,seed=t.ch+20,rot=2,maxw=830),470,530,tv,"pop"); s.a(mark(line,54,WH,seed=t.ch+3,rot=-2,maxw=780),470,640,tv+.35,"slideL",snd=False); s.a(disc(*d1,106,c1,K,-7),205,760,tv+.75,"pop"); s.a(disc(*d2,106,c2,K,6),455,766,tv+.98,"pop"); return s
# ================= INTRO
@shot("h1_0")
def _(t):
    s=Shot(0,t.D,bgimg(0,0)); s.a(photo("p_pikes",960,3),555,430,0,"cut",grow=.012); s.a(spray("2 ENGINES",190,WH,rot=3,maxw=790),1490,165,t.w("two")-.1,"stamp"); a=t.w("two")
    s.fn(lambda f,q,_:mid(f,pistons(390,320,4,q*17),1285,520,eb(q/.3)),a+.15); s.fn(lambda f,q,_:mid(f,pistons(390,320,4,q*17+1.4,(255,205,60)),1685,520,eb(q/.3)),a+.4); s.a(lab("FRONT",48),1285,735,a+.25); s.a(lab("REAR",48,K,YE),1685,735,a+.5); s.fx("rev",a+.1,.8); return s
@shot("h2_0")
def _(t):
    s=Shot(0,t.D,bgimg(0,1)); s.a(car("w12r",1120),1270,470,0,"slideR",.3,grow=.006); a=t.w("twelve"); s.a(spray("12",380,YE,seed=6,rot=3),300,220,a-.08,"stamp"); s.a(spray("CYLINDERS",120,WH,seed=7,rot=3,maxw=560),330,450,a+.25,"pop")
    def dots(f,q,_):
        for i in range(12): k=cl((q-i*.055)/.12); x=130+(i%6)*78; y=600+(i//6)*84; cv2.circle(f,(x,y),int(33*eb(k)),K,-1,cv2.LINE_AA); cv2.circle(f,(x,y),int(25*eb(k)),(255,int(120+100*abs(math.sin(q*9+i))),30),-1,cv2.LINE_AA)
    s.fn(dots,a+.35); b=t.l(1); s.a(scrib(135,YE,15),1330,255,b,"pop",idle=0); s.a(lab("BACK SEATS?",50,K,YE,-3),790,100,b+.15); s.a(arrow_(190,WH,3,-22),1120,118,b+.3,"pop"); s.fx("rev",a+.1); return s
@shot("h3_0")
def _(t):
    s=Shot(0,t.D,dark(0,2)); s.a(car("mk1",690),1400,440,0,"slideR",.3); s.a(spray("NAMED AFTER...",105,WH,rot=2,maxw=760),520,110,t.w("named")-.05,"pop"); h=t.w("horse"); s.a(spray("?",430,YE,seed=3),500,480,t.w("named")+.25,"pop",out=h-.12); s.a(glyph("\u265e",560),500,480,h-.08,"stamp"); s.a(spray("=",240,YE,seed=8),935,470,h+.18,"pop"); s.fx("neigh",h+.05); return s
CARS8=[("mk1",300,"1974"),("mk2",420,"1983"),("mk3",395,"1991"),("r32",400,"1997"),("mk5",410,"2003"),("mk6",430,"2008"),("mk7",385,"2012"),("ed50",385,"2019")]
def lineup(s,t0,dt,y0=205,y1=690,x0=255,dx=470,snd=True):
    for i,(k,w,y) in enumerate(CARS8): X=x0+(i%4)*dx; Y=y0 if i<4 else y1; s.a(car(k,w,b=7),X,Y,t0+i*dt,"pop",.24,snd=snd); s.a(lab(y,34,K if i%2 else WH,YE if i%2 else K,3),X-140,Y-105,t0+i*dt+.1,"pop",.2,snd=False)
@shot("h4_0")
def _(t):
    s=Shot(0,t.D,bgimg(0,0),pan=(-1,.4)); lineup(s,0,.17); g=t.w("volkswagen"); s.a(haz(2100,150,YE,2),W/2,425,g-.1,"slideL",idle=0,snd=False); s.a(spray("VOLKSWAGEN GOLF",165,WH,seed=5,rot=2,maxw=1500),W/2,423,g+.02,"stamp"); return s
# ================= GOLF 1
@shot("a1_0")
def _(t): return title(t,"1974","MK1","1974-1983","THE HERO","that saved Volkswagen",("49","HP"),("<800","KG"),"mk1",760,1370,430)
@shot("a2_0")
def _(t):
    s=Shot(1,t.D,bgimg(1,1),pan=(-1,.2)); c=car("beetle",760); b=t.w("getting"); cc=[c.grey(i/8) for i in range(9)]; s.fn(lambda f,q,_:mid(f,cc[int(cl((q-b)/1.1)*8)],455+math.sin(q)*2,500+math.sin(q*1.3)*3,1,math.sin(q)*.4)); s.a(spray("DEEP TROUBLE",130,WH,seed=4,rot=2,maxw=800),470,130,.12,"stamp"); m=t.w("eight")-.1; a=t.l(1)
    r=random.Random(5); pts=[(0,.12)]+[(i/14,.12+.76*(i/14)**1.6+r.uniform(-.05,.05)) for i in range(1,14)]+[(1,.93)]
    def ch(f,q,_):
        def d(c):
            box(c,6,6,928,528,14,(247,244,236),8)
            for i in range(1,5): ln(c,[(30,6+i*105),(910,6+i*105)],(205,200,190),3)
            u=cl(q/2.6); n=max(2,int(u*14)+2); P=[(50+x*840,40+y*460) for x,y in pts[:n]]; i=min(len(pts)-1,n-1); ln(c,P,RED,17); x,y=P[-1]; circ(c,x,y,17,RED,6)
        mid(f,cw(940,540,d),1410,300,.88*eb(q/.3)); 
    s.fn(ch,a); s.fn(lambda f,q,_:(num(f,"-"+f"{int(cnt(q,1.3,807))}",1410,630,165,RED,8,sc=WH)),m); s.a(lab("MILLION DEUTSCHE MARKS",44),1410,745,m+.5,"slideR",snd=False); s.a(lab("LOSS 1974",44,K,YE,-3),1660,90,a+.3); s.fx("fall",a+.2); s.shake(m+1.2,8); return s
@shot("a3_0")
def _(t):
    s=Shot(1,t.D,bgimg(1,2)); s.a(car("mk1",820),1330,450,0,"slideR",.32,grow=.008); s.a(spray("ALL IN.",250,WH,seed=2,rot=3,maxw=800),440,250,.35,"stamp"); b=t.w("small")
    def bx(f,q,_):
        u=sm(q/.7); x0,y0,x1,y1=880,85,1790,815; p=[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]; per=2*(x1-x0+y1-y0); L=per*u; 
        for (a,b_),(c,d) in zip(p,p[1:]):
            l=abs(c-a)+abs(d-b_); k=cl(L/l); cv2.line(f,(a,b_),(int(a+(c-a)*k),int(b_+(d-b_)*k)),K,16,cv2.LINE_AA); cv2.line(f,(a,b_),(int(a+(c-a)*k),int(b_+(d-b_)*k)),YE,8,cv2.LINE_AA); L-=l
            if L<=0: break
    s.fn(bx,b); s.a(lab("SMALL",64,WH,K,3),300,500,b,"pop"); s.a(lab("BOXY",64,K,YE,-2),510,600,b+.35,"pop"); return s
@shot("a3_1")
def _(t):
    s=Shot(1,t.D,bgimg(1,0),pan=(-1,0)); s.a(car("mk1",590),420,470,0,"slideL",.32); d=t.w("delorean"); s.a(sil("delorean",880),1370,520,.15,"slideR",.36,out=d-.05); s.a(car("delorean",880),1370,520,d-.02,"stamp"); s.a(spray("SAME DESIGNER",120,WH,seed=3,rot=2),940,120,t.w("same")-.05,"pop"); s.a(lab("GIORGETTO GIUGIARO",46,K,YE,1),1010,228,t.w("same")+.5,"slideR",snd=False); s.a(lab("1974",44),220,790,.4); s.a(lab("1981",44),1690,790,d+.1); s.post.append(flash(d)); return s
@memo
def newspaper():
    im=Image.new("RGBA",(1020,760),(240,234,216,255)); d=ImageDraw.Draw(im); S="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"; d.text((510,56),"EXTRA!  EXTRA!",font=F(58,S),fill=K,anchor="mm"); d.line([(30,102),(990,102)],fill=K,width=6); d.line([(30,112),(990,112)],fill=K,width=2)
    d.text((510,182),"\"THE LITTLE",font=F(104),fill=K,anchor="mm"); d.text((510,290),"SAVIOR\"",font=F(120),fill=(190,24,24),anchor="mm"); c=raws("mk1").resize((430,337),Image.LANCZOS); g=c.convert("LA").convert("RGBA"); b=Image.new("RGBA",(480,350),(196,190,172,255)); b.alpha_composite(g,(25,8)); im.paste(b.convert("RGB"),(36,376))
    r=random.Random(2)
    for i in range(12):
        for x in(548,776): d.rectangle([x,384+i*29,x+int(206*(1 if i%5!=4 else r.uniform(.4,.7))),384+i*29+10],fill=(150,144,130))
    a=np.asarray(im.convert("RGB")).astype(np.float32); a+=np.random.default_rng(1).normal(0,6,a.shape[:2])[...,None]; return Sp(hs(Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert("RGBA"),(14,16)))
@shot("a4_0")
def _(t):
    s=Shot(1,t.D,bgimg(1,1)); p=t.w("press")
    def np_(f,q,_): u=cl(q/.55); mid(f,newspaper(),1290,425,eo(u)*(.94+.010*q),-6+(1-eo(u))*560)
    s.fn(np_,.05); s.a(spray("IT WORKS!",180,YE,seed=5,rot=4,maxw=640),350,200,t.w("works")-.1,"stamp"); s.a(arrow_(250,WH,6,-10),480,390,p,"pop"); s.a(mark("the press loved it",58,WH,rot=3,maxw=560),340,540,p+.2,"slideL",snd=False); s.fx("paper",.05); return s
@shot("a4_2")
def _(t):
    s=Shot(1,t.D,bgimg(1,2),pan=(0,0)); m=bare("mk1",190); d=[(255,190,40)]
    def rows(f,q,_):
        for j in range(3):
            y=560+j*0; 
        f[640:826]=cv2.convertScaleAbs(f[640:826],alpha=.45); f[812:826]=(24,24,28)
        for i in range(12): x=(i*215+q*430)%(12*215)-200; blit(f,m,x,660)
    s.fn(rows); s.fn(lambda f,q,_:num(f,f"{int(cnt(q,1.5,1000000,2.4)):,}",W/2,300,270,WH,16),.05); s.a(lab("GOLFS BUILT",66,K,YE,2),W/2,108,.1); s.a(lab("MARCH 1974  >  OCTOBER 1976",48),W/2,515,t.w("just")-.1,"slideR",snd=False); s.fx("count",.05); return s
@shot("a5_0")
def _(t):
    s=Shot(1,t.D,bgimg(1,0)); g=t.l(1); s.a(spray("WHY",210,WH,seed=3,rot=4),470,190,.1,"pop",out=g); s.a(spray("\"GOLF\"?",330,YE,seed=6,rot=2,maxw=1100),W/2+40,470,t.w("golf")-.15,"stamp",out=g); r=random.Random(3)
    def waves(f,q,_):
        u=eo(q/.6)
        def d(c):
            for k,(col,y,am,sp) in enumerate((((20,70,130),230,34,1.0),((30,110,180),330,40,-1.4),((60,170,220),450,36,1.9))):
                P=[(x,y+(1-u)*700+am*math.sin(x/150+q*sp*2.2+k)+am*.4*math.sin(x/61-q*3+k)) for x in range(0,W+30,24)]; c.move_to(0,900); [c.line_to(*p) for p in P]; c.line_to(W,900); c.close_path(); rgb(c,col); c.fill(); ln(c,P,(235,248,255),9)
        blit(f,cw(W,840,d),0,172)
    s.fn(waves,g-.1); s.a(spray("GULF STREAM",215,WH,seed=8,rot=2,maxw=1300),W/2,250,g+.12,"pop"); s.a(lab("MOST PEOPLE SAY:",50,K,YE,-2),520,90,g+.05,"slideL",snd=False); s.fx("wave",g); return s
@shot("a5_2")
def _(t):
    s=Shot(1,t.D,bgimg(1,1),pan=(-1,0)); h=t.w("horse"); g=glyph("\u265e",600); s.a(haz(2100,80,YE),W/2,800,0,"cut",idle=0); s.a(lab("HANS-JOACHIM ZIMMERMANN",56,WH,K,1),620,120,t.l(2)+.2,"slideL",snd=False); s.a(lab("VW HEAD OF PURCHASING",42,K,YE,1),560,215,t.l(2)+.5,"slideL",snd=False)
    s.a(spray("A BETTER STORY",170,WH,seed=4,rot=3,maxw=1200),W/2,480,t.w("better")-.35,"pop",out=t.l(3)-.7)
    def run(f,q,_):
        u=eo(q/1.0); x=2350-(2350-1430)*u; b=abs(math.sin(q*11))*46*(1-cl(q/1.05)); mid(f,g,x,470-b,1,math.sin(q*11)*7*(1-cl(q/1.05))+math.sin(q*2)*1.5)
        if q<1.2: [ _puff(f,x+230+i*42,735-((i*37)%40),30+i*5,(225,205,170),.55*(1-q/1.2)) for i in range(7)]
    s.fn(run,t.l(3)-.55); s.a(spray("GOLF",330,WH,seed=7,rot=3,maxw=860),560,430,t.l(3)-.06,"stamp"); s.a(spray("WAS HIS HORSE!",120,YE,seed=9,rot=2,maxw=860),570,655,t.w("was")-.05,"pop"); s.fx("gallop",t.l(3)-.55); s.fx("neigh",h); return s
@shot("a6_0")
def _(t):
    s=Shot(1,t.D,cv2.convertScaleAbs(bgimg(1,2),alpha=.22)); c=sil("mk1gti",1180,(8,8,10))
    def spot(f,q,_): cv2.ellipse(f,(W//2,700),(760,95),0,0,360,(92,84,60),-1,cv2.LINE_AA)
    s.fn(spot); s.a(c,W/2,500,0,"fade",.4,grow=.015); s.a(plain("?",300,(90,90,96)),W/2,520,.2,"fade",idle=0); p=t.w("secret"); im=Image.new("RGBA",(980,240),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle([12,12,968,228],20,outline=RED+(255,),width=16); d.text((490,120),"TOP SECRET",font=F(150),fill=RED+(255,),anchor="mm"); s.a(Sp(rotim(im,9)),W/2,330,p-.1,"stamp",idle=0); return s
@shot("a6_1")
def _(t):
    g=t.w("gti") if any(w[0]=="gti" and w[2]=="a6" for w in TL["words"]) else t.w("the",1); s=Shot(1,t.D,bgimg(5,1)); s.a(car("mk1gti",1180),1240,520,0,"slideR",.36,grow=.006); s.a(spray("GTI",420,RED,seed=4,rot=4),420,250,g-.05,"stamp"); s.a(disc("108","HP",108,YE,K,-6),240,610,g+.3); s.a(disc("182","KM/H",108,WH,K,6),500,640,g+.5); s.post.append(flash(0)); s.fx("rev",.05); return s
@memo
def golfball(R):
    q=2*R+20; yy,xx=np.mgrid[0:q,0:q].astype(np.float32); u=(xx-R-10)/R; v=(yy-R-10)/R; r2=u*u+v*v; z=np.sqrt(np.clip(1-r2,0,1)); l=np.clip(-.45*u-.6*v+.66*z,0,1); c=150+105*l
    lon=np.arctan2(u,z+1e-3); lat=np.arcsin(np.clip(v,-1,1)); m=9.; b=lat*m; a=lon*m*np.cos(np.round(b)/m)+(np.round(b)%2)*.5; dd=np.sqrt((a-np.round(a))**2+(b-np.round(b))**2); c-=np.clip(.40-dd,0,1)*120*(.4+.6*z); al=np.clip((1-np.sqrt(r2))*R,0,1)*255; return Image.fromarray(np.dstack([np.clip(c,0,255)]*3+[al]).astype(np.uint8))
@shot("a7_0")
def _(t):
    s=Shot(1,t.D,tartan(),zoom=.05); b=t.w("ball" if any(w[0].startswith("ball") and w[2]=="a7" for w in TL["words"]) else "golf"); im=Image.new("RGBA",(620,840),(0,0,0,0)); d=ImageDraw.Draw(im); d.rectangle([286,480,334,840],fill=(196,198,204,255)); d.rectangle([298,480,308,840],fill=(240,242,246,255)); d.polygon([(200,840),(420,840),(360,690),(260,690)],fill=(24,24,27,255)); im.alpha_composite(golfball(250),(50,20))
    s.a(Sp(stick(im,10)),1430,470,b-.35,"slideU",.4); s.a(spray("TARTAN SEATS",150,WH,seed=3,rot=3,maxw=1000),590,250,t.w("tartan")-.03,"stamp"); s.a(spray("GOLF BALL",170,YE,seed=6,rot=3,maxw=900),570,480,b-.1,"pop"); s.a(mark("as a gear knob",76,WH,rot=2,maxw=700),570,640,t.w("gear")-.05,"slideL",snd=False); return s
@shot("a7_1")
def _(t):
    s=Shot(1,t.D,bgimg(5,2)); a=t.l(2)
    def bars(f,q,_):
        h1=20*eo(q/.4); cv2.rectangle(f,(330,780),(630,int(780-h1)),WH,-1); u=cl((q-(a-.1))/1.5); v=1-(1-u)**2.4; h=600*v
        if u>0: cv2.rectangle(f,(812,790),(1112,int(780-h+10)),K,-1); cv2.rectangle(f,(800,780),(1100,int(780-h)),RED,-1); num(f,f"{int(461690*v):,}",950,int(780-h)-62,100,WH,10)
        num(f,"5,000",480,690,100,WH,10)
    s.a(lab("PLANNED",50),480,590,.25); s.fn(bars,.05); s.a(lab("BUILT",50,K,YE),950,690,a+.9); s.a(car("mk1gti",640),1530,600,.1,"slideR",.36); s.a(spray("x92",260,YE,seed=5,rot=5),1540,250,a+1.4,"stamp"); s.fx("count",a); return s
@shot("a8_0")
def _(t):
    s=Shot(1,t.D,bgimg(1,2),pan=(0,0)); c=bare("mk1gti",760,True); e=t.l(1); r=t.l(2)
    s.a(spray("1976",300,WH,seed=6,rot=4),370,190,e-.05,"stamp"); s.a(spray("ELECTRIC?!",190,YE,seed=3,rot=2,maxw=1000),1250,150,t.w("electric")-.08,"stamp"); s.a(spray("ALMOST NOBODY KNOWS",130,WH,seed=2,rot=2,maxw=1500),W/2,330,.05,"pop",out=e-.1)
    def dr(f,q,_):
        road(f,690,q,820 if q<r+1.6 else 820*max(0,1-(q-r-1.6)),150); mid(f,car("mk1gti",760,True,7),640,600+math.sin(q*17)*1.6)
        k=.95 if q<r else .95-.88*cl((q-r)/1.7); 
        def d(c):
            box(c,6,6,560,210,26,(28,29,33),10,WH); box(c,566,66,34,90,8,WH,4); w=520*k; rr(c,26,26,max(24,w),170,14); rgb(c,GR if k>.35 else RED); c.fill(); poly(c,[(300,34),(230,122),(286,122),(262,190),(350,96),(294,96),(318,34)],YE,6)
        mid(f,cw(610,222,d),1450,370,eb(q/.3) if q<.3 else 1)
        if q>r: num(f,f"{int(cnt(q-r,1.5,50,1.5))} KM",1470,560,130,WH,12)
    s.fn(dr); s.a(lab("RANGE",44,K,YE,3),1130,560,r-.05); s.a(tag("SYMBOL PHOTO"),150,990-15,e,"fade",idle=0); s.fx("zap",e+.1); s.fx("down",r+.2); return s
