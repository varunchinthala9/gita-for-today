"""Render ny2027.html to frames piped into ffmpeg. Usage: python render.py out.mp4 [duration] [only_times]"""
import sys, subprocess, os
from playwright.sync_api import sync_playwright

out = sys.argv[1]
dur = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0
html = "file://" + os.path.abspath(os.path.join(os.path.dirname(__file__), "ny2027.html"))
fps = 30
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    if os.environ.get("TM"): pg.add_init_script("window.TM=" + os.environ["TM"] + ";")
    pg.goto(html); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    if len(sys.argv) > 3:  # stills
        for t in sys.argv[3].split(","):
            pg.evaluate(f"setTime({t})"); pg.screenshot(path=f"{out}_{t}.png")
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out],
                          stdin=subprocess.PIPE)
    for i in range(int(dur * fps)):
        pg.evaluate(f"setTime({i / fps})")
        ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
    ff.stdin.close(); ff.wait()
    b.close()
