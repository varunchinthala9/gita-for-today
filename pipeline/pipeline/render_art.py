import sys, os, asyncio
sys.path.insert(0, os.path.dirname(__file__))
from playwright.async_api import async_playwright
import importlib
async def main(style, outdir, scale):
    mod = importlib.import_module(f"art_{style}")
    os.makedirs(outdir, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None)
        pg = await b.new_page(viewport={"width":1080,"height":1920}, device_scale_factor=scale)
        for name, fn in mod.SCENES.items():
            await pg.set_content(f"<html><body style='margin:0'>{fn()}</body></html>")
            await pg.screenshot(path=f"{outdir}/{name}.png")
        await b.close()
if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv)>3 else 1.2))
