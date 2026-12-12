# Video pipeline (Gita for Today)

Everything needed to make the reels: scripts, artwork, fonts and the per-shloka content files.

- `content/<id>.v4.json`: one script per shloka (Sanskrit, English translation, scene per line, voiceover lines)
- `pipeline/kit.py`, `pipeline/art_v4.py`, `art_v5.py`, `art_v6.py`: characters and the animated scenes (original vector art); `art_v6` adds 32 scenes + 4 panel themes (renders only its new shots unless `ART_ALL=1`)
- `pipeline/tts_edge.py`: voiceover (Microsoft neural voice "Andrew", one continuous take, word timings)
- `pipeline/layers2.py`: captions and Sanskrit/English text layers
- `pipeline/compose3.py`: animation, camera, transitions, music and sound
- `pipeline/make_video.sh <id>`: builds `out/<id>_en.mp4`
- `instagram/`: profile picture and captions

```
bash setup.sh
ART=art_v5 python pipeline/render_layers3.py build/shots5   # render the artwork layers (once, or after art changes)
pipeline/make_video.sh BG-6-5
ART=art_v6 python pipeline/render_layers3.py build/shots6   # newer scenes
mkdir -p out; SHOTS3_DIR=build/shots6 pipeline/make_video.sh BG-3-8
```
Then copy the video to `../videos/` and add an entry to `../poster/queue.json`.
Older experiments (v1–v3: chanting, Telugu/Hindi voices) are kept in `pipeline/` for reference.
