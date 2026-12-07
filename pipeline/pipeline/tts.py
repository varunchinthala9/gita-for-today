"""Voiceover: synthesize every sentence of a content file with AI4Bharat Indic-TTS (FastPitch + HiFi-GAN).
Usage: python tts.py content/BG-2-47.json te [male|female] out_dir
Writes one wav per sentence plus timing.json (durations in seconds).
"""
import sys, os, json, re
import numpy as np
import soundfile as sf
from TTS.utils.synthesizer import Synthesizer

MODELS = os.environ.get("INDIC_TTS_MODELS", "/home/claude/models")


def clean(t):
    t = re.sub(r"[—–]", ",", t)  # dashes -> pause
    return t.replace("\n", " ").strip()


def main(content_path, lang, voice, out_dir):
    c = json.load(open(content_path, encoding="utf-8"))
    L = c["lang"][lang]
    voice = voice or L.get("voice", "male")
    b = f"{MODELS}/{lang}/{lang}"
    syn = Synthesizer(tts_checkpoint=f"{b}/fastpitch/best_model.pth", tts_config_path=f"{b}/fastpitch/config.json",
                      vocoder_checkpoint=f"{b}/hifigan/best_model.pth", vocoder_config=f"{b}/hifigan/config.json",
                      use_cuda=False)
    sr = syn.output_sample_rate
    os.makedirs(out_dir, exist_ok=True)
    timing = {"sample_rate": sr, "voice": voice, "scenes": {}}
    for scene, sentences in L["voiceover"].items():
        items = []
        for i, s in enumerate(sentences):
            wav = np.asarray(syn.tts(clean(s), speaker_name=voice), dtype=np.float32)
            # trim leading/trailing near-silence
            idx = np.where(np.abs(wav) > 0.01)[0]
            if len(idx):
                wav = wav[max(idx[0] - int(.03 * sr), 0): idx[-1] + int(.08 * sr)]
            path = f"{out_dir}/{scene}_{i}.wav"
            sf.write(path, wav, sr)
            items.append({"text": s, "wav": path, "dur": len(wav) / sr})
        timing["scenes"][scene] = items
    json.dump(timing, open(f"{out_dir}/timing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok", lang, voice, {k: round(sum(i['dur'] for i in v), 1) for k, v in timing["scenes"].items()})


if __name__ == "__main__":
    main(*sys.argv[1:5])
