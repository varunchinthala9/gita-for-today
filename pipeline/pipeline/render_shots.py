"""Render every v2 shot background and its overlay parts to PNG (1.2x for camera moves)."""
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(__file__))
from playwright.async_api import async_playwright
import art_shots
async def main(outdir, scale=1.2):
    os.makedirs(outdir, exist_ok=True)
    meta = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=scale)
        async def shot(svgs, path, transparent=False):
            await pg.set_content(f"<html><body style='margin:0;background:transparent'>{svgs}</body></html>")
            await pg.screenshot(path=path, omit_background=transparent)
        for name, s in art_shots.SHOTS.items():
            await shot(s["svg"](), f"{outdir}/{name}.png")
            meta[name] = {"zoom": s["zoom"], "overlays": []}
            for oid, fn, anim, prm in s["overlays"]:
                await shot(fn(), f"{outdir}/{name}__{oid}.png", True)
                meta[name]["overlays"].append({"id": oid, "anim": anim, **prm})
        await b.close()
    json.dump(meta, open(f"{outdir}/shots.json", "w"), indent=1)
asyncio.run(main(sys.argv[1]))
