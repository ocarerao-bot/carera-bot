import sys,json,math,re,numpy as np; sys.path.insert(0,"/home/claude/carera-bot/studio/long")
from golf8_script import B,CHAPTERS
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/vid/voice/kokoro-v1.0.onnx","/home/claude/vid/voice/voices-v1.0.bin")
fix={"GTI":"G T I","ChatGPT":"Chat G P T","Bugatti":"Boogotti","N\u00fcrburgring":"Nurburgring","BlueMotion":"Blue Motion"}
def say(t):
    for a,b in fix.items(): t=t.replace(a,b)
    a,sr=k.create(t,voice="am_adam",speed=.97,lang="en-us"); i=np.where(np.abs(a)>.008)[0]; return (min(len(a),i[-1]+1800)-max(0,i[0]-600))/sr
t=.25; CH={0:0.}; rows=[]
for id,ch,gap,segs in B:
    if id.endswith("1") and ch>0: CH[ch]=math.ceil((t-.35)/2)*2.; t=CH[ch]+(1.75 if ch<9 else .6)
    s0=t
    for j,s in enumerate(segs): t+=say(s[0])+(.16 if j<len(segs)-1 else 0)
    rows.append((id,ch,s0,t," ".join(s[0] for s in segs))); t+=gap
T=math.ceil(t/2)*2; f=lambda x:f"{int(x//60)}:{x%60:04.1f}"
txt=[]
for c in range(10): txt.append("\n\n".join(r[4] for r in rows if r[1]==c))
body='\n\n<break time="2.0s" />\n\n'.join(txt)
open("elevenlabs_text.txt","w").write(body)
o=["# CarEra: Golf, 8 eras (metric)","","Total: about "+f(T)+". Times are the plan; the video gets cut to your real voice.",""]
for c in range(10):
    o+=[f"## {f(CH[c])}  {CHAPTERS[c]}","","| Start | End | Line |","|---|---|---|"]+[f"| {f(r[2])} | {f(r[3])} | {r[4]} |" for r in rows if r[1]==c]+[""]
open("Golf_timing_metric.md","w").write("\n".join(o)); print(f(T),len(body),"chars",len(re.sub("<[^>]+>","",body).split()),"words",{c:f(v) for c,v in CH.items()}); print(sum(r[3]-r[2] for r in rows))
