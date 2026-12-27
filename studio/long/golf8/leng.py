"""CarEra 16:9 long-form engine (1920x1080, 30 fps). Frames are RGB uint8, sprites premultiplied. One mp4 per shot."""
import sys,os,math,random,json; sys.path.insert(0,"/home/claude/vid/src")
import numpy as np, cv2, cairocffi as cairo
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import urban as U, panels as P
cv2.setNumThreads(1)
W,H,FPS=1920,1080,30; D="/home/claude/vid/golf8/"; SP=D+"spr/"; IN="/usr/share/fonts/opentype/inter/"; BLACK=IN+"Inter-Black.otf"; DJ="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
K=(15,15,17); WH=(255,255,255); YE=(255,214,0); RED=(226,34,34); GR=(60,190,80)
cl=lambda u,a=0.,b=1.:max(a,min(b,u)); eo=lambda u:1-(1-cl(u))**3; ei=lambda u:cl(u)**3; sm=lambda u:cl(u)**2*(3-2*cl(u))
def eb(u,s=1.55): u=cl(u)-1; return 1+u*u*((s+1)*u+s)
np8=lambda im:np.array(im.convert("RGBA")) if isinstance(im,Image.Image) else im
class Sp:
    def __init__(s,a):
        a=np8(a); al=a[...,3:4].astype(np.uint16); s.rgb=((a[...,:3].astype(np.uint16)*al+127)//255).astype(np.uint8); s.ia=np.repeat(255-a[...,3:4],3,2); s.h,s.w=a.shape[:2]
    @staticmethod
    def raw(rgb,ia): o=object.__new__(Sp); o.rgb=rgb; o.ia=ia; o.h,o.w=rgb.shape[:2]; return o
    def fade(s,k): return Sp.raw(cv2.convertScaleAbs(s.rgb,alpha=k),cv2.convertScaleAbs(s.ia,alpha=k,beta=255*(1-k))) if k<.995 else s
    def grey(s,k):
        g=np.repeat(cv2.cvtColor(s.rgb,cv2.COLOR_RGB2GRAY)[...,None],3,2); return Sp.raw(cv2.addWeighted(s.rgb,1-k,g,k*.8,0),s.ia)
def blit(f,s,x,y):
    x,y=int(round(x)),int(round(y)); a,b,c,d=max(0,x),max(0,y),min(f.shape[1],x+s.w),min(f.shape[0],y+s.h)
    if c<=a or d<=b: return
    sl=(slice(b-y,d-y),slice(a-x,c-x)); f[b:d,a:c]=cv2.add(cv2.multiply(f[b:d,a:c],s.ia[sl],scale=1/255),s.rgb[sl])
def mid(f,s,cx,cy,sx=1.,rot=0.,sy=None):
    sy=sx if sy is None else sy
    if sx<=.01 or sy<=.01: return
    if abs(sx-1)<.0015 and abs(sy-1)<.0015 and abs(rot)<.02 and abs(cx-round(cx))<.02 and abs(cy-round(cy))<.02: return blit(f,s,cx-s.w/2,cy-s.h/2)
    r=math.radians(rot); co,si=math.cos(r),math.sin(r); bw=abs(co)*s.w*sx+abs(si)*s.h*sy; bh=abs(si)*s.w*sx+abs(co)*s.h*sy
    x0,y0=max(0,int(cx-bw/2)-2),max(0,int(cy-bh/2)-2); x1,y1=min(f.shape[1],int(cx+bw/2)+3),min(f.shape[0],int(cy+bh/2)+3)
    if x1<=x0 or y1<=y0: return
    M=np.float32([[co*sx,si*sy,0],[-si*sx,co*sy,0]]); M[0,2]=cx-x0-(M[0,0]*s.w/2+M[0,1]*s.h/2); M[1,2]=cy-y0-(M[1,0]*s.w/2+M[1,1]*s.h/2); q=(x1-x0,y1-y0); fl=cv2.INTER_AREA if max(sx,sy)<.5 else cv2.INTER_LINEAR
    a=cv2.warpAffine(s.rgb,M,q,flags=fl); b=cv2.warpAffine(s.ia,M,q,flags=fl,borderValue=(255,255,255)); r=f[y0:y1,x0:x1]; f[y0:y1,x0:x1]=cv2.add(cv2.multiply(r,b,scale=1/255),a)
# ---------- lettering and paper bits
_c={}
def memo(fn):
    def g(*a,**k):
        q=(fn.__name__,a,tuple(sorted(k.items())))
        if q not in _c: _c[q]=fn(*a,**k)
        return _c[q]
    return g
def F(size,path=BLACK): return ImageFont.truetype(path,int(size))
hs=lambda im,o=(8,10),al=235:U.hard_shadow(im,o,al)
def rotim(im,d): return im.rotate(d,resample=Image.BICUBIC,expand=True) if d else im
@memo
def spray(t,size,col=WH,seed=1,rot=0,maxw=1700,drips=False): return Sp(rotim(U.fit(U.spray_text(t,size,col,seed=seed,drips=drips),maxw),rot))
@memo
def lab(t,size,fg=WH,bg=K,rot=0): return Sp(rotim(hs(U.label(t,size,fg,bg,padx=int(size*.42),pady=int(size*.24)),(6,8)),rot))
@memo
def mark(t,size,col=WH,seed=2,rot=0,maxw=1600):
    f=F(size,IN+"Inter-ExtraBoldItalic.otf"); w=f.getlength(t); f=F(size*min(1,maxw/w),IN+"Inter-ExtraBoldItalic.otf"); im=Image.new("RGBA",(int(f.getlength(t))+30,int(size*1.4)),tuple(col)+(0,)); ImageDraw.Draw(im).text((12,im.height/2),t,font=f,fill=tuple(col)+(255,),anchor="lm",stroke_width=max(4,int(size*.09)),stroke_fill=K+(255,)); return Sp(rotim(hs(im,(5,6),220),rot))
@memo
def haz(w,h,c=YE,rot=0): return Sp(rotim(hs(U.hazard(w,h,c,(20,20,20)),(5,7)),rot))
@memo
def disc(a,b,R,c,fg=K,rot=0):
    q=2*R+24; im=Image.new("RGBA",(q*2,q*2),(0,0,0,0)); d=ImageDraw.Draw(im); o=q; n=lambda t,s,m:min(s,m/F(100).getlength(t)*100)
    d.ellipse([o-2*R,o-2*R,o+2*R,o+2*R],fill=K+(255,)); d.ellipse([o-2*R+14,o-2*R+14,o+2*R-14,o+2*R-14],fill=tuple(c)+(255,)); ls=b.split("\n")
    d.text((o,o-R*(.34 if len(ls)<2 else .62)),a,font=F(n(a,R*1.5,R*3.1)),fill=fg,anchor="mm")
    for i,l in enumerate(ls): d.text((o,o+R*(.84 if len(ls)<2 else .42+.58*i)),l,font=F(n(l,R*(.66 if len(ls)<2 else .56),R*(3.0 if len(ls)<2 else 2.55))),fill=fg,anchor="mm")
    return Sp(rotim(hs(im.resize((q,q),Image.LANCZOS),(6,8)),rot))
def raws(k): return Image.open(SP+k+".png").convert("RGBA")
def stick(im,b=9,sh=(12,15)): return hs(P.sticker(im,b),sh)
@memo
def car(k,w,flip=False,b=9): im=raws(k); im=im.resize((w,round(w*im.height/im.width)),Image.LANCZOS); im=im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im; return Sp(stick(im,b,(int(4+w*.009),int(5+w*.011))))
@memo
def bare(k,w,flip=False): im=raws(k); im=im.resize((w,round(w*im.height/im.width)),Image.LANCZOS); return Sp(im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im)
@memo
def sil(k,w,col=K): im=raws(k); im=im.resize((w,round(w*im.height/im.width)),Image.LANCZOS); o=Image.new("RGBA",im.size,col+(0,)); o.putalpha(im.getchannel("A")); return Sp(stick(o))
@memo
def photo(k,w,rot=0,crop=None,tape=True):
    im=raws(k).convert("RGB"); im=im.crop(crop) if crop else im; im=im.resize((w,round(w*im.height/im.width)),Image.LANCZOS); b=16; o=Image.new("RGBA",(im.width+2*b,im.height+2*b+16),(248,246,240,255)); o.paste(im,(b,b)); o=hs(o,(12,14))
    if tape:
        c=Image.new("RGBA",(o.width,o.height+40),(0,0,0,0)); c.alpha_composite(o,(0,40)); t=Image.new("RGBA",(190,52),(238,222,150,215)); t=t.rotate(-4,expand=True,resample=Image.BICUBIC); c.alpha_composite(t,(o.width//2-95,18)); o=c
    return Sp(rotim(o,rot))
@memo
def torn(w,h,col,seed=1,rot=0): P.rnd=random.Random(seed); im=P.torn(w,h,Image.new("RGB",(w,h),col),amp=7); return Sp(rotim(hs(im,(8,10),180),rot))
@memo
def tag(t,size=25,fg=(235,235,235),bg=(28,28,32)): f=ImageFont.truetype(U.MONO,size); w=int(f.getlength(t))+28; im=Image.new("RGBA",(w,size+20),bg+(225,)); ImageDraw.Draw(im).text((14,(size+20)//2),t,font=f,fill=fg,anchor="lm"); return Sp(im)
@memo
def plain(t,size,col=WH,sw=0,sc=K,path=BLACK): f=F(size,path); d=ImageDraw.Draw(Image.new("L",(4,4))); b=d.textbbox((0,0),t,font=f,stroke_width=sw); im=Image.new("RGBA",(b[2]-b[0]+8,b[3]-b[1]+8),tuple(col)+(0,)); ImageDraw.Draw(im).text((4-b[0],4-b[1]),t,font=f,fill=tuple(col)+(255,),stroke_width=sw,stroke_fill=sc+(255,)); return Sp(im)
class Num:                                        # live counter: fixed digit width
    def __init__(s,size,col=WH,sw=0,sc=K):
        f=F(size); s.g={}; s.adv=int(max(f.getlength(c) for c in "0123456789"))+2; h=int(size*1.3)+2*sw
        for c in "0123456789.,:+-/%kKMHPGmsL x":
            w=int(f.getlength(c))+2; im=Image.new("RGBA",(w+2*sw+4,h),tuple(col)+(0,)); ImageDraw.Draw(im).text((sw+2,h/2),c,font=f,fill=tuple(col)+(255,),anchor="lm",stroke_width=sw,stroke_fill=sc+(255,)); s.g[c]=(Sp(im),s.adv if c.isdigit() else w,w)
    def width(s,t): return sum(s.g[c][1] for c in t)
    def draw(s,f,t,cx,cy,al="m"):
        w=s.width(t); x=cx-w/2 if al=="m" else cx-w if al=="r" else cx
        for c in t: g,a,q=s.g[c]; blit(f,g,x+(a-q)/2-g.w/2+q/2,cy-g.h/2); x+=a
_n={}
def num(f,t,cx,cy,size,col=WH,sw=0,al="m",sc=K):
    q=(size,col,sw,sc); _n.setdefault(q,None); _n[q]=_n[q] or Num(size,col,sw,sc); _n[q].draw(f,t,cx,cy,al)
# ---------- cairo widgets: fn(c,t) draws on w x h
def cw(w,h,fn,*a):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); fn(c,*a); s.flush(); q=np.frombuffer(s.get_data(),np.uint8).reshape(h,s.get_stride()//4,4)[:,:w]; al=q[...,3]
    return Sp.raw(cv2.cvtColor(q,cv2.COLOR_BGRA2RGB),cv2.merge([255-al]*3))
def rgb(c,col,a=1.): c.set_source_rgba(col[0]/255,col[1]/255,col[2]/255,a)
def rr(c,x,y,w,h,r): c.new_sub_path(); [c.arc(px,py,r,a,a+math.pi/2) for px,py,a in((x+w-r,y+r,-math.pi/2),(x+w-r,y+h-r,0),(x+r,y+h-r,math.pi/2),(x+r,y+r,math.pi))]; c.close_path()
def box(c,x,y,w,h,r,col,lw=6,line=K,a=1.): rr(c,x,y,w,h,r); rgb(c,col,a); c.fill_preserve(); rgb(c,line); c.set_line_width(lw); c.stroke()
def circ(c,x,y,r,col,lw=6,line=K): c.new_sub_path(); c.arc(x,y,r,0,7); rgb(c,col); c.fill_preserve(); rgb(c,line); c.set_line_width(lw); c.stroke()
def ln(c,pts,col,lw,cap=cairo.LINE_CAP_ROUND): c.set_line_cap(cap); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; rgb(c,col); c.set_line_width(lw); c.stroke()
def poly(c,pts,col,lw=0,line=K): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); rgb(c,col); c.fill_preserve() if lw else c.fill(); (rgb(c,line),c.set_line_width(lw),c.stroke()) if lw else None
def tx(c,t,x,y,size,col,al=.5):
    c.select_font_face("Inter",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); e=c.text_extents(t); rgb(c,col); c.move_to(x-e[4]*al,y+size*.36); c.show_text(t)
# ---------- backgrounds
PAL=[dict(tint=(40,30,0),b=(255,205,0),p=((40,40,46),(230,60,40),(250,240,220))),dict(tint=(50,24,0),b=(232,96,28),p=((240,200,120),(120,66,40),(250,232,190))),dict(tint=(30,0,34),b=(255,70,160),p=((90,40,170),(0,200,190),(40,30,80))),
 dict(tint=(14,0,36),b=(140,80,235),p=((0,190,170),(255,220,40),(255,90,150))),dict(tint=(30,24,10),b=(255,176,30),p=((40,60,110),(215,222,230),(30,30,36))),dict(tint=(20,4,4),b=(24,24,28),p=((210,34,34),(240,240,236),(60,60,66))),
 dict(tint=(8,30,10),b=(96,200,70),p=((236,240,224),(30,100,60),(150,220,120))),dict(tint=(0,26,30),b=(0,196,180),p=((30,34,40),(236,240,240),(255,120,40))),dict(tint=(20,26,0),b=(188,232,40),p=((30,30,40),(90,70,220),(240,240,240))),dict(tint=(40,30,0),b=(255,205,0),p=((40,40,46),(230,60,40),(250,240,220)))]
BW,BH=2060,1160
def bgimg(ch,v):
    fn=f"{D}bg/{ch}_{v}.png"
    if os.path.exists(fn): return cv2.cvtColor(cv2.imread(fn),cv2.COLOR_BGR2RGB)
    U.W,U.H=BW,BH; p=PAL[ch]; r=random.Random(ch*17+v*5+3); P.rnd=random.Random(ch*7+v); bg=U.concrete(ch*31+v*7+1,p["tint"]); xs=[(150,220),(1900,250),(1880,930),(170,960)]; r.shuffle(xs)
    for i,(x,y) in enumerate(xs):
        c=p["p"][i%3]; o=p["p"][(i+1)%3]; U.paste(bg,U.hard_shadow(U.poster(r.randint(400,560),r.randint(420,620),c,tuple(int(a*.55+b*.45) for a,b in zip(c,o)),18),(8,10),150),x+r.randint(-40,40),y+r.randint(-40,40),r.uniform(-12,12))
    U.paste(bg,U.spray_blob((1750,980),p["b"],ch*13+v+5),BW/2+r.randint(-120,120),BH/2-40,r.uniform(-6,6))
    a=np.asarray(bg.convert("RGB")).astype(np.float32); yy,xx=np.mgrid[0:BH,0:BW].astype(np.float32); d2=((xx/BW-.5)*2)**2+((yy/BH-.5)*2)**2; a*=(1-.20*d2)[...,None]; a=np.clip(a,0,255).astype(np.uint8); Image.fromarray(a).save(fn); return a
def flat(col,dots=None,cell=26):
    a=np.zeros((BH,BW,3),np.uint8)+np.array(col,np.uint8)
    if dots: h=np.array(U.halftone(BW,BH,dots,cell)); m=h[...,3]>0; a[m]=dots
    yy,xx=np.mgrid[0:BH,0:BW].astype(np.float32); d2=((xx/BW-.5)*2)**2+((yy/BH-.5)*2)**2; return np.clip(a*(1-.22*d2)[...,None],0,255).astype(np.uint8)
def tartan(sc=1.):
    n=240; r=np.zeros((n,3),np.float32)+np.array((178,24,30)); bands=[(0,34,(24,24,26)),(44,52,(240,240,236)),(60,100,(120,16,20)),(110,118,(24,24,26)),(150,156,(240,240,236)),(176,210,(24,24,26)),(222,228,(240,240,236))]
    for a,b,c in bands: r[a:b]=c
    xx=np.arange(BW)%n; yy=np.arange(BH)%n; tw=((np.arange(BW)[None]+np.arange(BH)[:,None])//5)%2; a=np.where(tw[...,None]==0,r[xx][None],r[yy][:,None]); a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.8); g=np.random.default_rng(2).normal(0,5,(BH,BW,1)); d2=((np.arange(BW)[None]/BW-.5)*2)**2+((np.arange(BH)[:,None]/BH-.5)*2)**2
    return np.clip((a+g)*(1-.35*d2)[...,None],0,255).astype(np.uint8)
def dark(ch,v): return cv2.convertScaleAbs(bgimg(ch,v),alpha=.34)
# ---------- subtitles
def subimg(txt,hl):
    f=F(52); rows=[]
    for l in txt.split("|"):
        i=l.find(hl) if hl else -1; seg=[(l,0)] if i<0 else [q for q in((l[:i],0),(hl,1),(l[i+len(hl):],0)) if q[0]]; rows.append(seg)
    hh=76; w=max(sum(f.getlength(s) for s,_ in r)+36*1 for r in rows); im=Image.new("RGBA",(int(w)+60,hh*len(rows)+16),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,r in enumerate(rows):
        tw=sum(f.getlength(s) for s,_ in r)+36; x=(im.width-tw)/2; y=4+i*hh; n=len(r)
        for j,(s,h) in enumerate(r):
            ww=f.getlength(s); a=x-(0 if j else 0); b=x+ww+(18 if j==0 else 0)+(18 if j==n-1 else 0); d.rectangle([a,y,b,y+hh-1],fill=(YE if h else K)+(255,)); d.text((x+(18 if j==0 else 0),y+hh/2-1),s,font=f,fill=K if h else WH,anchor="lm"); x=b
    return Sp(im)
SUBY=980
# ---------- timeline at the bottom
YRS=["1974","1983","1991","1997","2003","2008","2012","2019"]
def hud(f,ch,prog):
    f[1012:1080]=(20,20,23); f[1012:1016]=YE; x0,x1=170,1750
    if ch==0 or ch==9: p=0 if ch==0 else 1
    else: p=(ch-1+cl(prog)*.96)/8
    cv2.line(f,(x0,1048),(x1,1048),(78,78,84),6,cv2.LINE_AA)
    if p>0: cv2.line(f,(x0,1048),(int(x0+(x1-x0)*p),1048),YE,6,cv2.LINE_AA)
    for i,y in enumerate(YRS):
        x=int(x0+(x1-x0)*i/8); on=ch>=i+1; cur=ch==i+1; cv2.circle(f,(x,1048),13 if cur else 9,YE if on else (78,78,84),-1,cv2.LINE_AA); s=plain(y,30 if cur else 25,K if cur else (WH if on else (150,150,156)))
        if cur: cv2.rectangle(f,(x+20,1027),(x+36+s.w,1069),YE,-1)
        else: cv2.rectangle(f,(x+20,1040),(x+32+s.w,1056),(20,20,23),-1)
        blit(f,s,x+28 if cur else x+24,1048-s.h/2)
    s=plain("NOW",25,WH if ch==9 else (150,150,156)); cv2.circle(f,(x1,1048),9,YE if ch==9 else (78,78,84),-1,cv2.LINE_AA); blit(f,s,x1+24,1048-s.h/2)
# ---------- shot
class Shot:
    def __init__(s,ch,Du,bg,pan=(1,.3),zoom=.02): s.ch=ch; s.D=Du; s.bg=bg; s.it=[]; s.pan=pan; s.z=zoom; s.subs=[]; s.sh=[]; s.post=[]; s.sfx=[]
    def fx(s,name,t,g=1.): s.sfx.append((name,round(t,3),g))
    def a(s,sp,x,y,t=0.,kind="pop",d=None,rot=0.,out=None,idle=1.,grow=0.,sc=1.,snd=True,mv=None):
        s.it.append((sp,x,y,t,kind,d or dict(pop=.30,stamp=.16,drop=.42,fade=.3,cut=.01).get(kind,.36),rot,out,idle,grow,sc,mv,len(s.it)*1.7))
        if kind=="stamp": s.sh.append((t+.14,11)); s.fx("stamp",t+.13) if snd else None
        elif snd and kind in("pop","drop"): s.fx("pop" if kind=="pop" else "thud",t+(.05 if kind=="pop" else .3),.8)
        elif snd and kind.startswith("slide"): s.fx("swish",t,.8)
        return s
    def fn(s,f,t=0.,out=None): s.it.append((f,t,out)); return s
    def shake(s,t,a=12): s.sh.append((t,a)); return s
    def sub(s,sp,a,b): s.subs.append((sp,a,b))
    def frame(s,t,prog=0.,hudon=True):
        u=t/s.D; z=1.+s.z*u; dx=-(BW-W)/2-s.pan[0]*34*(u-.5); dy=-(BH-H)/2-s.pan[1]*34*(u-.5); ox=oy=0.
        for ts,am in s.sh:
            if 0<=t-ts<.28: k=(1-(t-ts)/.28)**2*am; ox+=k*math.sin((t-ts)*95); oy+=k*math.cos((t-ts)*77)
        M=np.float32([[z,0,dx-(z-1)*W/2+ox],[0,z,dy-(z-1)*H/2+oy]]); f=cv2.warpAffine(s.bg,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        for it in s.it:
            if len(it)==3:
                fn,t0,out=it
                if t>=t0 and (out is None or t<out): fn(f,t-t0,t)
                continue
            sp,x,y,t0,kind,d,rot,out,idle,grow,sc,mv,ph=it
            if t<t0: continue
            q=t-t0; p=q/d; k=1.; X,Y,R,S=x+ox,y+oy,rot,sc*(1+grow*q)
            if mv: vx,vy=mv; X+=vx*q; Y+=vy*q
            if kind=="pop": S*=eb(p) if p<1 else 1
            elif kind=="stamp": S*=1+(1-cl(p))*1.1; k=cl(p*3)
            elif kind=="slideL": X-=(1-eb(p,.9))*1500
            elif kind=="slideR": X+=(1-eb(p,.9))*1500
            elif kind=="slideU": Y+=(1-eb(p,.9))*1000
            elif kind=="slideD": Y-=(1-eb(p,.9))*1000
            elif kind=="drop": h=1-cl(p/.7); Y-=h*h*1000 if p<.7 else abs(math.sin((p-.7)/.3*math.pi))*26*(p<1)
            elif kind=="fade": k=cl(p)
            if out is not None:
                e=(t-out)/.22
                if e>=1: continue
                if e>0: S*=1-ei(e); 
            if idle and p>=1: X+=math.sin(q*.9+ph)*2.2*idle; Y+=math.sin(q*1.25+ph*2)*2.8*idle; R+=math.sin(q*.8+ph)*.35*idle
            if abs(R)<.02 and p>=1 and not idle: R=0
            mid(f,sp.fade(k) if k<.995 else sp,X,Y,S,R)
        for g in s.post: f=g(f,t)
        for sp,a,b in s.subs:
            if a<=t<b: S=1 if t-a>=.12 else .8+.2*eo((t-a)/.12); mid(f,sp,W/2,SUBY-sp.h/2,S)
        if hudon: hud(f,s.ch,prog)
        return f
# ---------- transitions
def whip(a,b,u,dr=1):                              # a -> b, whip pan with motion blur
    e=sm(u); off=int(W*e); f=np.empty_like(a); 
    if dr>0: f[:,:W-off]=a[:,off:]; f[:,W-off:]=b[:,:off]
    else: f[:,off:]=a[:,:W-off]; f[:,:off]=b[:,W-off:]
    k=int(150*math.sin(math.pi*cl(u)))|1; g=cv2.blur(f,(k,1)) if k>3 else f; g[1012:]=b[1012:]; return g
_tp={}; PW=2700
def paper(col):
    if col not in _tp:
        P.rnd=random.Random(9); w=PW; r=np.random.default_rng(3); n=lambda s:np.interp(np.arange(H),np.arange(0,H+40,40),r.normal(0,1,len(np.arange(0,H+40,40))))*s; j=lambda:np.convolve(r.normal(0,1,H+8),np.ones(5)/5,"same")[4:4+H]*4
        e1=130+n(34)+j(); e2=w-130+n(34)+j(); xx=np.arange(w)[None].astype(np.float32); a=np.clip(xx-e1[:,None],0,1)*np.clip(e2[:,None]-xx,0,1); c=np.zeros((H,w,3),np.float32)+np.array(col); hh=np.array(U.halftone(w,H,(0,0,0),26))[...,3]>0; c[hh]*=.86; rim=((xx-e1[:,None]-n(9)[:,None]-24)<0)|((e2[:,None]-xx-n(9)[:,None]-24)<0); c[rim]=(246,244,238); _tp[col]=Sp(np.dstack([c,a*255]).astype(np.uint8))
    return _tp[col]
def tear(a,b,u,col):                              # torn paper sweeps right -> left
    f=(a if u<.5 else b).copy(); s=paper(col); x=W+20-(W+s.w+40)*(sm(u)*.5+u*.5); blit(f,s,x,0); return f
