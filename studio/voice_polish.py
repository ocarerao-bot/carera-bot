"""Studio polish for Rashid's ElevenLabs voice (his recording is boxy at 300-600 Hz and dull above 2.5 kHz).
python3 voice_polish.py in.mp3|wav out.wav      or: from voice_polish import polish; y = polish(x, sr)   (mono float)"""
import sys, subprocess, numpy as np
from scipy import signal

def _pk(x, sr, f, g, q):
    A = 10 ** (g / 40); w = 2 * np.pi * f / sr; al = np.sin(w) / 2 / q; c = np.cos(w); a0 = 1 + al / A
    return signal.lfilter(np.array([1 + al * A, -2 * c, 1 - al * A]) / a0, np.array([1, -2 * c / a0, (1 - al / A) / a0]), x)

def _shelf(x, sr, f, g):                                   # high shelf
    A = 10 ** (g / 40); w = 2 * np.pi * f / sr; c = np.cos(w); al = np.sin(w) / 2 * np.sqrt(2); s = 2 * np.sqrt(A) * al
    b = [A * ((A + 1) + (A - 1) * c + s), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - s)]; a = [(A + 1) - (A - 1) * c + s, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - s]
    return signal.lfilter(np.array(b) / a[0], np.array(a) / a[0], x)

def _env(x, sr, att, rel, hop=48):                         # peak-ish envelope with attack and release, in dB
    n = len(x) // hop + 1; p = np.sqrt((np.pad(x, (0, n * hop - len(x))).reshape(n, hop) ** 2).mean(1)) + 1e-7; a, r = np.exp(-hop / sr / att), np.exp(-hop / sr / rel); e = np.empty(n); s = p[0]
    for i, v in enumerate(p): s = v + (s - v) * (a if v > s else r); e[i] = s
    return 20 * np.log10(e)

def _gain(db, n, hop=48): return 10 ** (np.interp(np.arange(n), np.arange(len(db)) * hop, db) / 20)

def polish(x, sr=48000):
    x = np.asarray(x, np.float64); x = signal.sosfilt(signal.butter(3, 70, "high", fs=sr, output="sos"), x)
    for f, g, q in ((130, 1.5, .8), (430, -4.0, .9), (900, -1.0, 1.2), (3300, 3.5, .8)): x = _pk(x, sr, f, g, q)
    x = _shelf(x, sr, 8500, 3.5); e = _env(x, sr, .005, .12); lv = np.percentile(e, 75); x *= _gain(np.clip((e - (lv - 30)) * .6, -9, 0), len(x))          # breaths and noise a little lower
    e = _env(x, sr, .06, .35); x *= _gain(-np.clip(e - (lv - 6), 0, None) * .40, len(x)); e = _env(x, sr, .006, .09); lv = np.percentile(e, 75); x *= _gain(-np.clip(e - (lv - 2), 0, None) * .55, len(x))   # slow leveller, then fast compressor
    sos = signal.butter(2, [5200, 10500], "band", fs=sr, output="sos"); s = signal.sosfiltfilt(sos, x); es = _env(s, sr, .002, .05); th = np.percentile(es, 93); x -= s * (1 - _gain(-np.clip(es - th, 0, None) * .75, len(x)))   # de-esser
    p = np.percentile(np.abs(x), 99.5) + 1e-9; u = x / p; x = (.82 * u + .18 * (np.tanh(1.6 * u + .12) - np.tanh(.12))) * p                                 # a touch of tape warmth
    x = signal.sosfilt(signal.butter(1, 30, "high", fs=sr, output="sos"), x); return (x / np.sqrt((x[_g(x, sr)] ** 2).mean()) * .17).astype(np.float32)

def _g(x, sr): e = np.repeat(_env(x, sr, .005, .1), 48)[:len(x)]; e = np.pad(e, (0, len(x) - len(e)), mode="edge"); return e > np.percentile(e, 75) - 14

if __name__ == "__main__":
    import soundfile as sf
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True); sf.write(sys.argv[2], np.tanh(polish(np.frombuffer(r.stdout, np.float32)) * 1.02), 48000)
