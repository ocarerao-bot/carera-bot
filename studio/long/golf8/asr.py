import sherpa_onnx, soundfile as sf, subprocess, json, sys, glob
F=glob.glob("/mnt/user-data/uploads/7f6fea10*")[0]
subprocess.run(["ffmpeg","-y","-v","error","-i",F,"-ar","16000","-ac","1","v16.wav"],check=True)
d="sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/"
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",joiner=d+"joiner.int8.onnx",tokens=d+"tokens.txt",num_threads=4,model_type="nemo_transducer")
x,sr=sf.read("v16.wav",dtype="float32")
import numpy as np
# cut at quiet points about every 25 s
h=160; e=np.sqrt(np.convolve(x**2,np.ones(3200)/3200,"same"))[::h]
cuts=[0]; n=len(x)
while cuts[-1]+30*sr<n:
    a=(cuts[-1]+18*sr)//h; b=(cuts[-1]+30*sr)//h; cuts.append(int((a+np.argmin(e[a:b]))*h))
cuts.append(n); W=[]
for a,b in zip(cuts,cuts[1:]):
    s=r.create_stream(); s.accept_waveform(sr,x[a:b]); r.decode_stream(s); R=s.result
    for t,ts in zip(R.tokens,R.timestamps):
        if t.startswith(" ") or t.startswith("▁") or not W: W.append([t.strip(" ▁"),round(a/sr+ts,2)])
        else: W[-1][0]+=t
json.dump(W,open("words.json","w"))
l=0;out=""
for w,t in W:
    if t-l>8: out+=f"\n[{t:.1f}] "; l=t
    out+=w+" "
print(out)
