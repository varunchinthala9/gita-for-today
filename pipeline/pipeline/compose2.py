"""v2 composer: beat-driven quick cuts, animated shot parts, karaoke captions, Sanskrit word reveal,
whoosh + bell sound design, tanpura + soft pulse music. Loops cleanly (no fade at start/end).
Usage: python compose2.py content.v2.json lang work_dir out.mp4   (SHOTS_DIR env, default build/shots_flat)
"""
import sys, os, json, math, subprocess
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from compose import tanpura_note, bell, ease, load_sr, SR

W, H, FPS, S = 1080, 1920, 30, 1.2
GAP = 0.08
RECITE_LEAD, RECITE_TAIL = 0.35, 0.55  # recitation starts 0.35 s into the shloka beat; English 0.55 s after it ends


def ease_back(x):
    x = min(max(x, 0.0), 1.0)
    c1, c3 = 1.9, 2.9
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


# ------------------------------------------------------------------ timeline
def build(c, timing, man):
    beats, t = [], 0.0
    for i, b in enumerate(c["beats"]):
        bt = timing["beats"][b["key"]]
        speech = (bt["words"][-1]["t"] + bt["words"][-1]["d"] + 0.08) if bt["words"] else bt["dur"]
        if bt.get("natural"):
            speech = bt["dur"]  # keep the take's own pauses
        pre = b.get("pre", 0.0)
        rec = (c.get("_recite") or {}).get("lines")
        if "sanskrit" in b and rec and b["sanskrit"] < len(rec):
            r = rec[b["sanskrit"]]
            b = {**b, "recite": {"wav": r["wav"], "t": RECITE_LEAD, "dur": r["dur"]}}
            pre = max(pre, RECITE_LEAD + r["dur"] + RECITE_TAIL)  # words reveal while it is recited, then English
        nxt = c["beats"][i + 1]["shot"] if i + 1 < len(c["beats"]) else None
        nxt_is_shloka = i + 1 < len(c["beats"]) and "sanskrit" in c["beats"][i + 1]
        post = 1.9 if b.get("big") else (0.3 if "sanskrit" in b and not nxt_is_shloka else (0.0 if bt.get("natural") else GAP))
        d = pre + speech + post
        beats.append({**b, "t0": t, "dur": d, "pre": pre, "speech": speech, "bt": bt})
        t += d
    segs = []
    for b in beats:
        if segs and segs[-1]["shot"] == b["shot"]:
            segs[-1]["beats"].append(b); segs[-1]["dur"] += b["dur"]
        else:
            segs.append({"shot": b["shot"], "t0": b["t0"], "dur": b["dur"], "beats": [b]})
    return beats, segs, t


def screen_layers(seg, man, c):
    """List of (layer_id, t_start, t_end, kind) relative to segment start."""
    out = []
    for b in seg["beats"]:
        r0 = b["t0"] - seg["t0"]
        vs = r0 + b["pre"]
        if "sanskrit" in b:
            li = b["sanskrit"]
            ids = man["sanskrit"][str(li)]
            if "recite" in b:  # each word appears as it is recited (spread by syllable weight)
                wts = [max(1, len(w)) if w not in "।॥" else 1 for w in c["sanskrit"][li].split()][:len(ids)]
                wts += [1] * (len(ids) - len(wts))
                edges = np.cumsum([0] + wts) / sum(wts) * b["recite"]["dur"]
                starts = [r0 + b["recite"]["t"] + e - 0.1 for e in edges[:-1]]
            else:
                step = (b["pre"] - 0.7) / len(ids)
                starts = [r0 + 0.25 + n * step for n in range(len(ids))]
            for n, lid in enumerate(ids):
                out.append((lid, starts[n], starts[n + 1] if n < len(ids) - 1 else seg["dur"], "cut"))
            out.append((f"en_{li}", r0 + b["pre"] - 0.45, seg["dur"], "rise"))
            if b is seg["beats"][0]:
                out.append(("sk_title", 0.1, seg["dur"], "rise"))
        if b.get("big"):
            out += [("big", r0 + 0.05, seg["dur"], "pop"), ("big_ref", r0 + 0.7, seg["dur"], "rise"),
                    ("cta", vs + b["speech"] + 0.1, seg["dur"], "pop")]
            continue
        groups = man["captions"].get(b["key"], [])
        for gi, g in enumerate(groups):
            nxt_start = vs + groups[gi + 1][0]["t"] if gi + 1 < len(groups) else r0 + b["dur"] - 0.02
            for wi, w in enumerate(g):
                s = vs + w["t"] - 0.03
                e = vs + g[wi + 1]["t"] - 0.03 if wi + 1 < len(g) else nxt_start - 0.03
                out.append((w["id"], s, e, "cap0" if wi == 0 else "cut"))
    return out


# ------------------------------------------------------------------ render
class Img:
    def __init__(self, path):
        im = Image.open(path).convert("RGBA")
        bb = im.getbbox() or (0, 0, 1, 1)
        self.im, self.x, self.y, self.cache = im.crop(bb), bb[0], bb[1], {}

    def alpha(self, k):
        q = round(k * 16) / 16
        if q >= 1:
            return self.im
        if q not in self.cache:
            r, g, b, a = self.im.split()
            self.cache[q] = Image.merge("RGBA", (r, g, b, a.point(lambda v: int(v * q))))
        return self.cache[q]


def paste_scaled(dst, img, k_scale, alpha=1.0, cx=None, cy=None):
    src = img.alpha(alpha)
    if abs(k_scale - 1) < 0.01:
        dst.alpha_composite(src, (img.x, img.y)); return
    w, h = max(1, int(src.width * k_scale)), max(1, int(src.height * k_scale))
    cx = img.x + img.im.width / 2 if cx is None else cx
    cy = img.y + img.im.height / 2 if cy is None else cy
    sm = src.resize((w, h), Image.BILINEAR)
    dst.alpha_composite(sm, (int(cx - w / 2), int(cy - h / 2)))


def render_seg(seg, si, shots_dir, meta, layer_dir, man, c, out):
    bg = Image.open(f"{shots_dir}/{seg['shot']}.png").convert("RGBA")
    m = meta[seg["shot"]]
    ovs = []
    for o in m["overlays"]:
        ovs.append((Img(f"{shots_dir}/{seg['shot']}__{o['id']}.png"), o))
    lays = [(Img(f"{layer_dir}/{lid}.png"), a, b, k) for lid, a, b, k in screen_layers(seg, man, c)]
    z0, z1 = m["zoom"]
    n = int(round(seg["dur"] * FPS))
    tmp = out[:-4] + ".part.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                           "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        canvas = bg.copy() if ovs else bg
        for img, o in ovs:
            if o["anim"] == "rotate":
                px, py = o["pivot"][0] * S, o["pivot"][1] * S
                ang = -o["speed"] * t
                r = int(max(math.hypot(img.x - px, img.y - py), math.hypot(img.x + img.im.width - px, img.y + img.im.height - py)) + 4)
                sq = Image.new("RGBA", (2 * r, 2 * r))
                sq.alpha_composite(img.im, (int(img.x - px + r), int(img.y - py + r)))
                sq = sq.rotate(ang, resample=Image.BICUBIC, center=(r, r))
                canvas.alpha_composite(sq, (int(px - r), int(py - r)))
            elif o["anim"] == "pop":
                if t < o["start"]:
                    continue
                k = ease_back((t - o["start"]) / 0.38)
                paste_scaled(canvas, img, max(k, 0.02), min(1, (t - o["start"]) / 0.12))
        # camera: slow zoom + punch-in at the cut
        z = z0 + (z1 - z0) * ease(t / seg["dur"])
        z *= 1 + 0.07 * (1 - ease(t / 0.32)) if si > 0 else 1
        k = S / z
        sw, sh = canvas.size
        frame = canvas.transform((W, H), Image.AFFINE, (k, 0, sw / 2 - k * W / 2, 0, k, sh / 2 - k * H / 2), resample=Image.BILINEAR)
        for img, a, b, kind in lays:
            if t < a or t >= b:
                continue
            if kind == "cut":
                frame.alpha_composite(img.im, (img.x, img.y))
            elif kind == "cap0":
                p = (t - a) / 0.14
                paste_scaled(frame, img, 0.86 + 0.14 * ease(p), min(1, p * 1.5))
            elif kind == "pop":
                p = (t - a) / 0.4
                paste_scaled(frame, img, max(ease_back(p), 0.02), min(1, p * 2.5))
            else:  # rise
                p = ease((t - a) / 0.5)
                frame.alpha_composite(img.alpha(p), (img.x, img.y + int((1 - p) * 30)))
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg failed")
    os.replace(tmp, out)


# ------------------------------------------------------------------ audio
def whoosh(dur=0.45):
    n = int(dur * SR)
    x = np.random.default_rng(5).standard_normal(n)
    sos = butter(2, [700, 5000], btype="band", fs=SR, output="sos")
    x = sosfilt(sos, x)
    env = np.sin(np.pi * np.linspace(0, 1, n) ** 0.7) ** 2
    return x * env / (np.max(np.abs(x * env)) + 1e-9)


def pluck(freq, dur=1.6):
    """Soft kalimba-like tone: warm fundamental, faint metallic overtone, quick attack, gentle decay."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * freq * t) * np.exp(-t / 0.55)
         + 0.25 * np.sin(2 * np.pi * freq * 2.0 * t) * np.exp(-t / 0.25)
         + 0.08 * np.sin(2 * np.pi * freq * 5.4 * t) * np.exp(-t / 0.06))
    return x * np.minimum(t / 0.004, 1) / 1.33


def kick():
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 50 + 70 * np.exp(-t / 0.04)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)


def shaker():
    n = int(0.08 * SR)
    x = sosfilt(butter(2, 6000, btype="high", fs=SR, output="sos"), np.random.default_rng(2).standard_normal(n))
    return x * np.exp(-np.arange(n) / (0.02 * SR)) * 0.4


# Recitation voice treatment (Varun picked "B", Dec 2026): bass boost and warmth, light compression, temple-hall reverb.
# Same pitch as Vāgdhenu. RECITE_FX=none turns it off.
RECITE_EQ = ("bass=g=5:f=170:w=0.7,equalizer=f=3200:t=q:w=1.2:g=-1.5,"
             "acompressor=threshold=-20dB:ratio=3:attack=10:release=200:makeup=2")


def recite_fx(wav):
    if os.environ.get("RECITE_FX", "bass") == "none":
        return load_sr(wav)
    import subprocess, tempfile
    from music import reverb
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-af", RECITE_EQ, "-ar", str(SR), "-ac", "1", tmp], check=True)
    x = load_sr(tmp); os.remove(tmp)
    x = reverb(x, 2.2, 0.22, 11)
    return x


def build_audio(beats, segs, total, out_wav, c=None):
    from music import generate, pick_style
    c = c or {}
    n = int(total * SR) + 1
    voice, chant, sfx = np.zeros(n), np.zeros(n), np.zeros(n)
    for b in beats:
        x = load_sr(b["bt"]["wav"])
        a = int((b["t0"] + b["pre"]) * SR)
        x = x[: max(0, min(len(x), int((b["speech"] + (0.0 if b["bt"].get("natural") else 0.1)) * SR), n - a))]
        voice[a:a + len(x)] += x
    voice /= np.max(np.abs(voice)) + 1e-9
    spans = []
    for b in beats:
        if "recite" in b:
            x = recite_fx(b["recite"]["wav"])
            t = b["t0"] + b["recite"]["t"]
            a = int(t * SR); x = x[: max(0, min(len(x), n - a))]
            chant[a:a + len(x)] += x
            spans.append((t, t + b["recite"]["dur"]))
    if spans:
        chant /= np.max(np.abs(chant)) + 1e-9
    else:  # no recitation: keep the old contrast (music thins out on the shloka shots)
        spans = [(s["t0"], s["t0"] + s["dur"]) for s in segs if s["shot"].startswith("shloka")]
    sa = float((c.get("_recite") or {}).get("tonic_hz") or 138.59)
    style = c.get("music") or os.environ.get("MUSIC") or pick_style(c.get("id", "x"))
    print("music:", style, "Sa", round(sa, 1), "Hz", flush=True)
    music = generate(style, total, sa, spans, seed=c.get("id", "x"))[:n]
    # sound design, in the same key
    bl = bell(f0=sa * 4)
    phrase = [sa * 2 * r for r in (1, 9 / 8, 5 / 4, 3 / 2, 5 / 4, 9 / 8, 1, 3 / 4)]
    for si, s in enumerate(segs):
        if si > 0 and not s["shot"].startswith(("shloka", "takeaway")):
            x = pluck(phrase[(si - 1) % len(phrase)])
            a = int(s["t0"] * SR); x = x[: max(0, min(len(x), n - a))]; sfx[a:a + len(x)] += 0.22 * x
        if s["shot"].startswith(("shloka", "takeaway")) and not (s["shot"].startswith("shloka") and si > 0 and segs[si - 1]["shot"] == s["shot"]):
            a = int(s["t0"] * SR); x = bl[: max(0, min(len(bl), n - a))]
            sfx[a:a + len(x)] += (0.3 if s["shot"].startswith("shloka") and "recite" in s["beats"][0] else 0.45) * x
    win = int(0.3 * SR)
    act = np.convolve((np.abs(voice) > 0.03) | (np.abs(chant) > 0.03), np.ones(win) / win, mode="same")
    act = np.convolve(np.clip(act * 4, 0, 1), np.ones(win) / win, mode="same")
    music *= (0.32 - 0.21 * act) / (np.max(np.abs(music)) + 1e-9)
    mix = voice * 0.9 + chant * (0.95 if os.environ.get("RECITE_FX") == "none" else 0.8) + music + sfx * 0.6  # treated voice is denser, so a bit lower
    mix /= np.max(np.abs(mix)) + 1e-9
    sf.write(out_wav, np.stack([mix, mix], 1).astype(np.float32) * 0.95, SR)


def main(cp, lang, work, out_mp4):
    c = json.load(open(cp, encoding="utf-8"))
    timing = json.load(open(f"{work}/voice/timing.json", encoding="utf-8"))
    man = json.load(open(f"{work}/layers/manifest.json", encoding="utf-8"))
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    shots_dir = os.environ.get("SHOTS_DIR", f"{root}/build/shots_flat")
    meta = json.load(open(f"{shots_dir}/shots.json"))
    beats, segs, total = build(c, timing, man)
    sdir = f"{work}/segs"
    os.makedirs(sdir, exist_ok=True)
    only = os.environ.get("ONLY")
    files = []
    for si, s in enumerate(segs):
        p = f"{sdir}/{si:02d}_{s['shot']}.mp4"
        if not only or str(si) in only.split(","):
            render_seg(s, si, shots_dir, meta, f"{work}/layers", man, c, p)
        files.append(p)
        print("seg", si, s["shot"], round(s["dur"], 2), flush=True)
    open(f"{sdir}/list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in files))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{sdir}/list.txt", "-c", "copy",
                    f"{sdir}/video.mp4"], check=True)
    build_audio(beats, segs, total, f"{work}/mix.wav")
    tmp = out_mp4[:-4] + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{sdir}/video.mp4", "-i", f"{work}/mix.wav", "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "44100", "-movflags", "+faststart", "-shortest", tmp], check=True)
    os.replace(tmp, out_mp4)
    print("done", out_mp4, round(total, 1), "s")


if __name__ == "__main__":
    main(*sys.argv[1:5])
