# Video pipeline (Gita for Today)

Everything needed to make the reels: scripts, artwork, fonts and the per-shloka content files.

- `content/<id>.v4.json`: one script per shloka (Sanskrit, English translation, scene per line, voiceover lines)
- `pipeline/kit.py`, `pipeline/art_v4.py`, `art_v5.py`, `art_v6.py`: characters and the animated scenes (original vector art); `art_v6` and `art_v7` each add 32 scenes + 4 panel themes (render only their new shots unless `ART_ALL=1`; v7 shots live in build/shots7); `art_v8` adds 43 scenes + 4 panel themes (coral, crimson, indigo, cocoa) for BG 2.3, 4.40, 6.32 and 16.21, including 11 spare scenes not used in a reel yet (shots in build/shots8); `art_v9` adds 32 scenes + 4 panel themes (olive, mulberry, copper, petrol) for BG 5.22, 6.6, 6.26 and 12.15 (shots in build/shots9); `art_v10` adds 32 scenes + 4 panel themes (sunset, cobalt, aurora, graphite) for BG 2.48, 3.27, 2.71 and 18.48 (shots in build/shots10); `art_v11` adds 28 scenes + 4 panel themes (lamplight, lotuspond, marigold, wisteria) for BG 6.19, 5.10, 17.20 and 4.39, each reel also reusing one spare v8 scene (shots in build/shots11, including lights_out, road_rage, home_meal, court_practice); `art_v12` adds 32 scenes + 4 panel themes (ocean, moonstone, peacock, jasmine) for BG 2.70, 12.18, 18.66 and 2.11 (shots in build/shots12); `art_v13` adds 32 scenes + 4 panel themes (sandalwood, tulsi, ruby, lagoon) for BG 3.19, 9.27, 2.38 and 2.66 (shots in build/shots13); `art_v14` adds 32 scenes + 4 panel themes (sapphire, terracotta, amethyst, twilight) for BG 2.58, 9.22, 2.41 and 2.20 (shots in build/shots14); `art_v15` adds 32 scenes + 4 panel themes (pomegranate, sage, turquoise, bronze) for BG 3.37, 6.16, 2.55 and 18.63 (shots in build/shots15); `art_v16` adds 32 scenes + 4 panel themes (monsoon, inkwell, hibiscus, pearl) for BG 2.67, 4.38, 9.26 and 17.16, plus a `seat()` chair helper for sitting people (shots in build/shots16)
- `pipeline/tts_edge.py`: voiceover (Microsoft neural voice "Andrew", one continuous take, word timings)
- `pipeline/layers2.py`: captions and Sanskrit/English text layers (long half-verses, e.g. triṣṭubh, are set smaller so they fit)
- `pipeline/recite.py`: Sanskrit recitation of the shloka (Vāgdhenu by Prof. Prathosh, IISc), one clip per half-verse; it plays while the Sanskrit appears word by word, then the English line follows. The recitation gets a bass boost, light compression and a temple-hall reverb at composition time (`RECITE_FX=none` turns it off)
- `pipeline/music.py`: generated background music in 5 styles (bansuri, sitar + tabla, santoor + pads, lo-fi keys, temple bells), tuned to the reciter's pitch; the style rotates by queue position so consecutive reels never share one, and every style drops to a soft tanpura during the recitation
- `pipeline/compose3.py`: animation, camera, transitions, music and sound
- `pipeline/make_video.sh <id>`: builds `out/<id>_en.mp4`
- `instagram/`: profile picture and captions

```
bash setup.sh
bash setup_recite.sh                                         # once: Sanskrit recitation model (~4 GB, CPU is fine)
ART=art_v5 python pipeline/render_layers3.py build/shots5   # render the artwork layers (once, or after art changes)
pipeline/make_video.sh BG-6-5
ART=art_v6 python pipeline/render_layers3.py build/shots6   # newer scenes
ART=art_v8 python pipeline/render_layers3.py build/shots8   # BG 2.3, 4.40, 6.32, 16.21
ART=art_v9 python pipeline/render_layers3.py build/shots9   # BG 5.22, 6.6, 6.26, 12.15
ART=art_v10 python pipeline/render_layers3.py build/shots10 # BG 2.48, 3.27, 2.71, 18.48
ART=art_v11 python pipeline/render_layers3.py build/shots11 # newest scenes (BG 6.19, 5.10, 17.20, 4.39)
ART=art_v12 python pipeline/render_layers3.py build/shots12 # BG 2.70, 12.18, 18.66, 2.11
ART=art_v13 python pipeline/render_layers3.py build/shots13 # BG 3.19, 9.27, 2.38, 2.66
ART=art_v14 python pipeline/render_layers3.py build/shots14 # BG 2.58, 9.22, 2.41, 2.20
ART=art_v15 python pipeline/render_layers3.py build/shots15 # BG 3.37, 6.16, 2.55, 18.63
ART=art_v16 python pipeline/render_layers3.py build/shots16 # BG 2.67, 4.38, 9.26, 17.16
ONLY=lights_out,road_rage,home_meal,court_practice ART=art_v11 python pipeline/render_layers3.py build/shots11
mkdir -p out; REPO=$(cd .. && pwd) SHOTS3_DIR=build/shots6 pipeline/make_video.sh BG-3-8
```
Every reel includes the recitation (about 9 minutes per shloka on CPU). `NO_RECITE=1` skips it; `MUSIC=<style>` forces a music style.
To render only some scenes: `ONLY=shot_a,shot_b ART=art_v6 python pipeline/render_layers3.py build/shots6`.
Then copy the video to `../videos/` and add an entry to `../poster/queue.json`.
Older experiments (v1–v3: chanting, Telugu/Hindi voices) are kept in `pipeline/` for reference.
