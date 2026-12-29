"""Outro 'two garages': the prices are painted on two roller doors, the same car revs behind both, the doors creep up, light pours out... SLAM. The answer comes tomorrow."""
import sys; sys.path.insert(0,"/home/claude/vid/src")
import math, random, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import urban as U, panels as P, price_r5 as B
W,H=1080,1920; DW,DH=462,770; Y0=545; XS=(48,570); FLOOR=Y0+DH
cl=lambda u,a=0.,b=1.:max(a,min(b,u)); sm=lambda u:cl(u)**2*(3-2*cl(u))
T=dict(shutA=.20,shutB=.42,revA=1.15,revB=1.95,rise=2.75,slam=4.72,end=6.0)
def glow(r,col,p=1.6):
    yy,xx=np.mgrid[-r:r+1,-r:r+1].astype(np.float32)/r; g=np.clip(1-np.sqrt(xx**2+yy**2),0,1)**p; return (g[...,None]*np.array(col,np.float32)).astype(np.uint8)
def add(a,g,cx,cy,k,sx=1.,sy=1.,clip=None):
    if k<=.01: return
    if sx!=1 or sy!=1: g=cv2.resize(g,(max(2,int(g.shape[1]*sx)),max(2,int(g.shape[0]*sy))))
    h,w=g.shape[:2]; x,y=int(cx-w/2),int(cy-h/2); X0,Y0_,X1,Y1=clip or (0,0,W,H); x0,y0,x1,y1=max(X0,x),max(Y0_,y),min(X1,x+w),min(Y1,y+h)
    if x1<=x0 or y1<=y0: return
    a[y0:y1,x0:x1]=cv2.add(a[y0:y1,x0:x1],cv2.convertScaleAbs(g[y0-y:y1-y,x0-x:x1-x],alpha=k))
def door(col,price,seed):
    a=np.zeros((DH,DW,3),np.float32); y=np.arange(DH)%46; sh=np.where(y<5,.45,np.where(y<12,1.18,1.02-.30*(y-12)/34)); a[:]=np.array(col,np.float32)[None,None]*sh[:,None,None]
    rng=np.random.default_rng(seed); a*=(1+.05*cv2.GaussianBlur(rng.normal(0,1,(DH,DW)).astype(np.float32),(0,0),1.2)*3)[...,None]*(1-.18*np.linspace(-1,1,DW)**2)[None,:,None]
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(im)
    for _ in range(26): x,yy=rng.integers(0,DW),rng.integers(0,DH); d.line([x,yy,x+rng.integers(-24,24),yy+rng.integers(6,46)],fill=(20,20,22,70),width=int(rng.integers(1,4)))
    t=U.fit(U.spray_text(price,190,(255,255,255),seed=seed,drips=True),DW-34); t=t.resize((t.width,int(t.height*1.55)),Image.LANCZOS); im.alpha_composite(t,((DW-t.width)//2,340-t.height//2))
    hz=U.hazard(DW,54,(255,214,40),(20,20,20)).convert("RGBA").crop((0,0,DW,54)); im.alpha_composite(hz,(0,DH-54)); d.rectangle([DW//2-60,DH-92,DW//2+60,DH-66],fill=(28,28,31,255),outline=(150,152,158,255),width=4); return np.array(im.convert("RGB"))
def interior(carp):
    g=np.linspace(0,1,DH)[:,None,None]; a=(np.array([[[20,17,24]]],np.float32)*(1-g)+np.array([[[92,64,34]]],np.float32)*g); a=np.repeat(a,DW,1); im=Image.fromarray(a.astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(im)
    for x in range(-60,DW+60,58): d.line([x,0,DW/2+(x-DW/2)*.72,DH-150],fill=(8,8,10,130),width=4)
    d.rectangle([0,DH-90,DW,DH],fill=(34,28,24,255)); c=Image.open(carp).convert("RGBA"); c=c.crop(c.getbbox()); w=448; c=c.resize((w,round(w*c.height/c.width)),Image.LANCZOS); k=np.array(c); k[...,:3]=(k[...,:3]*np.array([.50,.44,.40])).astype(np.uint8); y=DH-c.height-26
    sh=Image.new("RGBA",im.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse([10,DH-70,DW-10,DH-8],fill=(0,0,0,170)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9))); im.alpha_composite(Image.fromarray(k),((DW-w)//2,y)); return np.array(im.convert("RGB")),((DW-w)//2,y,w/ (Image.open(carp).convert("RGBA").getbbox()[2]-Image.open(carp).convert("RGBA").getbbox()[0]))
def wall(seed=11):
    U.W,U.H=W,H; P.rnd=random.Random(seed); bg=U.concrete(seed,(16,18,40)); 
    for w,h,c,dd,x,y,r in ((420,470,(110,60,200),(40,20,90),70,240,-9),(460,420,(0,120,150),(10,50,70),1010,420,8)): U.paste(bg,U.hard_shadow(U.poster(w,h,c,dd),(8,10),160),x,y,r)
    a=np.asarray(bg.convert("RGB")).astype(np.float32)*np.array([.50,.50,.60]); fl=a[FLOOR:].copy(); u=np.linspace(0,1,H-FLOOR)[:,None,None]; a[FLOOR:]=fl*(.50+.35*u); im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(im); d.rectangle([0,FLOOR,W,FLOOR+9],fill=(12,12,16,255))
    for x in XS:                                              # steel frames
        d.rounded_rectangle([x-22,Y0-96,x+DW+22,FLOOR+4],14,fill=(46,48,56,255),outline=(12,12,14,255),width=7); d.rectangle([x-8,Y0-6,x+DW+8,FLOOR],fill=(10,10,12,255))
        for i in range(6): d.ellipse([x-17,Y0-70+i*150,x-7,Y0-60+i*150],fill=(120,122,130,255)); d.ellipse([x+DW+7,Y0-70+i*150,x+DW+17,Y0-60+i*150],fill=(120,122,130,255))
    return im
class Garage:
    def __init__(s,carp,prices,lamps,cols=((0,176,162),(226,62,122))):
        s.doors=[door(cols[i],prices[i],31+i) for i in(0,1)]; s.inn,(cx,cy,k)=interior(carp); s.lamps=[(cx+x*k,cy+y*k) for x,y in lamps]; s.g=glow(330,(255,226,160)); s.fl=glow(150,(255,250,235),2.6); s.pool=glow(400,(255,200,110),1.2); s.pf=[glow(90,(150,140,130),1.1)]
        f=ImageFont.truetype(B.INTER,76); s.sg=[]
        for i,l in enumerate("AB"): im=Image.new("RGBA",(150,112),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle([3,3,146,108],22,fill=(255,214,40,255),outline=(15,15,15,255),width=8); d.text((75,55),l,font=f,fill=(15,15,15),anchor="mm"); s.sg.append(im)
    def lift(s,i,t):
        a=T["shutA"] if i==0 else T["shutB"]
        if t<a: return DH*(1-cl((t-a+.2)/.2)**2)              # the doors crash down
        b=26*abs(math.sin((t-a)*22))*max(0,1-(t-a)/.22); r=T["revA"] if i==0 else T["revB"]
        if r<t<r+.62: b+=16+12*math.sin((t-r)*31+i)           # rattle with every rev
        if t>T["rise"]: u=(t-T["rise"])/(T["slam"]-T["rise"]); b=max(b,DH*(.05+.40*sm(u*.94)+.012*math.sin(t*37+i))) if t<T["slam"]-.09 else DH*.45*(1-cl((t-T["slam"]+.09)/.09)**2)
        return max(0,b)
    def power(s,i,t):
        r=T["revA"] if i==0 else T["revB"]; k=.12*(t>.7)
        if r<t<r+.75: k=max(k,math.sin(math.pi*cl((t-r)/.75))*(.85+.15*math.sin(t*60)))
        if T["rise"]<t<T["slam"]: k=max(k,.35+.65*sm((t-T["rise"])/1.6)*(.92+.08*math.sin(t*70+i)))
        return k if t<T["slam"] else 0.
    def draw(s,base,t,rng):
        a=np.asarray(base.convert("RGB")).copy(); sx=sy=0
        for ts,am in((T["shutA"],15),(T["shutB"],15),(T["slam"],30)):
            if 0<=t-ts<.3: q=(1-(t-ts)/.3)**2*am; sx+=q*math.sin((t-ts)*95); sy+=q*math.cos((t-ts)*77)
        if T["rise"]<t<T["slam"]: q=5*sm((t-T["rise"])/1.6); sx+=rng.uniform(-q,q); sy+=rng.uniform(-q,q)
        for i,x in enumerate(XS):
            l=int(min(DH,s.lift(i,t))); k=s.power(i,t); jx=int(rng.uniform(-4,4)*(k>.45)); r=a[Y0:FLOOR,x:x+DW]; r[:]=cv2.convertScaleAbs(s.inn,alpha=.45+1.15*k)
            if l>0:
                for hx,hy in s.lamps: add(a,s.g,x+hx,Y0+hy,k*.34,.8,.8,clip=(x,FLOOR-l,x+DW,FLOOR))
                for n in range(7): ph=(t*.55+n/7+i*.3)%1; add(a,s.pf[0],x+60+n*56+24*math.sin(t*2+n),FLOOR-20-ph*230,.42*k*(1-ph),1.1+ph*1.6,1.1+ph*1.6,clip=(x,FLOOR-l,x+DW,FLOOR))
            v=DH-l
            if v>0:
                d=s.doors[i][l:DH]; d=np.roll(d,jx,1) if jx else d; a[Y0:Y0+v,x:x+DW]=cv2.convertScaleAbs(d,alpha=.90-.18*k)
                if l>0: a[Y0+v:min(FLOOR,Y0+v+5),x:x+DW]=(8,8,10)
            if l>0:
                for hx,hy in s.lamps:
                    if hy>DH-l+8: add(a,s.fl,x+hx,Y0+hy,k,.55+.45*k,.55+.45*k); add(a,s.fl,x+hx,Y0+hy,k*.45,3.4,.07)
            add(a,s.pool,x+DW/2,FLOOR+20+150*k,k*(.42+.9*min(1,l/250)),.86,.62,clip=(0,FLOOR+4,W,H)); add(a,s.pool,x+DW/2,FLOOR,k*.75*(1-min(1,l/180)),.60,.055)
        if t>=T["slam"]:
            q=t-T["slam"]; dk=1-.80*cl(q/.10); a=cv2.convertScaleAbs(a,alpha=dk)
            for i,x in enumerate(XS):
                for n in range(9): r_=random.Random(n+i*20); add(a,s.pf[0],x+r_.uniform(0,DW),FLOOR-10-q*r_.uniform(20,120),.50*max(0,1-q/1.1),1.2+q*2.2,.8+q*1.2)
        if sx or sy: a=cv2.warpAffine(a,np.float32([[1.03,0,sx-W*.015],[0,1.03,sy-H*.015]]),(W,H),borderMode=cv2.BORDER_REFLECT)
        base.paste(Image.fromarray(a),(0,0))
        for i,x in enumerate(XS):
            if t<T["slam"]: base.alpha_composite(s.sg[i],(int(max(0,x+DW/2-75+sx)),int(Y0-112+sy)))
