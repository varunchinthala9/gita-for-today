"""v7 scene library: everything in art_v6 plus 32 new scenes (6 everyday + 1 sacred + 1 Krishna per reel) and 4 new
panel colour themes, for BG 2.62 (what you dwell on), 12.13 (forgive), 2.50 (skill in action) and 6.40 (no effort wasted)."""
import math, random
from kit import person, krishna, arjuna, shade
from art_flat import W, H, lin, mandala, horse
from art_layers import L, PROC
from art_v4 import FULL, bg_rect, person_layers, hand_pos, glow, text, room, panel
from art_v6 import ALL as V6, phone, bubble, sticky, heart, tick, flame, tree, sun_disc, wheel


# ================================================================== shared helpers
def k_layers(K, base, pre="k"):
    """Standard Krishna layer stack with gentle motion; base = (x, y) feet position."""
    return [L(f"{pre}_hair", K.parts["hair"], pivot=K.piv["neck"], sway=(1.5, 3.4, 0)),
            L(f"{pre}_body", K.parts["body"], pivot=base, breathe=(.01, 4)),
            L(f"{pre}_arm_rest", K.parts["arm_rest"], pivot=K.piv.get("arm_rest", K.piv["neck"]), sway=(1.5, 4, 1)),
            L(f"{pre}_head", K.parts["head"], pivot=K.piv["neck"], sway=(2.5, 3.4, 0)),
            L(f"{pre}_feather", K.parts["feather"], pivot=K.piv["feather"], sway=(6, 2.2, 0)),
            L(f"{pre}_arm", K.parts["arm_bless"], pivot=K.piv["arm_bless"], sway=(4, 2.6, 0))]


def a_layers(A, pre="a"):
    return [L(f"{pre}_body", A.parts["body"], pivot=A.piv["hip"], breathe=(.015, 3)), L(f"{pre}_bow", A.parts["bow"]),
            L(f"{pre}_arms", A.parts["arms"], pivot=A.piv["arms"], sway=(1, 3, 0)),
            L(f"{pre}_head", A.parts["head"], pivot=A.piv["neck"], sway=(2, 3.4, 0))]


def cloud(x, y, s=1.0, col="#fff", op=.9):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{col}" opacity="{op}"><ellipse cx="0" cy="0" rx="150" ry="46"/>'
            f'<circle cx="-50" cy="-26" r="52"/><circle cx="34" cy="-40" r="64"/><circle cx="90" cy="-10" r="40"/></g>')


def bird(x, y, s=1.0, col="#3d405b"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M-24 0 q12 -12 24 0 q12 -12 24 0" stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round"/>'


def mug(x, y, col="#e76f51"):
    return (f'<rect x="{x-30}" y="{y-60}" width="60" height="60" rx="10" fill="{col}"/><path d="M{x+30} {y-46} q26 4 0 34" stroke="{col}" stroke-width="9" fill="none"/>'
            f'<path d="M{x-8} {y-74} q10 -14 0 -28 M{x+8} {y-74} q10 -14 0 -28" stroke="#fff" stroke-width="4" fill="none" opacity=".7"/>')


def plant(x, y, s=1.0, pot="#c8553d", leaf="#52b788"):
    lv = "".join(f'<ellipse cx="{x+dx*s}" cy="{y-110*s+dy*s}" rx="{20*s}" ry="{50*s}" fill="{leaf}" transform="rotate({r} {x+dx*s} {y-110*s+dy*s})"/>'
                 for dx, dy, r in [(-34, 0, -35), (34, 0, 35), (0, -30, 0), (-18, -10, -15), (18, -12, 15)])
    return lv + f'<path d="M{x-40*s} {y-70*s} L{x+40*s} {y-70*s} L{x+30*s} {y} L{x-30*s} {y} Z" fill="{pot}"/>'


def balloon(x, y, col, label=None, s=1.0):
    out = (f'<line x1="{x}" y1="{y+70*s}" x2="{x+6}" y2="{y+300*s}" stroke="#555" stroke-width="2"/>'
           f'<ellipse cx="{x}" cy="{y}" rx="{58*s}" ry="{72*s}" fill="{col}"/><path d="M{x-8*s} {y+72*s} l8 12 l8 -12 Z" fill="{col}"/>'
           f'<ellipse cx="{x-20*s}" cy="{y-26*s}" rx="{12*s}" ry="{20*s}" fill="#fff" opacity=".25"/>')
    if label:
        out += text(x, y + 10, label, int(26 * s), "#f1f1f1", 800)
    return out


def bed(x0=60, y=1380, w=960, sheet="#3d5a80", pillow="#e0fbfc"):
    return (f'<rect x="{x0}" y="{y-120}" width="40" height="300" rx="10" fill="#5c4033"/><rect x="{x0}" y="{y}" width="{w}" height="120" rx="16" fill="#6b4f3a"/>'
            f'<rect x="{x0+40}" y="{y-60}" width="{w-40}" height="80" rx="20" fill="{sheet}"/><rect x="{x0+60}" y="{y-120}" width="220" height="70" rx="30" fill="{pillow}"/>')


def desk(y=1240, col="#6c757d", top="#8d99ae"):
    return f'<rect x="40" y="{y}" width="1000" height="36" rx="10" fill="{top}"/><rect x="80" y="{y+36}" width="920" height="{1920-y}" fill="{col}"/>'


def laptop(x, y, screen="#9ad1ff", s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-150 -170 L150 -170 L130 -8 L-130 -8 Z" fill="#2b2d42"/>'
            f'<path d="M-134 -156 L134 -156 L118 -22 L-118 -22 Z" fill="{screen}"/><rect x="-190" y="-12" width="380" height="16" rx="6" fill="#4a4e69"/></g>')


def mountain_range(y, col, peaks, snow=None):
    d = f"M-50 {y} " + " ".join(f"L{x} {py}" for x, py in peaks) + f" L1130 {y} Z"
    out = f'<path d="{d}" fill="{col}"/>'
    if snow:
        for x, py in peaks:
            out += f'<path d="M{x-46} {py+60} L{x} {py} L{x+46} {py+60} L{x+20} {py+48} L{x} {py+66} L{x-22} {py+46} Z" fill="{snow}"/>'
    return out


# ================================================================== reel A: BG 2.62, what you dwell on grows
def cart_scroll():
    bg = bg_rect("cs", [(0, "#10172a"), (1, "#1e2a48")]) + '<rect x="680" y="200" width="300" height="360" rx="10" fill="#0b1020" stroke="#33415c" stroke-width="12"/>'
    moon = '<circle cx="830" cy="330" r="46" fill="#fff4d6"/><circle cx="850" cy="316" r="40" fill="#0b1020"/>'
    clock = '<rect x="90" y="1150" width="210" height="80" rx="12" fill="#0b0f19"/>' + text(195, 1206, "1:47 AM", 40, "#4cc9f0", 700, "middle", "Courier New, monospace")
    b = bed(40, 1420, 1000, "#3a506b")
    F = person(560, 1440, 1.05, pose="sit", expr="focused", shirt="#5e60ce", arm_r=-140, arm_l=-40)
    hx, hy = hand_pos(F, "arm_r", -140)
    ph = phone(hx, hy - 30) + glow(hx, hy - 40, 200, "#7fc8ff", .5, "csg")
    blanket = '<path d="M40 1440 Q500 1380 1040 1430 L1040 1560 L40 1560 Z" fill="#5c677d"/>'
    card = ('<rect x="120" y="330" width="500" height="560" rx="36" fill="#fff"/><rect x="120" y="330" width="500" height="90" rx="36" fill="#ff7b54"/>'
            + text(370, 392, "SHOP", 44, "#fff", 900)
            + "".join(f'<rect x="{150+(i%2)*230}" y="{450+(i//2)*210}" width="210" height="190" rx="18" fill="{c}"/>'
                      f'<rect x="{170+(i%2)*230}" y="{590+(i//2)*210}" width="170" height="36" rx="18" fill="#ff7b54"/>' + text(255 + (i % 2) * 230, 616 + (i // 2) * 210, "ADD", 24, "#fff", 800)
                      for i, c in enumerate(["#ffd6a5", "#caffbf", "#9bf6ff", "#ffc6ff"])))
    items = ('<circle cx="255" cy="510" r="44" fill="#e76f51"/><rect x="440" y="470" width="90" height="80" rx="10" fill="#2a9d8f"/>'
             '<path d="M210 760 l90 0 l-10 -60 l-70 0 Z" fill="#457b9d"/><rect x="440" y="690" width="100" height="60" rx="30" fill="#8338ec"/>')
    cart = ('<g transform="translate(880 760)"><path d="M-80 -60 L-60 -60 L-40 40 L60 40 L80 -30 L-50 -30" stroke="#fff" stroke-width="12" fill="none" stroke-linejoin="round"/>'
            '<circle cx="-30" cy="64" r="14" fill="#fff"/><circle cx="50" cy="64" r="14" fill="#fff"/></g>')
    badges = [L(f"bd{i}", f'<circle cx="950" cy="680" r="40" fill="#e63946"/>' + text(950, 696, str(n), 44, "#fff", 900), pivot=(950, 680), pop=.5 + i * .9)
              for i, n in enumerate([1, 3, 7, 12])]
    return [L("bg", bg), L("moon", moon), L("clock", clock, alpha=(.7, 1.2)), L("bed", b), *person_layers(F, "idle", extra={"head": {"sway": (1.5, 4, 0)}}),
            L("blanket", blanket), L("ph", ph, pivot=F.piv["arm_r"], sway=(2, 3, 1)),
            L("card", '<g transform="translate(0 -110)">' + card + '</g>', pivot=(370, 500), pop=.2), L("items", '<g transform="translate(0 -110)">' + items + '</g>', pivot=(370, 500), pop=.3, drift=(0, -10)), L("cart", cart, pivot=(880, 760), pop=.4, bob=(6, 1.4, 0)), *badges]


def envy_post():
    bg = room("#e9e4f0", "#d3cce3", "#9d8189", 1400)
    lamp = '<rect x="900" y="700" width="14" height="700" fill="#6b4226"/><path d="M840 700 L974 700 L950 610 L864 610 Z" fill="#ffcad4"/>' + glow(907, 700, 240, "#fff3c4", .6, "epl")
    sofa = '<rect x="80" y="1080" width="760" height="260" rx="70" fill="#7d8597"/><rect x="40" y="1240" width="840" height="220" rx="60" fill="#5c677d"/>'
    F = person(520, 1460, 1.05, pose="sit", expr="sad", shirt="#ef476f", sex="f", arm_r=-135, arm_l=-40)
    hx, hy = hand_pos(F, "arm_r", -135)
    ph = phone(hx, hy - 30) + glow(hx, hy - 40, 160, "#7fc8ff", .45, "epg")
    post = ('<rect x="150" y="190" width="780" height="760" rx="34" fill="#fff"/><circle cx="210" cy="250" r="34" fill="#f4a261"/>'
            + text(262, 262, "meera.travels", 32, "#212529", 800, "start")
            + f'<defs>{lin("eps", [(0, "#48cae4"), (1, "#ade8f4")])}</defs><rect x="180" y="310" width="720" height="470" fill="url(#eps)"/>'
            '<circle cx="760" cy="410" r="60" fill="#fff3b0"/><path d="M180 640 Q540 600 900 640 L900 780 L180 780 Z" fill="#0096c7"/><path d="M180 720 Q540 690 900 720 L900 780 L180 780 Z" fill="#f6d6a8"/>'
            '<path d="M330 720 Q320 560 380 470" stroke="#7f5539" stroke-width="16" fill="none"/>'
            + "".join(f'<path d="M380 470 q{dx} {dy} {dx*2} {dy*.4}" stroke="#2d6a4f" stroke-width="20" fill="none" stroke-linecap="round"/>' for dx, dy in [(60, -30), (-60, -20), (50, 30), (-50, 40)])
            + text(200, 840, "Day 6 in paradise. Living my best life", 30, "#212529", 700, "start"))
    likes = [L("lk", heart(230, 885, .8) + text(290, 906, "2,431", 30, "#e63946", 800, "start"), pivot=(260, 900), pop=.8)]
    tint = '<rect width="1080" height="1920" fill="#7bd389" opacity=".10"/>'
    thought = bubble(760, 1060, 320, 110, ["Why not me?"], "#5a189a", "#5a189a", 38)
    return [L("bg", bg), L("lamp", lamp), L("sofa", sofa), *person_layers(F, "idle", extra={"head": {"sway": (2, 3.6, 0)}}),
            L("ph", ph, pivot=F.piv["arm_r"], sway=(2, 3, 1)), L("post", '<g transform="translate(0 -90)">' + post + '</g>', pivot=(540, 480), pop=.2, drift=(0, -8)), *[dict(l, svg='<g transform="translate(0 -90)">' + l["svg"] + '</g>') for l in likes],
            L("tint", tint, alpha=(.2, 3)), L("thought", thought, pivot=(760, 1060), pop=1.6, bob=(6, 2, 0))]


def sold_out():
    bg = room("#f8f9fa", "#e9ecef", "#adb5bd", 1300)
    shelf = '<rect x="80" y="300" width="400" height="16" fill="#8d99ae"/>' + "".join(f'<rect x="{110+i*90}" y="{240-(i%2)*20}" width="60" height="{60+(i%2)*20}" rx="6" fill="{c}"/>' for i, c in enumerate(["#e63946", "#457b9d", "#ffb703", "#2a9d8f"]))
    d = desk(1250)
    lap = laptop(560, 1250, "#fff", 1.35)
    shoe = '<g transform="translate(560 1060)"><path d="M-110 20 Q-110 -40 -60 -50 L-10 -30 Q40 -20 90 0 Q120 10 110 30 L-110 30 Z" fill="#ff006e"/><rect x="-114" y="26" width="228" height="16" rx="8" fill="#fff"/><path d="M-50 -40 l12 30 M-30 -34 l10 28 M-10 -28 l8 24" stroke="#fff" stroke-width="5"/></g>'
    stamp = ('<g transform="rotate(-14 560 1080)"><rect x="380" y="1030" width="360" height="100" rx="12" fill="#fff" fill-opacity=".9" stroke="#d00000" stroke-width="10"/>'
             + text(560, 1102, "SOLD OUT", 60, "#d00000", 900) + '</g>')
    F = person(880, 1700, 1.1, pose="stand", expr="angry", shirt="#3a0ca3", arm_r=-40, arm_l=20, flip=True)
    hcx, hcy = F.piv["head_c"]
    steam = "".join(f'<path d="M{hcx+dx} {hcy-80} q14 -24 0 -48 q-14 -24 0 -48" stroke="#adb5bd" stroke-width="8" fill="none" stroke-linecap="round"/>' for dx in (-40, 0, 40))
    timer = text(560, 900, "Drop ended", 40, "#6c757d", 700)
    return [L("bg", bg), L("shelf", shelf), L("d", d), L("lap", lap), L("shoe", shoe, pivot=(560, 1060), bob=(4, 2, 0)), L("timer", timer),
            L("stamp", stamp, pivot=(560, 1080), pop=.7), *person_layers(F, "angry", prefix="f"), L("steam", steam, drift=(0, -18), alpha=(.2, .9))]


def peacock_grove():
    sky = bg_rect("pg", [(0, "#0b2545"), (.5, "#13315c"), (.8, "#8d5a97"), (1, "#f4a261")])
    moon = glow(800, 380, 260, "#fff6d8", .5, "pgm") + '<circle cx="800" cy="380" r="60" fill="#fff4d6"/>'
    trees = "".join(tree(x, 1300, h, c, "#2b1a10") for x, h, c in [(80, 420, "#1b4332"), (980, 460, "#14342b"), (240, 330, "#2d6a4f"), (860, 360, "#1b4332")])
    ground = '<rect y="1280" width="1080" height="640" fill="#1b4332"/><path d="M0 1300 Q540 1250 1080 1300 L1080 1360 L0 1360 Z" fill="#2d6a4f"/>'
    cx, cy = 540, 1200
    fan = ""
    for a in range(190, 351, 8):
        r = math.radians(a)
        x1, y1 = cx + 430 * math.cos(r), cy + 430 * math.sin(r)
        fan += f'<line x1="{cx}" y1="{cy}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#40916c" stroke-width="6"/>'
        fan += (f'<ellipse cx="{x1:.0f}" cy="{y1:.0f}" rx="34" ry="48" fill="#2a9d8f" transform="rotate({a+90} {x1:.0f} {y1:.0f})"/>'
                f'<ellipse cx="{x1:.0f}" cy="{y1:.0f}" rx="20" ry="28" fill="#1d3557" transform="rotate({a+90} {x1:.0f} {y1:.0f})"/>'
                f'<circle cx="{x1:.0f}" cy="{y1:.0f}" r="9" fill="#e9c46a"/>')
        x2, y2 = cx + 280 * math.cos(r + .07), cy + 280 * math.sin(r + .07)
        fan += f'<ellipse cx="{x2:.0f}" cy="{y2:.0f}" rx="22" ry="32" fill="#52b788" transform="rotate({a+94} {x2:.0f} {y2:.0f})"/><circle cx="{x2:.0f}" cy="{y2:.0f}" r="7" fill="#1d3557"/>'
    body = (f'<ellipse cx="{cx}" cy="{cy+20}" rx="56" ry="90" fill="#1d4e89"/><path d="M{cx-10} {cy-50} Q{cx-24} {cy-150} {cx+6} {cy-190}" stroke="#1d4e89" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{cx+10}" cy="{cy-196}" r="24" fill="#1d4e89"/><path d="M{cx+30} {cy-196} l26 8 l-26 6 Z" fill="#e9c46a"/><circle cx="{cx+14}" cy="{cy-202}" r="5" fill="#fff"/>'
            f'<path d="M{cx+4} {cy-218} l-8 -30 M{cx+12} {cy-218} l2 -32 M{cx+20} {cy-216} l10 -28" stroke="#1d4e89" stroke-width="4"/>'
            f'<circle cx="{cx-4}" cy="{cy-250}" r="6" fill="#2a9d8f"/><circle cx="{cx+14}" cy="{cy-252}" r="6" fill="#2a9d8f"/><circle cx="{cx+30}" cy="{cy-246}" r="6" fill="#2a9d8f"/>'
            f'<rect x="{cx-26}" y="{cy+100}" width="8" height="70" fill="#e9c46a"/><rect x="{cx+14}" y="{cy+100}" width="8" height="70" fill="#e9c46a"/>')
    bell = '<line x1="160" y1="0" x2="160" y2="420" stroke="#b08968" stroke-width="5"/><path d="M120 480 Q120 420 160 420 Q200 420 200 480 L210 494 L110 494 Z" fill="#e9c46a"/><circle cx="160" cy="504" r="12" fill="#b8861f"/>'
    lamp = '<rect x="860" y="1420" width="60" height="80" fill="#a68a64"/><path d="M840 1420 L940 1420 L890 1360 Z" fill="#7f5539"/>' + flame(890, 1450, 1.2) + glow(890, 1440, 110, "#ffb347", .6, "pgl")
    return [L("sky", sky), PROC("stars", type="twinkle", n=30, color=(255, 255, 255), region=(0, 0, 1080, 700)), L("moon", moon, pivot=(800, 380), pulse=(.04, 3.5, 0)),
            L("trees", trees, pivot=(540, 1300), sway=(.8, 4, 0)), L("ground", ground), L("fan", fan, pivot=(cx, cy), pulse=(.035, 2.6, 0), sway=(1.5, 3.2, 0)),
            L("body", body, pivot=(cx, cy + 170), sway=(1.5, 2.6, 0)), L("bell", bell, pivot=(160, 0), sway=(4, 2.4, 0)), L("lamp", lamp),
            PROC("fireflies", type="fireflies", n=24, color=(190, 255, 200), region=(0, 600, 1080, 1700))]


def krishna_mist():
    sky = bg_rect("km", [(0, "#ffcdb2"), (.5, "#ffb4a2"), (.8, "#e5989b"), (1, "#b5838d")])
    sun = sun_disc(780, 980, 110, "#fff1d6", "#ffe5c4", "kms")
    hills = '<path d="M-100 1120 Q250 1000 600 1080 Q850 1020 1200 1100 L1200 1240 L-100 1240 Z" fill="#9d6b73"/>'
    ground = '<rect y="1200" width="1080" height="720" fill="#6d4c41"/><path d="M0 1200 Q540 1160 1080 1200 L1080 1260 L0 1260 Z" fill="#8d6e63"/>'
    mist = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="40" fill="#fff" opacity=".35"/>' for x, y, rx in [(200, 1180, 300), (700, 1220, 360), (1000, 1160, 220), (400, 1280, 280)])
    wh = '<g opacity=".95">' + wheel(150, 1320, 170).replace("#2b2d42", "#6b3e26").replace("#adb5bd", "#a0703f") + '</g>'
    K = krishna(470, 1600, 1.0, pose="bless")
    A = arjuna(830, 1600, .9, flip=True)
    links = []
    for i, (lab, x, y) in enumerate([("dwell", 320, 300), ("attach", 760, 300), ("desire", 320, 440), ("anger", 760, 440)]):
        links.append(L(f"ln{i}", f'<rect x="{x-110}" y="{y-44}" width="220" height="88" rx="44" fill="#5c2a3e" fill-opacity=".6" stroke="{["#fff", "#ffd6c9", "#ff8f7a", "#e63946"][i]}" stroke-width="12"/>'
                       + text(x, y + 14, lab, 38, "#fff", 800), pivot=(x, y), pop=.6 + i * .7, bob=(5, 2.2, i * .4)))
    return [L("sky", sky), L("sun", sun, pivot=(780, 980), pulse=(.03, 3, 0)), L("hills", hills), L("ground", ground), L("wheel", wh),
            L("mist", mist, bobx=(30, 7, 0), alpha=(.6, 5)), *a_layers(A), *k_layers(K, (470, 1600)), *links,
            PROC("dust", type="dust", n=30, color=(255, 236, 220), region=(0, 900, 1080, 1700))]


def mute_button():
    bg = bg_rect("mb", [(0, "#caf0f8"), (1, "#90e0ef")])
    rings = "".join(f'<circle cx="540" cy="860" r="{r}" fill="none" stroke="#fff" stroke-width="4" opacity=".4"/>' for r in (480, 600, 720))
    hand = '<g transform="translate(560 1520)"><rect x="-210" y="-120" width="420" height="600" rx="140" fill="#c68a5e"/><rect x="150" y="-200" width="70" height="230" rx="35" fill="#d39a6e" transform="rotate(-20 185 -100)"/></g>'
    ph = ('<rect x="250" y="300" width="580" height="1180" rx="66" fill="#111"/><rect x="274" y="336" width="532" height="1108" rx="46" fill="#f8f9fa"/>'
          '<circle cx="540" cy="500" r="90" fill="#ffd6a5"/><path d="M470 520 l140 0 l-20 -60 l-30 30 l-30 -50 l-30 50 Z" fill="#e76f51"/>'
          + text(540, 640, "@buy.more.now", 38, "#212529", 800) + text(540, 690, "1.2M followers", 28, "#6c757d", 600))
    rows = "".join(f'<rect x="304" y="{740+i*110}" width="472" height="90" rx="20" fill="#fff" stroke="#dee2e6" stroke-width="3"/>' + text(340, 798 + i * 110, lab, 36, "#212529", 700, "start")
                   for i, lab in enumerate(["Mute posts", "Mute stories", "Unfollow"]))
    tog_off = "".join(f'<rect x="650" y="{760+i*110}" width="100" height="50" rx="25" fill="#ced4da"/><circle cx="676" cy="{785+i*110}" r="21" fill="#fff"/>' for i in range(2))
    tog_on = [L(f"on{i}", f'<rect x="650" y="{760+i*110}" width="100" height="50" rx="25" fill="#2a9d8f"/><circle cx="724" cy="{785+i*110}" r="21" fill="#fff"/>', pivot=(700, 785 + i * 110), pop=.8 + i * .8) for i in range(2)]
    thumb = '<g transform="translate(720 1130)"><ellipse cx="0" cy="0" rx="56" ry="70" fill="#d39a6e"/><ellipse cx="-6" cy="-30" rx="34" ry="28" fill="#e0b08a"/></g>'
    calm = text(540, 1400, "Peace restored", 34, "#2a9d8f", 800)
    return [L("bg", bg), L("rings", rings, pivot=(540, 860), pulse=(.04, 3, 0)), L("hand", hand), L("ph", ph), L("rows", rows), L("off", tog_off), *tog_on,
            L("thumb", thumb, pivot=(720, 1130), bob=(10, .8, 0), bobx=(6, 1.6, 0)), L("calm", calm, pivot=(540, 1390), pop=2.4)]


def wait_week():
    bg = room("#fef9ef", "#fdf0d5", "#d4a373", 1400)
    cal = ('<rect x="140" y="240" width="800" height="760" rx="22" fill="#fff" stroke="#e9c46a" stroke-width="8"/><rect x="140" y="240" width="800" height="120" rx="22" fill="#e76f51"/>'
           + text(540, 322, "WISHLIST: WAIT 7 DAYS", 46, "#fff", 900)
           + "".join(f'<rect x="{180+i*105}" y="420" width="90" height="110" rx="12" fill="#fdf0d5"/>' + text(225 + i * 105, 470, f"D{i+1}", 30, "#bc6c25", 800) for i in range(7)))
    ticks = [L(f"t{i}", tick(225 + i * 105, 498, .9, "#2a9d8f", 11), pivot=(225 + i * 105, 490), pop=.3 + i * .45) for i in range(7)]
    item = ('<rect x="250" y="600" width="580" height="320" rx="20" fill="#f8f9fa"/><path d="M330 840 Q330 760 400 750 L470 770 Q540 780 600 800 Q640 810 630 840 Z" fill="#ff006e"/>'
            + text(720, 760, "₹6,999", 44, "#212529", 800) + text(720, 820, "in cart", 30, "#6c757d", 600))
    fade = '<rect x="250" y="600" width="580" height="320" rx="20" fill="#fff"/>' + text(540, 780, "Not needed after all", 40, "#2a9d8f", 800)
    F = person(840, 1680, 1.05, pose="stand", expr="calm", shirt="#2a9d8f", arm_r=-80, arm_l=8, flip=True)
    hx, hy = hand_pos(F, "arm_r", -80)
    m = mug(hx, hy + 10)
    return [L("bg", bg), L("cal", cal), *ticks, L("item", item), L("fade", fade, pivot=(540, 760), pop=3.4),
            *person_layers(F, "idle", prefix="f"), L("mug", m, pivot=F.piv["arm_r"], sway=(2, 3, 1))]


def garden_hobby():
    sky = bg_rect("gh", [(0, "#bde0fe"), (1, "#e2ece9")])
    sun = sun_disc(860, 300, 80, "#fff1c1", "#fff3c4", "ghs")
    city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{900-y}" fill="#a9b8c8"/>' for x, y, w in [(0, 520, 160), (180, 440, 140), (340, 560, 200), (560, 470, 150), (730, 540, 180), (930, 500, 150)])
    rail = '<rect y="900" width="1080" height="20" fill="#495057"/>' + "".join(f'<rect x="{x}" y="900" width="10" height="300" fill="#495057"/>' for x in range(20, 1080, 70)) + '<rect y="1190" width="1080" height="730" fill="#ddb892"/>'
    pots = "".join(plant(x, 1300, s, c, l) for x, s, c, l in [(140, 1.3, "#bc6c25", "#40916c"), (330, 1.0, "#e76f51", "#74c69d"), (900, 1.4, "#9c6644", "#2d6a4f")])
    flowers = "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/><circle cx="{x}" cy="{y}" r="6" fill="#ffb703"/>' for x, y, c in [(120, 1110, "#ff8fab"), (160, 1080, "#ff8fab"), (330, 1170, "#ffffff"), (900, 1080, "#ff6b6b")])
    F = person(430, 1700, 1.05, pose="stand", expr="happy", shirt="#ffb703", sex="f", style="bun", arm_r=-110, arm_l=10)
    hx, hy = hand_pos(F, "arm_r", -110)
    can = (f'<g transform="translate({hx} {hy})"><rect x="-10" y="-40" width="120" height="90" rx="14" fill="#2a9d8f"/><path d="M110 -10 L200 50" stroke="#2a9d8f" stroke-width="18" stroke-linecap="round"/>'
           f'<path d="M20 -40 Q50 -90 80 -40" stroke="#264653" stroke-width="10" fill="none"/><ellipse cx="204" cy="54" rx="16" ry="10" fill="#264653"/></g>')
    bfly = "".join(f'<g transform="translate({x} {y})"><ellipse cx="-12" cy="0" rx="14" ry="20" fill="{c}"/><ellipse cx="12" cy="0" rx="14" ry="20" fill="{c}"/><rect x="-2" y="-14" width="4" height="28" fill="#212529"/></g>' for x, y, c in [(420, 700, "#f72585"), (760, 820, "#ffb703")])
    return [L("sky", sky), L("sun", sun, pivot=(860, 300), pulse=(.04, 3, 0)), L("city", city), L("rail", rail), L("pots", pots, pivot=(540, 1300), sway=(.6, 3, 0)),
            L("flowers", flowers, pivot=(500, 1200), sway=(1, 2.6, 0)), *person_layers(F, "happy"), L("can", can, pivot=F.piv["arm_r"], sway=(4, 2.4, 0)),
            PROC("rain", type="rain", n=30, color=(120, 190, 255), region=(int(hx + 180), int(hy + 70), int(hx + 300), 1320)),
            L("bfly", bfly, drift=(-20, -14), bob=(20, 1.2, 0))]


# ================================================================== reel B: BG 12.13, hold no hate
def old_message():
    bg = bg_rect("om", [(0, "#0d1321"), (1, "#1d2d44")])
    win = '<rect x="660" y="180" width="320" height="420" rx="10" fill="#14213d" stroke="#3e5c76" stroke-width="12"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff"/>' for x, y in [(720, 260), (880, 300), (790, 420), (930, 520)])
    b = bed(40, 1500, 1000, "#3e5c76", "#d8e2dc")
    F = person(520, 1520, 1.05, pose="sit", expr="sad", shirt="#748cab", arm_r=-140, arm_l=-40)
    hx, hy = hand_pos(F, "arm_r", -140)
    ph = phone(hx, hy - 30) + glow(hx, hy - 40, 200, "#a0c4ff", .5, "omg")
    blanket = '<path d="M40 1520 Q500 1460 1040 1510 L1040 1640 L40 1640 Z" fill="#3e5c76"/>'
    date = '<rect x="390" y="180" width="300" height="56" rx="28" fill="#3e5c76"/>' + text(540, 218, "March 2023", 30, "#f0ebd8", 700)
    msgs = [("You ALWAYS do this.", "#e63946", 140, 330, "start"), ("That's not fair.", "#748cab", 940, 470, "end"),
            ("Fine. Whatever.", "#e63946", 140, 610, "start"), ("Don't call me.", "#e63946", 140, 750, "start")]
    bubs = []
    for i, (m, c, x, y, anc) in enumerate(msgs):
        w = 40 + len(m) * 21
        rx = x if anc == "start" else x - w
        bubs.append(L(f"m{i}", f'<rect x="{rx}" y="{y-50}" width="{w}" height="84" rx="30" fill="{c}"/>' + text(rx + w / 2, y + 4, m, 36, "#fff", 700),
                      pivot=(rx + w / 2, y), pop=.2 + i * .5, drift=(0, -10)))
    return [L("bg", bg), L("win", win), L("bed", b), *person_layers(F, "idle", extra={"head": {"sway": (1.5, 4, 0)}}), L("blanket", blanket),
            L("ph", ph, pivot=F.piv["arm_r"], sway=(2, 3, 1)), L("date", date), *bubs]


def family_silent():
    bg = room("#f6f1e9", "#eadbc8", "#b08968", 1400) + '<rect x="380" y="220" width="320" height="240" rx="10" fill="#fff" stroke="#b08968" stroke-width="10"/>'
    photo = '<circle cx="480" cy="330" r="34" fill="#c68a5e"/><circle cx="600" cy="330" r="34" fill="#c68a5e"/><rect x="440" y="370" width="80" height="80" rx="20" fill="#e76f51"/><rect x="560" y="370" width="80" height="80" rx="20" fill="#457b9d"/>'
    lamp = '<line x1="540" y1="0" x2="540" y2="560" stroke="#3d405b" stroke-width="6"/><path d="M450 640 L630 640 L590 560 L490 560 Z" fill="#e9c46a"/>' + glow(540, 680, 300, "#fff3c4", .5, "fsl")
    A = person(180, 1620, 1.0, pose="stand", expr="angry", shirt="#457b9d", arm_l=6, arm_r=-6, flip=True)
    B = person(900, 1620, 1.0, pose="stand", expr="angry", shirt="#e76f51", sex="f", arm_l=6, arm_r=-6)
    G = person(540, 1560, .8, pose="stand", expr="worried", shirt="#9d4edd", sex="f", style="bun", hair="#adb5bd", arm_l=6, arm_r=-6, head_scale=1.1)
    table = '<rect x="20" y="1330" width="1040" height="40" rx="10" fill="#9c6644"/><rect x="40" y="1370" width="1000" height="560" fill="#7f5539"/>'
    plates = "".join(f'<ellipse cx="{x}" cy="1320" rx="90" ry="20" fill="#fff"/><ellipse cx="{x}" cy="1312" rx="50" ry="12" fill="#e9c46a"/>' for x in (200, 540, 880))
    crack = '<path d="M540 1330 L520 1420 L560 1500 L515 1600 L550 1700 L530 1920" stroke="#a2d2ff" stroke-width="10" fill="none" stroke-linejoin="round"/>'
    frost = glow(540, 1600, 300, "#a2d2ff", .35, "fsf")
    dots = bubble(540, 860, 200, 100, ["..."], "#6c757d", "#adb5bd", 56)
    return [L("bg", bg), L("photo", photo), L("lamp", lamp, pivot=(540, 0), sway=(1, 4, 0)), *person_layers(G, "nervous", prefix="g"),
            *person_layers(A, "idle", prefix="a", extra={"head": {"sway": (1, 4, 0)}}), *person_layers(B, "idle", prefix="b", t0=.5, extra={"head": {"sway": (1, 4, 1)}}),
            L("table", table), L("plates", plates), L("frost", frost, alpha=(.4, 3)), L("crack", crack, wipe_up=(.4, 1.6)), L("dots", dots, pivot=(540, 860), pop=1.2, bob=(4, 2, 0))]


def replay_mirror():
    bg = bg_rect("rm", [(0, "#e0f2f1"), (1, "#b2dfdb")]) + "".join(f'<rect x="{x}" y="{y}" width="118" height="118" fill="none" stroke="#fff" stroke-width="3" opacity=".6"/>' for x in range(0, 1080, 120) for y in range(0, 1920, 120))
    mirror = '<rect x="230" y="250" width="620" height="900" rx="300" fill="#cfe8e5" stroke="#8d99ae" stroke-width="22"/>' + '<path d="M330 450 L420 360 M330 560 L520 370" stroke="#fff" stroke-width="10" opacity=".6" stroke-linecap="round"/>'
    R = person(540, 1500, 1.0, pose="stand", expr="angry", shirt="#ef476f", arm_r=-100, arm_l=40, flip=True)
    refl = '<defs><clipPath id="rmc"><rect x="241" y="261" width="598" height="878" rx="290"/></clipPath></defs><g clip-path="url(#rmc)" opacity=".65">' + "".join(R.parts[k] for k in ("leg_l", "leg_r", "arm_l", "torso", "head", "arm_r")) + '</g>'
    sink = '<rect x="140" y="1250" width="800" height="70" rx="20" fill="#fff"/><rect x="200" y="1320" width="680" height="600" fill="#e9ecef"/><rect x="520" y="1190" width="40" height="70" rx="10" fill="#adb5bd"/>'
    F = person(540, 1960, 1.25, pose="stand", expr="angry", shirt="#ef476f", arm_r=-110, arm_l=30)
    b1 = bubble(260, 560, 380, 130, ["And ANOTHER", "thing..."], "#d00000", "#d00000", 34)
    b2 = bubble(820, 700, 400, 130, ["I should've", "said..."], "#d00000", "#d00000", 34)
    b3 = bubble(300, 900, 330, 100, ["You never..."], "#d00000", "#d00000", 34)
    return [L("bg", bg), L("mirror", mirror), L("refl", refl, pivot=(540, 1200), sway=(1.5, 1.2, 0)), L("sink", sink),
            *person_layers(F, "angry", prefix="f"), L("b1", b1, pivot=(260, 560), pop=.3, bobx=(4, .3, 0)), L("b2", b2, pivot=(820, 700), pop=1.1, bobx=(4, .3, .1)),
            L("b3", b3, pivot=(300, 900), pop=1.9, bobx=(4, .3, .2))]


def dwarka_shore():
    sky = bg_rect("ds", [(0, "#3d348b"), (.45, "#7678ed"), (.72, "#f7b801"), (1, "#f18701")])
    sun = sun_disc(540, 1020, 140, "#fff3c4", "#ffd97d", "dss")
    rnd = random.Random(13)
    city = ""
    for i in range(14):
        x = 60 + i * 72 + rnd.uniform(-10, 10)
        h = rnd.uniform(140, 320)
        city += f'<rect x="{x-26:.0f}" y="{1020-h:.0f}" width="52" height="{h:.0f}" fill="#c9a227"/>'
        city += f'<path d="M{x-34:.0f} {1020-h:.0f} Q{x:.0f} {1020-h-90:.0f} {x+34:.0f} {1020-h:.0f} Z" fill="#e9c46a"/><line x1="{x:.0f}" y1="{1020-h-80:.0f}" x2="{x:.0f}" y2="{1020-h-120:.0f}" stroke="#e9c46a" stroke-width="4"/>'
        city += "".join(f'<rect x="{x-12:.0f}" y="{1020-h+30+k*50:.0f}" width="24" height="30" rx="12" fill="#8a5a19"/>' for k in range(int(h // 60)))
    flags = "".join(f'<path d="M{x} {y} l40 10 l-40 12 Z" fill="#e63946"/>' for x, y in [(130, 740), (420, 700), (700, 760), (920, 720)])
    wall = '<rect x="0" y="1010" width="1080" height="40" fill="#a47e1b"/>'
    sea = f'<defs>{lin("dsw", [(0, "#f6a65b"), (.3, "#3a6ea5"), (1, "#14325c")])}</defs><rect y="1050" width="1080" height="870" fill="url(#dsw)"/>'
    shimmer = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="6" rx="3" fill="#ffe8a3" opacity=".6"/>' for x, y, w in [(470, 1090, 140), (430, 1150, 220), (490, 1220, 100), (400, 1300, 280), (480, 1390, 120)])
    boat = ('<g transform="translate(260 1500)"><path d="M-120 0 L120 0 L90 50 L-90 50 Z" fill="#6b3e26"/><line x1="0" y1="0" x2="0" y2="-240" stroke="#4a2c17" stroke-width="8"/>'
            '<path d="M6 -230 Q120 -140 6 -20 Z" fill="#f4f1de"/></g>')
    boat2 = boat.replace("translate(260 1500)", "translate(820 1300) scale(.6)")
    waves = "".join(f'<path d="M{x} {y} q30 -24 60 0 q30 -24 60 0" stroke="#fff" stroke-width="5" fill="none" opacity=".5"/>' for x, y in [(60, 1650), (420, 1720), (760, 1640), (200, 1840), (640, 1860)])
    birds = "".join(bird(x, y, 1.1, "#3d348b") for x, y in [(200, 420), (260, 380), (800, 300), (860, 340)])
    return [L("sky", sky), L("sun", sun, pivot=(540, 1020), pulse=(.03, 3, 0)), L("birds", birds, drift=(24, -6), bob=(6, 1.3, 0)),
            L("city", city), L("flags", flags, pivot=(540, 760), sway=(1, 1.6, 0)), L("wall", wall), L("sea", sea), L("shimmer", shimmer, bobx=(14, 2.6, 0), alpha=(.4, 1.6)),
            L("boat2", boat2, pivot=(820, 1300), sway=(2, 3, 0), drift=(-10, 0)), L("boat", boat, pivot=(260, 1500), sway=(3, 2.6, 0), bob=(8, 2.6, 0)),
            L("waves", waves, bobx=(20, 3, 0), bob=(6, 1.5, 0))]


def krishna_doves():
    sky = bg_rect("kd", [(0, "#e0c3fc"), (.6, "#f1e4f3"), (1, "#fdf6ec")])
    halo = glow(500, 800, 500, "#fff3c4", .7, "kdh")
    arch = ('<path d="M120 1500 L120 700 Q120 300 500 300 Q880 300 880 700 L880 1500" stroke="#b5838d" stroke-width="40" fill="none"/>'
            + "".join(f'<circle cx="{500+380*math.cos(math.radians(a)):.0f}" cy="{700+400*math.sin(math.radians(a))*.0 - 400*abs(math.sin(math.radians(a))):.0f}" r="20" fill="#fff"/>' for a in range(180, 361, 12)))
    jasmine = "".join(f'<g><circle cx="{x}" cy="{y}" r="14" fill="#fff"/><circle cx="{x}" cy="{y}" r="5" fill="#ffd166"/></g>' for x, y in
                      [(120, 1300), (120, 1100), (120, 900), (880, 1300), (880, 1100), (880, 900), (140, 1200), (860, 1000)])
    floor = '<rect y="1500" width="1080" height="420" fill="#d8c3a5"/><path d="M0 1500 L1080 1500" stroke="#b5838d" stroke-width="10"/>'
    K = krishna(470, 1640, 1.02, pose="bless")
    A = arjuna(830, 1660, .8, flip=True)

    def dove(x, y, s=1.0):
        return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="46" ry="24" fill="#fff"/><circle cx="40" cy="-16" r="18" fill="#fff"/>'
                f'<path d="M56 -16 l16 4 l-16 4 Z" fill="#f4a261"/><path d="M-10 -10 Q-30 -80 30 -70 Q10 -40 -10 -10 Z" fill="#f8f9fa" stroke="#dee2e6" stroke-width="3"/>'
                f'<path d="M-44 0 l-30 -14 l6 24 Z" fill="#fff"/><circle cx="44" cy="-20" r="3" fill="#212529"/></g>')
    doves = [L(f"dv{i}", dove(x, y, s), pivot=(x, y), drift=(dx, -30), bob=(14, 1.1 + i * .2, i * .3)) for i, (x, y, s, dx) in enumerate([(780, 620, 1.1, 30), (900, 820, .9, 24), (680, 460, .8, 36)])]
    petals = "".join(f'<ellipse cx="{x}" cy="{y}" rx="10" ry="16" fill="#ffafcc" transform="rotate({r} {x} {y})"/>' for x, y, r in [(200, 400, 20), (900, 520, -30), (300, 900, 50), (760, 1100, 10), (980, 1300, 70)])
    return [L("sky", sky), L("halo", halo, pivot=(500, 800), pulse=(.05, 3.2, 0)), L("floor", floor), L("arch", arch), L("jasmine", jasmine, alpha=(.7, 3)),
            *a_layers(A), *k_layers(K, (470, 1640)), *doves, L("petals", petals, drift=(10, 50), sway=(3, 4, 0)),
            PROC("sparks", type="sparks", n=40, color=(255, 230, 170), region=(100, 300, 1000, 1500))]


def send_sorry():
    sky = bg_rect("ss7", [(0, "#ffd6a5"), (1, "#fdffb6")])
    trees = "".join(tree(x, 1200, h, c) for x, h, c in [(100, 360, "#90be6d"), (380, 300, "#43aa8b"), (760, 340, "#90be6d"), (1000, 300, "#43aa8b")])
    ground = '<rect y="1180" width="1080" height="740" fill="#b5e48c"/><path d="M-100 1500 Q540 1430 1180 1500 L1180 1580 L-100 1580 Z" fill="#e9d8a6"/>'
    bench = '<rect x="140" y="1300" width="560" height="26" rx="8" fill="#9c6644"/><rect x="140" y="1220" width="560" height="22" rx="8" fill="#9c6644"/><rect x="170" y="1326" width="18" height="140" fill="#3d405b"/><rect x="652" y="1326" width="18" height="140" fill="#3d405b"/>'
    F = person(500, 1470, 1.0, pose="sit", expr="worried", shirt="#6d597a", arm_r=-110, arm_l=-60)
    hx, hy = hand_pos(F, "arm_r", -110)
    ph = phone(hx, hy - 20, 50, 90)
    scr = ('<rect x="560" y="300" width="460" height="760" rx="50" fill="#111"/><rect x="580" y="330" width="420" height="700" rx="36" fill="#f8f9fa"/>'
           '<rect x="580" y="330" width="420" height="90" rx="36" fill="#6d597a"/>' + text(790, 390, "Ananya", 36, "#fff", 800))
    msg = '<rect x="640" y="480" width="340" height="150" rx="30" fill="#4361ee"/>' + text(810, 545, "Hey. Can we talk?", 30, "#fff", 700) + text(810, 590, "I miss us.", 30, "#fff", 700)
    deliv = text(970, 660, "Delivered", 24, "#6c757d", 700, "end") + tick(990, 650, .4, "#4361ee", 10)
    reply = '<rect x="600" y="720" width="340" height="110" rx="30" fill="#e9ecef"/>' + text(770, 788, "Yes. I'd like that.", 30, "#212529", 700)
    hearts = [L(f"h{i}", heart(x, y, .7), pivot=(x, y), pop=2.4 + i * .3, drift=(0, -12)) for i, (x, y) in enumerate([(860, 960), (940, 1000), (720, 1000)])]
    return [L("sky", sky), L("trees", trees, pivot=(540, 1200), sway=(.6, 4, 0)), L("ground", ground), L("bench", bench),
            *person_layers(F, "typing", extra={"head": {"sway": (2, 3, 0)}}), L("ph", ph, pivot=F.piv["arm_r"], sway=(2, 2.8, 0)),
            L("scr", scr, pivot=(790, 700), pop=.1), L("msg", msg, wipe=(.5, .6)), L("deliv", deliv, pivot=(940, 655), pop=1.3), L("reply", reply, pivot=(770, 775), pop=2.0), *hearts]


def release_balloons():
    sky = bg_rect("rb", [(0, "#4361ee"), (.5, "#b5179e"), (.85, "#f77f00"), (1, "#fcbf49")])
    sun = sun_disc(540, 1250, 160, "#fff1c1", "#ffd97d", "rbs")
    hills = '<path d="M-100 1300 Q300 1180 600 1260 Q850 1200 1200 1280 L1200 1920 L-100 1920 Z" fill="#6a4c93"/><path d="M-100 1450 Q540 1360 1200 1460 L1200 1920 L-100 1920 Z" fill="#3c2a5c"/>'
    F = person(540, 1720, 1.15, pose="stand", expr="calm", shirt="#f4a261", sex="f", arm_r=-160, arm_l=160, eyes_closed=True)
    bl = [("grudge", "#3d405b", 420, 700), ("anger", "#6a040f", 560, 560), ("pride", "#495057", 700, 720), ("blame", "#22223b", 300, 520)]
    balloons = [L(f"bl{i}", balloon(x, y, c, lab, 1.15), pivot=(x, y), drift=(8 * (i - 1.5), -80 - i * 12), sway=(4, 2.4 + i * .3, i)) for i, (lab, c, x, y) in enumerate(bl)]
    birds = "".join(bird(x, y, 1.2, "#fff") for x, y in [(180, 300), (240, 260), (860, 380)])
    return [L("sky", sky), L("sun", sun, pivot=(540, 1250), pulse=(.03, 3, 0)), L("birds", birds, drift=(20, -6)), L("hills", hills),
            *balloons, *person_layers(F, "idle", extra={"arm_l": {"sway": (3, 3, 0)}, "arm_r": {"sway": (3, 3, 1)}}),
            PROC("sparks", type="sparks", n=40, color=(255, 230, 170), region=(100, 200, 1000, 1300))]


def hug_door():
    night = bg_rect("hd", [(0, "#1d3557"), (1, "#457b9d")])
    house = '<rect x="80" y="300" width="920" height="1300" fill="#f1e3d3"/><path d="M40 320 L540 60 L1040 320 Z" fill="#9c6644"/>'
    door = '<rect x="300" y="620" width="480" height="980" fill="#ffd166"/>' + glow(540, 1100, 520, "#fff3c4", .8, "hdg")
    frame_ = '<rect x="280" y="600" width="520" height="1000" fill="none" stroke="#6b4226" stroke-width="30"/><rect x="200" y="1590" width="680" height="40" fill="#b08968"/>'
    porch = '<rect y="1630" width="1080" height="290" fill="#6c584c"/>' + plant(160, 1630, 1.4) + plant(930, 1630, 1.2, "#9c6644", "#2d6a4f")
    A = person(485, 1600, 1.05, pose="stand", expr="happy", shirt="#2a9d8f", arm_r=-62, arm_l=8, eyes_closed=True)
    B = person(615, 1600, 1.0, pose="stand", expr="happy", shirt="#e76f51", sex="f", arm_r=-62, arm_l=8, flip=True, eyes_closed=True)
    hearts = [L(f"h{i}", heart(x, y, .9), pivot=(x, y), pop=.6 + i * .4, drift=(0, -40), alpha=(.6, 2)) for i, (x, y) in enumerate([(380, 640), (700, 600), (540, 520)])]
    mat = '<rect x="380" y="1640" width="320" height="50" rx="10" fill="#bc4749"/>' + text(540, 1676, "WELCOME", 30, "#fff", 800)
    return [L("night", night), PROC("stars", type="twinkle", n=20, color=(255, 255, 255), region=(0, 0, 1080, 280)), L("house", house), L("door", door, pivot=(540, 1100), pulse=(.02, 3, 0)),
            L("frame", frame_), L("porch", porch), L("mat", mat), *person_layers(B, "idle", prefix="b", t0=.3), *person_layers(A, "idle", prefix="a"), *hearts,
            PROC("sparks", type="sparks", n=30, color=(255, 214, 120), region=(300, 600, 780, 1600))]


# ================================================================== reel C: BG 2.50, skill in action
def copy_paste():
    bg = room("#e5e5e5", "#d6d6d6", "#8d99ae", 1300) + '<rect x="680" y="240" width="300" height="200" rx="10" fill="#fff" stroke="#adb5bd" stroke-width="6"/>' + text(830, 330, "Q3 REPORT", 34, "#6c757d", 800) + text(830, 390, "due today", 28, "#e63946", 700)
    d = desk(1260)
    lap = laptop(420, 1260, "#fff", 1.3)
    doc = ('<rect x="270" y="1060" width="300" height="160" fill="#f8f9fa"/>' + "".join(f'<rect x="290" y="{1076+i*26}" width="{220-(i%3)*40}" height="10" fill="#adb5bd"/>' for i in range(5))
           + '<path d="M300 1110 l200 0" stroke="#e63946" stroke-width="5"/>' + text(420, 1056, "report_FINAL_v2(1).doc", 20, "#495057", 700))
    F = person(860, 1300, 1.0, pose="sit", expr="neutral", shirt="#8d99ae", arm_r=-70, arm_l=-60, flip=True, eyes_closed=True)

    def key(x, y, lab, w=150):
        return (f'<rect x="{x-w/2}" y="{y-60}" width="{w}" height="120" rx="20" fill="#495057"/><rect x="{x-w/2+8}" y="{y-56}" width="{w-16}" height="100" rx="16" fill="#f8f9fa"/>'
                + text(x, y + 10, lab, 44, "#212529", 800))
    keys = [L(f"k{i}", key(x, y, lab, w), pivot=(x, y), pop=st, bob=(6, .9, i * .3)) for i, (x, y, lab, w, st) in enumerate(
        [(260, 620, "Ctrl", 180, .3), (460, 620, "C", 120, .7), (260, 820, "Ctrl", 180, 1.3), (460, 820, "V", 120, 1.7)])]
    send = '<rect x="160" y="930" width="360" height="90" rx="45" fill="#4361ee"/>' + text(340, 990, "SEND", 44, "#fff", 900)
    zz = text(930, 760, "z z", 60, "#6c757d", 800)
    return [L("bg", bg), *person_layers(F, "idle", prefix="f", extra={"head": {"sway": (3, 4, 0)}}), L("d", d), L("lap", lap), L("doc", doc), *keys,
            L("send", send, pivot=(340, 975), pop=2.3), L("zz", zz, drift=(10, -20), alpha=(.2, 2))]


def clock_watch():
    bg = room("#dfe7fd", "#ccdbfd", "#7d8597", 1300)
    cx, cy, r = 540, 520, 230
    ticks = "".join(f'<line x1="{cx+(r-30)*math.cos(math.radians(a)):.0f}" y1="{cy+(r-30)*math.sin(math.radians(a)):.0f}" x2="{cx+(r-12)*math.cos(math.radians(a)):.0f}" y2="{cy+(r-12)*math.sin(math.radians(a)):.0f}" stroke="#4a4e69" stroke-width="8"/>' for a in range(0, 360, 30))
    face_ = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fffaf0" stroke="#22223b" stroke-width="22"/>{ticks}'
    hour = f'<line x1="{cx}" y1="{cy}" x2="{cx+110*math.cos(math.radians(-90+150)):.0f}" y2="{cy+110*math.sin(math.radians(-90+150)):.0f}" stroke="#22223b" stroke-width="16" stroke-linecap="round"/>'
    minute = f'<g transform="rotate(-12 {cx} {cy})"><line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-r+50}" stroke="#22223b" stroke-width="10" stroke-linecap="round"/></g>'
    sec = f'<line x1="{cx}" y1="{cy+30}" x2="{cx}" y2="{cy-r+40}" stroke="#e63946" stroke-width="5"/><circle cx="{cx}" cy="{cy}" r="14" fill="#e63946"/>'
    d = desk(1300)
    lap = laptop(320, 1300, "#9ad1ff", 1.1)
    F = person(860, 1340, 1.05, pose="sit", expr="sad", shirt="#5c677d", arm_r=-30, arm_l=-60)
    lbl = text(cx, cy + r + 80, "4:58 PM", 50, "#e63946", 800)
    yawn = bubble(900, 900, 220, 90, ["Yawn..."], "#5c677d", "#adb5bd", 34)
    return [L("bg", bg), L("face", face_), L("hour", hour), L("minute", minute), L("sec", sec, pivot=(cx, cy), rotate=36), L("lbl", lbl, alpha=(.6, 1)),
            *person_layers(F, "idle", extra={"head": {"sway": (2, 4, 0)}}), L("d", d), L("lap", lap), L("yawn", yawn, pivot=(900, 900), pop=1.4, bob=(5, 2, 0))]


def redo_stamp():
    bg = room("#fff1e6", "#fde2e4", "#a5a58d", 1300)
    d = desk(1220, "#6b705c", "#a5a58d")
    pile = "".join(f'<rect x="{120+i*4}" y="{1180-i*18}" width="260" height="16" fill="{["#fff", "#f8f9fa"][i%2]}" stroke="#ced4da" stroke-width="2"/>' for i in range(8))
    paper = ('<rect x="330" y="420" width="420" height="560" fill="#fff" stroke="#ced4da" stroke-width="4"/>'
             + "".join(f'<rect x="370" y="{480+i*44}" width="{300-(i%3)*50}" height="12" fill="#adb5bd"/>' for i in range(9))
             + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="#e63946" stroke-width="5"/>' for x, y in [(560, 530), (430, 700), (620, 840)]))
    stamp = '<g transform="rotate(-12 540 720)"><rect x="380" y="650" width="320" height="130" rx="14" fill="none" stroke="#d00000" stroke-width="12"/>' + text(540, 742, "REDO", 86, "#d00000", 900) + '</g>'
    M = person(940, 1700, 1.05, pose="stand", expr="angry", shirt="#264653", arm_r=-80, arm_l=8, flip=True)
    F = person(300, 1760, 1.12, pose="stand", expr="sad", shirt="#e9c46a", arm_r=-8, arm_l=8)
    return [L("bg", bg), L("paper", paper, pivot=(540, 700), pop=.1), L("stamp", stamp, pivot=(540, 720), pop=.8), L("d", d), L("pile", pile),
            *person_layers(M, "angry", prefix="m"), *person_layers(F, "idle", prefix="f", extra={"head": {"sway": (3, 2, 0)}})]


def konark_wheel():
    sky = bg_rect("kw", [(0, "#ffcb69"), (.5, "#ffb563"), (1, "#f28f3b")])
    sun = sun_disc(820, 360, 110, "#fff3c4", "#ffe5a8", "kws")
    wall = '<rect y="1300" width="1080" height="620" fill="#8a5a44"/>' + "".join(f'<rect x="{x}" y="{y}" width="130" height="60" fill="none" stroke="#6f4518" stroke-width="4"/>' for x in range(-40, 1080, 130) for y in range(1320, 1920, 60))
    frieze = '<rect y="1260" width="1080" height="60" fill="#a0673f"/>' + "".join(f'<circle cx="{x}" cy="1290" r="18" fill="#7f4f24"/>' for x in range(30, 1080, 60))
    cx, cy, R = 540, 960, 380
    rim = (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#9c6644" stroke-width="56"/><circle cx="{cx}" cy="{cy}" r="{R-36}" fill="none" stroke="#7f4f24" stroke-width="10"/>'
           f'<circle cx="{cx}" cy="{cy}" r="{R+26}" fill="none" stroke="#7f4f24" stroke-width="8"/>'
           + "".join(f'<circle cx="{cx+R*math.cos(math.radians(a)):.0f}" cy="{cy+R*math.sin(math.radians(a)):.0f}" r="12" fill="#6f4518"/>' for a in range(0, 360, 15)))
    spokes = ""
    for i in range(8):
        a = math.radians(i * 45)
        x1, y1 = cx + 80 * math.cos(a), cy + 80 * math.sin(a)
        x2, y2 = cx + (R - 30) * math.cos(a), cy + (R - 30) * math.sin(a)
        mx, my = cx + 210 * math.cos(a), cy + 210 * math.sin(a)
        spokes += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#9c6644" stroke-width="40" stroke-linecap="round"/>'
        spokes += f'<circle cx="{mx:.0f}" cy="{my:.0f}" r="34" fill="#b08968" stroke="#7f4f24" stroke-width="6"/><circle cx="{mx:.0f}" cy="{my:.0f}" r="12" fill="#7f4f24"/>'
        a2 = math.radians(i * 45 + 22.5)
        spokes += f'<line x1="{cx+90*math.cos(a2):.0f}" y1="{cy+90*math.sin(a2):.0f}" x2="{cx+(R-30)*math.cos(a2):.0f}" y2="{cy+(R-30)*math.sin(a2):.0f}" stroke="#a0673f" stroke-width="16"/>'
    hub = f'<circle cx="{cx}" cy="{cy}" r="100" fill="#b08968" stroke="#7f4f24" stroke-width="12"/>' + mandala(cx, cy, 80, "#6f4518", .9, 12, 2) + f'<circle cx="{cx}" cy="{cy}" r="26" fill="#6f4518"/>'
    birds = "".join(bird(x, y, 1.1, "#6f4518") for x, y in [(160, 300), (220, 260), (300, 320)])
    return [L("sky", sky), L("sun", sun, pivot=(820, 360), pulse=(.04, 3, 0)), L("birds", birds, drift=(24, -8), bob=(6, 1.3, 0)),
            L("rim", rim, pivot=(cx, cy), rotate=4), L("spokes", spokes, pivot=(cx, cy), rotate=4), L("hub", hub, pivot=(cx, cy), rotate=4),
            L("frieze", frieze), L("wall", wall), PROC("dust", type="dust", n=40, color=(255, 230, 190), region=(0, 300, 1080, 1500))]


def krishna_reins():
    sky = bg_rect("kr", [(0, "#a8dadc"), (.55, "#f1faee"), (1, "#ffe8c2")])
    sun = sun_disc(240, 520, 90, "#fff6d8", "#fff1c1", "krs")
    army = "".join(f'<rect x="{i*48-30}" y="{1080-(60+(i*37)%70)}" width="5" height="130" fill="#b07d62"/>' for i in range(24)) + '<rect x="-40" y="1060" width="1160" height="40" fill="#b07d62"/>'
    ground = '<rect y="1090" width="1080" height="830" fill="#d4a373"/>'
    h1 = horse(170, 1520, 1.35, body="#fbf4e6", shade="#e2d3b8")
    h2 = horse(60, 1590, 1.35, body="#efe3cc", shade="#d2bf9f")
    K = krishna(660, 1600, 1.0, pose="bless", flip=True)
    hx, hy = 660 + 118, 1600 - 590
    reins = f'<path d="M{hx} {hy+40} Q420 1300 110 1235 M{hx} {hy+40} Q400 1360 0 1305" stroke="#7a4a1d" stroke-width="6" fill="none"/>'
    A = arjuna(950, 1640, .75, flip=True)
    flag = '<rect x="1000" y="700" width="10" height="560" fill="#5c3a21"/><path d="M1010 710 Q1060 700 1080 740 Q1050 770 1010 780 Z" fill="#f4a261"/>'
    return [L("sky", sky), L("sun", sun, pivot=(240, 520), pulse=(.04, 3, 0)), L("army", army, bobx=(4, 6, 0)), L("ground", ground),
            L("flag", flag, pivot=(1005, 1260), sway=(1.5, 2, 0)), L("h2", h2, pivot=(200, 1590), bob=(4, 1.6, .4)), L("h1", h1, pivot=(310, 1520), bob=(4, 1.6, 0)),
            L("reins", reins, bob=(3, 1.6, 0)), *a_layers(A), *k_layers(K, (660, 1600)),
            PROC("dust", type="dust", n=40, color=(255, 230, 200), region=(0, 1000, 1080, 1700))]


def potter_wheel():
    bg = room("#e6ccb2", "#ddb892", "#7f5539", 1450)
    shelves = "".join(f'<rect x="60" y="{y}" width="420" height="16" fill="#6f4518"/>' for y in (420, 660)) + "".join(
        f'<path d="M{x-30} {y} Q{x-46} {y-60} {x-16} {y-90} L{x+16} {y-90} Q{x+46} {y-60} {x+30} {y} Z" fill="{c}"/>' for x, y, c in
        [(120, 420, "#bc6c25"), (220, 420, "#dda15e"), (330, 420, "#9c6644"), (430, 420, "#bc6c25"), (140, 660, "#dda15e"), (260, 660, "#9c6644"), (390, 660, "#bc6c25")])
    win = '<rect x="640" y="240" width="340" height="420" rx="10" fill="#fefae0" stroke="#7f5539" stroke-width="14"/>' + glow(810, 450, 300, "#fff3c4", .7, "pwg")
    base = '<path d="M420 1450 L520 1250 L740 1250 L840 1450 Z" fill="#6b705c"/>'
    disc = '<ellipse cx="630" cy="1250" rx="200" ry="40" fill="#a5a58d"/>'
    spin = "".join(f'<rect x="{440+i*60}" y="1240" width="26" height="8" rx="4" fill="#6b705c"/>' for i in range(7))
    pot = ('<path d="M540 1240 Q500 1170 540 1110 Q560 1080 590 1060 L670 1060 Q700 1080 720 1110 Q760 1170 720 1240 Z" fill="#bc6c25"/>'
           '<ellipse cx="630" cy="1062" rx="44" ry="10" fill="#8a4b1c"/><path d="M548 1160 Q630 1180 712 1160" stroke="#dda15e" stroke-width="5" fill="none"/>')
    F = person(400, 1450, 1.05, pose="sit", expr="focused", shirt="#588157", arm_r=-62, arm_l=-55)
    return [L("bg", bg), L("shelves", shelves), L("win", win), L("base", base), L("disc", disc), L("spin", spin, bobx=(60, .5, 0)),
            L("pot", pot, pivot=(630, 1240), pulse=(.01, .5, 0)), *person_layers(F, "typing", extra={"head": {"sway": (1.5, 3, 0)}}),
            PROC("dust", type="dust", n=24, color=(255, 236, 200), region=(500, 250, 1080, 1100))]


def chef_plate():
    bg = room("#edf6f9", "#d8e2dc", "#6c757d", 1350) + "".join(f'<rect x="{x}" y="{y}" width="118" height="58" fill="none" stroke="#c9d6df" stroke-width="3"/>' for x in range(0, 1080, 120) for y in range(150, 900, 60))
    hood = '<path d="M140 120 L940 120 L860 360 L220 360 Z" fill="#adb5bd"/><rect x="220" y="360" width="640" height="20" fill="#6c757d"/>'
    pans = '<circle cx="240" cy="500" r="70" fill="none" stroke="#495057" stroke-width="12"/><line x1="240" y1="570" x2="240" y2="700" stroke="#495057" stroke-width="12"/><circle cx="420" cy="480" r="56" fill="none" stroke="#495057" stroke-width="10"/><line x1="420" y1="536" x2="420" y2="640" stroke="#495057" stroke-width="10"/>'
    counter = '<rect x="0" y="1450" width="1080" height="50" fill="#e9ecef"/><rect y="1500" width="1080" height="570" fill="#adb5bd"/>'
    plate = ('<ellipse cx="560" cy="1430" rx="230" ry="50" fill="#fff" stroke="#dee2e6" stroke-width="5"/><ellipse cx="560" cy="1424" rx="150" ry="30" fill="#f8f9fa"/>'
             '<ellipse cx="560" cy="1412" rx="80" ry="26" fill="#e9c46a"/><ellipse cx="520" cy="1402" rx="26" ry="12" fill="#e76f51"/><ellipse cx="600" cy="1400" rx="26" ry="12" fill="#2a9d8f"/>')
    sauce = '<path d="M420 1440 q40 -20 80 0 q40 20 80 0 q40 -20 80 0" stroke="#9d0208" stroke-width="7" fill="none"/>'
    leaf = '<ellipse cx="562" cy="1382" rx="16" ry="7" fill="#52b788" transform="rotate(-20 562 1382)"/>'
    F = person(830, 1800, 1.1, pose="stand", expr="focused", shirt="#f8f9fa", arm_r=-60, arm_l=6, flip=True)
    hat = '<g>' + f'<rect x="{F.piv["head_c"][0]-56}" y="{F.piv["head_c"][1]-90}" width="112" height="40" fill="#fff" stroke="#dee2e6" stroke-width="3"/>' + "".join(
        f'<circle cx="{F.piv["head_c"][0]+dx}" cy="{F.piv["head_c"][1]-120}" r="42" fill="#fff" stroke="#dee2e6" stroke-width="3"/>' for dx in (-36, 0, 36)) + '</g>'
    hx, hy = hand_pos(F, "arm_r", -60)
    tweez = f'<path d="M{hx} {hy} L{hx-200} {hy-40}" stroke="#adb5bd" stroke-width="8" stroke-linecap="round"/><path d="M{hx} {hy+6} L{hx-200} {hy-34}" stroke="#6c757d" stroke-width="4"/>'
    return [L("bg", bg), L("hood", hood), L("pans", pans, pivot=(330, 420), sway=(1, 3, 0)), L("counter", counter), L("plate", plate), L("sauce", sauce, wipe=(.3, 1.4)),
            L("leaf", leaf, pivot=(562, 1382), pop=1.8), *person_layers(F, "idle", prefix="f", extra={"head": {"sway": (1.5, 3, 0)}}),
            L("hat", hat, pivot=F.piv["neck"], sway=(2.5, 3.0, 0)), L("tweez", tweez, pivot=F.piv["arm_r"], sway=(2, 2, 0)),
            PROC("sparks", type="sparks", n=24, color=(255, 214, 102), region=(380, 1150, 760, 1450))]


def double_check():
    bg = room("#f0efeb", "#ddd9ce", "#8a817c", 1300)
    board = ('<rect x="120" y="220" width="560" height="760" rx="20" fill="#fff" stroke="#ced4da" stroke-width="6"/><rect x="330" y="200" width="140" height="50" rx="12" fill="#8a817c"/>'
             + text(400, 320, "Before sending", 40, "#3d405b", 800)
             + "".join(f'<rect x="170" y="{390+i*120}" width="60" height="60" rx="10" fill="none" stroke="#adb5bd" stroke-width="6"/>' + text(260, 432 + i * 120, lab, 38, "#495057", 700, "start")
                       for i, lab in enumerate(["Numbers right?", "Names spelled?", "Files attached?", "Read it aloud?"])))
    ticks = [L(f"t{i}", tick(200, 420 + i * 120, 1.0, "#2a9d8f", 12), pivot=(200, 420 + i * 120), pop=.5 + i * .6) for i in range(4)]
    d = desk(1300)
    lap = laptop(760, 1300, "#fff", 1.05)
    F = person(480, 1340, 1.0, pose="sit", expr="focused", shirt="#3a86ff", sex="f", arm_r=-100, arm_l=-55)
    hx, hy = hand_pos(F, "arm_r", -100)
    mag = f'<circle cx="{hx+60}" cy="{hy-70}" r="70" fill="#caf0f8" opacity=".55" stroke="#495057" stroke-width="12"/><line x1="{hx+10}" y1="{hy-20}" x2="{hx-20}" y2="{hy+20}" stroke="#495057" stroke-width="18" stroke-linecap="round"/>'
    ok = '<rect x="660" y="1150" width="200" height="60" rx="30" fill="#2a9d8f"/>' + text(760, 1192, "SEND", 32, "#fff", 900)
    return [L("bg", bg), L("board", board), *ticks, *person_layers(F, "idle", extra={"head": {"sway": (1.5, 3, 0)}}), L("mag", mag, pivot=F.piv["arm_r"], sway=(5, 2.2, 0)),
            L("d", d), L("lap", lap), L("ok", ok, pivot=(760, 1180), pop=3.0, pulse=(.05, .8, 0))]


# ================================================================== reel D: BG 6.40, no good effort is wasted
def streak_lost():
    bg = bg_rect("sl", [(0, "#2b2d42"), (1, "#3d405b")])
    sofa = '<rect x="60" y="1180" width="960" height="280" rx="70" fill="#5f0f40"/><rect x="20" y="1340" width="1040" height="240" rx="60" fill="#4a0d33"/>'
    F = person(560, 1580, 1.05, pose="sit", expr="sad", shirt="#9a8c98", arm_r=-140, arm_l=-40)
    hx, hy = hand_pos(F, "arm_r", -140)
    ph = phone(hx, hy - 30) + glow(hx, hy - 40, 160, "#ffb4a2", .4, "slg")
    card = ('<rect x="200" y="220" width="680" height="800" rx="50" fill="#fff"/>' + text(540, 320, "Language app", 36, "#6c757d", 700)
            + '<g transform="translate(540 560)"><path d="M0 -150 Q90 -40 70 40 Q50 120 0 130 Q-50 120 -70 40 Q-90 -40 0 -150 Z" fill="#ced4da"/><path d="M0 -40 Q40 20 30 60 Q20 100 0 100 Q-20 100 -30 60 Q-40 20 0 -40 Z" fill="#e9ecef"/></g>'
            + text(540, 820, "0 day streak", 64, "#212529", 900) + text(540, 890, "You lost your 46-day streak", 32, "#e63946", 700))
    crack = '<path d="M520 400 L560 470 L520 540 L570 620 L530 700" stroke="#495057" stroke-width="8" fill="none"/>'
    old = text(540, 640, "46", 90, "#f77f00", 900)
    return [L("bg", bg), L("sofa", sofa), *person_layers(F, "idle", extra={"head": {"sway": (1.5, 4, 0)}}), L("ph", ph, pivot=F.piv["arm_r"], sway=(2, 3, 1)),
            L("card", card, pivot=(540, 620), pop=.1), L("crack", crack, wipe_up=(.8, .5)), L("old", old, pivot=(540, 610), alpha=(0, 1.6))]


def shop_closed():
    sky = bg_rect("sc", [(0, "#8d99ae"), (1, "#adb5bd")])
    front = ('<rect x="100" y="300" width="880" height="1300" fill="#e07a5f"/><rect x="100" y="300" width="880" height="140" fill="#3d405b"/>'
             + text(540, 395, "THE LITTLE BEAN", 60, "#f2cc8f", 900)
             + "".join(f'<path d="M{100+i*110} 440 L{210+i*110} 440 L{200+i*110} 560 L{110+i*110} 560 Z" fill="{["#f4f1de", "#81b29a"][i%2]}"/>' for i in range(8)))
    window = '<rect x="160" y="620" width="400" height="560" fill="#1d3557" opacity=".85"/><rect x="620" y="620" width="300" height="980" fill="#5c4033"/>'
    shutter = "".join(f'<rect x="160" y="{620+i*36}" width="400" height="30" fill="#8d99ae"/>' for i in range(9))
    sign = ('<line x1="700" y1="760" x2="770" y2="700" stroke="#212529" stroke-width="4"/><line x1="840" y1="760" x2="770" y2="700" stroke="#212529" stroke-width="4"/>'
            '<rect x="680" y="760" width="180" height="90" rx="10" fill="#fff" stroke="#212529" stroke-width="5"/>' + text(770, 820, "CLOSED", 40, "#d00000", 900))
    street = '<rect y="1600" width="1080" height="320" fill="#6c757d"/><rect y="1590" width="1080" height="20" fill="#495057"/>'
    F = person(330, 1800, 1.05, pose="stand", expr="sad", shirt="#f2cc8f", sex="f", arm_r=-60, arm_l=60)
    hcx = F.piv["hip"][0]
    box = f'<rect x="{hcx-130}" y="{F.piv["hip"][1]-150}" width="260" height="170" rx="8" fill="#c9a37a"/><path d="M{hcx-130} {F.piv["hip"][1]-150} l40 -30 l180 0 l40 30" fill="#b08968"/>'
    return [L("sky", sky), L("front", front), L("window", window), L("shutter", shutter, wipe_up=(0, .01)), L("sign", sign, pivot=(770, 700), sway=(6, 2.2, 0)), L("street", street),
            *person_layers(F, "idle", extra={"head": {"sway": (2, 4, 0)}}), L("box", box, pivot=F.piv["hip"], bob=(3, 2.8, 0)),
            PROC("rain", type="rain", n=80, color=(220, 230, 255), region=(0, 0, 1080, 1920))]


def dnf_runner():
    sky = bg_rect("dr", [(0, "#8ecae6"), (1, "#e0fbfc")])
    city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{900-y}" fill="#bde0fe"/>' for x, y, w in [(0, 560, 160), (180, 480, 140), (700, 500, 160), (880, 580, 200)])
    road = '<path d="M-200 1920 L440 860 L640 860 L1280 1920 Z" fill="#495057"/><rect y="860" width="1080" height="40" fill="#6a994e"/>' + "".join(f'<path d="M540 {900+i*160} L540 {980+i*160}" stroke="#fff" stroke-width="{8+i*3}"/>' for i in range(7))
    grass = '<rect y="880" width="1080" height="1040" fill="#90be6d"/>'
    arch = ('<path d="M400 860 L400 640 Q540 560 680 640 L680 860" stroke="#e63946" stroke-width="22" fill="none"/>'
            '<rect x="420" y="600" width="240" height="54" rx="10" fill="#e63946"/>' + text(540, 640, "FINISH", 36, "#fff", 900))
    rnd = random.Random(4)
    runners = "".join(f'<g transform="translate({x} {y}) scale(.16)"><circle cx="0" cy="-520" r="48" fill="#c68a5e"/><rect x="-40" y="-470" width="80" height="210" rx="30" fill="{c}"/><rect x="-36" y="-262" width="30" height="250" fill="#2b2d42"/><rect x="6" y="-262" width="30" height="250" fill="#2b2d42"/></g>'
                      for x, y, c in [(500, 960, "#2a9d8f"), (570, 930, "#e9c46a"), (610, 990, "#8e7dbe"), (470, 1010, "#f4a261")])
    curb = '<rect x="0" y="1560" width="460" height="40" fill="#adb5bd"/>'
    F = person(330, 1600, 1.0, pose="sit", expr="sad", shirt="#f72585", arm_r=-40, arm_l=-60)
    bib = f'<rect x="{F.piv["hip"][0]-40}" y="{F.piv["hip"][1]-140}" width="80" height="60" fill="#fff"/>' + text(F.piv["hip"][0], F.piv["hip"][1] - 98, "218", 28, "#212529", 900)
    bottle = '<rect x="540" y="1500" width="40" height="90" rx="10" fill="#4cc9f0"/><rect x="548" y="1484" width="24" height="20" fill="#212529"/>'
    cheer = "".join(f'<circle cx="{x}" cy="{y}" r="28" fill="#5c677d"/><rect x="{x-34}" y="{y+20}" width="68" height="90" rx="26" fill="#5c677d"/>' for x, y in [(840, 1340), (920, 1380), (1000, 1340)])
    return [L("sky", sky), L("city", city), L("grass", grass), L("road", road), L("arch", arch), L("runners", runners, drift=(0, -14), bob=(4, .3, 0)),
            L("cheer", cheer, bob=(6, .6, 0)), L("curb", curb), *person_layers(F, "idle", extra={"head": {"sway": (2, 3.6, 0)}}), L("bib", bib), L("bottle", bottle),
            PROC("dust", type="dust", n=20, color=(255, 255, 255), region=(0, 300, 1080, 1200))]


def himalaya_shrine():
    sky = bg_rect("hs", [(0, "#1b263b"), (.4, "#415a77"), (.75, "#e0a96d"), (1, "#fcd5ce")])
    sun = sun_disc(320, 880, 90, "#fff1d6", "#ffd6a5", "hss")
    far = mountain_range(1000, "#778da9", [(80, 640), (280, 520), (500, 700), (700, 460), (900, 620), (1080, 540)], "#f8f9fa")
    near = mountain_range(1260, "#415a77", [(0, 900), (240, 820), (520, 960), (800, 840), (1080, 940)], "#e0e1dd")
    ground = '<path d="M0 1260 Q540 1180 1080 1260 L1080 1920 L0 1920 Z" fill="#344e41"/><path d="M200 1920 Q540 1500 600 1350 L700 1350 Q660 1550 900 1920 Z" fill="#a3b18a"/>'
    shrine = ('<rect x="520" y="1180" width="220" height="180" fill="#adb5bd"/><path d="M500 1180 L630 1030 L760 1180 Z" fill="#6c757d"/><rect x="600" y="1250" width="60" height="110" fill="#343a40"/>'
              '<line x1="630" y1="1030" x2="630" y2="960" stroke="#495057" stroke-width="6"/><path d="M630 960 l70 18 l-70 18 Z" fill="#f77f00"/>' + glow(630, 1300, 120, "#ffb347", .6, "hsg"))
    flags_line = '<path d="M100 1060 Q330 1140 520 1120" stroke="#6c757d" stroke-width="3" fill="none"/>'
    flags = "".join(f'<path d="M{x} {y} l24 0 l-12 36 Z" fill="{c}"/>' for x, y, c in [(140, 1076, "#f77f00"), (200, 1094, "#ffd166"), (260, 1108, "#f77f00"), (320, 1116, "#e63946"), (380, 1120, "#ffd166"), (440, 1122, "#f77f00")])
    bell = '<line x1="770" y1="1180" x2="770" y2="1220" stroke="#495057" stroke-width="4"/><path d="M752 1250 Q752 1220 770 1220 Q788 1220 788 1250 L794 1258 L746 1258 Z" fill="#e9c46a"/>'
    mist = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="36" fill="#fff" opacity=".4"/>' for x, y, rx in [(160, 1000, 280), (760, 1080, 320), (460, 1240, 300)])
    birds = "".join(bird(x, y, 1.0, "#1b263b") for x, y in [(600, 380), (660, 340), (720, 400)])
    return [L("sky", sky), PROC("stars", type="twinkle", n=20, color=(255, 255, 255), region=(0, 0, 1080, 400)), L("sun", sun, pivot=(320, 880), pulse=(.04, 3, 0)),
            L("far", far), L("near", near), L("ground", ground), L("flags_line", flags_line), L("flags", flags, pivot=(300, 1100), sway=(1.5, 1.2, 0)),
            L("shrine", shrine), L("bell", bell, pivot=(770, 1180), sway=(8, 2, 0)), L("mist", mist, bobx=(40, 8, 0), alpha=(.5, 5)), L("birds", birds, drift=(-20, -6), bob=(6, 1.3, 0))]


def krishna_cloud():
    sky = bg_rect("kc", [(0, "#5390d9"), (.6, "#a2d2ff"), (1, "#ffe5ec")])
    rays = "".join(f'<path d="M760 420 L{760+1500*math.cos(math.radians(a-2)):.0f} {420+1500*math.sin(math.radians(a-2)):.0f} L{760+1500*math.cos(math.radians(a+2)):.0f} {420+1500*math.sin(math.radians(a+2)):.0f} Z" fill="#fff" opacity=".18"/>' for a in range(0, 360, 12))
    sun = sun_disc(760, 420, 80, "#fff6d8", "#fff3c4", "kcs")
    c_left = cloud(330, 520, 1.1, "#fff", .95)
    c_right = cloud(600, 560, 1.0, "#f8f9fa", .9)
    hill = '<path d="M-100 1460 Q300 1300 700 1380 Q900 1420 1200 1360 L1200 1920 L-100 1920 Z" fill="#74c69d"/><path d="M-100 1600 Q540 1520 1200 1620 L1200 1920 L-100 1920 Z" fill="#52b788"/>'
    K = krishna(440, 1640, 1.0, pose="bless")
    A = arjuna(820, 1660, .85, flip=True)
    flowers = "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{c}"/>' for x, y, c in [(100, 1760, "#ffafcc"), (220, 1840, "#fff"), (640, 1800, "#ffd166"), (980, 1780, "#ffafcc"), (900, 1880, "#fff")])
    return [L("sky", sky), L("rays", rays, pivot=(760, 420), rotate=3), L("sun", sun, pivot=(760, 420), pulse=(.04, 3, 0)),
            L("c_left", c_left, drift=(-26, -4), alpha=(.5, 6)), L("c_right", c_right, drift=(26, 2), alpha=(.5, 6)),
            L("c_far", cloud(900, 860, .7, "#fff", .7) + cloud(150, 940, .6, "#fff", .7), drift=(-8, 0)), L("hill", hill),
            *a_layers(A), *k_layers(K, (440, 1640)), L("flowers", flowers, pivot=(540, 1800), sway=(1.5, 3, 0)),
            PROC("sparks", type="sparks", n=40, color=(255, 230, 170), region=(100, 300, 1000, 1600))]


def restart_mat():
    bg = room("#fff8e7", "#ffedd2", "#c8a27a", 1350) + '<rect x="620" y="220" width="360" height="520" rx="10" fill="#bde0fe" stroke="#fff" stroke-width="18"/>' + glow(800, 480, 360, "#fff3c4", .8, "rmg")
    shelf = plant(200, 1350, 1.6, "#e07a5f", "#40916c") + sticky(330, 520, "Day 1 (again)", "#ffd166", -5, 1.15)
    beam = '<path d="M620 740 L980 740 L760 1350 L300 1350 Z" fill="#fff3c4" opacity=".25"/>'
    mat_roll = '<rect x="120" y="1440" width="90" height="90" rx="45" fill="#7b2cbf"/>'
    mat = '<rect x="160" y="1450" width="760" height="70" rx="12" fill="#9d4edd"/><rect x="160" y="1450" width="760" height="10" fill="#c77dff"/>'
    F = person(740, 1760, 1.05, pose="stand", expr="calm", shirt="#ff8fab", sex="f", style="bun", arm_r=-150, arm_l=150)
    return [L("bg", bg), L("beam", beam, alpha=(.6, 4)), L("shelf", shelf), L("mat", mat, wipe=(.2, 1.4)), L("mat_roll", mat_roll.replace('x="120"', 'x="880"'), pivot=(925, 1485), pop=1.6),
            *person_layers(F, "idle", extra={"arm_l": {"sway": (6, 3, 0)}, "arm_r": {"sway": (6, 3, 0)}}),
            PROC("dust", type="dust", n=24, color=(255, 240, 200), region=(300, 700, 1000, 1400))]


def regrow_stump():
    sky = bg_rect("rs", [(0, "#d8f3dc"), (1, "#fefae0")])
    sun = sun_disc(820, 360, 100, "#fff1c1", "#fff3c4", "rss")
    far = "".join(tree(x, 1100, h, c) for x, h, c in [(80, 320, "#95d5b2"), (300, 260, "#74c69d"), (900, 300, "#95d5b2"), (1060, 260, "#74c69d")])
    ground = '<rect y="1080" width="1080" height="840" fill="#95d5b2"/><path d="M-100 1300 Q540 1220 1180 1300 L1180 1920 L-100 1920 Z" fill="#74c69d"/>'
    stump = ('<path d="M330 1500 L360 1180 L720 1180 L750 1500 Q800 1540 820 1580 L260 1580 Q280 1540 330 1500 Z" fill="#7f5539"/>'
             '<ellipse cx="540" cy="1180" rx="180" ry="44" fill="#ddb892"/>' + "".join(f'<ellipse cx="540" cy="1180" rx="{r}" ry="{r*.24:.0f}" fill="none" stroke="#b08968" stroke-width="4"/>' for r in (40, 80, 120, 160))
             + '<path d="M380 1300 L400 1450 M700 1280 L680 1420" stroke="#6b4226" stroke-width="6"/>')
    shoots = []
    for i, (x, h, r, st) in enumerate([(470, 220, -8, .3), (560, 330, 4, .8), (640, 200, 10, 1.3)]):
        shoots.append(L(f"st{i}", f'<path d="M{x} 1180 Q{x+r} {1180-h/2} {x+r*2} {1180-h}" stroke="#40916c" stroke-width="12" fill="none" stroke-linecap="round"/>', wipe_up=(st, 1.0)))
        for j in range(2):
            ly = 1180 - h * (0.55 + j * .4)
            lx = x + r * (1.1 + j * .8)
            side = 1 if j % 2 == 0 else -1
            shoots.append(L(f"lf{i}{j}", f'<ellipse cx="{lx+side*30}" cy="{ly}" rx="38" ry="16" fill="#52b788" transform="rotate({-side*30} {lx+side*30} {ly})"/>',
                            pivot=(lx, ly), pop=st + .6 + j * .3, sway=(5, 2.4, i)))
    bird_ = '<g transform="translate(800 1150)"><ellipse cx="0" cy="0" rx="40" ry="28" fill="#e76f51"/><circle cx="34" cy="-20" r="20" fill="#e76f51"/><path d="M52 -20 l16 4 l-16 4 Z" fill="#ffb703"/><circle cx="40" cy="-24" r="3" fill="#212529"/><path d="M-40 -4 l-26 -10 l4 22 Z" fill="#9d0208"/><path d="M-6 26 l0 30 M10 26 l0 30" stroke="#6b4226" stroke-width="4"/></g>'
    return [L("sky", sky), L("sun", sun, pivot=(820, 360), pulse=(.04, 3, 0)), L("far", far, pivot=(540, 1100), sway=(.5, 4, 0)), L("ground", ground),
            L("stump", stump), *shoots, L("bird", bird_, pivot=(800, 1200), bob=(6, .9, 0)),
            PROC("sparks", type="sparks", n=30, color=(180, 240, 160), region=(350, 700, 750, 1200))]


def brick_wall():
    sky = bg_rect("bw", [(0, "#ffd6a5"), (1, "#ffe8d6")])
    sun = sun_disc(200, 380, 90, "#fff1c1", "#fff3c4", "bws")
    ground = '<rect y="1500" width="1080" height="420" fill="#ccd5ae"/>'
    rows = []
    bw, bh = 150, 70
    for r in range(8):
        y = 1500 - (r + 1) * bh
        off = 0 if r % 2 == 0 else bw / 2
        bricks = "".join(f'<rect x="{120+off+c*bw}" y="{y}" width="{bw-8}" height="{bh-8}" rx="6" fill="{["#bc4749", "#c8553d", "#a4452c"][(r+c)%3]}"/>' for c in range(5 if r % 2 == 0 else 4))
        rows.append(L(f"r{r}", bricks, pivot=(540, y + bh / 2), pop=.1 + r * .45))
    F = person(940, 1680, 1.0, pose="stand", expr="focused", shirt="#457b9d", arm_r=-150, arm_l=8, flip=True)
    hx, hy = hand_pos(F, "arm_r", -150)
    held = f'<rect x="{hx-70}" y="{hy-40}" width="142" height="62" rx="6" fill="#c8553d"/>'
    trowel = '<path d="M120 1560 l60 -20 l20 30 Z" fill="#adb5bd"/><rect x="60" y="1560" width="70" height="16" rx="6" fill="#6b4226"/>'
    lbls = [L("lb", text(540, 830, "attempt 1, 2, 3 ... 47", 40, "#6b4226", 800), pivot=(540, 820), pop=3.4)]
    return [L("sky", sky), L("sun", sun, pivot=(200, 380), pulse=(.04, 3, 0)), L("ground", ground), *rows, *person_layers(F, "idle", prefix="f"),
            L("held", held, pivot=F.piv["arm_r"], sway=(6, 1.6, 0)), L("trowel", trowel), *lbls,
            PROC("dust", type="dust", n=24, color=(255, 230, 200), region=(100, 900, 1000, 1550))]


def cam(z=(1.04, 1.12), p=((0, 20), (0, -20))):
    return {"zoom": z, "pan": p}


PANEL_CAM = cam((1.0, 1.04), ((0, 0), (0, 0)))
NEW = {
    "shloka_rose": {"vb": FULL, "layers": panel("#6d1a36", "#24060f", "#ffc2d1"), "cam": PANEL_CAM},
    "takeaway_rose": {"vb": FULL, "layers": panel("#5a1430", "#1c040c", "#ffe3a3"), "cam": PANEL_CAM},
    "shloka_lavender": {"vb": FULL, "layers": panel("#3a2d6b", "#120c2b", "#d8c8ff"), "cam": PANEL_CAM},
    "takeaway_lavender": {"vb": FULL, "layers": panel("#2e2257", "#0d0821", "#ffd6a5"), "cam": PANEL_CAM},
    "shloka_moss": {"vb": FULL, "layers": panel("#2f3e1f", "#0e1408", "#d4e09b"), "cam": PANEL_CAM},
    "takeaway_moss": {"vb": FULL, "layers": panel("#283618", "#0b1004", "#ffd166"), "cam": PANEL_CAM},
    "shloka_slate": {"vb": FULL, "layers": panel("#22313f", "#0a1118", "#bcd4e6"), "cam": PANEL_CAM},
    "takeaway_slate": {"vb": FULL, "layers": panel("#1b2836", "#070c12", "#ffd27a"), "cam": PANEL_CAM},
    "cart_scroll": {"vb": FULL, "layers": cart_scroll(), "cam": cam((1.03, 1.10), ((0, 0), (0, -30)))},
    "envy_post": {"vb": FULL, "layers": envy_post(), "cam": cam((1.04, 1.12), ((0, -20), (0, 20)))},
    "sold_out": {"vb": FULL, "layers": sold_out(), "cam": cam((1.04, 1.14), ((-20, 20), (20, -10)))},
    "peacock_grove": {"vb": FULL, "layers": peacock_grove(), "cam": cam((1.12, 1.03), ((0, -20), (0, 0)))},
    "krishna_mist": {"vb": FULL, "layers": krishna_mist(), "cam": cam((1.03, 1.10), ((0, 10), (0, -20)))},
    "mute_button": {"vb": FULL, "layers": mute_button(), "cam": cam((1.02, 1.10), ((0, 0), (0, -20)))},
    "wait_week": {"vb": FULL, "layers": wait_week(), "cam": cam((1.04, 1.10), ((0, 20), (0, -20)))},
    "garden_hobby": {"vb": FULL, "layers": garden_hobby(), "cam": cam((1.04, 1.12), ((20, 20), (-20, -10)))},
    "old_message": {"vb": FULL, "layers": old_message(), "cam": cam((1.03, 1.10), ((0, -10), (0, 20)))},
    "family_silent": {"vb": FULL, "layers": family_silent(), "cam": cam((1.04, 1.12), ((0, 20), (0, -10)))},
    "replay_mirror": {"vb": FULL, "layers": replay_mirror(), "cam": cam((1.04, 1.12), ((20, 20), (-20, -10)))},
    "dwarka_shore": {"vb": FULL, "layers": dwarka_shore(), "cam": cam((1.10, 1.02), ((0, -20), (0, 10)))},
    "krishna_doves": {"vb": FULL, "layers": krishna_doves(), "cam": cam((1.03, 1.10), ((0, 10), (0, -20)))},
    "send_sorry": {"vb": FULL, "layers": send_sorry(), "cam": cam((1.04, 1.10), ((-20, 0), (20, -10)))},
    "release_balloons": {"vb": FULL, "layers": release_balloons(), "cam": cam((1.08, 1.02), ((0, 20), (0, -20)))},
    "hug_door": {"vb": FULL, "layers": hug_door(), "cam": cam((1.02, 1.12), ((0, 0), (0, -20)))},
    "copy_paste": {"vb": FULL, "layers": copy_paste(), "cam": cam((1.04, 1.12), ((-20, 20), (20, -10)))},
    "clock_watch": {"vb": FULL, "layers": clock_watch(), "cam": cam((1.03, 1.12), ((0, -20), (0, 10)))},
    "redo_stamp": {"vb": FULL, "layers": redo_stamp(), "cam": cam((1.04, 1.12), ((20, 20), (-20, -10)))},
    "konark_wheel": {"vb": FULL, "layers": konark_wheel(), "cam": cam((1.12, 1.03), ((0, -20), (0, 0)))},
    "krishna_reins": {"vb": FULL, "layers": krishna_reins(), "cam": cam((1.03, 1.10), ((-10, 10), (10, -20)))},
    "potter_wheel": {"vb": FULL, "layers": potter_wheel(), "cam": cam((1.04, 1.12), ((20, 20), (-20, -10)))},
    "chef_plate": {"vb": FULL, "layers": chef_plate(), "cam": cam((1.04, 1.14), ((-20, 20), (-30, 0)))},
    "double_check": {"vb": FULL, "layers": double_check(), "cam": cam((1.04, 1.10), ((0, 20), (0, -20)))},
    "streak_lost": {"vb": FULL, "layers": streak_lost(), "cam": cam((1.02, 1.10), ((0, 0), (0, -20)))},
    "shop_closed": {"vb": FULL, "layers": shop_closed(), "cam": cam((1.04, 1.12), ((0, 20), (0, -10)))},
    "dnf_runner": {"vb": FULL, "layers": dnf_runner(), "cam": cam((1.04, 1.12), ((-20, 20), (20, -10)))},
    "himalaya_shrine": {"vb": FULL, "layers": himalaya_shrine(), "cam": cam((1.12, 1.03), ((0, -20), (0, 0)))},
    "krishna_cloud": {"vb": FULL, "layers": krishna_cloud(), "cam": cam((1.03, 1.10), ((0, 10), (0, -20)))},
    "restart_mat": {"vb": FULL, "layers": restart_mat(), "cam": cam((1.04, 1.12), ((20, 20), (-20, -10)))},
    "regrow_stump": {"vb": FULL, "layers": regrow_stump(), "cam": cam((1.06, 1.12), ((0, 20), (0, -30)))},
    "brick_wall": {"vb": FULL, "layers": brick_wall(), "cam": cam((1.04, 1.10), ((0, 20), (0, -20)))},
}
# render only what is new unless ART_ALL=1 (older shots live in build/shots6 / build/shots5)
import os as _os
SHOTS = {**V6, **NEW} if _os.environ.get("ART_ALL") else dict(NEW)
ALL = {**V6, **NEW}
