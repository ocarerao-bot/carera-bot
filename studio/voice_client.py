"""Rashid's own voice (ElevenLabs clone) for the videos.
   from voice_client import request, collect
   request("golf8", {"h1": "This Golf has two engines.", ...}, speed=1.0)   # writes voice.json -> commit + push it, voice.yml does the rest
   collect("golf8", "out_dir")                                              # after git pull: out_dir/<id>.mp3, returns timing (words with t0/t1)
The private key stays in ~/.carera_voice of the session that asked. Never commit it."""
import json, os
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); KD = os.path.expanduser("~/.carera_voice")


def _key():
    p = os.path.join(KD, "key.pem")
    if os.path.exists(p): return serialization.load_pem_private_key(open(p, "rb").read(), None)
    k = rsa.generate_private_key(65537, 3072); os.makedirs(KD, mode=0o700, exist_ok=True)
    with open(os.open(p, os.O_WRONLY | os.O_CREAT, 0o600), "wb") as f: f.write(k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
    return k


def request(name, lines, **opts):
    pub = _key().public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo).decode()
    json.dump({"name": name, "pubkey": pub, **opts, "lines": lines}, open(os.path.join(ROOT, "voice.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def collect(name, out):
    d = os.path.join(ROOT, "voice", name); tm = json.load(open(os.path.join(d, "timing.json"), encoding="utf-8")); k = _key(); n = k.key_size // 8; os.makedirs(out, exist_ok=True)
    for i in tm:
        b = open(os.path.join(d, i + ".enc"), "rb").read(); a = k.decrypt(b[:n], padding.OAEP(padding.MGF1(hashes.SHA256()), hashes.SHA256(), None))
        open(os.path.join(out, i + ".mp3"), "wb").write(AESGCM(a).decrypt(b[n:n + 12], b[n + 12:], None))
    return tm
