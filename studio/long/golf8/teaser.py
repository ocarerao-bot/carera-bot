"""9:16 teaser (post + story) for the long video, cut to the user's own voice. python3 teaser.py prev | render"""
import sys,os,subprocess,json,math,random,numpy as np,soundfile as sf
import leng as E
E.W,E.H,E.BW,E.BH,E.SUBY=1080,1920,1180,2060,1490; E.PW=1640
import shots1 as S1; S1.W,S1.H=1080,1920
from leng import *; from shots1 import pistons,glyph,scrib,arrow_,flash,CARS8,confetti
W,H,BW,BH=1080,1920,1180,2060; O=D+"teaser/"; TL=json.load(open(D+"tl.json")); w_=lambda k,x:[w[1] for w in TL["words"] if w[2]==k and w[0].startswith(x)][0]; LN={(l["id"],l["i"]):l for l in TL["lines"]}
CUT=[0,3.0667,6.8333,10.8333,15.5,19.5,24.5]; TOT=CUT[-1]; WORKS=17.45; ERA=20.75
# ---------- voice track + envelope for the live waveform
v0,SR=sf.read(D+"voice.wav",dtype="float32"); V=np.zeros(int(TOT*SR),np.float32); V[:int(15.25*SR)]=v0[:int(15.25*SR)]
def add(a,b,t): x=v0[int(a*SR):int(b*SR)].copy(); n=int(.02*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); i=int(t*SR); V[i:i+len(x)]+=x
k=LN["a4",0]; add(k["a"]-.06,k["b"]+.10,WORKS-.06); k=LN["z3",0]; add(k["a"]-.06,k["b"]+.12,ERA-.06)
_e=np.sqrt(np.convolve(V**2,np.ones(1600)/1600,"same"))[::400]; _e=np.clip(_e/np.percentile(_e[_e>.02],92),0,1.15)   # 120 values per second
env_=lambda t:float(_e[int(np.clip(t*120,0,len(_e)-1))])
def bg(ch,v,dim=1.):
    fn=f"{O}bg{ch}_{v}.png"
    if not os.path.exists(fn):
        U.W,U.H=BW,BH; p=PAL[ch]; r=random.Random(ch*17+v*5+4); P.rnd=random.Random(ch*7+v+1); b=U.concrete(ch*31+v*7+2,p["tint"]); xs=[(110,260),(1090,330),(1080,1620),(120,1750)]; r.shuffle(xs)
        for i,(x,y) in enumerate(xs): c=p["p"][i%3]; o=p["p"][(i+1)%3]; U.paste(b,U.hard_shadow(U.poster(r.randint(380,520),r.randint(460,640),c,tuple(int(a*.55+q*.45) for a,q in zip(c,o)),18),(8,10),150),x,y,r.uniform(-12,12))
        U.paste(b,U.spray_blob((1150,1500),p["b"],ch*13+v+6),BW/2,BH/2-90,r.uniform(-6,6)); a=np.asarray(b.convert("RGB")).astype(np.float32); yy,xx=np.mgrid[0:BH,0:BW].astype(np.float32); d2=((xx/BW-.5)*2)**2+((yy/BH-.5)*2)**2; Image.fromarray(np.clip(a*(1-.18*d2)[...,None],0,255).astype(np.uint8)).save(fn)
    a=cv2.cvtColor(cv2.imread(fn),cv2.COLOR_BGR2RGB); return a if dim==1 else cv2.convertScaleAbs(a,alpha=dim)
def mic(c,x,y,s,col=YE,line=K):
    lw=.10*s; c.new_sub_path(); c.arc(x,y-.12*s,.42*s,0,math.pi); rgb(c,col); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); ln(c,[(x,y+.30*s),(x,y+.52*s)],col,lw); ln(c,[(x-.24*s,y+.54*s),(x+.24*s,y+.54*s)],col,lw); rr(c,x-.25*s,y-.66*s,.50*s,.80*s,.25*s); rgb(c,col); c.fill()
    for i in range(3): ln(c,[(x-.13*s,y-(.42-.16*i)*s),(x+.13*s,y-(.42-.16*i)*s)],line,.045*s)
def strip(f,t):                                    # live waveform of his voice
    def d(c):
        rr(c,4,4,752,112,56); rgb(c,K); c.fill_preserve(); rgb(c,YE); c.set_line_width(6); c.stroke(); mic(c,66,64,76); tx(c,"MY OWN VOICE",124,62,38,WH,0)
        for i in range(24): h=5+62*env_(t-.045*(23-i)); x=446+i*12; rr(c,x,60-h/2,7,h,3.5); rgb(c,YE if h>9 else (120,120,126)); c.fill()
    mid(f,cw(760,120,d),W/2,292)
def shot(i,ch,b): s=Shot(ch,CUT[i+1]-CUT[i],b,pan=(.8,.6)); return s
def subs(s,t0,*ls):
    for t,h,a,b in ls: s.sub(subimg(t,h),a-t0-.04,b-t0)
def s1():
    s=shot(0,0,bg(0,0)); a=w_("h1","two"); s.a(photo("p_pikes",930,3),W/2,730,0,"cut",grow=.012); s.a(spray("1 GOLF...",210,WH,seed=2,rot=3,maxw=760),W/2,1175,0,"cut",out=a-.12); s.a(spray("2 ENGINES",210,WH,rot=3,maxw=900),W/2,430,a-.1,"stamp")
    s.fn(lambda f,q,_:mid(f,pistons(330,250,4,q*17),320,1180,eb(q/.3)),a+.15); s.fn(lambda f,q,_:mid(f,pistons(330,250,4,q*17+1.4,(255,205,60)),730,1180,eb(q/.3)),a+.4); s.a(lab("FRONT",42),320,1045,a+.25); s.a(lab("REAR",42,K,YE),730,1045,a+.5); s.fx("rev",a+.1,.8); subs(s,0,("THIS GOLF HAS|TWO ENGINES.","TWO ENGINES.",.04,3.2)); return s
def s2():
    t0=CUT[1]; s=shot(1,0,bg(0,1)); a=w_("h2","twelve")-t0; b=LN["h2",1]["a"]-t0; X,Y,w=530,960,980; s.a(car("w12r",w),X,Y,0,"slideR",.3,grow=.006); s.a(spray("12",430,WH,seed=6,rot=3),285,500,a-.08,"stamp"); s.a(spray("CYLINDERS",150,WH,seed=7,rot=3,maxw=520),770,560,a+.25,"pop")
    x,y=X-w/2+785*w/1606,Y-w*911/1606/2+165*w/1606; s.a(scrib(118,YE,14),x,y,b,"pop",idle=0); s.a(lab("BACK SEATS?",54,K,YE,-3),760,690-20,b+.15); s.fx("rev",a+.1); subs(s,t0,("THIS ONE HAS|12 CYLINDERS...","12 CYLINDERS...",3.2,5.18),("WHERE THE BACK SEATS|SHOULD BE.","SHOULD BE.",5.22,7.)); return s
def s3():
    t0=CUT[2]; s=shot(2,0,bg(0,2,.36)); n=w_("h3","named")-t0; h=w_("h3","horse")-t0; s.a(spray("NAMED AFTER...",120,WH,rot=2,maxw=880),W/2,450,n-.05,"pop"); s.a(car("mk1",430),800,860,0,"slideR",.3); s.a(spray("?",430,YE,seed=3),275,860,.3,"pop",out=h-.12); s.a(glyph("\u265e",440),255,860,h-.08,"stamp"); s.a(spray("=",150,YE,seed=8),510,860,h+.18,"pop"); s.a(spray("A HORSE?!",190,YE,seed=9,rot=3,maxw=900),W/2,1185,h+.1,"stamp",snd=False); s.fx("neigh",h+.05); subs(s,t0,("AND ITS NAME?|MAYBE A HORSE.","MAYBE A HORSE.",6.96,11.)); return s
def s4():
    t0=CUT[3]; s=shot(3,0,bg(0,0)); 
    for i,(k,w,y) in enumerate(CARS8): X=275+(i%2)*500; Y=(456,655,1015,1215)[i//2]; s.a(car(k,int(w*(.72 if k=="mk1" else .92)),b=7),X,Y,i*.17,"pop",.24); s.a(lab(y,34,K if i%2 else WH,YE if i%2 else K,3),X-165,Y-(75 if i<4 else 58),i*.17+.1,"pop",.2,snd=False)
    g=w_("h4","volkswagen")-t0; s.a(haz(1300,122,YE,2),W/2,815,g-.1,"slideL",idle=0,snd=False); s.a(spray("VOLKSWAGEN GOLF",150,WH,seed=5,rot=2,maxw=1000),W/2,813,g+.02,"stamp"); subs(s,t0,("ONE CAR.","",10.96,11.99),("EIGHT ERAS.","EIGHT ERAS.",12.03,13.2),("THE VOLKSWAGEN|GOLF!","GOLF!",13.26,15.3)); return s
def s5():
    t0=CUT[4]; s=shot(4,5,bg(5,1)); 
    def wave(f,q,_):
        t=q+t0
        def d(c):
            for i in range(27): u=max(0,abs(i-13)-4)/9; h=26+16*math.sin(q*5+i*.8)+470*env_(t-u*.16)*(1-.55*u)*(.75+.25*math.sin(i*2.1+q*20)); x=22+i*40; rr(c,x,300-h/2,24,h,12); rgb(c,YE if i%2 else WH); c.fill()
        mid(f,cw(1090,620,d),W/2,900)
    s.fn(wave,.2); s.fn(lambda f,q,_:mid(f,cw(330,380,lambda c:(circ(c,165,190,155,K,12,YE),mic(c,165,200,190))),W/2,900,eb(q/.3)*(1+.10*env_(q+t0+.3))),.3); s.a(lab("NEW ON THE CHANNEL",56,K,YE,-3),W/2,345,.45,"pop"); s.a(spray("MY OWN VOICE",230,WH,seed=4,rot=3,maxw=960),W/2,500,.62,"stamp"); subs(s,t0,("AND IT WORKS.","IT WORKS.",WORKS,CUT[5]+.1)); s.fx("riser",.0); return s
@memo
def tprint(w):
    im=Image.open(D+"CarEra_Golf_8_Eras_thumbnail.jpg").convert("RGB"); im=im.resize((w,round(w*9/16)),Image.LANCZOS); b=14; o=Image.new("RGBA",(im.width+2*b,im.height+2*b),(248,246,240,255)); o.paste(im,(b,b)); return Sp(rotim(hs(o,(12,14)),2))
def s6():
    t0=CUT[5]; s=shot(5,9,bg(9,1)); s.a(spray("FULL STORY",210,WH,seed=3,rot=3,maxw=940),W/2,440,.12,"stamp"); s.a(tprint(930),W/2,790,.2,"pop",.34)
    s.fn(lambda f,q,_:mid(f,cw(220,220,lambda c:(circ(c,110,110,96,K,10,WH),poly(c,[(82,62),(82,158),(164,110)],YE))),660,885,eb(q/.3)*(1+.05*math.sin(q*6))),.65); s.a(lab("4:43",50,WH,K),905,1010,.8,"pop"); em=Image.open("/home/claude/vid/assets/emblem.png").convert("RGBA").resize((150,150),Image.LANCZOS)
    s.a(Sp(stick(em,8,(7,9))),215,1200,.95,"pop"); s.a(lab("CarEra ON YOUTUBE",62,WH,K,0),620,1200,1.05,"slideR"); subs(s,t0,("WHICH ERA IS|YOUR ERA?","YOUR ERA?",ERA,TOT+1)); s.fx("click",.7); return s
SH=[s1,s2,s3,s4,s5,s6]
def vtear(a,b,u,col): return tear(a,b,u,col)
def vwhip(a,b,u,dr):
    e=sm(u); off=int(H*e); f=np.empty_like(a)
    if dr>0: f[:H-off]=a[off:]; f[H-off:]=b[:off]
    else: f[off:]=a[:H-off]; f[:off]=b[H-off:]
    k=int(170*math.sin(math.pi*cl(u)))|1; return cv2.blur(f,(1,k)) if k>3 else f
def render():
    fn=O+"v.mp4"; ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709",fn],stdin=subprocess.PIPE); pf=None; ev=[]
    for i,m in enumerate(SH):
        s=m(); n0,n1=round(CUT[i]*30),round(CUT[i+1]*30); N=16 if i in(4,5) else 8; ev+=[[n,CUT[i]+t,g] for n,t,g in s.sfx]+([["tear" if i in(4,5) else "whip",CUT[i],1.]] if i else [])
        for j in range(n1-n0):
            f=s.frame(j/30,0,False)
            if pf is not None and j<N: f=vtear(pf,f,(j+.5)/N,PAL[(0,0,0,0,5,9)[i]]["b"]) if N==16 else vwhip(pf,f,(j+1)/(N+1),1 if i%2 else -1)
            if i<4: strip(f,(n0+j)/30)
            ff.stdin.write(np.ascontiguousarray(f).tobytes())
        pf=s.frame(s.D,0,False)
        if i<4: strip(pf,CUT[i+1])
    ff.stdin.close(); assert ff.wait()==0; json.dump(ev,open(O+"ev.json","w")); audio(ev); o=O+"CarEra_Golf_teaser_own_voice.mp4"
    subprocess.run(["ffmpeg","-y","-v","error","-i",fn,"-i",O+"a.m4a","-map","0:v","-map","1:a","-c","copy","-movflags","+faststart",o],check=True); print(o)
def audio(ev):
    src=open("music.py").read(); G={"__name__":"x"}; exec(src[:src.index("CH=[((62")],G); exec("sweep=None\n"+src[src.index("def sweep"):src.index("G=dict(whip")],G)   # instruments and effects only
    mu=sf.read(D+"music.wav")[0]; n=int(TOT*SR); M=np.zeros((n,2)); a=int(15.5*SR); M[:a]=mu[:a]; b=int(6*SR); M[a:a+b]=mu[int(259*SR):int(265*SR)]; c=a+b; q=mu[int(279.5*SR):int(279.5*SR)+n-c]; M[c:c+len(q)]=q
    e=np.repeat(np.clip(_e*1.6,0,1),400)[:n]; e=np.pad(e,(0,n-len(e))); k=np.hanning(int(.3*SR)); e=np.convolve(e,k/k.sum(),"same") if n<1 else __import__("scipy.signal",fromlist=["x"]).oaconvolve(e,k/k.sum(),"same").clip(0,1); g=1-.62*np.clip(e*1.5,0,1)
    t=np.arange(n)/SR; g*=1-.97*np.clip((t-(WORKS-.32))/.05,0,1)*np.clip(((WORKS+1.05)-t)/.05,0,1)                         # music stops for "And it works."
    X=np.zeros((n,2)); lv=dict(whip=.75,tear=.95,pop=.42,swish=.45,stamp=.95,rev=.75)
    for nme,tt,gg in ev:
        if nme=="riser": continue
        x=G["make"](nme); i=int(tt*SR); x=x[:max(0,n-i)]; X[i:i+len(x)]+=(x*gg*lv.get(nme,.7))[:,None]
    mix=V[:n,None]*.98+M*(.40*1.9*g)[:,None]+np.tanh(X)*.36*(1-.35*np.clip(e*1.5,0,1))[:,None]; mix[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]; sf.write(O+"a.wav",np.tanh(mix),SR)
    subprocess.run(["ffmpeg","-y","-v","error","-i",O+"a.wav","-af","loudnorm=I=-14:TP=-2:LRA=11,aresample=192000,alimiter=limit=0.76:attack=2:release=60:level=false,aresample=48000","-c:a","aac","-b:a","256k",O+"a.m4a"],check=True)
if __name__=="__main__":
    if sys.argv[1]=="prev":
        T_=[.25,1.6,2.9,4.6,6.6,8.8,10.6,12.4,14.6,16.3,17.75,19.3,20.3,21.4,24.2]; o=Image.new("RGB",(5*360,3*640)); S=[m() for m in SH]
        for n,t in enumerate(T_):
            i=max(j for j in range(6) if CUT[j]<=t); f=S[i].frame(t-CUT[i],0,False); 
            if i<4: strip(f,t)
            o.paste(Image.fromarray(f).resize((360,640),Image.LANCZOS),(n%5*360,n//5*640))
        o.save(O+"p.jpg",quality=88)
    elif sys.argv[1]=="audio": audio(json.load(open(O+"ev.json")))
    else: render()
