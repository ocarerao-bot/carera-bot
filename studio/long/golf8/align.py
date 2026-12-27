"""Rashid's ElevenLabs MP3 -> time of every script line. words.json = ASR words [[word,t],...]"""
import sys,json,re,difflib,glob,subprocess; sys.path.insert(0,"/home/claude/carera-bot/studio/long")
import numpy as np, soundfile as sf
from golf8_script import B
D="/home/claude/vid/golf8/"; SRC=glob.glob("/mnt/user-data/uploads/7f6fea10*")[0]
subprocess.run(["ffmpeg","-y","-v","error","-i",SRC,"-ar","48000","-ac","1","-c:a","pcm_f32le",D+"voice_raw.wav"],check=True)
W=json.load(open("/home/claude/asr/words.json"))
fix={"golfs":"golf","gulf":"golf","ring":"","savior":"saviour","no":"number"}
ONES="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS="x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def num(n):
    if 1900<=n<2000 or 2010<=n<2100: return num(n//100)+num(n%100)
    o=[]
    if n>=1000: o+=num(n//1000)+["thousand"]; n%=1000
    if n>=100: o+=[ONES[n//100],"hundred"]; n%=100
    if n>=20: o.append(TENS[n//10]); n%=10; o+= [ONES[n]] if n else []
    elif n or not o: o.append(ONES[n])
    return o
def norm(w):
    w=w.lower().replace("ü","u"); r=[]
    for p in re.findall(r"[a-z']+|\d+",w): r+=num(int(p)) if p.isdigit() else [p.replace("'","")]
    return r
A=[];At=[]
for w,t in W:
    for k in norm(w): A.append(k); At.append(t)
S=[];Sl=[]; lines=[(b[0],i) for b in B for i in range(len(b[3]))]
for n,(b,i) in enumerate(lines):
    v=[x for x in B if x[0]==b][0][3][i][0]
    for w in v.replace("-"," ").split():
        for k in norm(w): S.append(k); Sl.append(n)
m=difflib.SequenceMatcher(None,S,A,autojunk=False); T=[None]*len(S)
for a,b,n in m.get_matching_blocks():
    for k in range(n): T[a+k]=At[b+k]
print("matched",sum(t is not None for t in T),"/",len(T)); idx=[i for i,t in enumerate(T) if t is not None]; Ti=np.interp(range(len(T)),idx,[T[i] for i in idx])
x,sr=sf.read(D+"voice_raw.wav",dtype="float32"); h=sr//100; n=len(x)//h; e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-7); es=np.convolve(e,np.ones(3)/3,"same"); sp=np.percentile(es,75); th=sp-26
print("speech level",round(sp,1),"floor",np.percentile(es,2).round(1),"thr",th.round(1))
q=es<th; R=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]: j+=1
        if j-i>=9: R.append((i/100,j/100))
        i=j
    else: i+=1
first=[Sl.index(k) for k in range(len(lines))]; out=[]; cut=[0.0]
for k in range(1,len(lines)):
    t=Ti[first[k]]; prev=Ti[first[k]-1]
    c=[r for r in R if r[1]>prev and r[0]<t+.25 and r[1]<t+.6]
    g=max(c,key=lambda r:(r[1]-r[0])-abs(r[1]-t)*.5) if c else None
    cut.append(g if g else (t-.03,t-.01)); 
    if not g: print("no pause before",lines[k],round(t,2))
st=[max(0,Ti[0]-.1)]+[c[1] for c in cut[1:]]; en=[c[0] for c in cut[1:]]+[len(x)/sr]
L=[dict(id=b,i=i,t0=round(float(s),3),t1=round(float(q),3)) for (b,i),s,q in zip(lines,st,en)]
json.dump(L,open(D+"lines_raw.json","w"))
p=None
for l in L: print(f"{l['id']}.{l['i']} {l['t0']:7.2f}-{l['t1']:7.2f} gap {0 if p is None else l['t0']-p:4.2f}",end="  |  " if l['i']%2==0 else "\n"); p=l['t1']
