"""Render all text overlays for one video as transparent 1080x1920 PNG layers (headless Chrome).
Usage: python layers.py content.json lang timing.json out_dir
"""
import sys, os, json, html, asyncio
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = f"file://{ROOT}/assets/fonts"
FONT_CSS = "".join(f'<link rel="stylesheet" href="{F}/{p}">' for p in [
    "tiro-devanagari-sanskrit/400.css", "noto-sans-telugu/600.css", "noto-sans-telugu/800.css",
    "noto-sans-devanagari/600.css", "noto-sans-devanagari/800.css", "cormorant-garamond/500.css",
    "cormorant-garamond/500-italic.css", "cormorant-garamond/700.css", "ramabhadra/400.css", "mukta/700.css"])

SCRIPT_FONT = {"te": "'Noto Sans Telugu'", "hi": "'Noto Sans Devanagari'"}
DISPLAY_FONT = {"te": "'Ramabhadra','Noto Sans Telugu'", "hi": "'Tiro Devanagari Sanskrit','Noto Sans Devanagari'"}

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;background:transparent;overflow:hidden}
.L{position:absolute;left:0;width:1080px;display:flex;justify-content:center;text-align:center;visibility:hidden}
.show{visibility:visible}
.gold{color:#f1d27a;text-shadow:0 2px 10px rgba(0,0,0,.55)}
.label{font-family:'Cormorant Garamond',serif;font-weight:700;font-size:40px;letter-spacing:6px;text-transform:uppercase}
.pill{display:inline-block;padding:14px 34px;border-radius:40px;background:rgba(14,12,30,.55);border:2px solid rgba(241,210,122,.7)}
.sk{font-family:'Tiro Devanagari Sanskrit',serif;font-size:60px;line-height:1.45;padding:0 40px;white-space:nowrap}
.tr{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:500;font-size:44px;line-height:1.35;color:#f6e7c8;padding:0 90px}
.en{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:54px;line-height:1.3;color:#fffaf0;padding:0 95px}
.div{width:220px;height:3px;background:linear-gradient(90deg,transparent,#f1d27a,transparent)}
.cap{align-items:flex-end}
.cap span{display:inline-block;max-width:930px;padding:24px 38px;border-radius:30px;background:rgba(12,10,28,.68);
  color:#fffaf0;font-size:52px;line-height:1.42;box-shadow:0 8px 30px rgba(0,0,0,.25)}
.big{font-size:92px;line-height:1.3;padding:0 70px}
.mid{font-size:78px;line-height:1.35;padding:0 80px}
"""


def page(lang, elements):
    sf = SCRIPT_FONT[lang]
    df = DISPLAY_FONT[lang]
    css = CSS + f".sc{{font-family:{sf};font-weight:600}} .df{{font-family:{df};font-weight:400}} .cap span{{font-family:{sf};font-weight:600}}"
    body = "".join(f'<div id="{i}" class="L {cls}" style="{st}">{inner}</div>' for i, cls, st, inner in elements)
    return f"<!doctype html><html><head><meta charset='utf-8'>{FONT_CSS}<style>{css}</style></head><body>{body}</body></html>"


def esc(t):
    return html.escape(t).replace("\n", "<br>")


def build_elements(c, lang, timing):
    L = c["lang"][lang]
    el = []  # (id, class, style, inner)
    # hook
    el.append(("hook_text", "gold df big", "top:1230px", esc(L["hook_text"])))
    el.append(("hook_label", "gold sc", "top:1520px;font-size:42px", f'<span class="pill">{esc(L["label"])}</span>'))
    # shloka panel
    el.append(("sk_title", "gold label", "top:300px", f"Chapter {c['chapter']} · Verse {c['verse']}"))
    el.append(("sk_0", "gold sk", "top:470px", esc(c["sanskrit"][0])))
    el.append(("sk_1", "gold sk", "top:640px", esc(c["sanskrit"][1])))
    el.append(("sk_div", "", "top:850px", '<div class="div"></div>'))
    el.append(("sk_tr", "tr", "top:900px", "<br>".join(esc(t) for t in c["translit"])))
    el.append(("sk_en", "en", "top:1130px", esc(c["english"])))
    # scene labels
    for sc, lab in L.get("scene_labels", {}).items():
        if lab:
            el.append((f"lab_{sc}", "gold sc", "top:190px;font-size:46px", f'<span class="pill">{esc(lab)}</span>'))
    # captions for every spoken sentence except hook + takeaway (shown as big text)
    for sc, items in timing["scenes"].items():
        if sc in ("hook", "takeaway"):
            continue
        for i, it in enumerate(items):
            el.append((f"cap_{sc}_{i}", "cap", "top:1240px;height:420px", f"<span>{esc(it['text'])}</span>"))
    # takeaway + end
    el.append(("tk_label", "gold label", "top:560px", "Today's takeaway"))
    el.append(("tk_text", "gold df mid", "top:760px", esc(L["takeaway_text"])))
    el.append(("tk_ref", "label", "top:1180px;color:#c9b98f;font-size:34px", f"Bhagavad Gita {c['chapter']}.{c['verse']}"))
    el.append(("end_text", "gold df big", "top:720px", esc(L["end_text"])))
    el.append(("end_sub", "sc", "top:960px;color:#fffaf0;font-size:50px", esc(L["end_sub"])))
    el.append(("end_ref", "label", "top:1120px;color:#c9b98f;font-size:34px", "Bhagavad Gita · one shloka a day"))
    return el


async def render(c, lang, timing, out_dir):
    els = build_elements(c, lang, timing)
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(out_dir, "_layers.html")
    open(tmp, "w", encoding="utf-8").write(page(lang, els))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None)
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto(f"file://{tmp}")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(300)
        for i, *_ in els:
            await pg.evaluate(f"document.querySelectorAll('.L').forEach(e=>e.classList.toggle('show', e.id==='{i}'))")
            await pg.screenshot(path=f"{out_dir}/{i}.png", omit_background=True)
        await b.close()
    return [e[0] for e in els]


if __name__ == "__main__":
    cpath, lang, tpath, out = sys.argv[1:5]
    c = json.load(open(cpath, encoding="utf-8"))
    t = json.load(open(tpath, encoding="utf-8"))
    ids = asyncio.run(render(c, lang, t, out))
    print("layers", len(ids))
