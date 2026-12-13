"""Background music for the reels: several generated styles (no licensing), all tuned to the reciter's Sa.
Consecutive videos never share a style (rotation by queue position). During the recited shloka every style
thins out to a soft drone so the Sanskrit stays clear.

    from music import generate, pick_style
    m = generate(pick_style("BG-3-8"), total_s, sa_hz, shloka_spans, seed="BG-3-8")

Preview all styles:  python music.py preview_dir
"""
import os, sys, json, zlib
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
STYLES = ["bansuri", "sitar_tabla", "santoor_pad", "lofi_keys", "temple_bells"]
RAGAS = {  # semitones from Sa, over two octaves the melody walks these
    "bhupali": [0, 2, 4, 7, 9],
    "yaman": [0, 2, 4, 6, 7, 9, 11],
    "durga": [0, 2, 5, 7, 9],
    "bilawal": [0, 2, 4, 5, 7, 9, 11],
}


def pick_style(vid, repo=None):
    """Style for a video: its position in the posting queue picks the next style in the rotation."""
    repo = repo or os.environ.get("REPO", "")
    q = os.path.join(repo, "poster", "queue.json") if repo else ""
    ids = [p["id"] for p in json.load(open(q, encoding="utf-8"))["posts"]] if q and os.path.exists(q) else []
    if vid in ids:
        idx = ids.index(vid)
    elif ids:  # new reels not queued yet: continue the rotation in order of their content files
        import glob, re
        key = lambda i: tuple(int(x) for x in re.findall(r"\d+", i))
        here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content")
        pend = sorted({os.path.basename(f).split(".")[0] for f in glob.glob(f"{here}/BG-*.v4.json")} - set(ids) | {vid}, key=key)
        idx = len(ids) + pend.index(vid)
    else:
        idx = zlib.crc32(vid.encode()) % len(STYLES)
    return STYLES[idx % len(STYLES)]


# ------------------------------------------------------------------ building blocks
def lp(x, f, order=2):
    return sosfilt(butter(order, f, btype="low", fs=SR, output="sos"), x)


def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype="band", fs=SR, output="sos"), x)


def reverb(x, secs=2.4, wet=0.3, seed=0):
    n = int(secs * SR)
    rng = np.random.default_rng(seed)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / (SR * secs / 6.5))
    ir = lp(ir, 5000); ir /= np.sqrt(np.sum(ir ** 2))
    y = fftconvolve(x, ir)[: len(x)]
    return (1 - wet) * x + wet * y * (np.max(np.abs(x)) / (np.max(np.abs(y)) + 1e-9))


def place(buf, x, t, gain=1.0):
    a = int(t * SR)
    if a >= len(buf) or a + len(x) <= 0:
        return
    s = max(0, -a); x = x[s:]; a = max(a, 0)
    m = min(len(x), len(buf) - a)
    buf[a:a + m] += gain * x[:m]


def hz(sa, semis):
    return sa * 2 ** (semis / 12)


def tanpura_note(freq, dur):
    t = np.arange(int(dur * SR)) / SR
    out = np.zeros_like(t)
    for n in range(1, 24):
        if freq * n > 9000:
            break
        bloom = (t / (0.25 + 0.06 * n)) * np.exp(1 - t / (0.25 + 0.06 * n)) if n > 3 else 1.0
        out += (1 / n ** 0.9) * bloom * np.exp(-t / (2.6 / (1 + 0.08 * n))) * np.sin(
            2 * np.pi * freq * n * t * (1 + 0.0007 * np.sin(2 * np.pi * 0.4 * t)) + n)
    return out * np.minimum(t / 0.01, 1)


def drone(total, sa, pa=True):
    """Tanpura cycle Pa(low) Sa' Sa' Sa plus a soft sustained bed."""
    n = int(total * SR) + 1
    m = np.zeros(n)
    cyc = [sa * (0.75 if pa else 0.6674), sa * 2, sa * 2, sa]
    notes, tt, i = {}, 0.0, 0
    while tt < total:
        f = cyc[i % 4]
        place(m, notes.setdefault(f, tanpura_note(f, 4.5)), tt)
        i += 1; tt += 1.0 if i % 4 else 1.25
    m /= np.max(np.abs(m)) + 1e-9
    tl = np.arange(n) / SR
    m += 0.3 * sum(w * np.sin(2 * np.pi * f * tl) for f, w in [(sa / 2, .5), (sa, .3), (sa * 1.5, .2)])
    return m / (np.max(np.abs(m)) + 1e-9)


def melody_line(rng, scale, beats, start_deg=7, rest_p=0.18):
    """Phrase-shaped random walk on the raga: list of (degree, length_in_beats) with None for rests."""
    out, deg, used = [], start_deg, 0.0
    while used < beats:
        if rng.random() < rest_p and out and out[-1][0] is not None:
            ln = rng.choice([1, 2]); out.append((None, ln)); used += ln; continue
        deg = int(np.clip(deg + rng.choice([-2, -1, -1, 0, 1, 1, 2]), 0, 2 * len(scale) - 1))
        ln = rng.choice([0.5, 1, 1, 1.5, 2, 3], p=[.15, .3, .2, .1, .15, .1])
        out.append((deg, ln)); used += ln
    return out


def deg_semis(scale, d):
    return scale[d % len(scale)] + 12 * (d // len(scale))


def flute_line(line, sa, beat, t0, n_total):
    """Bansuri: continuous pitch with meend glides, delayed vibrato, breath noise."""
    scale = line[0]
    notes = line[1]
    n = n_total
    f = np.zeros(n); amp = np.zeros(n)
    t = t0
    prev = None
    for d, ln in notes:
        a, b = int(t * SR), int((t + ln * beat) * SR)
        if a >= n:
            break
        b = min(b, n)
        if d is None:
            prev = None
        else:
            fr = hz(sa * 2, deg_semis(scale, d))
            f[a:b] = fr
            seg = b - a
            env = np.minimum(np.arange(seg) / (0.09 * SR), 1) * np.minimum((seg - np.arange(seg)) / (0.12 * SR), 1)
            amp[a:b] = env
            if prev is not None:  # glide from previous note
                g = min(int(0.09 * SR), seg)
                f[a:a + g] = np.linspace(prev, fr, g)
            prev = fr
        t += ln * beat
    # fill gaps in f so the phase never jumps
    idx = np.nonzero(f)[0]
    if len(idx) == 0:
        return np.zeros(n)
    f = np.interp(np.arange(n), idx, f[idx])
    tl = np.arange(n) / SR
    vib_depth = 0.006 * lp(np.clip(amp, 0, 1), 1.5)  # vibrato grows as a note is held
    f = f * (1 + vib_depth * np.sin(2 * np.pi * 5.2 * tl))
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) + 0.22 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    breath = bp(np.random.default_rng(3).standard_normal(n), 900, 4000) * 0.06
    amp = lp(amp, 18)
    return (tone + breath) * amp


def ks(freq, dur, decay=0.996, bright=0.5, seed=0, buzz=0.0):
    """Karplus-Strong plucked string (sitar with buzz, santoor bright and short)."""
    n = int(dur * SR); p = max(2, int(SR / freq))
    rng = np.random.default_rng(seed)
    buf = rng.uniform(-1, 1, p)
    buf = lp(buf, 1500 + 6000 * bright, 1) if p > 12 else buf
    out = np.empty(n)
    for i in range(n):  # short loops only (a few seconds per note), cheap enough
        out[i] = buf[i % p]
        buf[i % p] = decay * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    if buzz:
        out = np.tanh(out * (1 + buzz * 4)) + buzz * 0.3 * bp(out, 2000, 6000)
    return out * np.minimum(np.arange(n) / (0.002 * SR), 1)


_KS_CACHE = {}


def ks_c(freq, dur, **kw):
    k = (round(freq, 2), dur, tuple(sorted(kw.items())))
    if k not in _KS_CACHE:
        _KS_CACHE[k] = ks(freq, dur, **kw)
    return _KS_CACHE[k]


def tabla(kind, sa):
    n = int(0.6 * SR); t = np.arange(n) / SR
    click = bp(np.random.default_rng(7).standard_normal(n), 2000, 7000) * np.exp(-t / 0.004)
    na = (np.sin(2 * np.pi * sa * 2 * t) + 0.4 * np.sin(2 * np.pi * sa * 2 * 2.76 * t)) * np.exp(-t / 0.16)
    ge = np.sin(2 * np.pi * np.cumsum(70 + 40 * np.exp(-t / 0.08)) / SR) * np.exp(-t / 0.35)
    ti = np.sin(2 * np.pi * sa * 3 * t) * np.exp(-t / 0.05)
    return {"na": na + 0.5 * click, "ge": ge + 0.2 * click, "dha": na + ge + 0.5 * click,
            "ti": ti + 0.6 * click, "ka": 0.8 * click}[kind]


def kick():
    n = int(0.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(50 + 70 * np.exp(-t / 0.04)) / SR) * np.exp(-t / 0.12)


def snare():
    n = int(0.25 * SR); t = np.arange(n) / SR
    return (bp(np.random.default_rng(4).standard_normal(n), 1500, 7000) * np.exp(-t / 0.06) * 0.6
            + np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.05) * 0.5)


def hat():
    n = int(0.06 * SR)
    x = sosfilt(butter(2, 7000, btype="high", fs=SR, output="sos"), np.random.default_rng(2).standard_normal(n))
    return x * np.exp(-np.arange(n) / (0.015 * SR)) * 0.35


def epiano(freq, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    idx = 1.6 * np.exp(-t / 0.4)
    x = np.sin(2 * np.pi * freq * t + idx * np.sin(2 * np.pi * freq * t)) * np.exp(-t / 1.6)
    x += 0.15 * np.sin(2 * np.pi * freq * 4 * t) * np.exp(-t / 0.08)
    return x * np.minimum(t / 0.003, 1) * np.minimum((n - np.arange(n)) / (0.05 * SR), 1)


def pad(freqs, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.11):
            ph = 2 * np.pi * f * 2 ** (det / 12) * t
            x += sum(np.sin(k * ph) / k for k in range(1, 7))
    x = lp(x, 1400)
    env = np.minimum(t / 1.2, 1) * np.minimum((n - np.arange(n)) / (1.2 * SR), 1)
    return x * env


def bell(f0, dur=4.0):
    t = np.arange(int(dur * SR)) / SR
    parts = [(1, 1, 3.0), (2.0, .5, 2.2), (2.76, .35, 1.6), (5.4, .2, .9), (8.93, .1, .5)]
    return sum(a * np.exp(-t / d) * np.sin(2 * np.pi * f0 * r * t) for r, a, d in parts) * np.minimum(t / 0.004, 1)


def in_spans(t, spans, pad_s=0.3):
    return any(a - pad_s <= t < b + pad_s for a, b in spans)


# ------------------------------------------------------------------ styles
def s_bansuri(total, sa, spans, rng):
    n = int(total * SR) + 1
    scale = RAGAS[rng.choice(["bhupali", "yaman"])]
    beat = 60 / 72
    fl = flute_line((scale, melody_line(rng, scale, total / beat + 4, start_deg=len(scale))), sa, beat, 0.4, n)
    fl = reverb(fl, 2.8, 0.38, 1)
    perc = np.zeros(n)
    for j in range(int(total / beat) + 1):
        tb = j * beat
        if not in_spans(tb, spans):
            place(perc, tabla("ge" if j % 4 == 0 else "na" if j % 2 else "ka", sa), tb, 0.35 if j % 4 == 0 else 0.18)
    return 0.55 * fl, 0.5 * perc


def s_sitar_tabla(total, sa, spans, rng):
    n = int(total * SR) + 1
    scale = RAGAS[rng.choice(["yaman", "bilawal", "durga"])]
    beat = 60 / 88
    mel = np.zeros(n)
    t, d = 0.5, len(scale)
    while t < total:
        for deg, ln in melody_line(rng, scale, 8, start_deg=d, rest_p=0.1):
            if deg is not None and t < total:
                x = ks_c(hz(sa, deg_semis(scale, deg)), 1.4, decay=0.9975, bright=0.7, seed=deg, buzz=0.35)
                place(mel, x, t, 0.5)
                if ln >= 1 and rng.random() < 0.35:  # quick ornament (krintan)
                    place(mel, ks_c(hz(sa, deg_semis(scale, deg + 1)), 0.5, decay=0.995, bright=0.7, seed=99, buzz=0.3),
                          t + beat * 0.25, 0.3)
                d = deg
            t += ln * beat * 0.5
    mel = reverb(mel, 1.8, 0.25, 2)
    perc = np.zeros(n)
    theka = ["dha", "ge", "na", "ti", "na", "ka", "dha", "na"]  # keherwa
    for j in range(int(total / (beat / 2)) + 1):
        tb = j * beat / 2
        if not in_spans(tb, spans):
            place(perc, tabla(theka[j % 8], sa), tb, 0.45 if j % 8 == 0 else 0.3)
    return 0.6 * mel, 0.55 * reverb(perc, 0.8, 0.15, 3)


def s_santoor_pad(total, sa, spans, rng):
    n = int(total * SR) + 1
    scale = RAGAS["bhupali"]
    beat = 60 / 76
    chords = [[0, 7, 16], [9, 16, 21], [4, 11, 19], [7, 14, 19]]  # Sa, Dha, Ga, Pa colours
    pd = np.zeros(n)
    t, ci = 0.0, 0
    while t < total:
        dur = 4 * beat * 2
        place(pd, pad([hz(sa / 2, s) for s in chords[ci % 4]], dur + 1.2), t, 1.0)
        t += dur; ci += 1
    pd /= np.max(np.abs(pd)) + 1e-9
    mel = np.zeros(n)
    pattern = [0, 2, 4, 2, 3, 4, 5, 4]
    for j in range(int(total / (beat / 2)) + 1):
        tb = j * beat / 2
        if in_spans(tb, spans) or rng.random() < 0.12:
            continue
        deg = pattern[j % 8] + 5 * ((j // 32) % 2) + (2 if (j // 8) % 4 == 2 else 0)
        f = hz(sa * 2, deg_semis(scale, deg))
        x = ks_c(f, 1.2, decay=0.993, bright=0.95, seed=deg)
        place(mel, x, tb, 0.35); place(mel, x, tb + 0.045, 0.2)  # double hammer
    mel = reverb(mel, 2.6, 0.4, 4)
    return 0.35 * pd + 0.5 * mel, None


def s_lofi_keys(total, sa, spans, rng):
    n = int(total * SR) + 1
    beat = 60 / 80
    prog = [[0, 4, 7, 11], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17]]  # Imaj7 vi7 IVmaj7 V7
    keys = np.zeros(n)
    t, ci = 0.0, 0
    while t < total:
        for s in prog[ci % 4]:
            place(keys, epiano(hz(sa, s), 4 * beat + 0.4), t + rng.uniform(0, 0.03), 0.3)
        place(keys, epiano(hz(sa / 2, prog[ci % 4][0]), 4 * beat), t, 0.35)
        t += 4 * beat; ci += 1
    keys = reverb(lp(keys, 3500), 1.6, 0.3, 5)
    perc = np.zeros(n)
    for j in range(int(total / (beat / 2)) + 1):
        tb = j * beat / 2 + (0.025 if j % 2 else 0)  # swing
        if in_spans(tb, spans):
            continue
        if j % 8 in (0, 5):
            place(perc, kick(), tb, 0.7)
        if j % 8 in (2, 6):
            place(perc, snare(), tb, 0.35)
        place(perc, hat(), tb, 0.5)
    crackle = (np.random.default_rng(9).random(n) > 0.9996) * np.random.default_rng(10).uniform(-0.3, 0.3, n)
    return 0.6 * keys + 0.05 * lp(crackle, 4000), 0.45 * lp(perc, 6000)


def s_temple_bells(total, sa, spans, rng):
    n = int(total * SR) + 1
    pd = np.zeros(n)
    t = 0.0
    while t < total:
        place(pd, pad([hz(sa / 2, 0), hz(sa / 2, 7), hz(sa, 0)], 9.0), t, 1.0)
        t += 7.5
    pd /= np.max(np.abs(pd)) + 1e-9
    bl = np.zeros(n)
    scale = RAGAS["durga"]
    t = 1.0
    while t < total:
        if not in_spans(t, spans):
            deg = rng.integers(0, 10)
            place(bl, bell(hz(sa * 4, deg_semis(scale, deg))), t, 0.25)
        t += rng.choice([1.5, 2.25, 3.0])
    bl = reverb(bl, 3.2, 0.45, 6)
    perc = np.zeros(n)
    beat = 60 / 64
    for j in range(int(total / beat) + 1):
        tb = j * beat
        if not in_spans(tb, spans) and j % 2 == 0:
            place(perc, tabla("ge", sa) + 0.4 * tabla("ka", sa), tb, 0.4 if j % 4 == 0 else 0.22)
    return 0.4 * pd + 0.6 * bl, 0.5 * reverb(perc, 1.2, 0.3, 7)


FUNCS = {"bansuri": s_bansuri, "sitar_tabla": s_sitar_tabla, "santoor_pad": s_santoor_pad,
         "lofi_keys": s_lofi_keys, "temple_bells": s_temple_bells}


def generate(style, total, sa, spans=(), seed="x"):
    """Mono music bed at SR. spans: [(t0, t1)] where the shloka is recited -> only a soft drone there."""
    rng = np.random.default_rng(zlib.crc32(f"{seed}:{style}".encode()))
    n = int(total * SR) + 1
    main, perc = FUNCS[style](total, sa, list(spans), rng)
    main = main[:n] if len(main) >= n else np.pad(main, (0, n - len(main)))
    if perc is not None:
        main = main + perc[:n]
    main /= np.max(np.abs(main)) + 1e-9
    dr = drone(total, sa)[:n]
    # melody/percussion fade out around the recitation, a tanpura holds the space
    keep = np.ones(n)
    for a, b in spans:
        keep[int(max(a - 0.4, 0) * SR): int(min(b + 0.2, total) * SR)] = 0
    w = int(0.6 * SR)
    keep = np.convolve(keep, np.ones(w) / w, mode="same")
    bed = 0.28 if style in ("lofi_keys", "santoor_pad") else 0.45  # how much drone under the music itself
    m = main * keep + dr * (bed * keep + 0.9 * (1 - keep))
    return m / (np.max(np.abs(m)) + 1e-9)


if __name__ == "__main__":
    import soundfile as sf
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    sa = float(sys.argv[2]) if len(sys.argv) > 2 else 138.6
    for s in STYLES:
        m = generate(s, 30.0, sa, [(12.0, 22.0)], seed="preview")
        sf.write(f"{out}/{s}.wav", (m * 0.8).astype(np.float32), SR)
        print("wrote", s)
