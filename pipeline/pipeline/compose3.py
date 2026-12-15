"""v3 composer: fully animated layered shots (sway/bob/rotate/pulse/drift), procedural particles and ripples,
camera pan + handheld drift, push/zoom transitions between shots. Text layers, audio and timing reuse compose2.
Usage: python compose3.py content.v2.json lang work_dir out.mp4   (SHOTS3_DIR env, default build/shots3)
"""
import sys, os, json, math, random, subprocess
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
from compose import ease
from compose2 import build, screen_layers, Img, paste_scaled, ease_back, build_audio

W, H, FPS, S = 1080, 1920, 30, 1.2
TRANS = 0.38
TRANSITIONS = ["push", "zoom", "push_up", "zoom"]


def wave(t, spec):
    amp, period, phase = (list(spec) + [0, 0, 0])[:3]
    return amp * math.sin(2 * math.pi * (t + phase) / period)


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


class Shot:
    def __init__(self, d, meta):
        self.vb = meta["vb"]
        self.cam = meta["cam"]
        vx, vy, vw, vh = self.vb
        self.f = W * S / vw
        self.map = lambda x, y: ((x - vx) * self.f, (y - vy) * self.f)
        self.layers, base = [], None
        for lay in meta["layers"]:
            if "proc" in lay:
                self.layers.append(("proc", lay["proc"], self.init_proc(lay["proc"])))
                continue
            im = Img(f"{d}/{lay['id']}.png")
            if base is None:
                base = Image.open(f"{d}/{lay['id']}.png").convert("RGBA")
                continue
            if not lay["anim"] and not any(k == "proc" or k == "anim" for k, *_ in self.layers):
                base.alpha_composite(im.im, (im.x, im.y))  # merge leading static layers
                continue
            self.layers.append(("anim", lay["anim"], im))
        self.base = base
        self.size = base.size

    # ---------------- procedural layers
    def init_proc(self, p):
        rnd = random.Random(hash(p["type"]) & 0xffff)
        if "region" not in p:
            return {}
        x0, y0, x1, y1 = p["region"]
        (X0, Y0), (X1, Y1) = self.map(x0, y0), self.map(x1, y1)
        pts = [dict(x=rnd.uniform(X0, X1), y=rnd.uniform(Y0, Y1), r=rnd.uniform(2, 6) * S, ph=rnd.uniform(0, 6.28),
                    sp=rnd.uniform(.5, 1.5), a=rnd.uniform(.25, .7)) for _ in range(p["n"])]
        return {"pts": pts, "box": (X0, Y0, X1, Y1)}

    def draw_proc(self, canvas, p, st, t):
        ov = Image.new("RGBA", canvas.size)
        dr = ImageDraw.Draw(ov)
        typ = p["type"]
        if typ == "breath":
            cx, cy = self.map(*p["center"])
            for k in range(3):
                age = (t + k * 1.33) % 4.0
                rr = (80 + age * 110) * self.f
                a = int(120 * max(0, 1 - age / 4.0))
                dr.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(255, 255, 255, a), width=int(5 * S))
            canvas.alpha_composite(ov)
            return
        if typ == "ripples":
            cx, cy = self.map(*p["center"])
            for k in range(5):
                age = (t + k * 1.1) % 5.5
                rx = (60 + age * 120) * self.f
                a = int(150 * max(0, 1 - age / 5.5))
                dr.ellipse((cx - rx, cy - rx * .11, cx + rx, cy + rx * .11), outline=(255, 255, 255, a), width=int(3 * S))
            canvas.alpha_composite(ov)
            return
        X0, Y0, X1, Y1 = st["box"]
        w, h = X1 - X0, Y1 - Y0
        r_, g_, b_ = p["color"]
        for q in st["pts"]:
            if typ == "rain":
                ln = 38 * S * q["sp"]
                y = Y0 + (q["y"] - Y0 + 1500 * q["sp"] * t * S) % h
                x = X0 + (q["x"] - X0 - 0.25 * (y - Y0)) % w
                dr.line((x, y, x - ln * .25, y + ln), fill=(r_, g_, b_, int(140 * q["a"])), width=max(1, int(2 * S)))
                continue
            if typ == "dust":
                x = X0 + (q["x"] - X0 + 12 * q["sp"] * t * S + 20 * math.sin(t * .7 + q["ph"])) % w
                y = Y0 + (q["y"] - Y0 - 18 * q["sp"] * t * S) % h
                a = int(255 * q["a"] * (0.6 + 0.4 * math.sin(t * 1.5 + q["ph"])))
                rr = q["r"]
            elif typ == "sparks":
                life = 4.0 / q["sp"]
                age = (t + q["ph"] * life / 6.28) % life
                x = q["x"] + 25 * math.sin(age * 1.3 + q["ph"]) * S
                y = q["y"] - age * 70 * q["sp"] * S
                y = Y0 + (y - Y0) % h
                a = int(255 * q["a"] * math.sin(math.pi * age / life))
                rr = q["r"] * 1.0
            elif typ == "twinkle":
                x, y = q["x"], q["y"]
                a = int(255 * max(0, math.sin(t * 2.2 * q["sp"] + q["ph"])) ** 2)
                rr = q["r"] * .5
            else:  # fireflies
                x = q["x"] + 60 * math.sin(t * .6 * q["sp"] + q["ph"]) * S
                y = q["y"] + 40 * math.sin(t * .8 * q["sp"] + q["ph"] * 2) * S
                a = int(255 * (0.4 + 0.6 * max(0, math.sin(t * 1.8 + q["ph"]))))
                dr.ellipse((x - rr * 3 if False else x - q["r"] * 3, y - q["r"] * 3, x + q["r"] * 3, y + q["r"] * 3), fill=(r_, g_, b_, a // 6))
                rr = q["r"] * .7
            dr.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(r_, g_, b_, max(0, min(255, a))))
        canvas.alpha_composite(ov)

    # ---------------- animated layer placement (one affine per layer)
    def place(self, canvas, im, an, t):
        alpha, sx, sy, ang, dx, dy = 1.0, 1.0, 1.0, 0.0, 0.0, 0.0
        if "pop" in an:
            if t < an["pop"]:
                return
            k = max(ease_back((t - an["pop"]) / 0.42), 0.02)
            sx *= k; sy *= k; alpha *= min(1, (t - an["pop"]) / .12)
        if "slide" in an:
            st, sdx, sdy = an["slide"]
            if t < st:
                return
            p = ease_out((t - st) / 0.55)
            dx += (1 - p) * sdx * self.f; dy += (1 - p) * sdy * self.f
            alpha *= min(1, (t - st) / .15)
        if "rotate" in an: ang += an["rotate"] * t
        if "sway" in an: ang += wave(t, an["sway"])
        if "pulse" in an:
            k = 1 + wave(t, an["pulse"]); sx *= k; sy *= k
        if "breathe" in an: sy *= 1 + an["breathe"][0] * math.sin(2 * math.pi * t / an["breathe"][1])
        if "bob" in an: dy += wave(t, an["bob"]) * self.f
        if "bobx" in an: dx += wave(t, an["bobx"]) * self.f
        if "drift" in an: dx += an["drift"][0] * t * self.f; dy += an["drift"][1] * t * self.f
        if "alpha" in an:
            mn, per = an["alpha"]
            alpha *= mn + (1 - mn) * (0.5 + 0.5 * math.sin(2 * math.pi * t / per))
        src = im.alpha(alpha) if alpha < 0.999 else im.im
        Y = im.y
        if "wipe" in an:
            ws, wd = an["wipe"]
            frac = min(max((t - ws) / wd, 0), 1)
            if frac <= 0:
                return
            src = src.crop((0, 0, max(1, int(src.width * frac)), src.height))
        if "wipe_up" in an:
            ws, wd = an["wipe_up"]
            frac = min(max((t - ws) / wd, 0), 1)
            if frac <= 0:
                return
            cut = int(src.height * (1 - frac))
            src = src.crop((0, cut, src.width, src.height))
            Y = im.y + cut
        X = im.x
        px, py = self.map(*an["pivot"]) if "pivot" in an else (X + src.width / 2, Y + src.height / 2)
        if abs(ang) < 1e-3 and abs(sx - 1) < 1e-3 and abs(sy - 1) < 1e-3:
            self.paste_clip(canvas, src, int(round(X + dx)), int(round(Y + dy)))
            return
        a, b = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        M = [[a * sx, -b * sy], [b * sx, a * sy]]
        corners = []
        for u, v in [(0, 0), (src.width, 0), (0, src.height), (src.width, src.height)]:
            qx, qy = X + u - px, Y + v - py
            corners.append((px + M[0][0] * qx + M[0][1] * qy + dx, py + M[1][0] * qx + M[1][1] * qy + dy))
        ox, oy = math.floor(min(c[0] for c in corners)), math.floor(min(c[1] for c in corners))
        ow, oh = math.ceil(max(c[0] for c in corners)) - ox + 1, math.ceil(max(c[1] for c in corners)) - oy + 1
        Mi = [[a / sx, b / sx], [-b / sy, a / sy]]
        cu = Mi[0][0] * (ox - dx - px) + Mi[0][1] * (oy - dy - py) + px - X
        cv = Mi[1][0] * (ox - dx - px) + Mi[1][1] * (oy - dy - py) + py - Y
        out = src.transform((ow, oh), Image.AFFINE, (Mi[0][0], Mi[0][1], cu, Mi[1][0], Mi[1][1], cv), resample=Image.BILINEAR)
        self.paste_clip(canvas, out, ox, oy)

    @staticmethod
    def paste_clip(canvas, img, x, y):
        cw, ch = canvas.size
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(cw, x + img.width), min(ch, y + img.height)
        if x1 <= x0 or y1 <= y0:
            return
        if (x0, y0, x1, y1) != (x, y, x + img.width, y + img.height):
            img = img.crop((x0 - x, y0 - y, x1 - x, y1 - y))
        canvas.alpha_composite(img, (x0, y0))

    def frame(self, t, dur):
        canvas = self.base.copy()
        for kind, spec, obj in self.layers:
            if kind == "proc":
                self.draw_proc(canvas, spec, obj, t)
            else:
                self.place(canvas, obj, spec, t)
        z0, z1 = self.cam["zoom"]
        (ax, ay), (bx, by) = self.cam["pan"]
        e = ease(t / dur)
        z = z0 + (z1 - z0) * e
        k = S / z
        sw, sh = self.size
        ox = (ax + (bx - ax) * e + 7 * math.sin(2 * math.pi * t / 3.7)) * k
        oy = (ay + (by - ay) * e + 6 * math.sin(2 * math.pi * t / 4.3 + 1)) * k
        mx, my = max(0, (sw - k * W) / 2), max(0, (sh - k * H) / 2)
        ox, oy = max(-mx, min(mx, ox)), max(-my, min(my, oy))
        cx, cy = sw / 2 + ox, sh / 2 + oy
        return canvas.transform((W, H), Image.AFFINE, (k, 0, cx - k * W / 2, 0, k, cy - k * H / 2), resample=Image.BILINEAR)


def transition(kind, old, new, e):
    if kind in ("push", "push_up"):
        out = Image.new("RGB", (W, H))
        if kind == "push":
            out.paste(old, (int(-W * 0.35 * e), 0)); out.paste(new, (int(W * (1 - e)), 0))
        else:
            out.paste(old, (0, int(-H * 0.3 * e))); out.paste(new, (0, int(H * (1 - e))))
        return out
    # zoom-through: old scales up and fades into the new shot settling in
    def scaled(img, s):
        w, h = int(W * s), int(H * s)
        return img.resize((w, h), Image.BILINEAR).crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H))
    return Image.blend(scaled(new, 1.12 - 0.12 * e), scaled(old, 1 + 0.35 * e), 1 - e)


_FX = {}


def fx():
    if not _FX:
        import numpy as np
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
        va = (np.clip(d - .55, 0, 1) ** 1.6 * 230).astype("uint8")
        vig = np.zeros((H, W, 4), "uint8"); vig[..., 3] = va
        _FX["vig"] = Image.fromarray(vig, "RGBA")
        rng = np.random.default_rng(4)
        _FX["grain"] = []
        for _ in range(3):
            g = np.zeros((H, W, 4), "uint8")
            n = rng.integers(0, 255, (H, W), dtype="uint8")
            g[..., 0] = g[..., 1] = g[..., 2] = n
            g[..., 3] = 9
            _FX["grain"].append(Image.fromarray(g, "RGBA"))
    return _FX


def render_seg(seg, si, shot, layer_dir, man, c, out, prev_last):
    lays = [(Img(f"{layer_dir}/{lid}.png"), a, b, k) for lid, a, b, k in screen_layers(seg, man, c)]
    n = int(round(seg["dur"] * FPS))
    tmp = out[:-4] + ".part.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                           "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    last = None
    for f in range(n):
        t = f / FPS
        frame = shot.frame(t, seg["dur"])
        frame.alpha_composite(fx()["vig"])
        frame.alpha_composite(fx()["grain"][f % 3])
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
            else:
                p = ease((t - a) / 0.5)
                frame.alpha_composite(img.alpha(p), (img.x, img.y + int((1 - p) * 30)))
        rgb = frame.convert("RGB")
        if prev_last is not None and t < TRANS:
            rgb = transition(TRANSITIONS[(si - 1) % len(TRANSITIONS)], prev_last, rgb, ease(t / TRANS))
        ff.stdin.write(rgb.tobytes())
        last = rgb
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg failed")
    os.replace(tmp, out)
    return last


def main(cp, lang, work, out_mp4):
    c = json.load(open(cp, encoding="utf-8"))
    rp = f"{work}/recite/recite.json"  # Sanskrit recitation from recite.py (skipped if absent or NO_RECITE=1)
    if os.path.exists(rp) and not os.environ.get("NO_RECITE"):
        c["_recite"] = json.load(open(rp, encoding="utf-8"))
    timing = json.load(open(f"{work}/voice/timing.json", encoding="utf-8"))
    man = json.load(open(f"{work}/layers/manifest.json", encoding="utf-8"))
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sd = os.environ.get("SHOTS3_DIR", f"{root}/build/shots3")
    meta = json.load(open(f"{sd}/shots3.json"))
    beats, segs, total = build(c, timing, man)
    odir = f"{work}/segs3"
    os.makedirs(odir, exist_ok=True)
    files, prev, cache = [], None, {}
    for si, s in enumerate(segs):
        if s["shot"] not in cache:
            cache[s["shot"]] = Shot(f"{sd}/{s['shot']}", meta[s["shot"]])
        p = f"{odir}/{si:02d}_{s['shot']}.mp4"
        prev = render_seg(s, si, cache[s["shot"]], f"{work}/layers", man, c, p, prev)
        files.append(p)
        print("seg", si, s["shot"], round(s["dur"], 2), flush=True)
    open(f"{odir}/list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in files))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{odir}/list.txt", "-c", "copy",
                    f"{odir}/video.mp4"], check=True)
    build_audio(beats, segs, total, f"{work}/mix.wav", c)
    tmp = out_mp4[:-4] + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{odir}/video.mp4", "-i", f"{work}/mix.wav", "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "44100", "-movflags", "+faststart", "-shortest", tmp], check=True)
    os.replace(tmp, out_mp4)
    # segment times, used by make_story.py to cut the shloka part into a story clip
    json.dump([{"shot": x["shot"], "t0": round(x["t0"], 3), "dur": round(x["dur"], 3)} for x in segs],
              open(out_mp4[:-4] + ".segs.json", "w"))
    print("done", out_mp4, round(total, 1), "s")


if __name__ == "__main__":
    main(*sys.argv[1:5])
