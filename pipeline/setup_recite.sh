#!/bin/bash
# One-time setup for the Sanskrit recitation (Vāgdhenu by Prof. Prathosh, IISc). ~4 GB download, CPU is fine.
# Creates ~/vagdhenu (code + weights) and ~/vagdhenu-venv (Python 3.10). make_video.sh then uses them automatically.
set -e
pip install -q uv 2>/dev/null || pip install -q --break-system-packages uv
[ -d ~/vagdhenu/.git ] || git clone -q --depth 1 https://github.com/prathoshap/vagdhenu ~/vagdhenu
[ -d ~/vagdhenu/BigVGAN/.git ] || git clone -q --depth 1 https://github.com/NVIDIA/BigVGAN.git ~/vagdhenu/BigVGAN
uv venv -q -p 3.10 ~/vagdhenu-venv
. ~/vagdhenu-venv/bin/activate
uv pip install -q -r ~/vagdhenu/requirements.txt
# pin after the requirements: IndicF5 pulls a newer torch/pyarrow that break its imports
uv pip install -q torch==2.4.1 torchaudio==2.4.1 pyarrow==17.0.0 --index-url https://download.pytorch.org/whl/cpu --extra-index-url https://pypi.org/simple
(cd ~/vagdhenu && python scripts/download_weights.py)
echo "recitation ready"
