"""Speak the lines of voice.json with Rashid's ElevenLabs voice clone (runs in GitHub Actions, see voice.yml).

The repo is public, so the clean voice recordings are encrypted for the one session that asked for them ("pubkey", see studio/voice_client.py).

voice.json: {"name": "golf8", "pubkey": "-----BEGIN PUBLIC KEY-----...", "speed": 1.0, "voice": "optional voice name", "model": "optional", "lines": {"h1": "This Golf has two engines.", ...}}
Result:     voice/<name>/<id>.enc + voice/<name>/timing.json (start/end of every word). Lines that did not change are not paid for twice.
The key is only read from the secret ELEVENLABS_API_KEY and is never printed.
"""
import base64, hashlib, json, os, sys
import requests
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

API = os.environ.get("ELEVENLABS_API", "https://api.elevenlabs.io") + "/v1"
KEY = os.environ.get("ELEVENLABS_API_KEY", "").strip()


def fail(msg):
    print("::error::" + msg); sys.exit(1)


def call(method, path, **kw):
    r = requests.request(method, API + path, headers={"xi-api-key": KEY}, timeout=180, **kw)
    if r.status_code != 200:
        hint = {401: "key wrong or missing a permission (Text to Speech: Access, Voices: Read)", 402: "plan does not allow this voice", 429: "too many requests or no credits left"}.get(r.status_code, "")
        fail(f"ElevenLabs {r.status_code} {hint} {r.text[:300].replace(KEY, '***')}")
    return r.json()


def pick_voice(name):
    own = [v for v in call("GET", "/voices")["voices"] if v.get("category") in ("cloned", "professional")]
    if name: own = [v for v in own if name.lower() in v["name"].lower()]
    if not own: fail("no cloned voice found in this ElevenLabs account" + (f" with the name {name}" if name else ""))
    own.sort(key=lambda v: v["category"] != "professional")          # a professional clone wins over an instant one
    return own[0]


def seal(data, pub):                                       # RSA-OAEP(AES key) + nonce + AES-GCM(audio)
    k, n = AESGCM.generate_key(256), os.urandom(12)
    return pub.encrypt(k, padding.OAEP(padding.MGF1(hashes.SHA256()), hashes.SHA256(), None)) + n + AESGCM(k).encrypt(n, data, None)


def words(al):
    out, cur = [], None
    for c, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if c.isspace(): cur = None; continue
        if cur is None: cur = {"w": "", "t0": round(a, 3)}; out.append(cur)
        cur["w"] += c; cur["t1"] = round(b, 3)
    return out


def main():
    if not KEY: fail("secret ELEVENLABS_API_KEY is not set yet")
    job = json.load(open("voice.json", encoding="utf-8"))
    if not job.get("pubkey"): fail("voice.json has no pubkey (use studio/voice_client.py)")
    pub = serialization.load_pem_public_key(job["pubkey"].encode())
    voice = pick_voice(job.get("voice")); model = job.get("model", "eleven_multilingual_v2")
    out = os.path.join("voice", os.path.basename(job["name"])); os.makedirs(out, exist_ok=True)
    tf = os.path.join(out, "timing.json"); old = json.load(open(tf, encoding="utf-8")) if os.path.exists(tf) else {}
    vs = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.0, "use_speaker_boost": True, **job.get("settings", {}), "speed": job.get("speed", 1.0)}
    ids, res, chars = list(job["lines"]), {}, 0
    for i, k in enumerate(ids):
        text = job["lines"][k]; enc = os.path.join(out, os.path.basename(k) + ".enc")
        h = hashlib.sha256(json.dumps([text, voice["voice_id"], model, vs, job["pubkey"]], sort_keys=True).encode()).hexdigest()[:16]
        if old.get(k, {}).get("hash") == h and os.path.exists(enc): res[k] = old[k]; continue
        body = {"text": text, "model_id": model, "voice_settings": vs}
        if i: body["previous_text"] = job["lines"][ids[i - 1]]        # keeps the intonation connected
        if i + 1 < len(ids): body["next_text"] = job["lines"][ids[i + 1]]
        j = call("POST", f"/text-to-speech/{voice['voice_id']}/with-timestamps", params={"output_format": "mp3_44100_128"}, json=body)
        open(enc, "wb").write(seal(base64.b64decode(j["audio_base64"]), pub)); chars += len(text)
        res[k] = {"hash": h, "text": text, "words": words(j["alignment"])}
        json.dump({**old, **res}, open(tf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(res, open(tf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"done: {len(res)} lines, {chars} new characters, {voice['category']} voice clone")


if __name__ == "__main__": main()
