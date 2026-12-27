"""python3 render.py a b : renders shots a..b-1 to out/NN.mp4 (+ sfx events)."""
import sys,os,subprocess,json,time; from shots3 import *
def run(a,b):
    prev=None; pf=None
    if a>0: p=make(ORDER[a-1]); pf=p.frame(p.D,(TL["shots"][a-1]["t1"]-TL["C"][p.ch])/(TL["C"][p.ch+1]-TL["C"][p.ch]))
    for i in range(a,b):
        k=ORDER[i]; q=SHOT[k]; t=time.time(); s=make(k); n0,n1=round(q["t0"]*30),round(q["t1"]*30); c0,c1=TL["C"][q["ch"]],TL["C"][q["ch"]+1]; fn=f"{D}out/{i:02d}"; ev=list(s.sfx)
        if i: ev.append(("tear" if q["first"] else "whip",0.,1.))
        json.dump([[n,round(q["t0"]+x,3),g] for n,x,g in ev],open(fn+".json","w"))
        ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709","-video_track_timescale","15360","-g","60",fn+"_t.mp4"],stdin=subprocess.PIPE)
        N=16 if q["first"] else 8
        for j in range(n1-n0):
            f=s.frame(j/30,(q["t0"]+j/30-c0)/(c1-c0))
            if pf is not None and j<N: f=tear(pf,f,(j+.5)/N,PAL[q["ch"]]["b"]) if q["first"] else whip(pf,f,(j+1)/(N+1),1 if i%2 else -1)
            ff.stdin.write(np.ascontiguousarray(f).tobytes())
        ff.stdin.close(); assert ff.wait()==0; os.replace(fn+"_t.mp4",fn+".mp4"); pf=s.frame(s.D,(q["t1"]-c0)/(c1-c0)); 
        for z in [z for z in _c if z[0] in("car","sil","photo","spray","bare")]: del _c[z]
        print(k,n1-n0,f"{time.time()-t:.1f}s",flush=True)
from leng import _c
if __name__=="__main__":
    if sys.argv[1]=="only": [run(ORDER.index(k),ORDER.index(k)+1) for k in sys.argv[2].split(",")]
    else: run(int(sys.argv[1]),int(sys.argv[2]))
