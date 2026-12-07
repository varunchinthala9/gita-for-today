"""Synthesize a chanted shloka: Indic-TTS Hindi voice reading the Devanagari pādas, with an imposed
anuṣṭubh-style chant melody (rise on odd pādas, settle on even pādas), slower pace, lengthened pāda endings,
and a reverb tail. Output: chant.wav + chant.json (pāda start times).
Usage: python chant.py content.json out_dir [male|female]
"""
import sys, os, json, math
import numpy as np
import soundfile as sf
import torch
from TTS.utils.synthesizer import Synthesizer

MODELS = os.environ.get("INDIC_TTS_MODELS", "/home/claude/models")
PACE = 1.45          # >1 = slower
END_HOLD = 2.6       # lengthening of the last syllable of each pāda


def smooth_curve(points, n):
    xs = np.linspace(0, 1, n)
    px, py = zip(*points)
    y = np.interp(xs, px, py)
    k = max(1, n // 8)
    if n > 3:
        y = np.convolve(np.pad(y, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), mode="valid")[:n]
    return y


# pitch contours in the model's normalised pitch units (natural speech here sits around -1.0 .. 0.0)
ODD = [(0, -0.80), (0.18, -0.45), (0.35, -0.20), (0.75, -0.15), (0.9, -0.02), (1, -0.10)]
EVEN = [(0, -0.25), (0.35, -0.22), (0.6, -0.40), (0.82, -0.70), (1, -0.92)]


def reverb(x, sr, decay=1.6, mix=0.22):
    n = int(decay * sr)
    rng = np.random.default_rng(1)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / (sr * decay / 6.5))
    ir[: int(0.012 * sr)] = 0
    ir /= np.sqrt(np.sum(ir ** 2))
    wet = np.convolve(x, ir)[: len(x) + n]
    wet = np.pad(wet, (0, len(x) + n - len(wet)))
    dry = np.pad(x, (0, n))
    return dry * (1 - mix) + wet * mix * 0.6


def main(cpath, out_dir, voice="male"):
    c = json.load(open(cpath, encoding="utf-8"))
    padas = c["chant_padas"]
    b = f"{MODELS}/hi/hi"
    syn = Synthesizer(tts_checkpoint=f"{b}/fastpitch/best_model.pth", tts_config_path=f"{b}/fastpitch/config.json",
                      vocoder_checkpoint=f"{b}/hifigan/best_model.pth", vocoder_config=f"{b}/hifigan/config.json",
                      use_cuda=False)
    m = syn.tts_model
    sr = syn.output_sample_rate
    m.length_scale = PACE
    state = {"contour": ODD}
    p_orig, d_orig = m.pitch_predictor.forward, m.duration_predictor.forward

    def pitch_fn(*a, **k):
        o = p_orig(*a, **k)
        T = o.shape[-1]
        cur = torch.tensor(smooth_curve(state["contour"], T), dtype=o.dtype).view(1, 1, T)
        return 0.25 * o + 0.75 * cur  # keep a little natural micro-variation

    def dur_fn(*a, **k):
        o = d_orig(*a, **k)  # log(1+frames)
        T = o.shape[-1]
        f = torch.ones(T)
        f[max(T - 2, 0):] = END_HOLD
        f[max(T - 4, 0):max(T - 2, 0)] = 1.3
        return torch.log(f.view(1, 1, T) * (torch.exp(o) - 1) + 1)

    m.pitch_predictor.forward, m.duration_predictor.forward = pitch_fn, dur_fn
    pieces, starts, t = [], [], 0.45
    gaps = [0.28, 0.75, 0.28, 0.0]
    for i, p in enumerate(padas):
        state["contour"] = ODD if i % 2 == 0 else EVEN
        w = np.asarray(syn.tts(p, speaker_name=voice), dtype=np.float32)
        idx = np.where(np.abs(w) > 0.01)[0]
        w = w[max(idx[0] - int(.02 * sr), 0): idx[-1] + int(.1 * sr)]
        starts.append(t)
        pieces.append(np.zeros(int((t - sum(len(x) for x in pieces) / sr) * sr)))
        pieces.append(w)
        t += len(w) / sr + gaps[i]
    x = np.concatenate(pieces)
    x = reverb(x, sr)
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.9
    os.makedirs(out_dir, exist_ok=True)
    sf.write(f"{out_dir}/chant.wav", x, sr)
    json.dump({"wav": f"{out_dir}/chant.wav", "dur": len(x) / sr, "pada_starts": starts, "voice": voice},
              open(f"{out_dir}/chant.json", "w"), indent=1)
    print("chant", voice, round(len(x) / sr, 1), [round(s, 2) for s in starts])


if __name__ == "__main__":
    main(*sys.argv[1:4])
