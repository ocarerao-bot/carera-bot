"""1280x720 thumbnail (drawn at 1920x1080)"""
from leng import *; import leng
f=cv2.warpAffine(dark(5,1),np.float32([[1,0,-70],[0,1,-40]]),(W,H))
for i in range(18): a=i*math.pi/9+.1; cv2.fillConvexPoly(f,np.array([(1130,640),(1130+2400*math.cos(a),640+2400*math.sin(a)),(1130+2400*math.cos(a+.17),640+2400*math.sin(a+.17))],np.int32),(255,205,0),cv2.LINE_AA)
def p(sp,x,y,s=1.,r=0): mid(f,sp,x,y,s,r)
p(car("w12red",1330,b=16),1225,690); p(car("mk1",330,b=10),200,880); p(car("ed50",400,b=10),1690,190); p(lab("1974",58,WH,K,4),190,700); p(lab("2026",58,WH,K,-3),1690,360)
p(spray("12 CYLINDERS",250,(240,40,36),seed=4,rot=3,maxw=1330),700,170); p(spray("IN A GOLF?!",250,WH,seed=7,rot=3,maxw=1100),590,405); p(lab("ALL 8 ERAS",84,K,YE,-3),300,585)
Image.fromarray(f).resize((1280,720),Image.LANCZOS).save(D+"CarEra_Golf_8_Eras_thumbnail.jpg",quality=93)
