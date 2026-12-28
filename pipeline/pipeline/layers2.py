"""v2 text layers: karaoke captions (one PNG per chunk x active word), Sanskrit word-by-word reveal,
English lines, takeaway, CTA. Writes layers/*.png + layers/manifest.json.
Usage: python layers2.py content.v2.json lang timing.json out_dir
"""
import sys, os, json, html, asyncio, re
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = f"file://{ROOT}/assets/fonts"
FONT_CSS = "".join(f'<link rel="stylesheet" href="{F}/{p}">' for p in [
    "tiro-devanagari-sanskrit/400.css", "noto-sans-telugu/800.css", "noto-sans-devanagari/800.css",
    "cormorant-garamond/500-italic.css", "poppins/800.css", "cormorant-garamond/700.css", "ramabhadra/400.css"])
SF = {"te": "'Noto Sans Telugu'", "hi": "'Noto Sans Devanagari'", "en": "'Poppins'"}
DF = {"te": "'Ramabhadra','Noto Sans Telugu'", "hi": "'Tiro Devanagari Sanskrit','Noto Sans Devanagari'", "en": "'Cormorant Garamond'"}

MAX_CHARS, MAX_WORDS = 22, 4


def css(lang):
    return f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;background:transparent;overflow:hidden}}
.L{{position:absolute;left:0;width:1080px;display:none;justify-content:center;text-align:center}}
.show{{display:flex}}
.cap{{font-family:{SF[lang]};font-weight:800;font-size:68px;line-height:1.32;color:#fff;max-width:960px;
  -webkit-text-stroke:12px #14101f;paint-order:stroke fill;text-shadow:0 6px 18px rgba(0,0,0,.45)}}
.cap .w{{display:inline-block;margin:0 17px}}
.cap .on{{color:#ffd166;transform:scale(1.1)}}
.sk{{font-family:'Tiro Devanagari Sanskrit',serif;font-size:62px;line-height:1.4;color:#f1d27a;white-space:nowrap;
  text-shadow:0 2px 12px rgba(0,0,0,.6)}}
.sk .w{{display:inline-block;margin:0 8px}} .sk .hid{{visibility:hidden}}
.en{{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:500;font-size:46px;line-height:1.3;color:#fff6e3;padding:0 110px}}
.lab{{font-family:'Cormorant Garamond',serif;font-weight:700;font-size:38px;letter-spacing:6px;color:#f1d27a;text-transform:uppercase}}
.big{{font-family:{DF[lang]};font-size:104px;line-height:1.3;color:#f1d27a;padding:0 70px;text-shadow:0 4px 18px rgba(0,0,0,.5)}}
.cta{{font-family:{SF[lang]};font-weight:800;font-size:44px;color:#14101f;background:#ffd166;padding:16px 40px;border-radius:44px}}
""" + (".big{font-weight:700;font-size:96px}" if lang == "en" else "")


def chunks_for(text, words, lang=''):
    mc, mw = (26, 5) if lang == 'en' else (MAX_CHARS, MAX_WORDS)
    toks = text.split()
    if len(toks) != len(words):
        toks = [w["w"] for w in words]
    out, cur, n = [], [], 0
    for i, tok in enumerate(toks):
        if cur and (len(cur) >= mw or n + len(tok) > mc):
            out.append(cur); cur, n = [], 0
        cur.append(i); n += len(tok) + 1
        if re.search(r"[,.!?।]$", tok) and n > 8:
            out.append(cur); cur, n = [], 0
    if cur:
        out.append(cur)
    return toks, out


def esc(t):
    return html.escape(t).replace("\n", "<br>")


def build(c, lang, timing):
    L = c["lang"][lang]
    els, man = [], {"captions": {}, "sanskrit": {}}
    for b in c["beats"]:
        k = b["key"]
        if b.get("big"):
            continue
        bt = timing["beats"][k]
        toks, groups = chunks_for(bt["text"], bt["words"], lang)
        man["captions"][k] = []
        for gi, g in enumerate(groups):
            ids = []
            for ai in g:
                spans = "".join(f'<span class="w{" on" if i == ai else ""}">{esc(toks[i])}</span>' for i in g)
                lid = f"cap_{k}_{gi}_{ai}"
                els.append((lid, "", "top:1230px", f'<div class="cap">{spans}</div>'))
                ids.append({"id": lid, "t": bt["words"][ai]["t"], "end": bt["words"][ai]["t"] + bt["words"][ai]["d"]})
            man["captions"][k].append(ids)
    for li, line in enumerate(c["sanskrit"]):
        ws = line.split()
        man["sanskrit"][li] = []
        top = 430 if li == 0 else 770
        for n in range(1, len(ws) + 1):
            spans = "".join(f'<span class="w{"" if i < n else " hid"}">{esc(w)}</span>' for i, w in enumerate(ws))
            lid = f"sk_{li}_{n}"
            fs = f' style="font-size:{62 * 44 / (len(line) + 2 * max(0, line.count(" ") - 5)):.0f}px"' if len(line) > 46 else ""  # long (e.g. trishtubh) lines: shrink to fit; many short words are wider
            els.append((lid, "", f"top:{top}px", f'<div class="sk"{fs}>{spans}</div>'))
            man["sanskrit"][li].append(lid)
        els.append((f"en_{li}", "", f"top:{top + 120}px", f'<div class="en">{esc(c["english"][li])}</div>'))
    els.append(("sk_title", "", "top:290px", f'<div class="lab">Bhagavad Gita {c["chapter"]}.{c["verse"]}</div>'))
    big = next(b for b in c["beats"] if b.get("big"))["key"]
    txt = L["lines"][big].replace(". ", ".\n").replace("। ", "।\n")
    els.append(("big", "", "top:700px", f'<div class="big">{esc(txt)}</div>'))
    els.append(("big_ref", "", "top:1130px", f'<div class="lab">Bhagavad Gita {c["chapter"]}.{c["verse"]}</div>'))
    els.append(("cta", "", "top:1330px", f'<div class="cta">{esc(L["cta"])}</div>'))
    return els, man


async def render(c, lang, timing, out):
    els, man = build(c, lang, timing)
    os.makedirs(out, exist_ok=True)
    body = "".join(f'<div id="{i}" class="L" style="{st}">{inner}</div>' for i, _, st, inner in els)
    tmp = f"{out}/_layers.html"
    open(tmp, "w", encoding="utf-8").write(
        f"<!doctype html><html><head><meta charset='utf-8'>{FONT_CSS}<style>{css(lang)}</style></head><body>{body}</body></html>")
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto(f"file://{tmp}")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(300)
        for i, *_ in els:
            await pg.evaluate(f"document.querySelectorAll('.L').forEach(e=>e.classList.toggle('show', e.id==='{i}'))")
            await pg.screenshot(path=f"{out}/{i}.png", omit_background=True)
        await b.close()
    json.dump(man, open(f"{out}/manifest.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("layers", len(els))


if __name__ == "__main__":
    cp, lang, tp, out = sys.argv[1:5]
    asyncio.run(render(json.load(open(cp, encoding="utf-8")), lang, json.load(open(tp, encoding="utf-8")), out))
