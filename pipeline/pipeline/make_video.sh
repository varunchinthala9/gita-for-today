#!/bin/bash
# Usage: pipeline/make_video.sh BG-6-5   -> out/BG-6-5_en.mp4  (content/BG-6-5.v4.json)
set -e
V=$1; W=/home/claude/work/v4/$V/en; ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"
# refuse a shloka that already has a video (repo checkout of gita-for-today)
REPO=${REPO:-/home/claude/gita-poster}; export REPO   # music style rotates by position in $REPO/poster/queue.json
[ -z "$FORCE" ] && python3 $REPO/pipeline/pipeline/check_unique.py $V content/$V.v4.json
python3 pipeline/tts_edge.py content/$V.v4.json en $W/voice
# Sanskrit recitation (Vāgdhenu, setup_recite.sh once); ~9 min per shloka on CPU. NO_RECITE=1 skips it.
if [ -z "$NO_RECITE" ] && [ ! -f $W/recite/recite.json ]; then
  ${RECITE_PY:-$HOME/vagdhenu-venv/bin/python} pipeline/recite.py content/$V.v4.json $W/recite
fi
python3 pipeline/layers2.py content/$V.v4.json en $W/voice/timing.json $W/layers
SHOTS3_DIR=${SHOTS3_DIR:-build/shots5} python3 pipeline/compose3.py content/$V.v4.json en $W out/${V}_en.mp4
# shareable size (grain is costly to compress; Instagram re-compresses anyway)
ffmpeg -loglevel error -y -i out/${V}_en.mp4 -vf "hqdn3d=1.2:1.2:4:4" -c:v libx264 -preset medium -crf 23 -maxrate 3.6M -bufsize 7M -pix_fmt yuv420p -c:a copy -movflags +faststart out/${V}_en.small.mp4
mv out/${V}_en.small.mp4 out/${V}_en.mp4
# story clip: the shloka part (Sanskrit + English meaning), posted as an Instagram story 2 h after the reel
python3 pipeline/make_story.py out/${V}_en.mp4 out/${V}_story.mp4 out/${V}_en.segs.json
