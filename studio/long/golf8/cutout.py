"""rembg cutouts at 1800 px width -> cut/<key>.png (RGBA) ; colour profile and EXIF handled on load"""
import os,io,sys; from PIL import Image,ImageOps,ImageCms
R="/home/claude/carera-bot/photos/"; D="/home/claude/vid/golf8/cut/"
SRC=dict(mk1="golflong/Volkswagen_Golf_I_1978_52874881574_.jpg",mk1gti="golfgti1/VW_Golf_GTI_1983_51231403119_.jpg",beetle="golflong2/1974_Volkswagen_Beetle_1303_S_Super_Beetle.jpg",delorean="golflong2/1983_DeLorean_DMC-12_front_right_05-18-2024.jpg",
 mk2="golflong/Volkswagen_Golf_II_GTI_16V_IMG_9644.jpg",pikes="golflong2/Golf_2_Pikes_Peak_38629925652_.jpg",rear="golflong2/Golf_2_Pikes_Peak_38605854586_.jpg",mk3="golflong2/1995_Volkswagen_Golf_1H_VR6_5-door_hatchback_27426958161_cropped_.jpg",
 r32="golflong2/Volkswagen_Golf_IV_R32_Classic-Days_2022_IMG_7046.jpg",mk5="golfgti/Volkswagen_Golf_GTI_V.jpg",w12f="golflong2/Volkswagen_Golf_GTI_W12_650_Concept_-_7618300090.jpg",w12r="golflong2/Volkswagen_Golf_GTI_W12_650_Concept_-_7618301436.jpg",
 mk6="golflong2/2009-2012_Volkswagen_Golf_5K_118TSI_Comfortline_5-door_hatchback_2018-11-02_01.jpg",mk7="golflong/Volkswagen_Golf_GTi_Clubsport_S.jpg",egolf="golflong2/VW_e-Golf_VII_Frontansicht_19._Juni_2014_D_sseldorf.jpg",
 mk8="golfgti/Volkswagen_Golf_VIII_GTI_Facelift_IMG_0426.jpg",ed50="golflong/Volkswagen_Golf_VIII_GTI_Edition_50_IAA_2025_DSC_2026.jpg")
def load(p):
    im=Image.open(R+p); icc=im.info.get("icc_profile"); im=ImageOps.exif_transpose(im)
    if icc:
        try: im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(icc)),ImageCms.createProfile("sRGB"),outputMode="RGB")
        except Exception as e: print("icc",p,e)
    im=im.convert("RGB"); return im.resize((1800,round(1800*im.height/im.width)),Image.LANCZOS)
if __name__=="__main__":
    from rembg import remove,new_session
    s=new_session("isnet-general-use")
    for k,p in SRC.items():
        if os.path.exists(D+k+".png"): continue
        im=load(p); im.save(D+k+"_o.png"); remove(im,session=s,post_process_mask=False).save(D+k+".png"); print(k,im.size,flush=True)
