"""Sanskrit recitation of the shloka with Vāgdhenu (Prof. Prathosh, IISc; Apache-2.0 code, open weights).
One wav per half-verse (the lines of content["sanskrit"]), plus recite.json with durations and the chant's tonic (Hz),
which the music generator uses to tune itself to the reciter.

Usage: python recite.py content/BG-3-8.v4.json work/v4/BG-3-8/en/recite
Env:   VAGDHENU_DIR  (clone of github.com/prathoshap/vagdhenu with models/ from scripts/download_weights.py
                      and BigVGAN/ cloned beside it; default ~/vagdhenu)
       RECITE_NFE    (flow steps, default 64 = production quality; 32 is ~2x faster on CPU)
"""
import sys, os, json, time
import numpy as np
import soundfile as sf

VAG = os.environ.get("VAGDHENU_DIR", os.path.expanduser("~/vagdhenu"))
sys.path.insert(0, os.path.join(VAG, "src"))
sys.path.insert(0, os.path.join(VAG, "BigVGAN"))


def tonic_hz(audio, sr):
    """Median pitch of the voiced frames, folded to the reciter's Sa."""
    import librosa
    f0, voiced, _ = librosa.pyin(audio.astype(np.float32), fmin=70, fmax=400, sr=sr, frame_length=2048)
    f0 = f0[voiced & np.isfinite(f0)]
    if len(f0) < 10:
        return None
    # the most frequent pitch class is Sa in pārāyaṇa chant; histogram in cents
    cents = 1200 * np.log2(f0 / 55.0)
    hist, edges = np.histogram(cents % 1200, bins=120, range=(0, 1200))
    hist = np.convolve(np.r_[hist[-2:], hist, hist[:2]], np.ones(5), "valid")
    pc = edges[np.argmax(hist)] + 5
    low = np.percentile(cents, 20)  # put Sa in the reciter's lower register
    octv = np.floor((low - pc) / 1200 + 0.5)
    return float(55.0 * 2 ** ((pc + 1200 * octv) / 1200))


def main(content_path, out_dir):
    import torch
    torch.set_num_threads(os.cpu_count())
    from render_core import Renderer
    c = json.load(open(content_path, encoding="utf-8"))
    from render_core import detect_meter_key
    meter = c.get("meter") or detect_meter_key(" । ".join(c["sanskrit"])) or "anushtubh"  # auto-detect from the full verse
    os.makedirs(out_dir, exist_ok=True)
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    t = time.time()
    r = Renderer(f"{VAG}/models/voice_steer_ema_2026-06-17.pt", f"{VAG}/models/voc_bigvgan_EMA_2026-06-11.pth",
                 f"{VAG}/src/reference_bank/bank.json", device=dev, vocab_file=f"{VAG}/models/vocab.txt",
                 nfe=int(os.environ.get("RECITE_NFE", 64)))
    print(f"recite: model loaded on {dev} in {time.time() - t:.0f}s", flush=True)
    res, allau = {"meter": meter, "lines": []}, []
    for i, line in enumerate(c["sanskrit"]):
        t = time.time()
        sr, au = r.render_one(line, meter=meter, seed=int(c.get("recite_seed", 60)))
        p = os.path.abspath(f"{out_dir}/{i}.wav")
        sf.write(p, au, sr)
        allau.append(au)
        res["lines"].append({"wav": p, "dur": len(au) / sr, "text": line})
        print(f"recite: line {i} {len(au) / sr:.1f}s audio in {time.time() - t:.0f}s", flush=True)
    res["sr"] = sr
    res["tonic_hz"] = tonic_hz(np.concatenate(allau), sr)
    json.dump(res, open(f"{out_dir}/recite.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("recite: ok, tonic", res["tonic_hz"])


if __name__ == "__main__":
    main(*sys.argv[1:3])
