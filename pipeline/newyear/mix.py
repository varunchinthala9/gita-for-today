"""Audio for the New Year reel: temple-bells bed tuned to the reciter, tanpura under the recitation (same treatment as the reels).
Usage: python mix.py recite.json timing.json out.wav"""
import sys, json, os
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline"))
import music
from compose2 import recite_fx, SR
rec, tm, out = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]
total = tm["total"]; n = int(total * SR) + 1
d = [l["wav"] for l in rec["lines"]]
plays = [(tm["A1"], d[0]), (tm["A2"], d[1]), (tm["R"], d[0]), (tm["R"] + tm["D1"] + .5, d[1])]
chant = np.zeros(n); spans = []
for t, w in plays:
    x = recite_fx(w); a = int(t * SR); x = x[:n - a]; chant[a:a + len(x)] += x
    spans.append((t, t + sf.info(w).duration))
chant /= np.max(np.abs(chant)) + 1e-9
sa = float(rec.get("tonic_hz") or 138.59)
m = music.generate("temple_bells", total, sa, spans, seed="NY-2027")[:n]
m = np.pad(m, (0, n - len(m)))
f = np.ones(n); fo = int(3 * SR); f[-fo:] = np.linspace(1, 0, fo); fi = int(.3 * SR); f[:fi] = np.linspace(0, 1, fi)
mixd = (0.42 * m + 0.95 * chant) * f
sf.write(out, (mixd / (np.max(np.abs(mixd)) + 1e-9) * 0.89).astype(np.float32), SR)
print("Sa", round(sa, 1), "spans", [(round(a, 1), round(b, 1)) for a, b in spans])
