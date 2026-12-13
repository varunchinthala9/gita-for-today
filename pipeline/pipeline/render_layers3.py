"""Render every v3 shot layer to PNG at 1.2x (transparent except the first layer) + shots3.json metadata."""
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(__file__))
from playwright.async_api import async_playwright
import importlib
A = importlib.import_module(os.environ.get('ART', 'art_layers'))
async def main(outdir, scale=1.2):
    meta = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": A.W, "height": A.H}, device_scale_factor=scale)
        only = [x for x in os.environ.get("ONLY", "").split(",") if x]
        shots = {k: getattr(A, "ALL", A.SHOTS)[k] for k in only} if only else A.SHOTS
        for name, s in shots.items():
            d = f"{outdir}/{name}"; os.makedirs(d, exist_ok=True)
            x, y, w, h = s["vb"]
            meta[name] = {"vb": s["vb"], "cam": s["cam"], "layers": []}
            for i, lay in enumerate(s["layers"]):
                if "proc" in lay:
                    meta[name]["layers"].append({"id": lay["id"], "proc": lay["proc"]}); continue
                svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{A.W}" height="{A.H}" '
                       f'preserveAspectRatio="xMidYMid slice" overflow="hidden">{lay["svg"]}</svg>')
                await pg.set_content(f"<html><body style='margin:0;background:transparent'>{svg}</body></html>")
                await pg.screenshot(path=f"{d}/{lay['id']}.png", omit_background=(i > 0))
                meta[name]["layers"].append({"id": lay["id"], "anim": lay["anim"]})
        await b.close()
    old = json.load(open(f"{outdir}/shots3.json")) if os.path.exists(f"{outdir}/shots3.json") else {}
    json.dump({**old, **meta}, open(f"{outdir}/shots3.json", "w"), indent=1)
asyncio.run(main(sys.argv[1]))
