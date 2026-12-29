"""SAMPLE, not approved yet: Guess the price as a quiz. Open question from the first frame, two hints, then the two garage doors (../price_garage/garage.py). Nobody says "A or B".
Whoever answers gets the right answer at once: YouTube Quiz sticker in the free zone, on TikTok and Instagram the last line of the caption ("ANSWER BELOW" fits both).
Free zone for a quiz/poll sticker in every scene: x 140-940, y 1270-1530 (only small teaser labels sit there, the sticker may cover them)."""
import sys; sys.path.insert(0,"/home/claude/vid/src")
import math, random
from PIL import Image, ImageDraw, ImageFont
import anim as A, urban as U, panels as P, price_r5 as B
from anim import prep, put, ease_out_back
from anim7 import L7
from logotimer import Timer
from price_r5 import tag, Counter, Pulse, Delayed, bg_for
import m5cfg
# ---- EDIT PER CAR ----
MP="/home/claude/vid/golf8/spr/"
ERAS=[dict(year="1976",car=MP+"gti76.png",cw=960,cy=800,price=5500,cur="$",note="Golf GTI Mk1 · DM 13,850",pal=U.CFG[0]["pal"],posters=U.CFG[0]["posters"],seed=11,style="70"),
      dict(year="2004",car=MP+"gti04.png",cw=960,cy=770,price=30000,cur="$",note="Golf V GTI · €24,200",pal=U.CFG[1]["pal"],posters=U.CFG[1]["posters"],seed=21,style="90"),
      dict(year="2024",car=MP+"gti24.png",cw=930,cy=760,price=48000,cur="$",note="Golf 8 GTI · €44,505",pal=U.CFG[2]["pal"],posters=U.CFG[2]["posters"],seed=31,style="24")]
NAME="VW GOLF GTI"; CHOICES=("$5,500","$9,500"); LAMPS=((85,430),(558,500))     # headlights in the old car's cut-out          # right answer changes side from day to day; never say it in the video
OUTDIR="/home/claude/vid/gtq/out/"
OFF={"hook":0,"h1":4.0,"h2":7.0,"end":9.9}; DUR={"hook":4.0,"h1":3.0,"h2":2.9,"end":6.0}; TOT=14.62
TEAL=(0,215,195); PINK=(255,90,150); K=(15,15,15); W_=(255,255,255); YE=(255,214,40)
def sprite(e,cw):
    car=Image.open(e["car"]).convert("RGBA"); car=car.crop(car.getbbox()); car=car.resize((cw,int(cw*car.height/car.width)),Image.LANCZOS); return U.hard_shadow(m5cfg.sticker_pad(car,14))
def L(img,x,y,r,t0,dur,kind,frm=(0,0),idle=None): im,px,py=prep(img,x,y,r); return L7(im,px,py,t0,dur,kind,frm,idle)
def choice(let,price,col,s=1.0):
    f=ImageFont.truetype(B.INTER,int(82*s)); g=ImageFont.truetype(B.INTER,int(118*s)); w,h=int(490*s),int(176*s); im=Image.new("RGBA",(w+16,h+16),(0,0,0,0)); d=ImageDraw.Draw(im); b=int(128*s)
    d.rounded_rectangle([4,4,w+12,h+12],int(30*s),fill=K+(255,)); d.rounded_rectangle([12,12,w+4,h+4],int(24*s),fill=YE+(255,)); d.rounded_rectangle([12,12,b,h+4],int(24*s),fill=col+(255,)); d.rectangle([b-26,12,b,h+4],fill=col+(255,)); d.rectangle([b,12,b+7,h+4],fill=K+(255,))
    d.text((12+(b-12)/2,(h+16)/2),let,font=g,fill=K,anchor="mm"); d.text((b+7+(w+4-b-7)/2,(h+16)/2),price,font=f,fill=K,anchor="mm"); return U.hard_shadow(im,(9,11))
class Bump:                                                 # A and B jump in turn, like "pick me"
    def __init__(s,img,cx,cy,rot,ph,t0=0,pop=False): s.img,s.cx,s.cy,s.ph,s.t0,s.pop=img.rotate(rot,resample=Image.BICUBIC,expand=True),cx,cy,ph,t0,pop
    def draw(s,base,t,rng):
        t-=s.t0
        if t<0: return
        k=max(0,math.sin((t*1.25+s.ph)*2*math.pi))**3; sc=1+.075*k
        if s.pop and t<.3: sc*=ease_out_back(t/.3,2.)
        im=s.img.resize((max(2,int(s.img.width*sc)),max(2,int(s.img.height*sc))),Image.BILINEAR); put(base,im,s.cx-im.width/2,s.cy-im.height/2-14*k)
def pick(still):                                            # first and last scene share this layout, so the end runs into the start
    e=ERAS[0]; ls=[]; ls.append(L(U.spray_text(e["year"],230,W_,seed=5),345,215,-4,0,.35,"settle")); ls.append(L(U.spray_text("PRICE?",190,YE,seed=6),430,420,-3,0,.35,"settle")); ls.append(L(sprite(e,880),540,765,-3,0,.35,"settle",idle=(6,3,.8)))
    ls.append(L(U.hard_shadow(U.label(NAME,54,W_,K)),790,988,3,0,.3,"settle")); ls.append(Bump(tag("$ ?,???",168),500,1192,-4,0)); return bg_for(e),ls
def hook():
    bg,ls=pick(0); ls.append(Pulse(U.hard_shadow(U.fit(U.spray_text("YOUR GUESS?",180,W_,seed=8),760)),540,1395)); ls.append(Timer(OFF["hook"],TOT,930,300,210)); return bg,ls,DUR["hook"],"70",1
def mini(t0):
    old=sprite(ERAS[0],330); return L(old,270,1395,-4,t0,.3,"pop")
def hint(i,lab,key):
    e=ERAS[i]; ls=[]; ls.append(L(U.hard_shadow(U.label(lab,60,K,YE)),400,175,-3,0,.3,"slide",(-1400,0))); ls.append(L(U.spray_text(e["year"],250,W_,seed=e["seed"]),400,345,-4,.05,.3,"slide",(0,-600)))
    ls.append(L(sprite(e,e["cw"]),540,e["cy"]-25,-3,.05,.4,"slide",((1500 if i%2 else -1500),0),idle=(6,3,.8))); ls.append(Counter(e["price"],540,1090,.5,dur=1.1,cur=e["cur"])); ls.append(L(U.hard_shadow(U.label(e["note"],38,W_,K)),540,1212,-2,1.6,.3,"pop"))
    ls.append(mini(.3)); ls.append(L(U.hard_shadow(U.label("AND 1976?",70,W_,(230,40,90))),720,1405,4,.5,.3,"pop")); ls.append(Timer(OFF[key],TOT,930,300,210)); return bg_for(e),ls,DUR[key],e["style"],10+i
def end():
    import garage as G; ls=[G.Garage(ERAS[0]["car"],CHOICES,LAMPS)]
    ls.append(Until(L(U.fit(U.spray_text("ONLY ONE",168,W_,seed=5),690),400,190,-4,.55,.28,"pop"),G.T["slam"])); ls.append(Until(L(U.fit(U.spray_text("IS REAL.",168,YE,seed=6),640),400,350,-3,.85,.28,"pop"),G.T["slam"])); ls.append(Until(Timer(OFF["end"],TOT,930,300,210),G.T["slam"]))
    hz=U.hazard(1500,300,YE,(20,20,20)).convert("RGBA"); ImageDraw.Draw(hz).rectangle([0,44,1500,256],fill=(15,15,15,255)); ls.append(L(U.hard_shadow(hz),540,930,-5,G.T["slam"]+.22,.14,"pop")); ls.append(L(U.fit(U.spray_text("YOUR TURN!",230,YE,seed=9),940),540,930,-5,G.T["slam"]+.30,.16,"pop")); ls.append(Delayed(Nod(below()),G.T["slam"]+.50)); return G.wall(),ls,DUR["end"],"24",1
def below():                                                # label with a drawn arrow: points at the sticker (YouTube) or the caption (TikTok, Instagram)
    f=ImageFont.truetype(B.INTER,66); t="ANSWER BELOW"; w=int(f.getlength(t))+190; im=Image.new("RGBA",(w,118),(0,0,0,0)); d=ImageDraw.Draw(im); d.rectangle([0,0,w,118],fill=(230,40,90,255)); d.text((34,60),t,font=f,fill=W_,anchor="lm"); x=w-78; d.line([(x,22),(x,74)],fill=W_,width=20); d.polygon([(x-38,62),(x+38,62),(x,102)],fill=W_); return U.hard_shadow(im).rotate(-3,resample=Image.BICUBIC,expand=True)
class Nod:
    def __init__(s,img): s.img=img
    def draw(s,base,t,rng):
        im=s.img; sc=ease_out_back(min(1,t/.2),2.) if t<.2 else 1
        if sc!=1: im=im.resize((max(2,int(im.width*sc)),max(2,int(im.height*sc))),Image.BILINEAR)
        put(base,im,540-im.width/2,1165-im.height/2+10*abs(math.sin(t*7)))
class Until:
    def __init__(s,l,t1): s.l,s.t1=l,t1
    def draw(s,base,t,rng):
        if t<s.t1: s.l.draw(base,t,rng)
SC={"hook":hook,"h1":lambda:hint(2,"HINT 1: TODAY","h1"),"h2":lambda:hint(1,"HINT 2","h2"),"end":end}
if __name__=="__main__":
    import os; os.makedirs(OUTDIR+"scenes",exist_ok=True); os.makedirs(OUTDIR+"prev",exist_ok=True); A.OUT=OUTDIR; mode=sys.argv[1]
    for n in sys.argv[2:] or list(SC):
        bg,ls,d,st,sd=SC[n]()
        if mode=="preview": A.render_scene(n,bg,ls,d,st,sd,preview={0,20,42,100,125,139,150,175})
        else: A.render_scene(n,bg,ls,d,st,sd); print("done",n,flush=True)
