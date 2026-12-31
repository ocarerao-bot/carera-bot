"""Fixes brand names that the Kokoro voice (espeak phonemes) says wrong.
Use right after `k=Kokoro(...)`:  import say; say.patch(k)
Matching is case-sensitive: write the brand as in SAY ("SEAT", never "Seat" - "seat" is the chair).
Every line prints its phonemes ("PH ..."): read them and check make + model before rendering."""
import re
SAY={                       # brand -> phonemes
"SEAT":"sˈeɪɑːt",           # SAY-aht, two syllables (user, 2026-12-31: "si-at", not the chair)
"Porsche":"pˈɔːɹʃə",         # POR-shuh, two syllables (user, 2026-12-31)
"Cupra":"kˈuːpɹə",
"Bugatti":"buːɡˈɑːɾi",
"Lancia":"lˈɑːntʃə",
"Dacia":"dˈɑːtʃiə",
"Citroën":"sˈɪtɹoʊən","Citroen":"sˈɪtɹoʊən",
"Autobianchi":"ˌaʊtoʊbiˈɑːŋki",
}
def phonemes(k,txt,lang="en-us"):
    """phonemes of the whole sentence, with the brands of SAY put in"""
    used=[]
    def hold(m):
        used.append(SAY[m.group(0)]); return "zubzub"      # placeholder word, so the rest of the line keeps its rhythm
    t=re.sub(r"\b("+"|".join(map(re.escape,SAY))+r")\b",hold,txt)
    ph=k.tokenizer.phonemize(t,lang)
    if used:
        z=k.tokenizer.phonemize("zubzub",lang).strip(" .ˈˌ"); parts=re.split("[ˈˌ]?"+z,ph)
        assert len(parts)==len(used)+1,(ph,z,used)
        ph=parts[0]+"".join(u+p for u,p in zip(used,parts[1:]))
    return ph,bool(used)
def patch(k):
    orig=k.create
    def create(txt,voice,speed=1.0,lang="en-us",**kw):
        ph,fixed=phonemes(k,txt,lang); print("PH",txt,"->",ph)
        return orig(ph,voice=voice,speed=speed,lang=lang,is_phonemes=True,**kw) if fixed else orig(txt,voice=voice,speed=speed,lang=lang,**kw)
    k.create=create; return k
