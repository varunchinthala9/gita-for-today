# Video pipeline (Gita for Today)

Everything needed to make the reels: scripts, artwork, fonts and the per-shloka content files.

- `content/<id>.v4.json`: one script per shloka (Sanskrit, English translation, scene per line, voiceover lines)
- `pipeline/kit.py`, `pipeline/art_v4.py`: characters and the 27 animated scenes (original vector art)
- `pipeline/tts_edge.py`: voiceover (Microsoft neural voice "Andrew", one continuous take, word timings)
- `pipeline/layers2.py`: captions and Sanskrit/English text layers
- `pipeline/compose3.py`: animation, camera, transitions, music and sound
- `pipeline/make_video.sh <id>`: builds `out/<id>_en.mp4`
- `instagram/`: profile picture and captions

```
bash setup.sh
ART=art_v5 python pipeline/render_layers3.py build/shots5   # render the artwork layers (once, or after art changes)
pipeline/make_video.sh BG-6-5
```
Then copy the video to `../videos/` and add an entry to `../poster/queue.json`.
Older experiments (v1–v3: chanting, Telugu/Hindi voices) are kept in `pipeline/` for reference.
