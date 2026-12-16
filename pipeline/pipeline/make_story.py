"""Cut the shloka part of a reel (Sanskrit verse + English meaning) into an Instagram story clip.

Usage: python make_story.py <reel.mp4> <story.mp4> [segments.json]

The shloka part is the reel's shloka panel segment. compose3.py writes <reel>.segs.json with exact segment
times; for older reels without it, the segment is found from the transitions (frame-difference peaks):
it is the longest stretch between two transitions in the first half of the reel.
The clip holds its last frame 1.5 s so the full verse can be read, with short fades in and out.
"""
import json, os, subprocess, sys
import numpy as np

TRANS = 0.38  # transition length in compose3.py


def probe_dur(v):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v],
                                capture_output=True, text=True).stdout)


def from_segments(path):
    segs = json.load(open(path))
    s = next(x for x in segs if x["shot"].startswith("shloka"))
    return s["t0"] + TRANS, s["t0"] + s["dur"] - 0.1  # stop before the next transition's first frame (it would be held)


def detect(v):
    w, h, fps = 36, 64, 10
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-vf", f"fps={fps},scale={w}:{h}", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32)
    d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2, 3))
    peaks = []
    for i in range(1, len(d) - 1):
        if d[i] >= d[i - 1] and d[i] >= d[i + 1] and d[i] > 6:
            if peaks and i - peaks[-1][0] < 6:
                if d[i] > peaks[-1][1]:
                    peaks[-1] = (i, d[i])
            else:
                peaks.append((i, d[i]))
    t = [(i + 1) / fps for i, _ in peaks]
    total = len(f) / fps
    gaps = [(b - a, a, b) for a, b in zip(t, t[1:]) if a < total * 0.45]
    _, a, b = max(gaps)
    return a + 0.25, b - 0.25


def main(reel, out, segs=None):
    segs = segs or reel[:-4] + ".segs.json"
    a, b = from_segments(segs) if os.path.exists(segs) else detect(reel)
    dur, hold = b - a, 1.5
    tmp = out[:-4] + ".part.mp4"
    vf = (f"tpad=stop_mode=clone:stop_duration={hold},fade=t=in:st=0:d=0.3,"
          f"fade=t=out:st={dur + hold - 0.5}:d=0.5,format=yuv420p")
    af = f"apad=pad_dur={hold},afade=t=in:st=0:d=0.3,afade=t=out:st={dur + hold - 1.2}:d=1.2"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.2f}", "-t", f"{dur:.2f}", "-i", reel, "-vf", vf, "-af", af,
                    "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "4M", "-bufsize", "8M",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)
    print(f"story {out}: {a:.1f}-{b:.1f}s of the reel, {dur + hold:.1f}s long")


if __name__ == "__main__":
    main(*sys.argv[1:4])
