"""Voiceover with Microsoft Edge neural voices (te-IN / hi-IN) + per-word timings for karaoke captions.
Usage: python tts_edge.py content.v2.json te out_dir
"""
import sys, os, json, ssl, asyncio, subprocess
import edge_tts
import edge_tts.communicate as _c

CA = "/root/.ccr/ca-bundle.crt"
if os.path.exists(CA):  # this workspace re-terminates TLS at a proxy
    _c.SSL_CTX = ssl.create_default_context(cafile=CA)


async def speak(text, voice, rate, mp3, tries=5):
    for i in range(tries):
        try:
            return await _speak(text, voice, rate, mp3)
        except Exception as e:  # the service sometimes drops a request; retry
            if i == tries - 1:
                raise
            await asyncio.sleep(3 + 2 * i)


async def _speak(text, voice, rate, mp3):
    com = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    words = []
    with open(mp3, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"w": ch["text"], "t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7})
    return words


def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))


def norm(t):
    import re
    return re.sub(r"[^\w]", "", t.lower())


async def continuous(c, L, out):
    """One take for the whole script (natural flow between lines), then split per beat at the pauses."""
    import soundfile as sf
    keys = [b["key"] for b in c["beats"]]
    full = " ".join(L["lines"][k] for k in keys)
    mp3, wav = f"{out}/full.mp3", f"{out}/full.wav"
    words = await speak(full, L["voice"], L.get("rate", "+0%"), mp3)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ar", "44100", "-ac", "1", wav], check=True)
    audio, sr = sf.read(wav)
    groups, wi = [], 0
    for k in keys:
        need, got, g = len(norm(L["lines"][k])), 0, []
        while wi < len(words) and got < need:
            g.append(words[wi]); got += len(norm(words[wi]["w"])); wi += 1
        groups.append(g)
    cuts = [0.0]
    for a, b in zip(groups[:-1], groups[1:]):
        end_a, start_b = a[-1]["t"] + a[-1]["d"], b[0]["t"]
        cuts.append(end_a + 0.6 * (start_b - end_a))
    cuts.append(len(audio) / sr)
    res = {"voice": L["voice"], "continuous": True, "beats": {}}
    for i, k in enumerate(keys):
        a, b = cuts[i], cuts[i + 1]
        piece = audio[int(a * sr): int(b * sr)]
        p = f"{out}/{k}.wav"
        sf.write(p, piece, sr)
        res["beats"][k] = {"wav": p, "dur": len(piece) / sr, "natural": True, "text": L["lines"][k],
                           "words": [{**w, "t": w["t"] - a} for w in groups[i]]}
    return res


async def main(cpath, lang, out):
    c = json.load(open(cpath, encoding="utf-8"))
    L = c["lang"][lang]
    os.makedirs(out, exist_ok=True)
    if L.get("continuous"):
        res = await continuous(c, L, out)
        json.dump(res, open(f"{out}/timing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("ok", lang, "continuous", round(sum(v["dur"] for v in res["beats"].values()), 1), "s")
        return
    res = {"voice": L["voice"], "beats": {}}
    for b in c["beats"]:
        k = b["key"]
        mp3, wav = f"{out}/{k}.mp3", f"{out}/{k}.wav"
        words = await speak(L["lines"][k], L["voice"], L.get("rate", "+0%"), mp3)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ar", "44100", "-ac", "1", wav], check=True)
        res["beats"][k] = {"wav": wav, "dur": dur(wav), "words": words, "text": L["lines"][k]}
    json.dump(res, open(f"{out}/timing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok", lang, round(sum(v["dur"] for v in res["beats"].values()), 1), "s of speech")


if __name__ == "__main__":
    asyncio.run(main(*sys.argv[1:4]))
