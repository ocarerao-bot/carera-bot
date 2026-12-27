"""voice + ducked music + sfx -> loudness-normalised AAC, joined with the shots -> CarEra_Golf_8_Eras_own_voice.mp4"""
import json,subprocess,glob,sys,numpy as np,soundfile as sf
from scipy import signal
D="/home/claude/vid/golf8/"; SR=48000; TL=json.load(open(D+"tl.json")); n=int(TL["total"]*SR); MUS=float(sys.argv[1]) if len(sys.argv)>1 else .40
v=sf.read(D+"voice.wav")[0][:n]; m=sf.read(D+"music.wav")[0][:n]; s=sf.read(D+"sfx.wav")[0][:n]
e=np.zeros(n); 
for l in TL["lines"]: e[int(max(0,l["a"]-.10)*SR):int((l["b"]+.12)*SR)]=1
k=int(.22*SR); w=np.hanning(k); w/=w.sum(); e=signal.oaconvolve(e,w,"same").clip(0,1); g=1-.60*e
# make room for the voice: dip the music where consonants live while he speaks
sos=signal.butter(2,[1300,4200],"band",fs=SR,output="sos"); mid=np.stack([signal.sosfiltfilt(sos,m[:,c]) for c in(0,1)],1); m=m-mid*(.45*e)[:,None]
sg=1-.35*e; mix=v[:,None]*.95+m*(MUS*g)[:,None]*1.9+s*.42*sg[:,None]; mix[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))[:,None]
sf.write(D+"mix.wav",(np.tanh(mix*1.0)).astype(np.float32),SR)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); on=e>.9; print("voice",r(v[on]).round(1),"music under voice",r((m*(MUS*g)[:,None]*1.9)[on]).round(1),"music alone",r((m*(MUS*g)[:,None]*1.9)[e<.05]).round(1),"sfx",r((s*.42)[on]).round(1))
fl="loudnorm=I=-14.5:TP=-2:LRA=11:print_format=none,aresample=192000,alimiter=limit=0.76:attack=2:release=60:level=false,aresample=48000"
subprocess.run(["ffmpeg","-y","-v","error","-i",D+"mix.wav","-af",fl,"-c:a","aac","-b:a","256k",D+"mix.m4a"],check=True)
open(D+"list.txt","w").write("".join(f"file '{f}'\n" for f in sorted(glob.glob(D+"out/[0-9][0-9].mp4")))); O=D+"CarEra_Golf_8_Eras_own_voice.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",D+"list.txt","-i",D+"mix.m4a","-map","0:v","-map","1:a","-c","copy","-movflags","+faststart","-metadata","title=One car. Eight eras. The Volkswagen Golf.",O],check=True)
print(subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_name,width,height,r_frame_rate,duration:format=duration,size","-of","compact",O],capture_output=True,text=True).stdout)
