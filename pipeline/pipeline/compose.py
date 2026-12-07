"""Compose one reel: backgrounds (Ken Burns) + text layers + voiceover + generated tanpura music.
Usage: python compose.py content.json lang style work_dir out_mp4
  work_dir must contain voice/timing.json and layers/*.png (from tts.py and layers.py)
  style: name of a folder of background PNGs (hook, shloka, kurukshetra, interview, lotus, takeaway)
"""
import sys, os, json, subprocess, math
import numpy as np
import soundfile as sf
from scipy.signal import resample_poly
from PIL import Image, ImageEnhance

W, H, FPS = 1080, 1920, 30
SR = 44100
BG_SCALE = 1.2
GAP = 0.35


# ---------------------------------------------------------------- timeline
def build_timeline(c, lang, timing, chant=None):
    L = c["lang"][lang]
    tl = []
    for sc in c["scenes"]:
        items = timing["scenes"].get(sc, [])
        s = {"name": sc, "voice": [], "layers": []}
        if sc == "hook":
            t = 0.5
            for i, it in enumerate(items):
                s["voice"].append((t, it["wav"]))
                if i == len(items) - 1:
                    s["layers"].append(("hook_label", t - 0.1, None))
                t += it["dur"] + GAP
            s["layers"].insert(0, ("hook_text", 0.25, None))
            s["dur"], s["bg"], s["zoom"] = t + 0.5, ("hook", 0), (1.0, 1.08)
        elif sc == "shloka":
            if chant:
                c0 = 1.0
                ps = chant["pada_starts"]
                sung_end = c0 + chant["dur"] - 1.4
                s["chant"] = (c0, chant["wav"])
                s["layers"] = [("sk_title", .3, None), ("sk_0", c0 + ps[0] - .25, None), ("sk_1", c0 + ps[2] - .25, None),
                               ("sk_div", sung_end, None), ("sk_tr", sung_end + .2, None), ("sk_en", sung_end + 1.4, None)]
                s["dur"] = sung_end + 6.2
            else:
                s["layers"] = [("sk_title", .3, None), ("sk_0", .8, None), ("sk_1", 2.4, None), ("sk_div", 3.8, None),
                               ("sk_tr", 4.0, None), ("sk_en", 6.0, None)]
                s["dur"] = 12.5
            s["bg"], s["zoom"] = ("shloka", 0), (1.0, 1.04)
        elif sc in ("takeaway",):
            t = 1.0
            for it in items:
                s["voice"].append((t, it["wav"]))
                t += it["dur"] + GAP
            s["layers"] = [("tk_label", .2, None), ("tk_text", .5, None), ("tk_ref", 1.0, None)]
            s["dur"], s["bg"], s["zoom"] = t + 1.4, ("takeaway", 0), (1.0, 1.03)
        elif sc == "end":
            s["layers"] = [("end_text", .2, None), ("end_sub", .6, None), ("end_ref", .9, None)]
            s["dur"], s["bg"], s["zoom"] = 3.8, ("takeaway", 0), (1.04, 1.0)
        else:  # illustrated story scenes with captions
            t = 0.45
            if L.get("scene_labels", {}).get(sc):
                s["layers"].append((f"lab_{sc}", .15, None))
            for i, it in enumerate(items):
                s["voice"].append((t, it["wav"]))
                end = t + it["dur"] + (GAP if i < len(items) - 1 else 0.45)
                s["layers"].append((f"cap_{sc}_{i}", t - 0.08, end, "cap"))
                t = t + it["dur"] + GAP
            zooms = {"kurukshetra": (1.08, 1.0), "interview": (1.0, 1.07), "lotus": (1.0, 1.06)}
            s["dur"], s["bg"], s["zoom"] = t + 0.35, (sc, 0), zooms.get(sc, (1.0, 1.05))
        tl.append(s)
    return tl


# ---------------------------------------------------------------- video
def load_bg(path):
    im = Image.open(path).convert("RGBA")
    tw, th = int(W * BG_SCALE), int(H * BG_SCALE)
    r = max(tw / im.width, th / im.height)
    im = im.resize((math.ceil(im.width * r), math.ceil(im.height * r)), Image.LANCZOS)
    x, y = (im.width - tw) // 2, (im.height - th) // 2
    return im.crop((x, y, x + tw, y + th))


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


class Layer:
    def __init__(self, path):
        im = Image.open(path).convert("RGBA")
        bb = im.getbbox() or (0, 0, 1, 1)
        self.im, self.x, self.y = im.crop(bb), bb[0], bb[1]
        self.cache = {}

    def faded(self, k):
        q = round(k * 20) / 20
        if q >= 1:
            return self.im
        if q not in self.cache:
            r, g, b, a = self.im.split()
            a = a.point(lambda v: int(v * q))
            self.cache[q] = Image.merge("RGBA", (r, g, b, a))
        return self.cache[q]


def render_scene(s, bg_dir, layer_dir, out, first, last):
    bg = load_bg(os.path.join(bg_dir, f"{s['bg'][0]}.png"))
    if s["bg"][1]:
        bg = Image.blend(bg, Image.new("RGBA", bg.size, (8, 6, 20, 255)), s["bg"][1])
    layers = []
    for spec in s["layers"]:
        lid, t0, t1 = spec[:3]
        kind = spec[3] if len(spec) > 3 else "rise"
        layers.append((Layer(os.path.join(layer_dir, f"{lid}.png")), t0, t1, kind))
    n = int(round(s["dur"] * FPS))
    z0, z1 = s["zoom"]
    tmp = out[:-4] + ".part.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                           "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    sw, sh = bg.size
    for f in range(n):
        t = f / FPS
        z = z0 + (z1 - z0) * ease(t / s["dur"])
        k = BG_SCALE / z  # source px per output px
        cx, cy = sw / 2, sh / 2
        a, b0 = k, cx - k * W / 2
        e, f0 = k, cy - k * H / 2
        frame = bg.transform((W, H), Image.AFFINE, (a, 0, b0, 0, e, f0), resample=Image.BILINEAR)
        for lay, t0, t1, kind in layers:
            if t < t0 or (t1 is not None and t > t1):
                continue
            fin = 0.22 if kind == "cap" else 0.6
            k_in = ease((t - t0) / fin)
            k_out = ease((t1 - t) / 0.2) if t1 is not None else 1.0
            kk = min(k_in, k_out)
            if kk <= 0.01:
                continue
            dy = int((1 - k_in) * (18 if kind == "cap" else 34))
            frame.alpha_composite(lay.faded(kk), (lay.x, lay.y + dy))
        # dip to dark at scene edges
        fade_in = 0.45 if first else 0.22
        fade_out = 0.7 if last else 0.22
        dk = min(ease(t / fade_in), ease((s["dur"] - t) / fade_out))
        rgb = frame.convert("RGB")
        if dk < 0.999:
            rgb = ImageEnhance.Brightness(rgb).enhance(dk)
        ff.stdin.write(rgb.tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit(f"ffmpeg failed on {out}")
    os.replace(tmp, out)


# ---------------------------------------------------------------- audio
def tanpura_note(freq, dur, sr=SR):
    t = np.arange(int(dur * sr)) / sr
    out = np.zeros_like(t)
    for n in range(1, 24):
        f = freq * n
        if f > 9000:
            break
        amp = 1.0 / n ** 0.9
        bloom = (t / (0.25 + 0.06 * n)) * np.exp(1 - t / (0.25 + 0.06 * n)) if n > 3 else 1.0  # jawari shimmer
        decay = np.exp(-t / (2.6 / (1 + 0.08 * n)))
        out += amp * bloom * decay * np.sin(2 * np.pi * f * t * (1 + 0.0007 * np.sin(2 * np.pi * 0.4 * t)) + n)
    att = np.minimum(t / 0.01, 1)
    return out * att


def bell(dur=5.0, f0=523.25, sr=SR):
    t = np.arange(int(dur * sr)) / sr
    parts = [(1, 1, 3.0), (2.0, .5, 2.2), (2.76, .35, 1.6), (5.4, .2, .9), (8.93, .1, .5)]
    return sum(a * np.exp(-t / d) * np.sin(2 * np.pi * f0 * r * t) for r, a, d in parts) * np.minimum(t / 0.004, 1)


def music(total, scene_starts, sr=SR, sa=138.59):
    n = int(total * sr) + sr
    m = np.zeros(n)
    cycle = [sa * 1.5 / 2, sa * 2, sa * 2, sa]  # Pa(low) Sa' Sa' Sa
    step = 1.05
    i, t = 0, 0.0
    notes = {}
    while t < total + 1:
        fq = cycle[i % 4]
        if fq not in notes:
            notes[fq] = tanpura_note(fq, 4.5)
        nt = notes[fq]
        a = int(t * sr)
        seg = nt[: max(0, min(len(nt), n - a))]
        m[a:a + len(seg)] += seg * (0.9 if i % 4 else 1.0)
        i += 1
        t += step if i % 4 else step * 1.25
    # soft pad
    tt = np.arange(n) / sr
    pad = sum(w * np.sin(2 * np.pi * f * tt) for f, w in [(sa / 2, .5), (sa, .35), (sa * 1.5, .22), (sa * 2, .12)])
    pad *= 0.25 * (0.75 + 0.25 * np.sin(2 * np.pi * 0.07 * tt))
    m = m / (np.max(np.abs(m)) + 1e-9) * 0.8 + pad * 0.5
    b = bell()
    for st in scene_starts[1:]:
        a = int(st * sr)
        seg = b[: max(0, min(len(b), n - a))]
        m[a:a + len(seg)] += 0.35 * seg
    return m[: int(total * sr)]


def load_sr(wav):
    x, sr0 = sf.read(wav)
    if x.ndim > 1:
        x = x.mean(1)
    if sr0 != SR:
        g = math.gcd(SR, sr0)
        x = resample_poly(x, SR // g, sr0 // g)
    return x


def build_audio(tl, out_wav, sa=138.59):
    total = sum(s["dur"] for s in tl)
    n = int(total * SR)
    voice = np.zeros(n)
    chant = np.zeros(n)
    starts, t = [], 0.0
    for s in tl:
        starts.append(t)
        if s.get("chant"):
            ct, cw = s["chant"]
            x = load_sr(cw)
            a = int((t + ct) * SR)
            x = x[: max(0, n - a)]
            chant[a:a + len(x)] += x
        for vt, wav in s["voice"]:
            x = load_sr(wav)
            a = int((t + vt) * SR)
            x = x[: max(0, n - a)]
            voice[a:a + len(x)] += x
        t += s["dur"]
    voice = voice / (np.max(np.abs(voice)) + 1e-9) * 0.9
    if np.any(chant):
        chant = chant / (np.max(np.abs(chant)) + 1e-9) * 0.85
    m = music(total, starts, sa=sa)
    m = m / (np.max(np.abs(m)) + 1e-9)
    # duck music under voice
    env = np.abs(voice)
    win = int(0.35 * SR)
    act = np.convolve(env > 0.02, np.ones(win) / win, mode="same")
    act = np.clip(act * 4, 0, 1)
    act = np.convolve(act, np.ones(win) / win, mode="same")
    gain = 0.30 - 0.20 * act  # ~-10 dB when speaking, louder in music-only parts
    cact = np.convolve(np.abs(chant) > 0.02, np.ones(win) / win, mode="same")
    cact = np.convolve(np.clip(cact * 4, 0, 1), np.ones(win) / win, mode="same")
    gain = gain - 0.12 * cact  # drone stays present under the chant
    fade = np.minimum(1, np.minimum(np.arange(n) / (1.0 * SR), (n - np.arange(n)) / (1.5 * SR)))
    mix = voice + chant + m * gain * fade
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.95
    sf.write(out_wav, np.stack([mix, mix], 1).astype(np.float32), SR)
    return total, starts


def chant_tonic(chant):
    """Tune the tanpura to the note the chant settles on (end of pādas 2 and 4)."""
    if "tonic" in chant:
        return chant["tonic"]
    import librosa
    y, sr = librosa.load(chant["wav"], sr=22050)
    f0, _, _ = librosa.pyin(y, fmin=70, fmax=400, sr=sr)
    t = librosa.times_like(f0, sr=sr)
    ps, end = chant["pada_starts"], chant["dur"] - 1.6
    vals = []
    for a, b in [(ps[1], ps[2]), (ps[3], end)]:
        seg = f0[(t >= a + 0.6 * (b - a)) & (t < b)]
        vals += list(seg[~np.isnan(seg)])
    sa = float(np.median(vals)) if vals else 138.59
    while sa < 95:
        sa *= 2
    while sa > 190:
        sa /= 2
    return sa


# ---------------------------------------------------------------- main
def main(cpath, lang, style, work, out_mp4):
    c = json.load(open(cpath, encoding="utf-8"))
    timing = json.load(open(f"{work}/voice/timing.json", encoding="utf-8"))
    chant_json = os.environ.get("CHANT", os.path.join(os.path.dirname(work), "chant_male", "chant.json"))
    chant = json.load(open(chant_json)) if os.path.exists(chant_json) else None
    tl = build_timeline(c, lang, timing, chant)
    sa = chant_tonic(chant) if chant else 138.59
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    bg_dir = os.environ.get("BG_DIR", f"{root}/build/bg_{style}")
    sdir = f"{work}/scenes_{style}"
    os.makedirs(sdir, exist_ok=True)
    only = os.environ.get("ONLY_SCENES")
    files = []
    for i, s in enumerate(tl):
        out = f"{sdir}/{i:02d}_{s['name']}.mp4"
        if not only or s["name"] in only.split(","):
            render_scene(s, bg_dir, f"{work}/layers", out, i == 0, i == len(tl) - 1)
        files.append(out)
        print("scene", s["name"], round(s["dur"], 2), flush=True)
    lst = f"{sdir}/list.txt"
    open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in files))
    vid = f"{sdir}/video.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    wav = f"{work}/mix.wav"
    total, _ = build_audio(tl, wav, sa)
    tmp = out_mp4[:-4] + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
                    "-movflags", "+faststart", "-shortest", tmp], check=True)
    os.replace(tmp, out_mp4)
    print("done", out_mp4, round(total, 1), "s")


if __name__ == "__main__":
    main(*sys.argv[1:6])
