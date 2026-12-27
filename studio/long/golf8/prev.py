import sys,importlib,time; import leng as E
mods=[importlib.import_module(m) for m in sys.argv[2].split(",")]; from shots1 import make,FN,SHOT
ks=sys.argv[3].split(","); fr=[float(x) for x in (sys.argv[4] if len(sys.argv)>4 else ".35,.92").split(",")]; w=640; h=360; n=len(ks)*len(fr); c=3; o=E.Image.new("RGB",(c*w,((n+c-1)//c)*h)); i=0
for k in ks:
    t0=time.time(); s=make(k); b=time.time()-t0; t0=time.time()
    for u in fr: im=E.Image.fromarray(s.frame(s.D*u,.5)).resize((w,h),E.Image.LANCZOS); E.ImageDraw.Draw(im).text((5,3),f"{k} {s.D*u:.1f}/{s.D:.1f}",fill=(0,255,0)); o.paste(im,(i%c*w,i//c*h)); i+=1
    print(k,f"build {b:.1f}s frame {(time.time()-t0)/len(fr)*1000:.0f}ms",end=" | ")
o.save(sys.argv[1],quality=88)
