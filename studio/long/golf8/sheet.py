import sys; from PIL import Image,ImageDraw
S="/home/claude/vid/golf8/spr/"; ks=sys.argv[2:]; n=len(ks); c=3; w,h=640,460; o=Image.new("RGB",(c*w,((n+c-1)//c)*h),(190,120,150))
for i,k in enumerate(ks):
    im=Image.open(S+k+".png").convert("RGBA"); im.thumbnail((w-16,h-30)); o.paste(im,(i%c*w+8,i//c*h+24),im); ImageDraw.Draw(o).text((i%c*w+8,i//c*h+4),k,fill=(255,255,255))
o.save(sys.argv[1],quality=88)
