#!/bin/bash
# One-time setup for rendering (Linux). Needs Python 3.10+, ffmpeg and Google Chrome/Chromium.
pip install playwright pillow numpy scipy soundfile edge-tts pyyaml
python -m playwright install chromium   # or point the scripts at an installed Chrome (they use /usr/bin/google-chrome)
