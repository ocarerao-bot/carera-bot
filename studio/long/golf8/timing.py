"""lines_raw.json -> final timeline: chapter gaps inserted, voice track cut and re-spaced, shot list. Writes tl.json + voice.wav"""
import sys,json,math; sys.path.insert(0,"/home/claude/carera-bot/studio/long")
import numpy as np, soundfile as sf
from scipy import signal
from golf8_script import B
D="/home/claude/vid/golf8/"; L=json.load(open(D+"lines_raw.json")); LEAD=.35; SEEN=.95   # title card visible before the voice says the year
ch={b[0]:b[1] for b in B}; extra={("b5",1):.55,("a5",3):.15,("z3",0):.25,("e4",1):.15}
off=LEAD; out=[]; C=[0.]; prev=None
for l in L:
    c=ch[l["id"]]
    if prev and c!=ch[prev["id"]]:
        e=prev["t1"]+off; cs=math.ceil((e+.55)/.5)*.5; C.append(cs); off=cs+SEEN-l["t0"]
    elif prev: off+=extra.get((l["id"],l["i"]),0)
    out.append(dict(l,a=round(l["t0"]+off,3),b=round(l["t1"]+off,3),off=off,ch=c)); prev=l
TOT=math.ceil((out[-1]["b"]+3.4)*2)/2
x,sr=sf.read(D+"voice_raw.wav",dtype="float32"); y=np.zeros(int((TOT+1)*sr),np.float32)
for i,l in enumerate(out):                                                # copy every line with its own surrounding breath, soft edges
    a=l["t0"]-(min(.12,(l["t0"]-out[i-1]["t1"])/2) if i else l["t0"]); b=l["t1"]+(min(.25,(out[i+1]["t0"]-l["t1"])/2) if i+1<len(out) else 0)
    s=x[int(a*sr):int(b*sr)].copy(); n=min(int(.008*sr),len(s)//2)
    if i and abs(out[i-1]["off"]-l["off"])>1e-6: s[:n]*=np.linspace(0,1,n)
    if i+1<len(out) and abs(out[i+1]["off"]-l["off"])>1e-6: s[-n:]*=np.linspace(1,0,n)
    p=int((a+l["off"])*sr); y[p:p+len(s)]+=s
# broadcast polish: rumble out, a little less box, a little more presence, gentle compression
def pk(f,g,q):
    A=10**(g/40); w=2*np.pi*f/sr; al=np.sin(w)/2/q; b=[1+al*A,-2*np.cos(w),1-al*A]; a=[1+al/A,-2*np.cos(w),1-al/A]; return np.array(b)/a[0],np.array(a)/a[0]
y=signal.sosfilt(signal.butter(2,75,"high",fs=sr,output="sos"),y)
for f,g,q in((260,-1.5,1.),(3400,2.,.9)): y=signal.lfilter(*pk(f,g,q),y)
e=np.sqrt(signal.sosfiltfilt(signal.butter(1,9,"low",fs=sr,output="sos"),y**2).clip(1e-9)); th=np.percentile(e[e>.01],55); y=y*np.where(e>th,(th/e)**.42,1); y=y/np.sqrt((y[e>.02]**2).mean())*.17; y=np.tanh(y*1.05)/1.05
sf.write(D+"voice.wav",y.astype(np.float32),sr)
W=[]; raw=json.load(open("/home/claude/asr/words.json"))
for w,t in raw: 
    k=[l for l in out if l["t0"]-.15<=t<=l["t1"]+.1]; k=k[-1] if k else min(out,key=lambda l:abs(l["t0"]-t)); W.append([w.lower().strip(".,?!'"),round(t+k["off"],2),k["id"],k["i"]])
S="h1:0 h2:0 h3:0 h4:0 a1:0 a2:0 a3:0 a3:1 a4:0 a4:2 a5:0 a5:2 a6:0 a6:1 a7:0 a7:1 a8:0 b1:0 b1:1 b2:0 b3:0 b4:0 b5:0 c1:0 c1:1 c2:0 c3:0 c4:0 c4:1 d1:0 d2:0 d2:2 d3:0 d4:0 d4:1 e1:0 e1:2 e2:0 e3:0 e4:0 e4:1 f1:0 f2:0 f3:0 f3:1 g1:0 g1:1 g2:0 g3:0 g3:2 g4:0 i1:0 i1:1 i2:0 i3:0 z1:0 z2:0 z3:0".split()
SH=[]
for s in S:
    b,i=s.split(":"); l=[q for q in out if q["id"]==b and q["i"]==int(i)][0]; c=l["ch"]; first=not SH or SH[-1]["ch"]!=c
    SH.append(dict(k=b+"_"+i,ch=c,first=first,t0=C[c] if first else l["a"]-.13))
for i,s in enumerate(SH): s["t0"]=round(round(s["t0"]*30)/30,4)
for i,s in enumerate(SH): s["t1"]=SH[i+1]["t0"] if i+1<len(SH) else TOT
json.dump(dict(total=TOT,C=C+[TOT],lines=[{k:l[k] for k in("id","i","a","b","ch")} for l in out],words=W,shots=SH),open(D+"tl.json","w"))
print("total",TOT,"chapters",[round(c,2) for c in C]); print(" ".join(f"{s['k']}:{s['t1']-s['t0']:.1f}" for s in SH))
