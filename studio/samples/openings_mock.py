import sys; sys.path.insert(0,"/home/claude/carera-bot/studio/long/golf8")
import teaser as T; from teaser import *; import leng as E
Q="/home/claude/vid/hook/"
def hue(k,to,sf=1.,vf=1.): 
    a=np.array(raws(k)); h=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV).astype(np.int32); m=((h[...,0]<10)|(h[...,0]>170))&(h[...,1]>110); h[...,0]=np.where(m,to,h[...,0]); h[...,1]=np.where(m,h[...,1]*sf,h[...,1]); h[...,2]=np.where(m,np.clip(h[...,2]*vf,0,255),h[...,2]); o=a.copy(); o[...,:3]=cv2.cvtColor(np.clip(h,0,255).astype(np.uint8),cv2.COLOR_HSV2RGB); return Image.fromarray(o)
I={"76":raws("mk1gti"),"04":hue("mk5",104,.9),"24":raws("mk8")}
def C(k,w): im=I[k]; im=im.resize((w,round(w*im.height/im.width)),Image.LANCZOS); return Sp(stick(im,11,(12,15)))
def B(c,v): return bg(c,v)[70:1990,50:1130].copy()
def pt(t,size,rot=-4):                                # price tag
    f=F(size); w=int(f.getlength(t))+size; h=int(size*1.35); im=Image.new("RGBA",(w+size,h+20),(0,0,0,0)); d=ImageDraw.Draw(im); p=[(6,h//2+6),(size*.55,6),(w+size*.6,6),(w+size*.6,h+6),(size*.55,h+6)]; d.polygon(p,fill=YE+(255,)); d.line(p+[p[0]],fill=K+(255,),width=7); d.ellipse([size*.42,h/2-6,size*.42+24,h/2+18],fill=K+(255,)); d.text((size*.85,h/2+4),t,font=f,fill=K,anchor="lm"); return Sp(rotim(hs(im,(8,10)),rot))
def sub(f,t,h,y=1560): s=subimg(t,h); mid(f,s,W/2,y,1.15)
def e1a():
    f=B(5,1); mid(f,spray("BUILT IN",230,WH,seed=3,rot=3,maxw=900),W/2,330); mid(f,spray("SECRET.",300,RED,seed=5,rot=3,maxw=980),W/2,560); mid(f,C("76",1010),W/2,1030); sub(f,"THIS CAR WAS|BUILT IN SECRET.","BUILT IN SECRET."); return f
def e1b():
    f=e1a_(); mid(f,haz(1300,190,YE,2),W/2,450); mid(f,spray("ONE CAR. THREE ERAS.",120,WH,seed=4,rot=2,maxw=1000),W/2,448); mid(f,lab("THE VW GOLF GTI",62,K,YE,-2),W/2,600); mid(f,spray("1976",200,WH,seed=8,rot=4),290,1370); sub(f,"ONE CAR. THREE ERAS.|THE GOLF GTI...","THE GOLF GTI..."); return f
def e1a_(): f=B(5,1); mid(f,C("76",1010),W/2,1000); return f
def e2a(): f=B(0,0); mid(f,spray("ONE CAR.",290,WH,seed=3,rot=3,maxw=980),W/2,400); mid(f,C("76",1030),W/2,960); mid(f,spray("1976",260,YE,seed=8,rot=4),W/2,1400); return f
def e2b(): f=B(2,1); mid(f,spray("ERAS.",400,YE,seed=3,rot=3,maxw=980),W/2,390); mid(f,C("24",1000),W/2,970); mid(f,spray("2024",260,WH,seed=8,rot=4),W/2,1420); return f
def e3(q):
    f=B(4,0); 
    for k,y,x,w in(("76",600,430,740),("04",965,640,740),("24",1330,430,720)): mid(f,C(k,w),x,y)
    mid(f,spray("ONE GOT 12 CYLINDERS",150,WH,seed=3,rot=3,maxw=1020),W/2,260)
    for t,x,y in(("1976",900,560),("2004",150,960),("2024",900,1300)): mid(f,lab(t if not q else t+"?",56,K if q else WH,YE if q else K,3),x,y)
    if q: mid(f,spray("WHICH ONE?",230,YE,seed=6,rot=3,maxw=980),W/2,1625)
    return f
def p1(q):
    f=B(0,1); mid(f,spray("1976 PRICE?",200,WH,seed=3,rot=3,maxw=900),W/2,300); mid(f,C("76",1000),W/2,740); mid(f,lab("VW GOLF GTI",54,WH,K,3),800,1010)
    for i,(l,p,c) in enumerate((("A","$2,500",(0,200,180)),("B","$5,500",(255,90,150)),("C","$9,500",(90,150,255)))): y=1145+i*178; mid(f,pt(p,120,0),640,y); mid(f,lab(l,110,K,c,0),250,y)
    sub(f,"COMMENT A, B OR C ↓" if q else "GUESS HOW MUCH...","A, B OR C" if q else "HOW MUCH...",1690); return f
def p2(q):
    f=B(1 if q else 7,1)
    if not q: mid(f,spray("TODAY:",230,WH,seed=3,rot=3),W/2,330); mid(f,C("24",980),W/2,790); mid(f,pt("$48,000",165),W/2,1260); return f
    mid(f,spray("AND IN 1976?",190,YE,seed=3,rot=3,maxw=980),W/2,290); mid(f,C("76",1000),W/2,720); mid(f,pt("$ ?,???",175),W/2,1130); mid(f,C("24",330),260,1440); mid(f,lab("2024 = $48,000",50,WH,K,2),700,1450); return f
def p3(q):
    f=B(8,0); mid(f,spray("$10,000?",290,WH,seed=3,rot=3,maxw=980),W/2,330); mid(f,C("76",1000),W/2,780); mid(f,lab("VW GOLF GTI, 1976",54,WH,K,2),W/2,1090)
    def ar(c,up,col): p=[(150,20),(280,170),(205,170),(205,290),(95,290),(95,170),(20,170)]; p=p if up else [(x,310-y) for x,y in p]; poly(c,p,col,12)
    mid(f,cw(300,310,lambda c:ar(c,1,(60,200,90))),270,1330); mid(f,cw(300,310,lambda c:ar(c,0,(235,50,45))),810,1330); mid(f,lab("HIGHER",66,WH,K),270,1560); mid(f,lab("LOWER",66,WH,K),810,1560)
    if q: mid(f,lab("COMMENT YOUR GUESS ↓",50,K,YE,-1),W/2,1690)
    return f
def now(fn,t): c=cv2.VideoCapture(Q+fn); c.set(1,int(t*30)); return cv2.cvtColor(c.read()[1],cv2.COLOR_BGR2RGB)
def sheet(out,cols):
    w,h=450,800; g=18; o=np.full((90+2*(h+58)+10,4*(w+g)+g,3),(24,24,27),np.uint8)
    for i,(n,c,(t0,a),(t1,b)) in enumerate(cols):
        x=g+i*(w+g); s=plain(n,40,K if i else WH); 
        if i: cv2.rectangle(o,(x,16),(x+w,76),YE,-1)
        mid(o,s,x+w/2,46,min(1,(w-20)/s.w))
        for r,(t,f) in enumerate(((t0,a),(t1,b))): y=90+r*(h+58); o[y:y+h,x:x+w]=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA); p=plain(t,30,(215,215,220)); blit(o,p,x+w/2-p.w/2,y+h+12)
    Image.fromarray(o).save(out,quality=91)
eg="g_2026-12-06_carera_gti_eras.mp4"; pg="g_2026-12-06_carera_gti_price.mp4"
sheet(Q+"CarEra_openings_three_eras.jpg",[("NOW",0,("0.0 s",now(eg,0)),("1.5 s",now(eg,1.5))),("A  FACT FIRST",0,("0.0 s",e1a()),("2.0 s",e1b())),("B  THREE HITS",0,("0.0 s",e2a()),("1.2 s",e2b())),("C  RIDDLE",0,("0.0 s",e3(0)),("1.2 s",e3(1)))])
sheet(Q+"CarEra_openings_guess_the_price.jpg",[("NOW",0,("0.0 s",now(pg,0)),("1.5 s",now(pg,1.5))),("A  THREE CHOICES",0,("0.0 s",p1(0)),("1.5 s",p1(1))),("B  TODAY FIRST",0,("0.0 s",p2(0)),("1.5 s",p2(1))),("C  HIGHER / LOWER",0,("0.0 s",p3(0)),("1.5 s",p3(1)))])
