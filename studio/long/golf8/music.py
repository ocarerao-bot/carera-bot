"""CarEra long-form score: 120 BPM, D minor, Dm-Bb-F-C, one hook, a new style for every decade. + all sound effects. -> music.wav, sfx.wav"""
import json,glob,functools,numpy as np,soundfile as sf
from scipy import signal
D="/home/claude/vid/golf8/"; SR=48000; TL=json.load(open(D+"tl.json")); TOT=TL["total"]; N=int((TOT+1)*SR); C=TL["C"]; rng=np.random.default_rng(11); SH={s["k"]:s for s in TL["shots"]}
S16=.125; T=lambda d:np.arange(int(d*SR))/SR; mf=lambda m:440*2**((m-69)/12); memo=functools.lru_cache(None)
def flt(x,f,k="low",o=2): return signal.sosfilt(signal.butter(o,np.clip(np.array(f)/(SR/2),1e-4,.98),k,output="sos"),x)
nz=lambda n:rng.standard_normal(n)
def env(n,a=.004,r=.03): e=np.ones(n); i=max(1,int(a*SR)); j=max(1,int(r*SR)); e[:i]*=np.linspace(0,1,i); e[-j:]*=np.linspace(1,0,j); return e
def saw(f,t,p=0.): return 2*((f*t+p)%1)-1
# ---- drums
@memo
def kick(k=0): t=T(.32); f=(48,44,52)[k]+(120,150,90)[k]*np.exp(-t*(32,40,26)[k]); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*(8,7,11)[k]); return np.tanh(x*1.7)*.9*env(len(t),.0005)+flt(nz(len(t)),3500,"high")*np.exp(-t*260)*.12
@memo
def clap(): t=T(.24); x=flt(nz(len(t)),[900,5500],"band"); return x*(sum(np.exp(-np.clip(t-d,0,9)*70)*(t>=d) for d in(0,.011,.022))+np.exp(-t*16)*.7)*.45
@memo
def snare(g=0): t=T(.5 if g else .22); x=np.sin(2*np.pi*(185+60*np.exp(-t*40))*t)*np.exp(-t*20)*.7+flt(nz(len(t)),[1200,9000],"band")*(np.exp(-t*(5 if g else 17))*(t<(.30 if g else 9)))*.55; return x*env(len(t),.0005)
@memo
def hat(o=0): t=T(.22 if o else .05); return flt(nz(len(t)),8500,"high")*np.exp(-t*(15 if o else 75))*.34*env(len(t),.0005)
@memo
def rim(): t=T(.07); return (np.sin(2*np.pi*1720*t)+.6*np.sin(2*np.pi*2630*t))*np.exp(-t*85)*.4
@memo
def shk(): t=T(.08); return flt(nz(len(t)),[6000,14000],"band")*np.sin(np.pi*t/.08)**2*.3
@memo
def crash(): t=T(2.2); return flt(nz(len(t)),5200,"high")*np.exp(-t*2.3)*.36
@memo
def riser(d): t=T(d); n=nz(len(t)); o=np.zeros(len(t)); s=4096; w=np.hanning(s)
@memo
def rise(d):
    n=int(d*SR); x=nz(n+4096); o=np.zeros(n+4096); w=np.hanning(4096)
    for i in range(0,n,2048): u=i/n; o[i:i+4096]+=flt(x[i:i+4096],[300+4200*u*u,900+11000*u*u],"band")*w
    return o[:n]*(np.arange(n)/n)**1.8*.5
# ---- tones
@memo
def bass(m,d,k):
    t=T(d); f=mf(m); s=np.sin(2*np.pi*f*t)
    if k=="sub": x=s*.9+.25*saw(f,t)
    elif k=="disco": x=flt(saw(f,t)*.6+signal.square(2*np.pi*f*t)*.25,900+1400*0,o=3)*1.1+s*.5; x*=np.exp(-t*3)
    elif k=="synth": x=flt(saw(f,t)+saw(f*1.006,t,.3),700,o=2)*.6+s*.5
    elif k=="house": x=flt(np.tanh((saw(f,t)+saw(f*1.01,t,.4))*1.8),1500)*.55+s*.5
    elif k=="tech": x=flt(signal.square(2*np.pi*f*t),420,o=3)*.8+s*.5; x*=np.exp(-t*6)
    return x*env(len(t),.004,.025)*.62
@memo
def acid(m,d,c): 
    t=T(d); f=mf(m); x=saw(f,t); o=np.zeros_like(x); n=5; sg=len(x)//n+1
    e=np.exp(-t*9); a=flt(x,220+c*2600,o=2); b=flt(x,180+c*700,o=2); r=flt(x,[max(150,(180+c*2300)*.85),(180+c*2300)*1.15],"band")*1.6; return np.tanh((b+(a-b)*e+r*e)*1.5)*env(len(t),.002,.02)*.34
@memo
def stab(ms,d,k):
    t=T(d); 
    if k=="piano": x=sum(sum(np.sin(2*np.pi*mf(m)*h*t*(1+.0004*h*h))*np.exp(-t*(3.2+h*1.4))/h**1.25 for h in range(1,8)) for m in ms)*.20
    elif k=="ep": x=sum(np.sin(2*np.pi*mf(m)*t+1.4*np.exp(-t*7)*np.sin(2*np.pi*mf(m)*2*t))*np.exp(-t*4) for m in ms)*.17
    elif k=="wah": x=sum(saw(mf(m),t) for m in ms); x=flt(x,[700,2600],"band")*np.exp(-t*20)*.22
    elif k=="pad": x=flt(sum(saw(mf(m)*q,t,m*.13) for m in ms for q in(.996,1.,1.005)),1500)*.055*np.minimum(1,t/.25)
    elif k=="super": x=flt(sum(saw(mf(m)*q,t,(m*7+i)*.137) for m in ms for i,q in enumerate((.989,.994,1.,1.006,1.011))),5200)*.050
    elif k=="str": x=flt(sum(saw(mf(m)*q,t,m*.21) for m in ms for q in(.997,1.004)),3200)*.062*np.minimum(1,t/.05)
    elif k=="dist": x=np.tanh(sum(saw(mf(m)*q,t) for m in ms for q in(1,1.007))*1.3)*.22; x=flt(x,3800)
    return x*env(len(t),.004,.05)
@memo
def lead(m,d,k):
    t=T(d); f=mf(m); vb=1+.004*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/.25); ph=np.cumsum(f*vb)/SR
    if k=="saw": x=flt((2*(ph%1)-1)+(2*((ph*1.007+.3)%1)-1),3600)*.30
    elif k=="sq": x=flt(np.sign(np.sin(2*np.pi*ph))*.5+.4*(2*(ph%1)-1),2800)*.34
    elif k=="hoov": x=flt(sum(2*((ph*q+i*.2)%1)-1 for i,q in enumerate((.5,1,1.012,.988))),3400)*.18
    elif k=="mar": x=(np.sin(2*np.pi*ph)+.35*np.sin(2*np.pi*ph*4)*np.exp(-t*22))*np.exp(-t*7)*.55
    elif k=="bell": x=(np.sin(2*np.pi*ph)*np.exp(-t*4)+.4*np.sin(2*np.pi*ph*2.76)*np.exp(-t*9)+.2*np.sin(2*np.pi*ph*5.4)*np.exp(-t*16))*.5
    elif k=="arp": x=flt(2*(ph%1)-1+.6*np.sign(np.sin(np.pi*ph*2)),2600)*np.exp(-t*8)*.26
    elif k=="str": x=flt((2*(ph%1)-1)+(2*((ph*1.005+.4)%1)-1),4200)*.24*np.minimum(1,t/.03)
    return x*env(len(t),.004,.04)
CH=[((62,65,69),38),((62,65,70),34),((60,65,69),41),((60,64,67),36)]
HOOK=[[(0,3,69),(3,3,74),(6,2,77),(8,3,76),(11,3,74),(14,2,72)],[(0,6,74),(6,2,77),(8,7,74)],[(0,3,72),(3,3,77),(6,2,81),(8,3,79),(11,3,77),(14,2,76)],[(0,6,76),(6,2,79),(8,4,76),(12,2,74),(14,2,72)]]
class Bus:
    def __init__(s): s.a=np.zeros((N,2),np.float32)
    def put(s,x,t,g=1.,pan=0.):
        i=int(t*SR); 
        if i<0: x=x[-i:]; i=0
        x=x[:max(0,N-i)]; s.a[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.3; s.a[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.3
dr,ba,ha,le=Bus(),Bus(),Bus(),Bus(); KICK=[]
def style(c): return ["tense","disco","wave","euro","beat","electro","mini","prog","tech","full"][c]
quiet=[(SH["h3_0"]["t0"],SH["h4_0"]["t0"]),(SH["a6_0"]["t0"],SH["a6_1"]["t0"]),(SH["e4_0"]["t0"],SH["e4_1"]["t0"])]
BRK=[w[1] for w in TL["words"] if w[2]=="b5" and w[0].startswith("break")][0]; STOP=(BRK,SH["b5_0"]["t1"]); LOOK=[w[1] for w in TL["words"] if w[2]=="c2" and w[0].startswith("looked")][0]; quiet.append((SH["c2_0"]["t0"],LOOK))
isq=lambda t:any(a-.02<=t<b-.02 for a,b in quiet)
for c in range(10):
    t0,t1=C[c],C[c+1]-(3.0 if c==9 else 0); n=int(round((t1-t0)/S16)); st=style(c)
    if c: dr.put(crash(),t0+.27,.75,.1); dr.put(kick(1),t0+.27,1.)
    for s in range(n):
        t=t0+s*S16; bar=s//16; q=s%16; ch,rt=CH[bar%4]; left=n-s; fill=left<=8 and c<9; qu=isq(t); hk=[(l,m) for a,l,m in HOOK[bar%4] if a==q]; full=(bar//4)%2==1 or st in("full",)
        if st=="tense":
            drop=t>=SH["h4_0"]["t0"]-.01
            if q%2==0: ba.put(bass(38 if q%8<6 else 41,.22,"sub"),t,.75 if not qu else .4)
            if not qu and q%4==0: dr.put(kick(1),t,.95 if drop else .75); KICK.append(t)
            if drop:
                if q%8==4: dr.put(clap(),t,.8)
                if q%4==2: dr.put(hat(1),t,.7,.3)
                if q%8 in(0,3,6): ha.put(stab(ch,.3,"super"),t,1.)
            elif q%2==1 and not qu: dr.put(hat(),t,.6,.3)
            if qu and q%8==0: le.put(lead(74 if q==0 else 77,.9,"bell"),t,.35,.2)
        elif st=="disco":
            if not qu:
                if q%4==0 and not(fill and q>=8): dr.put(kick(2),t,.9); KICK.append(t)
                if q%8==4: dr.put(clap(),t,.75)
                dr.put(hat(1) if q%4==2 else hat(),t,.6 if q%4==2 else .3,.25)
                if q in(3,6,7,11,14): ha.put(stab(tuple(x+12 for x in ch),.12,"wah"),t,.9,-.5)
            if q%2==0: ba.put(bass(rt+(12 if q%4==2 else 0),.2,"disco"),t,.8 if not qu else .45)
            if q in(0,6): ha.put(stab(ch,.55,"ep"),t,.8,.3)
            if full and hk and not qu: le.put(lead(hk[0][1]+0,hk[0][0]*S16*.95,"str"),t,.42,.15)
        elif st=="wave":
            if t>=STOP[0]-.02: continue
            if q%4==0: dr.put(kick(1),t,.85); KICK.append(t)
            if q%8==4: dr.put(snare(1),t,.75)
            if q%2==0: dr.put(hat(),t,.4,.3)
            ba.put(bass(rt,.11,"synth"),t,.62); arp=(ch[0],ch[1],ch[2],ch[0]+12); le.put(lead(arp[s%4]+12,.2,"arp"),t,.5,.4 if s%2 else -.4)
            if q==0: ha.put(stab(ch,2.,"pad"),t,1.1)
            if full and hk: le.put(lead(hk[0][1],hk[0][0]*S16,"saw"),t,.36)
        elif st=="euro":
            if qu:
                if q%8==0: ba.put(bass(rt,.4,"sub"),t,.6)
                continue
            if q%4==0: dr.put(kick(1),t,1.); KICK.append(t)
            if q%8==4: dr.put(clap(),t,.8)
            if q%4==2: dr.put(hat(1),t,.75,.2); ba.put(bass(rt,.2,"house"),t,.8)
            if q%4==3: ba.put(bass(rt,.1,"house"),t,.5)
            if q in(0,3,6,10,12): ha.put(stab(tuple(x+12 for x in ch),.42,"piano"),t,.95,.2)
            if full and hk: le.put(lead(hk[0][1],hk[0][0]*S16*.9,"hoov"),t,.42,-.1)
        elif st=="beat":
            if q in(0,3,10): dr.put(kick(1),t,.95); KICK.append(t)
            if q in(4,12): dr.put(snare(),t,.95)
            if q in(7,9,15): dr.put(snare(),t,.22)
            if q%2==0: dr.put(hat(1) if q==14 else hat(),t,.55,.2)
            pat=[0,None,12,0,None,3,0,None,10,0,12,None,0,7,None,5][q]
            if pat is not None: le.put(acid(rt+12+pat,.13,.15+.7*(.5+.5*np.sin(s/21))),t,.72,.15)
            if q in(0,8): ba.put(bass(rt,.5,"sub"),t,.75)
            if full and q in(0,6,12): ha.put(stab(ch,.2,"dist"),t,.45,-.3)
        elif st=="electro":
            if qu:
                if q==0: ba.put(bass(38,1.6,"sub"),t,.7)
                if q in(0,8): le.put(lead(74,.8,"bell"),t,.3)
                continue
            calm=t<SH["e1_2"]["t0"]
            if q%4==0: dr.put(kick(1),t,1. if not calm else .7); KICK.append(t)
            if q%8==4: dr.put(clap(),t,.85)
            if q%4==2: dr.put(hat(1),t,.6,.2)
            if calm:
                if q==0: ha.put(stab(ch,1.7,"ep"),t,.9)
                if q%4==2: ba.put(bass(rt,.2,"sub"),t,.7)
            else:
                g=[0,0,None,0,12,None,0,3,None,0,0,None,10,None,7,5][q]
                if g is not None: ba.put(bass(38+g-(0 if g<8 else 12),.12,"house"),t,.85); ha.put(stab((50+g,57+g),.11,"dist"),t,.55,.2 if q%2 else -.2)
                if full and hk: le.put(lead(hk[0][1],hk[0][0]*S16*.8,"sq"),t,.30)
        elif st=="mini":
            if q%4==0 and q!=12: dr.put(kick(2),t,.6); KICK.append(t)
            if q in(4,12): dr.put(rim(),t,.7,.2)
            dr.put(shk(),t,.55 if q%4==2 else .3,-.3)
            m=[ch[0],None,ch[1],ch[2],None,ch[0]+12,None,ch[1]][q%8]
            if m: le.put(lead(m+12,.35,"mar"),t,.6,.35 if q%4<2 else -.35)
            if q in(0,7,10): ba.put(bass(rt,.28,"sub"),t,.7)
            if q==0: ha.put(stab(ch,2.,"pad"),t,.55)
        elif st=="prog":
            if q%4==0: dr.put(kick(0),t,1.); KICK.append(t)
            if q%8==4: dr.put(clap(),t,.8)
            if q%4==2: dr.put(hat(1),t,.7,.2)
            if q%2: dr.put(hat(),t,.3,-.2)
            if q%4: ba.put(bass(rt,.11,"house"),t,.6)
            if q in(0,3,6,8,11,14): ha.put(stab(ch+(ch[0]+12,),.32,"super"),t,.95)
            if full and hk: le.put(lead(hk[0][1]+0,hk[0][0]*S16,"saw"),t,.34)
        elif st=="tech":
            if q%4==0: dr.put(kick(0),t,1.); KICK.append(t)
            if q%8==4: dr.put(clap(),t,.7)
            if q%4==2: dr.put(hat(1),t,.6,.2)
            if q in(3,7,10,15): dr.put(rim(),t,.5,-.4)
            g=[None,0,0,None,None,0,3,None,None,0,0,None,None,5,3,0][q]
            if g is not None: ba.put(bass(38+g,.14,"tech"),t,.95)
            if q in(3,11): ha.put(stab(tuple(x+12 for x in ch),.16,"dist"),t,.32,.35)
            if q%2==0 and full: le.put(lead([74,81,77,84,74,81,79,77][q//2],.16,"arp"),t,.5,.3 if q%4 else -.3)
        else:
            if q%4==0: dr.put(kick(1),t,1.); KICK.append(t)
            if q%8==4: dr.put(clap(),t,.85)
            if q%4==2: dr.put(hat(1),t,.75,.2); ba.put(bass(rt,.22,"house"),t,.8)
            if q%2: dr.put(hat(),t,.35,-.2); ba.put(bass(rt,.1,"synth"),t,.4)
            if q in(0,3,6,8,11,14): ha.put(stab(ch+(ch[0]+12,),.32,"super"),t,.8); ha.put(stab(tuple(x+12 for x in ch),.35,"piano"),t,.5,.3)
            if hk: le.put(lead(hk[0][1],hk[0][0]*S16,"saw"),t,.36); le.put(lead(hk[0][1]+12,hk[0][0]*S16,"bell"),t,.14,.4)
        if fill and not(st=="wave"): dr.put(snare(),t,.25+.06*(8-left))
    if c<9 and c!=2: dr.put(rise(1.5),t1-1.5+.1,.75)
dr.put(rise(1.4),C[3]-1.4+.1,.7)
end=TOT-3.0; ba.put(bass(26+12,2.4,"sub"),end,.9); ha.put(stab((62,65,69,74),2.6,"super"),end,1.2); ha.put(stab((74,77,81),2.6,"piano"),end,.9); dr.put(crash(),end,.9); dr.put(kick(1),end,1.); [le.put(lead(m,2.,"bell"),end+i*.07,.3,.3) for i,m in enumerate((74,77,81,86))]
# tape stop when the suspension breaks: everything slows down, then silence
def tape(a):
    i=int((STOP[0]-.05)*SR); L=int(.75*SR); src=a[i-int(.5*SR):i+L].copy(); u=np.arange(L)/L; pos=int(.5*SR)+np.cumsum(np.clip(1-u,0,1)**1.3)*1.0; pos=np.clip(pos,0,len(src)-1); a[i:]=np.concatenate([np.stack([np.interp(pos,np.arange(len(src)),src[:,k]) for k in(0,1)],1)*(1-u**3)[:,None],a[i+L:]]).astype(np.float32); j,k=i+L,int((STOP[1]-1.35)*SR); a[j:k]*=0
sc=np.ones(N,np.float32); w=1-.62*np.exp(-T(.26)*11)
for t in KICK: i=int(t*SR); m=min(len(w),N-i); sc[i:i+m]=np.minimum(sc[i:i+m],w[:m])
def verb(x,d=1.4,g=.16):
    ir=rng.standard_normal((int(d*SR),2))*np.exp(-T(d)*4.2)[:,None]; ir=np.stack([flt(flt(ir[:,k],5200),300,"high") for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); return x+np.stack([signal.oaconvolve(x[:,k],ir[:,k])[:N] for k in(0,1)],1)*g
ba.a*=sc[:,None]**.9; ha.a*=sc[:,None]; le.a*=sc[:,None]**.6; ha.a=verb(ha.a,1.6,.28).astype(np.float32); le.a=verb(le.a,1.8,.34).astype(np.float32); mus=dr.a*.62+ba.a*.62+ha.a*.85+le.a*.62
# equal loudness per chapter
for c in range(10):
    i,j=int(C[c]*SR),int(C[c+1]*SR); r=np.sqrt((mus[i:j]**2).mean()); g=np.clip(.16/r,.4,2.2); k=int(.02*SR); e=np.full(j-i,g); mus[i:j]*=e[:,None]
tape(mus); mus=np.tanh(mus*1.25)/1.25; sf.write(D+"music.wav",mus.astype(np.float32),SR)
# ================= sound effects
fx=Bus(); 
def sweep(d,a,b,p=1.): t=T(d); f=a+(b-a)*(t/d)**p; return np.sin(2*np.pi*np.cumsum(f)/SR),t
def engine(d,f0,f1,dn=True):
    t=T(d); u=t/d; f=f0+(f1-f0)*np.sin(np.pi*np.minimum(u*1.15,1))**.8 if dn else f0+(f1-f0)*u; ph=np.cumsum(f)/SR; x=sum((2*((ph*h+h*.17)%1)-1)/h for h in(1,2,3,.5)); x=np.tanh((x*(1+.35*np.sin(2*np.pi*ph*.5))+.35*flt(nz(len(t)),1800))*1.3); return flt(x,2400)*env(len(t),.06,.25)*.5
def wsh(d,lo,hi,up=True):
    n=int(d*SR); x=nz(n+2048); o=np.zeros(n+2048); w=np.hanning(2048)
    for i in range(0,n,1024): u=i/n; u=u if up else 1-u; fc=lo+(hi-lo)*u; o[i:i+2048]+=flt(x[i:i+2048],[fc*.6,fc*1.5],"band")*w
    return o[:n]*np.sin(np.pi*np.arange(n)/n)**1.3
def tick(f=2600,d=.03): t=T(d); return np.sin(2*np.pi*f*t)*np.exp(-t*190)
def seq(L,parts):
    o=np.zeros(int(L*SR)+SR)
    for x,t,g in parts: i=int(t*SR); o[i:i+len(x)]+=x[:max(0,len(o)-i)]*g
    return o
def make(n):
    if n=="pop": x,t=sweep(.09,420,980); return x*np.exp(-t*34)*.7
    if n=="stamp": t=T(.32); return np.sin(2*np.pi*np.cumsum(55+150*np.exp(-t*45))/SR)*np.exp(-t*13)*1.1+flt(nz(len(t)),[300,3600],"band")*np.exp(-t*42)*.8
    if n=="thud": t=T(.4); return np.sin(2*np.pi*np.cumsum(46+80*np.exp(-t*25))/SR)*np.exp(-t*9)+flt(nz(len(t)),800)*np.exp(-t*24)*.6
    if n=="swish": return wsh(.26,900,4200)*.75
    if n=="whip": return wsh(.34,700,5200)*.9
    if n=="tear": t=T(.62); g=(rng.random(len(t))<.02+.05*np.sin(np.pi*t/.62)).astype(float)*nz(len(t)); return flt(g,[1200,9500],"band")*2.6*np.sin(np.pi*t/.62)**.6+wsh(.62,500,3000)*.5
    if n=="rev": return engine(.95,62,205)*.9
    if n=="launch": return engine(1.7,60,290,False)*.8
    if n=="rally": return seq(4.6,[(engine(1.1,90,250,False),0,.7),(engine(1.0,120,270,False),1.05,.7),(engine(1.2,130,300,False),2.0,.7),(engine(1.2,120,310,False),3.15,.6)])
    if n=="fall": x,t=sweep(1.5,900,170); return x*env(len(t),.02,.2)*.35
    if n=="down": x,t=sweep(1.1,1200,260); return np.sign(x)*.12*env(len(t),.01,.1)
    if n=="paper": return wsh(.55,1500,5000)*.8+make("tear")[:int(.55*SR)]*.4
    if n=="count": return seq(1.5,[(tick(1500+i*22),(i/34)**1.5*1.45,.35) for i in range(34)])
    if n=="tick": return seq(3.2,[(tick(3000 if i%2 else 2300),i*.125,.45) for i in range(24)])
    if n=="bell": t=T(1.2); return (np.sin(2*np.pi*1568*t)+.5*np.sin(2*np.pi*3136*t*1.003)+.3*np.sin(2*np.pi*4700*t))*np.exp(-t*4.5)*.5
    if n=="wave": t=T(2.6); return flt(nz(len(t)),[250,2400],"band")*(.35+.65*np.sin(np.pi*t/1.3)**2)*env(len(t),.2,.6)*.5
    if n=="gallop": return seq(1.1,[(flt(make("thud"),1500),a+b,.8) for a in(0,.36,.72) for b in(0,.09,.18)])
    if n=="neigh": t=T(.95); f=(1250-650*(t/.95))*(1+.10*np.sin(2*np.pi*13*t)); p=np.cumsum(f)/SR; return flt(np.sin(2*np.pi*p)+.6*np.sin(4*np.pi*p)+.35*np.sin(6*np.pi*p),[500,4200],"band")*(.6+.4*np.sin(2*np.pi*13*t+1))*env(len(t),.05,.3)*.42
    if n=="zap": t=T(.5); f=300+2600*(t/.5)**2; return np.sin(2*np.pi*np.cumsum(f)/SR+2.5*np.sin(2*np.pi*90*t))*env(len(t),.02,.1)*.45
    if n=="weld": t=T(2.6); g=(rng.random(len(t))<.012)*nz(len(t)); return (flt(g,2500,"high")*3+.10*np.sign(np.sin(2*np.pi*100*t)))*(np.sin(2*np.pi*1.4*t)>-.2)*env(len(t),.02,.1)*.6
    if n=="power": x,t=sweep(1.0,330,40,.7); return (x+.4*np.sign(x))*env(len(t),.01,.3)*.5
    if n=="break": t=T(1.3); return np.tanh(flt(nz(len(t)),2600)*np.exp(-t*6)*1.6+sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((210,7),(533,9),(1217,12),(2310,15)))*.5)*1.25
    if n=="squeeze": x,t=sweep(.7,240,760); return x*env(len(t),.02,.08)*.35
    if n=="drumroll": return seq(1.6,[(snare(),i*.052,.18+.45*i/30) for i in range(30)])
    if n=="tada": return seq(1.4,[(stab((62,66,69,74),.18,"super"),0,3.2),(stab((66,69,74,78),1.0,"super"),.2,3.6)])
    if n=="ratchet": return seq(.3,[(flt(nz(int(.02*SR)),[1500,7000],"band")*np.exp(-T(.02)*120),i*.036,1.1) for i in range(7)])
    if n=="cash": return seq(.8,[(tick(2100,.05),0,.7),(make("bell"),.07,.8),(tick(2600,.05),.12,.5)])
    if n=="shift": return seq(.2,[(tick(900,.04),0,.9),(flt(nz(int(.05*SR)),[500,3000],"band")*np.exp(-T(.05)*70),.03,.9)])
    if n=="glitch": return seq(1.4,[(np.sign(np.sin(2*np.pi*rng.integers(90,1800)*T(.05)))*.4,i*.07,rng.random()) for i in range(19)])
    if n=="crane": t=T(2.4); return flt(saw(82,t)+saw(83.5,t),500)*env(len(t),.1,.2)*.35
    if n=="drive": t=T(6.); return flt(saw(74,t)+saw(111,t,.2)+nz(len(t))*.5,420)*env(len(t),.4,.6)*.32
    if n=="msg": return seq(.3,[(np.sin(2*np.pi*880*T(.1))*np.exp(-T(.1)*30),0,.6),(np.sin(2*np.pi*1320*T(.16))*np.exp(-T(.16)*22),.07,.6)])
    if n=="click": return seq(.2,[(tick(1800,.03),0,1.),(tick(1200,.03),.07,.8)])
    if n.startswith("up"): return lead((62,65,67,69,72,74,77,81)[int(n[2:])]+12,.4,"bell")*.9
    raise KeyError(n)
G=dict(whip=.75,tear=.95,pop=.42,swish=.45,stamp=.95,count=.7,rev=.75,launch=.8,rally=.55,drive=.5); _m={}; cnt={}
for f in sorted(glob.glob(D+"out/*.json")):
    for n,t,g in json.load(open(f)):
        if n not in _m: _m[n]=make(n).astype(np.float32)
        fx.put(_m[n],t,g*G.get(n,.7),float(rng.uniform(-.25,.25))); cnt[n]=cnt.get(n,0)+1
sf.write(D+"sfx.wav",(np.tanh(verb(fx.a,.9,.08)*1.1)/1.1).astype(np.float32),SR); print(cnt)
