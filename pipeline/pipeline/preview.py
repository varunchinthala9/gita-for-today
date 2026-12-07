"""Compose still previews: bg + chosen layers, for checking layout before a full render."""
import sys, os
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from compose import load_bg, W, H
def still(bg_path, layer_paths, dim=0):
    bg = load_bg(bg_path)
    if dim: bg = Image.blend(bg, Image.new("RGBA", bg.size, (8,6,20,255)), dim)
    fr = bg.resize((W, H), Image.BILINEAR)
    for p in layer_paths: fr.alpha_composite(Image.open(p).convert("RGBA"))
    return fr.convert("RGB")
if __name__ == "__main__":
    bgd, ld, out = sys.argv[1:4]
    specs = [("hook", ["hook_text","hook_label"], 0), ("shloka", ["sk_title","sk_0","sk_1","sk_div","sk_tr","sk_en"], 0),
             ("kurukshetra", ["lab_kurukshetra","cap_kurukshetra_2"], 0), ("interview", ["lab_interview","cap_interview_3"], 0),
             ("lotus", ["cap_lotus_0"], 0), ("takeaway", ["tk_label","tk_text","tk_ref"], 0), ("takeaway", ["end_text","end_sub","end_ref"], 0)]
    ims = [still(f"{bgd}/{b}.png", [f"{ld}/{x}.png" for x in ls if os.path.exists(f"{ld}/{x}.png")], d) for b, ls, d in specs]
    sheet = Image.new("RGB", (540*4+30, 960*2+10), "white")
    for i, im in enumerate(ims): sheet.paste(im.resize((540,960)), ((i%4)*550, (i//4)*970))
    sheet.save(out)
