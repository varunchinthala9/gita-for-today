"""v12 scene library: everything in art_v11 plus 32 new scenes (6 everyday + 1 sacred + 1 Krishna per reel) and 4 new
panel colour themes (ocean, moonstone, peacock, jasmine), for BG 2.70 (the ocean that stays still as rivers enter),
12.18 (alike in praise and blame), 18.66 (take refuge, do not grieve) and 2.11 (the wise do not grieve)."""
import math
from kit import person, krishna, arjuna, shade, horse_silhouette
from art_flat import W, H, lin, chariot
from art_layers import L, PROC
from art_v4 import FULL, bg_rect, person_layers, hand_pos, glow, text, room, panel, chair
from art_v6 import phone, bubble, sticky, heart, tick, flame, tree, sun_disc, diya, dog
from art_v7 import k_layers, a_layers, cloud, bird, mug, plant, desk, laptop, cam, PANEL_CAM, mountain_range, bed
from art_v8 import window, table, clock_face, star_dots, lotus, big_phone_hand, car
from art_v9 import monitor, book_open, parcel, mirror_frame
from art_v10 import stars_field, stone
from art_v11 import ALL as V11, chat_bubble, marigold_string


# ================================================================== helpers
def waves(y, col, amp=18, n=8, w=1080):
    step = w / n
    d = f"M-40 {y} " + " ".join(f"Q{i*step+step/4:.0f} {y-amp} {i*step+step/2:.0f} {y} T{(i+1)*step:.0f} {y}" for i in range(n + 1))
    return f'<path d="{d} L1120 1960 L-40 1960 Z" fill="{col}"/>'


def river(x0, y0, x1, y1, wdt, col):
    return (f'<path d="M{x0-wdt/2:.0f} {y0} Q{(x0+x1)/2-120:.0f} {(y0+y1)/2:.0f} {x1-wdt*1.4:.0f} {y1} L{x1+wdt*1.4:.0f} {y1} '
            f'Q{(x0+x1)/2+120:.0f} {(y0+y1)/2:.0f} {x0+wdt/2:.0f} {y0} Z" fill="{col}"/>')


def shopping_bag(x, y, col, s=1.0, label=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -100 Q-40 -150 0 -150 Q40 -150 40 -100" stroke="{shade(col, .6)}" stroke-width="10" fill="none"/>'
            f'<rect x="-70" y="-110" width="140" height="150" rx="10" fill="{col}"/>' + text(0, -20, label, 34, "#fff", 900) + '</g>')


def boulder(x, y, r, col, label, tc="#fff"):
    return (f'<path d="M{x-r} {y} Q{x-r} {y-r*1.1:.0f} {x} {y-r} Q{x+r*1.1:.0f} {y-r*.9:.0f} {x+r} {y} Q{x+r*.8:.0f} {y+r*.8:.0f} {x} {y+r*.7:.0f} Q{x-r*.9:.0f} {y+r*.8:.0f} {x-r} {y} Z" fill="{col}"/>'
            + text(x, y + 10, label, max(22, int(r * .38)), tc, 900))


def plate(x, y, r=60, col="#f8f9fa", label=""):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.32:.0f}" fill="{col}" stroke="#adb5bd" stroke-width="4"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{r*.6:.0f}" ry="{r*.18:.0f}" fill="none" stroke="#ced4da" stroke-width="3"/>'
            + (text(x, y - r * .45, label, 26, "#fff", 900) if label else ""))


def conch(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 Q-110 -90 0 -96 Q110 -90 140 -20 Q120 30 40 40 Q-60 50 -120 0 Z" fill="#fdf6e3"/>'
            '<path d="M-100 -10 Q0 -70 120 -20" stroke="#e0c9a6" stroke-width="6" fill="none"/><path d="M-70 10 Q20 -30 110 0" stroke="#e0c9a6" stroke-width="5" fill="none"/>'
            '<path d="M140 -20 L190 -40 L180 0 Z" fill="#f1dcc0"/><circle cx="-110" cy="-6" r="20" fill="#f1dcc0"/>'
            '<path d="M-40 -60 Q20 -80 80 -50" stroke="#fff" stroke-width="6" fill="none" opacity=".7"/></g>')


def snow(seed, n, region):
    import random
    r = random.Random(seed)
    x0, y0, x1, y1 = region
    return "".join(f'<circle cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.uniform(4, 9):.0f}" fill="#fff" opacity=".9"/>' for _ in range(n))


def photo(x, y, w, h, inner, rot=0, frame="#fff"):
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+44}" fill="{frame}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ced4da"/>{inner}</g>')


def flower_pot(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 L-40 -70 L40 -70 L50 0 Z" fill="#bc6c25"/>'
            '<path d="M0 -70 Q-10 -140 -30 -170 M0 -70 Q10 -150 30 -190" stroke="#2d6a4f" stroke-width="7" fill="none"/>'
            '<circle cx="-30" cy="-180" r="22" fill="#ff8fab"/><circle cx="30" cy="-200" r="24" fill="#ffd166"/><circle cx="-30" cy="-180" r="8" fill="#fff"/><circle cx="30" cy="-200" r="8" fill="#fff"/></g>')


def sofa(x, y, col="#e76f51", s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-230" y="-150" width="460" height="110" rx="30" fill="{shade(col, .8)}"/>'
            f'<rect x="-250" y="-70" width="500" height="80" rx="24" fill="{col}"/><rect x="-270" y="-120" width="60" height="140" rx="26" fill="{shade(col, .9)}"/>'
            f'<rect x="210" y="-120" width="60" height="140" rx="26" fill="{shade(col, .9)}"/></g>')


# ================================================================== reel A: BG 2.70, the ocean (endless wants)
def cart_checkout_loop():
    bg = bg_rect("ccl", [(0, "#ffd6a5"), (1, "#ff8fab")])
    ph = big_phone_hand("#ffffff")
    head = '<rect x="256" y="276" width="568" height="110" fill="#ff6b6b"/>' + text(300, 345, "🛒 Cart (12)", 36, "#fff", 900, "start")
    rows = []
    for i, (name, price, col) in enumerate([("Phone 16 Pro", "₹1,29,900", "#4361ee"), ("Sneakers", "₹8,999", "#2a9d8f"), ("Smart watch", "₹24,500", "#7209b7"),
                                             ("Headphones", "₹19,990", "#f77f00"), ("Gadget #5", "₹3,499", "#e63946")]):
        y = 430 + i * 150
        rows.append(L(f"r{i}", f'<rect x="280" y="{y}" width="520" height="126" rx="18" fill="#f8f9fa"/><rect x="300" y="{y+18}" width="90" height="90" rx="14" fill="{col}"/>'
                      + text(410, y + 56, name, 30, "#212529", 800, "start") + text(410, y + 98, price, 28, "#e63946", 800, "start"), pop=.2 + i * .45))
    total = '<rect x="280" y="1200" width="520" height="110" rx="55" fill="#ffb703"/>' + text(540, 1270, "Buy now", 42, "#212529", 900)
    empty = text(540, 1420, "…still something missing?", 32, "#6c757d", 800)
    bags = [L(f"b{i}", shopping_bag(x, y, c, .9, l), pivot=(x, y), pop=1.2 + i * .3, bob=(8, 1.2, i * .3)) for i, (x, y, c, l) in
            enumerate([(130, 700, "#4361ee", "NEW"), (950, 900, "#2a9d8f", "SALE"), (130, 1200, "#7209b7", "50%")])]
    return [L("bg", bg), L("ph", ph), L("head", head), *rows, L("total", total, pivot=(540, 1255), pulse=(.04, .9, 0)), L("empty", empty, wipe=(3.0, .8)), *bags]


def neighbour_upgrade():
    sky = bg_rect("nbu", [(0, "#90e0ef"), (1, "#caf0f8")])
    houses = ('<rect x="40" y="700" width="460" height="560" fill="#ffd6a5"/><path d="M10 720 L270 520 L530 720 Z" fill="#bc4749"/>'
              '<rect x="580" y="700" width="460" height="560" fill="#e9edc9"/><path d="M550 720 L810 520 L1070 720 Z" fill="#6d597a"/>'
              + window(100, 800, 140, 140, "#bde0fe") + window(320, 800, 140, 140, "#bde0fe") + window(640, 800, 140, 140, "#bde0fe") + window(860, 800, 140, 140, "#bde0fe"))
    drive = '<rect y="1260" width="1080" height="660" fill="#adb5bd"/><rect x="535" y="1260" width="10" height="660" fill="#fff"/>'
    old = car(270, 1560, "#8d99ae", .85)
    shiny = car(820, 1560, "#e63946", .95, flip=True)
    sparkle = "".join(f'<path d="M{x} {y-24} L{x+6} {y-6} L{x+24} {y} L{x+6} {y+6} L{x} {y+24} L{x-6} {y+6} L{x-24} {y} L{x-6} {y-6} Z" fill="#fff"/>' for x, y in [(700, 1380), (930, 1420), (1000, 1340)])
    bow = '<path d="M820 1410 q-60 -60 -70 -10 q10 20 70 10 q60 -60 70 -10 q-10 20 -70 10 Z" fill="#ffd166"/>'
    F = person(260, 1860, .9, pose="stand", expr="sad", shirt="#457b9d", arm_l=10, arm_r=-10, head_tilt=14)
    G = person(940, 1860, .8, pose="stand", expr="happy", shirt="#ffb703", sex="f", arm_r=-150, arm_l=10, flip=True)
    return [L("sky", sky), L("cl", cloud(240, 300, 1.2) + cloud(820, 220, 1.0), bobx=(20, 8, 0)), L("houses", houses), L("drive", drive), L("old", old),
            L("shiny", shiny, slide=(.3, 400, 0)), L("bow", bow, pop=1.2), L("sparkle", sparkle, alpha=(.2, .8)), *person_layers(G, "happy", "g"), *person_layers(F, "idle")]


def leaky_bucket():
    bg = bg_rect("lkb", [(0, "#cdb4db"), (1, "#a2d2ff")])
    tap = '<rect x="380" y="240" width="320" height="70" rx="20" fill="#adb5bd"/><rect x="620" y="300" width="70" height="120" rx="14" fill="#adb5bd"/><rect x="500" y="200" width="80" height="50" rx="10" fill="#6c757d"/>'
    stream = '<rect x="636" y="420" width="38" height="600" fill="#48cae4" opacity=".85"/>'
    bucket = ('<path d="M420 1000 L460 1500 L850 1500 L890 1000 Z" fill="#6c757d"/><ellipse cx="655" cy="1000" rx="235" ry="46" fill="#495057"/>'
              '<ellipse cx="655" cy="1010" rx="210" ry="34" fill="#48cae4"/><path d="M420 1000 Q655 760 890 1000" stroke="#343a40" stroke-width="10" fill="none"/>')
    labels = text(655, 1260, "MORE", 70, "#f8f9fa", 900)
    holes = [(500, 1200), (560, 1360), (760, 1300), (820, 1180), (650, 1440)]
    jets = [L(f"j{i}", f'<path d="M{x} {y} Q{x + (-140 if x < 655 else 140)} {y+40} {x + (-200 if x < 655 else 200)} {y+300}" stroke="#48cae4" stroke-width="16" fill="none" stroke-linecap="round"/>'
              f'<circle cx="{x}" cy="{y}" r="12" fill="#212529"/>', alpha=(.5, .7 + i * .1)) for i, (x, y) in enumerate(holes)]
    puddle = '<ellipse cx="655" cy="1700" rx="480" ry="60" fill="#48cae4" opacity=".55"/>'
    F = person(220, 1800, 1.0, pose="stand", expr="worried", shirt="#e76f51", arm_r=-80, arm_l=10)
    tags = [L(f"t{i}", text(x, y, s, 32, "#3a0ca3", 900), pop=1 + i * .4, bob=(6, 1.5, i)) for i, (s, x, y) in enumerate([("new phone", 220, 600), ("bigger flat", 880, 640), ("more likes", 880, 820)])]
    return [L("bg", bg), PROC("rp", type="ripples", center=(655, 1700)), L("puddle", puddle, pivot=(655, 1700), pulse=(.05, 2, 0)), L("tap", tap), L("stream", stream, alpha=(.7, .5)),
            L("bucket", bucket), L("labels", labels), *jets, *tags, *person_layers(F, "nervous")]


def rivers_to_sea():
    sky = bg_rect("rts", [(0, "#ffcdb2"), (.35, "#ffb4a2"), (.5, "#e5989b"), (1, "#355070")])
    sun = sun_disc(540, 760, 150, "#fff1e6", "#ffe8d6", "rtss")
    sea = f'<defs>{lin("rtsw", [(0, "#6d8fb3"), (1, "#1d3557")])}</defs><rect y="880" width="1080" height="1040" fill="url(#rtsw)"/>'
    glint = "".join(f'<rect x="{540-w/2:.0f}" y="{y}" width="{w}" height="8" rx="4" fill="#ffe8d6" opacity=".7"/>' for y, w in [(920, 260), (980, 200), (1050, 150), (1130, 110)])
    land = ('<path d="M-50 1300 Q200 1240 360 1320 L300 1920 L-50 1920 Z" fill="#6b705c"/><path d="M1130 1260 Q880 1220 720 1320 L800 1920 L1130 1920 Z" fill="#6b705c"/>'
            '<path d="M-50 1400 Q150 1360 260 1420 L220 1920 L-50 1920 Z" fill="#a5a58d"/><path d="M1130 1380 Q920 1350 820 1420 L860 1920 L1130 1920 Z" fill="#a5a58d"/>')
    rivers = river(120, 1920, 400, 1300, 60, "#5e81ac") + river(960, 1920, 690, 1300, 60, "#5e81ac")
    shrine = ('<g transform="translate(910 1240)"><rect x="-50" y="-80" width="100" height="80" fill="#f4f1de"/><path d="M-60 -80 L0 -170 L60 -80 Z" fill="#e07a5f"/>'
              '<rect x="-14" y="-50" width="28" height="50" fill="#3d405b"/><path d="M0 -170 L0 -210 L30 -195 L0 -180" fill="#f77f00"/></g>')
    flow = [L(f"f{i}", "".join(f'<path d="M{x+dx} {y} q10 -20 20 0" stroke="#d8e2dc" stroke-width="4" fill="none"/>' for dx in (0, 40)),
              drift=(vx, -60), alpha=(.2, 1.2)) for i, (x, y, vx) in enumerate([(160, 1800, 25), (260, 1600, 20), (880, 1800, -25), (780, 1600, -20)])]
    return [L("sky", sky), L("sun", sun, pivot=(540, 760), pulse=(.03, 4, 0)), L("birds", bird(300, 500, 1.1) + bird(380, 540, .8) + bird(760, 460, .9), drift=(14, 0)),
            L("sea", sea), L("glint", glint, alpha=(.4, 2)), L("w1", waves(1000, "#4a6fa5", 10, 10), bobx=(20, 6, 0), alpha=(.5, 4)), L("land", land), L("rivers", rivers),
            *flow, L("shrine", shrine), PROC("rp", type="ripples", center=(540, 1240))]


def krishna_sea_cliff():
    sky = bg_rect("ksc", [(0, "#0b2545"), (.45, "#13315c"), (.7, "#8da9c4"), (1, "#eef4ed")])
    stars = stars_field(50, 71, (0, 0, 1080, 600))
    moon = '<circle cx="820" cy="380" r="70" fill="#fff8e1"/>' + glow(820, 380, 220, "#fff8e1", .35, "kscm")
    sea = f'<defs>{lin("kscw", [(0, "#3e6990"), (1, "#0b2545")])}</defs><rect y="1000" width="1080" height="920" fill="url(#kscw)"/>'
    path = "".join(f'<rect x="{820-w/2:.0f}" y="{y}" width="{w}" height="6" rx="3" fill="#fff8e1" opacity=".6"/>' for y, w in [(1030, 160), (1080, 120), (1140, 90), (1220, 60)])
    cliff = '<path d="M-50 1920 L-50 1300 Q200 1240 460 1290 Q620 1320 700 1400 Q760 1500 700 1920 Z" fill="#344e41"/><path d="M-50 1330 Q200 1270 460 1316 Q600 1340 680 1420" stroke="#588157" stroke-width="20" fill="none"/>'
    rivers = river(1000, 1920, 900, 1260, 30, "#6d9dc5")
    K = krishna(300, 1330, .95, pose="bless")
    A = arjuna(560, 1360, .7, flip=True)
    return [L("sky", sky), L("stars", stars), PROC("tw", type="twinkle", n=40, color=(255, 255, 230), region=(0, 0, 1080, 700)), L("moon", moon, pivot=(820, 380), pulse=(.03, 4, 0)),
            L("sea", sea), L("path", path, alpha=(.4, 2)), L("w1", waves(1100, "#2c5d8a", 12, 9), bobx=(24, 7, 0)), L("rivers", rivers), L("w2", waves(1500, "#1d4e7a", 16, 7), bobx=(30, 5, 1)),
            L("cliff", cliff), *a_layers(A), *k_layers(K, (300, 1330)), PROC("sparks", type="sparks", n=24, color=(220, 235, 255), region=(120, 600, 600, 1300))]


def buy_button_pause():
    bg = room("#f8edeb", "#fae1dd", "#d8a48f", 1300)
    d = desk(1300, "#b5838d", "#e5989b")
    lap = laptop(540, 1290, "#ffffff", 1.6)
    btn = '<rect x="400" y="1040" width="280" height="70" rx="35" fill="#ffb703"/>' + text(540, 1088, "Buy now", 34, "#212529", 900)
    item = '<rect x="420" y="900" width="120" height="120" rx="16" fill="#4361ee"/>' + text(620, 950, "₹19,990", 30, "#e63946", 900) + text(620, 990, "Headphones", 24, "#495057", 700)
    hand = '<g transform="translate(700 1250)"><rect x="-40" y="-150" width="80" height="180" rx="36" fill="#d39a6e"/><rect x="-14" y="-200" width="28" height="80" rx="14" fill="#d39a6e"/></g>'
    hour = ('<g transform="translate(220 1150)"><rect x="-70" y="-160" width="140" height="18" fill="#7f5539"/><rect x="-70" y="0" width="140" height="18" fill="#7f5539"/>'
            '<path d="M-56 -142 L56 -142 L8 -72 L56 0 L-56 0 L-8 -72 Z" fill="#caf0f8" stroke="#7f5539" stroke-width="5"/><path d="M-30 -120 L30 -120 L0 -80 Z" fill="#e9c46a"/><path d="M-36 0 Q0 -30 36 0 Z" fill="#e9c46a"/></g>')
    note = sticky(860, 820, "wait 1 day", "#b9fbc0", 6, 1.1)
    cart = text(860, 1080, "→ wishlist", 30, "#2d6a4f", 900)
    return [L("bg", bg), L("note", note, pivot=(860, 820), pop=1.6, sway=(3, 2, 0)), L("d", d), L("lap", lap), L("item", item), L("btn", btn),
            L("hand", hand, slide=(.2, 0, 120), bob=(10, 2.2, 0)), L("hour", hour, pivot=(220, 1070), sway=(4, 3, 0)), L("cart", cart, wipe=(2.2, .7))]


def enough_shelf():
    bg = room("#e9f5db", "#dde5b6", "#a98467", 1450)
    shelf = "".join(f'<rect x="120" y="{y}" width="840" height="24" rx="6" fill="#7f5539"/>' for y in (620, 920, 1220))
    items = [("#457b9d", 200, 620, '<rect x="-40" y="-150" width="80" height="150" fill="#457b9d"/><rect x="40" y="-130" width="60" height="130" fill="#e63946"/><rect x="100" y="-160" width="50" height="160" fill="#2a9d8f"/>'),
             ("", 560, 620, mug(0, 0, "#f4a261")), ("", 820, 620, plant(0, 0, .9, "#bc6c25", "#52b788")),
             ("", 260, 920, '<rect x="-90" y="-150" width="180" height="150" rx="8" fill="#fff"/><rect x="-74" y="-134" width="148" height="100" fill="#90e0ef"/><circle cx="-20" cy="-90" r="24" fill="#ffd166"/>'),
             ("", 600, 920, '<circle cx="0" cy="-70" r="70" fill="#e76f51"/><path d="M-70 -70 Q0 -20 70 -70 M0 -140 L0 0" stroke="#fff" stroke-width="5" fill="none"/>'),
             ("", 840, 920, '<rect x="-60" y="-120" width="120" height="120" rx="10" fill="#ffafcc"/>' + text(0, -50, "♪", 60, "#fff", 900)),
             ("", 300, 1220, '<path d="M-100 0 L-80 -60 L80 -60 L100 0 Z" fill="#2b2d42"/><ellipse cx="60" cy="-6" rx="30" ry="12" fill="#e9ecef"/>'),
             ("", 700, 1220, book_open(0, 0, .8, "#6a4c93"))]
    lays = [L(f"i{i}", f'<g transform="translate({x} {y})">{svg}</g>', pop=.2 + i * .25) for i, (_, x, y, svg) in enumerate(items)]
    ticks = [L(f"k{i}", tick(x, y, .9, "#2d6a4f"), pop=1.8 + i * .25) for i, (x, y) in enumerate([(260, 460), (560, 500), (820, 420), (420, 780), (840, 780), (500, 1120)])]
    F = person(540, 1880, 1.05, pose="stand", expr="happy", shirt="#52b788", sex="f", style="bun", arm_r=-30, arm_l=10)
    word = text(540, 300, "Enough.", 80, "#283618", 900)
    return [L("bg", bg), L("shelf", shelf), *lays, *ticks, L("word", word, wipe=(3, .8)), *person_layers(F, "happy")]


def beach_rock_calm():
    sky = bg_rect("brc", [(0, "#ffafcc"), (.4, "#ffc8dd"), (.6, "#bde0fe"), (1, "#457b9d")])
    sun = sun_disc(540, 900, 160, "#fff4e6", "#ffe5d9", "brcs")
    sea = f'<defs>{lin("brcw", [(0, "#a2d2ff"), (1, "#1d3557")])}</defs><rect y="960" width="1080" height="960" fill="url(#brcw)"/>'
    sand = '<path d="M-50 1600 Q540 1500 1130 1600 L1130 1920 L-50 1920 Z" fill="#f2cc8f"/>'
    rock = '<path d="M300 1660 Q330 1520 540 1510 Q760 1520 800 1660 Z" fill="#6c757d"/><path d="M360 1600 Q540 1540 720 1600" stroke="#adb5bd" stroke-width="8" fill="none"/>'
    F = person(620, 1520, .85, pose="sit", expr="calm", shirt="#ffffff", arm_l=-20, arm_r=20, eyes_closed=True)
    wants = [L(f"w{i}", text(x, y, s, 30, "#fff", 800), drift=(0, 50), alpha=(.2, 2 + i * .3)) for i, (s, x, y) in enumerate([("want", 200, 300), ("more", 860, 260), ("next", 520, 220), ("upgrade", 780, 520)])]
    return [L("sky", sky), L("sun", sun, pivot=(540, 900), pulse=(.03, 4, 0)), *wants, L("sea", sea), L("w1", waves(1100, "#8ecae6", 10, 9), bobx=(20, 6, 0)),
            L("w2", waves(1350, "#5390d9", 14, 7), bobx=(26, 5, 1)), L("w3", waves(1560, "#caf0f8", 12, 6), bob=(10, 3, 0), alpha=(.6, 3)), L("sand", sand), L("rock", rock), *person_layers(F, "idle"),
            PROC("rp", type="ripples", center=(540, 1450))]


# ================================================================== reel B: BG 12.18, alike in praise and blame
def comment_whiplash():
    bg = bg_rect("cwh", [(0, "#3a0ca3"), (1, "#7209b7")])
    ph = big_phone_hand("#fafafa")
    post = '<rect x="280" y="300" width="520" height="360" rx="20" fill="#cdb4db"/><circle cx="540" cy="440" r="90" fill="#ffafcc"/>' + text(540, 620, "my first song 🎤", 30, "#3a0ca3", 900)
    cm = [("Amazing!! 😍", "#d8f3dc", "#2d6a4f"), ("This is terrible 👎", "#ffccd5", "#9d0208"), ("Genius 🔥", "#d8f3dc", "#2d6a4f"), ("Unfollow.", "#ffccd5", "#9d0208")]
    cms = [L(f"c{i}", f'<rect x="280" y="{700+i*170}" width="520" height="140" rx="20" fill="{bgc}"/><circle cx="330" cy="{770+i*170}" r="30" fill="#adb5bd"/>'
              + text(380, 782 + i * 170, t, 32, tc, 800, "start"), pop=.3 + i * .6) for i, (t, bgc, tc) in enumerate(cm)]
    hearts = [L(f"h{i}", heart(x, y, 1.0, "#ff4d6d"), drift=(0, -60), alpha=(.3, 1.4)) for i, (x, y) in enumerate([(140, 900), (950, 700)])]
    thumbs = [L(f"t{i}", text(x, y, "👎", 80, "#fff"), pivot=(x, y - 30), pop=1 + i * .6, bob=(10, .6, i)) for i, (x, y) in enumerate([(140, 1300), (950, 1150)])]
    return [L("bg", bg), L("ph", ph), L("post", post), *cms, *hearts, *thumbs]


def praise_snub_week():
    bg = room("#edf2f4", "#e5e8ea", "#8d99ae", 1250)
    split = '<rect x="536" y="0" width="8" height="1920" fill="#2b2d42"/>'
    labs = ('<rect x="80" y="120" width="380" height="100" rx="20" fill="#2a9d8f"/>' + text(270, 190, "MONDAY", 50, "#fff", 900)
            + '<rect x="620" y="120" width="380" height="100" rx="20" fill="#6c757d"/>' + text(810, 190, "TUESDAY", 50, "#fff", 900))
    boss1 = person(160, 1500, .85, pose="stand", expr="happy", shirt="#6a4c93", sex="f", style="bun", arm_r=-120, arm_l=10)
    me1 = person(400, 1500, .85, pose="stand", expr="happy", shirt="#ffb703", arm_l=10, arm_r=-10, flip=True)
    boss2 = person(880, 1500, .85, pose="stand", expr="focused", shirt="#6a4c93", sex="f", style="bun", arm_l=-40, arm_r=-40, flip=True)
    me2 = person(660, 1500, .85, pose="stand", expr="sad", shirt="#ffb703", arm_l=10, arm_r=-10, head_tilt=10)
    star = '<path d="M270 400 l26 60 l64 6 l-48 42 l14 62 l-56 -32 l-56 32 l14 -62 l-48 -42 l64 -6 Z" fill="#ffd166"/>'
    praise = bubble(110, 560, 320, 110, ["Great job!"], "#2a9d8f", "#2a9d8f", 42)
    ph = phone(860, 1130, 70, 120, "#9ad1ff")
    dots = text(700, 800, "…", 120, "#6c757d", 900)
    return [L("bg", bg), L("labs", labs), L("star", star, pivot=(270, 470), pop=.6, rotate=20), L("praise", praise, pop=.4),
            *person_layers(boss1, "happy", "b1"), *person_layers(me1, "happy", "m1"), L("split", split),
            *person_layers(boss2, "typing", "b2"), L("ph", ph), *person_layers(me2, "idle", "m2"), L("dots", dots, alpha=(.2, 1.2))]


def mood_dial():
    bg = bg_rect("mdl", [(0, "#ffd166"), (.5, "#f8f9fa"), (1, "#8ecae6")])
    dial = ('<circle cx="540" cy="760" r="330" fill="#fff" stroke="#2b2d42" stroke-width="16"/>'
            '<path d="M260 760 A280 280 0 0 1 540 480" stroke="#ef476f" stroke-width="40" fill="none"/><path d="M540 480 A280 280 0 0 1 820 760" stroke="#118ab2" stroke-width="40" fill="none"/>'
            + text(330, 700, "😊", 70, "#fff") + text(750, 700, "😞", 70, "#fff") + text(540, 980, "MY MOOD", 40, "#2b2d42", 900))
    needle = '<path d="M540 760 L530 760 L540 470 L550 760 Z" fill="#212529"/><circle cx="540" cy="760" r="30" fill="#212529"/>'
    hands = [L(f"hd{i}", f'<g transform="translate({x} {y}) rotate({r})"><rect x="-30" y="-20" width="200" height="60" rx="30" fill="{c}"/>'
                         f'<circle cx="0" cy="10" r="36" fill="{c}"/></g>' + text(x + (60 if x < 540 else -60), y + 120, lab, 32, "#2b2d42", 900), pop=.3 + i * .4)
             for i, (x, y, r, c, lab) in enumerate([(80, 500, 30, "#d39a6e", "\"Love it!\""), (1000, 500, 150, "#c68a5e", "\"Meh.\""), (80, 1060, -20, "#c68a5e", "\"Wrong!\"")])]
    F = person(540, 1880, 1.0, pose="stand", expr="worried", shirt="#06d6a0", arm_l=20, arm_r=-20)
    return [L("bg", bg), L("dial", dial), L("needle", needle, pivot=(540, 760), sway=(70, 1.6, 0)), *hands, *person_layers(F, "nervous")]


def sun_snow_peak():
    sky = bg_rect("ssp", [(0, "#a2d2ff"), (.5, "#e0f2fe"), (1, "#f1faee")])
    sun = sun_disc(240, 380, 120, "#fff3b0", "#ffe066", "ssps")
    clouds = cloud(820, 360, 1.3, "#adb5bd") + cloud(940, 470, .9, "#ced4da")
    mtn = mountain_range(1400, "#6c757d", [(120, 1000), (540, 620), (900, 980)], "#fff")
    temple = ('<g transform="translate(540 740)"><rect x="-70" y="-40" width="140" height="80" fill="#f4f1de"/><path d="M-80 -40 L0 -150 L80 -40 Z" fill="#e07a5f"/>'
              '<rect x="-18" y="0" width="36" height="40" fill="#3d405b"/><path d="M0 -150 L0 -200 L40 -184 L0 -170" fill="#f77f00"/></g>')
    left = '<path d="M-50 1920 L-50 1380 Q270 1300 540 1400 L540 1920 Z" fill="#95d5b2"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#ffd166"/>' for x, y in [(100, 1560), (240, 1650), (380, 1520), (160, 1780), (440, 1720)])
    right = '<path d="M540 1920 L540 1400 Q810 1300 1130 1380 L1130 1920 Z" fill="#e9ecef"/>' + tree(800, 1700, 260, "#dee2e6") + tree(1000, 1650, 200, "#dee2e6")
    steps = "".join(f'<rect x="{520-i*6}" y="{900+i*70}" width="{40+i*12}" height="16" rx="6" fill="#f4f1de"/>' for i in range(7))
    return [L("sky", sky), L("sun", sun, pivot=(240, 380), pulse=(.04, 3, 0)), L("clouds", clouds, bobx=(16, 7, 0)), L("mtn", mtn), L("steps", steps), L("temple", temple),
            L("left", left), L("right", right), L("snow", snow(5, 40, (560, 300, 1080, 1900)), drift=(0, 70)), PROC("sparks", type="sparks", n=20, color=(255, 230, 150), region=(0, 300, 520, 1400))]


def krishna_two_seasons():
    sky = '<rect width="540" height="1920" fill="#ffd6a5"/><rect x="540" width="540" height="1920" fill="#bcd4e6"/>'
    halo = glow(540, 900, 600, "#fff", .5, "k2sh")
    sun = sun_disc(200, 380, 110, "#fff3b0", "#ffe066", "k2ss")
    moon = '<circle cx="880" cy="380" r="80" fill="#f8f9fa"/><circle cx="910" cy="360" r="70" fill="#bcd4e6"/>'
    hill = '<path d="M-50 1920 L-50 1420 Q540 1220 1130 1420 L1130 1920 Z" fill="#7f9c96"/><path d="M540 1290 Q840 1300 1130 1420 L1130 1920 L540 1920 Z" fill="#e9ecef"/>'
    K = krishna(540, 1340, 1.0, pose="bless")
    A = arjuna(820, 1440, .62, flip=True)
    leaves = [L(f"lf{i}", f'<ellipse cx="{x}" cy="{y}" rx="16" ry="7" fill="#f77f00" transform="rotate(30 {x} {y})"/>', drift=(30, 60), alpha=(.3, 2)) for i, (x, y) in enumerate([(80, 600), (300, 500), (160, 900), (420, 760)])]
    return [L("sky", sky), L("halo", halo, pivot=(540, 900), pulse=(.04, 4, 0)), L("sun", sun, pivot=(200, 380), pulse=(.04, 3, 0)), L("moon", moon), *leaves,
            L("snow", snow(9, 30, (560, 200, 1080, 1300)), drift=(0, 60)), L("hill", hill), *a_layers(A), *k_layers(K, (540, 1340)),
            PROC("sparks", type="sparks", n=24, color=(255, 240, 200), region=(300, 500, 800, 1300))]


def read_once_close():
    bg = room("#f1faee", "#e8f1ec", "#a8dadc", 1300)
    d = desk(1300, "#457b9d", "#a8dadc")
    lap = laptop(560, 1290, "#ffffff", 1.4)
    cards = [L("good", '<rect x="200" y="420" width="300" height="200" rx="20" fill="#d8f3dc"/>' + text(350, 500, "\"Brilliant!\"", 34, "#2d6a4f", 900) + text(350, 560, "→ keep going", 26, "#2d6a4f", 700),
               pop=.3, slide=(2.4, 0, 420)),
            L("bad", '<rect x="580" y="420" width="300" height="200" rx="20" fill="#ffccd5"/>' + text(730, 500, "\"Too long.\"", 34, "#9d0208", 900) + text(730, 560, "→ trim it", 26, "#9d0208", 700),
              pop=.7, slide=(2.6, 0, 420))]
    box = '<rect x="380" y="900" width="320" height="200" rx="16" fill="#e9c46a"/><rect x="360" y="880" width="360" height="40" rx="10" fill="#f4a261"/>' + text(540, 1020, "LEARNED", 36, "#6b4226", 900)
    note = sticky(880, 900, "learn, let go", "#ffd166", 8, 1.0)
    F = person(240, 1800, 1.0, pose="sit", expr="calm", shirt="#1d3557", sex="f", arm_r=-50, arm_l=-55, flip=False)
    return [L("bg", bg), *cards, L("box", box), L("note", note, pivot=(880, 900), pop=2.6), L("d", d), L("lap", lap), *person_layers(F, "typing")]


def same_smile_door():
    bg = room("#fefae0", "#faedcd", "#d4a373", 1500)
    door = '<rect x="400" y="560" width="280" height="940" fill="#7f5539"/><rect x="420" y="580" width="240" height="900" fill="#fff8e7"/><circle cx="640" cy="1040" r="12" fill="#b8861f"/>'
    mat = '<rect x="380" y="1500" width="320" height="40" rx="10" fill="#bc6c25"/>' + text(540, 1530, "WELCOME", 26, "#fff", 900)
    host = person(540, 1500, .95, pose="stand", expr="happy", shirt="#2a9d8f", arm_l=40, arm_r=-40)
    friend = person(190, 1640, .9, pose="stand", expr="happy", shirt="#ffb703", sex="f", arm_r=-40, arm_l=10)
    critic = person(890, 1640, .9, pose="stand", expr="angry", shirt="#495057", arm_l=10, arm_r=-10, flip=True)
    labf = text(190, 1000, "friend", 36, "#2d6a4f", 900)
    labc = text(890, 1000, "critic", 36, "#9d0208", 900)
    tea = mug(380, 1290, "#e76f51") + mug(700, 1290, "#e76f51")
    eq = text(540, 400, "=", 140, "#6b4226", 900)
    return [L("bg", bg), L("door", door), L("mat", mat), L("eq", eq, pop=1.6), L("labf", labf, pop=.4), L("labc", labc, pop=.8), *person_layers(friend, "happy", "f"),
            *person_layers(critic, "idle", "c"), *person_layers(host, "happy"), L("tea", tea, pop=1.2)]


def balcony_weather():
    sky_l = '<rect width="1080" height="1920" fill="#ffd166"/>'
    sky_r = '<rect width="1080" height="1920" fill="#577590"/>'
    city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1300-y}" fill="#4d5a6b" opacity=".6"/>' for x, y, w in [(0, 700, 200), (220, 600, 180), (420, 760, 160), (600, 640, 200), (820, 720, 260)])
    rail = '<rect y="1300" width="1080" height="620" fill="#e9ecef"/>' + "".join(f'<rect x="{x}" y="1120" width="16" height="200" fill="#495057"/>' for x in range(30, 1080, 80)) + '<rect y="1110" width="1080" height="24" fill="#495057"/>'
    mat = '<ellipse cx="540" cy="1760" rx="360" ry="50" fill="#9b5de5"/>'
    F = person(600, 1760, 1.0, pose="sit", expr="calm", shirt="#f15bb5", sex="f", style="bun", arm_l=-90, arm_r=90, eyes_closed=True)
    pot = flower_pot(170, 1700, 1.2)
    sun = sun_disc(240, 380, 120, "#fff3b0", "#ffe066", "blws")
    cl = cloud(820, 420, 1.3, "#adb5bd")
    return [L("sky_r", sky_r), L("sky_l", sky_l, alpha=(0, 6)), L("sun", sun, pivot=(240, 380), pulse=(.04, 3, 0)), L("cl", cl, bobx=(24, 6, 0)),
            PROC("rain", type="rain", n=60, color=(210, 225, 255), region=(540, 0, 1080, 1300)), L("city", city), L("rail", rail), L("mat", mat), L("pot", pot, pivot=(170, 1700), sway=(2, 3, 0)),
            *person_layers(F, "idle"), PROC("breath", type="breath", center=(560, 1300))]


# ================================================================== reel C: BG 18.66, take refuge, do not grieve
def boulder_backpack():
    bg = bg_rect("bbp", [(0, "#adb5bd"), (1, "#495057")])
    road = '<path d="M300 1920 L480 1000 L600 1000 L780 1920 Z" fill="#6c757d"/><rect x="530" y="1100" width="20" height="80" fill="#e9ecef"/><rect x="525" y="1300" width="30" height="110" fill="#e9ecef"/>'
    F = person(540, 1820, 1.05, pose="stand", expr="sad", shirt="#e76f51", arm_l=24, arm_r=-24, head_tilt=10)
    hx, hy = F.piv["neck"]
    rocks = [L(f"r{i}", boulder(x, y, r, c, lab), pivot=(x, y), pop=.3 + i * .35, bob=(4, 2 + i * .2, i))
             for i, (x, y, r, c, lab) in enumerate([(540, hy - 190, 190, "#6d597a", "BILLS"), (310, hy - 330, 130, "#355070", "DEADLINES"), (770, hy - 330, 120, "#b56576", "EMI"),
                                                    (540, hy - 470, 150, "#e56b6f", "EXPECTATIONS"), (330, hy - 560, 95, "#457b9d", "FAMILY"), (750, hy - 570, 95, "#2a9d8f", "WORK")])]
    straps = f'<path d="M{hx-50} {hy+50} L{hx-56} {hy+220} M{hx+50} {hy+50} L{hx+56} {hy+220}" stroke="#3d2817" stroke-width="16"/>'
    sweat = '<path d="M620 1180 q12 22 0 32 q-12 -10 0 -32 Z" fill="#90e0ef"/>'
    return [L("bg", bg), L("road", road), *rocks, *person_layers(F, "nervous", extra={"torso": {"pivot": F.piv["hip"], "bob": (6, 1.6, 0)}}), L("straps", straps), L("sweat", sweat, drift=(0, 40), alpha=(.2, 1))]


def three_am_bills():
    bg = room("#22223b", "#2b2d42", "#1b1b2f", 1300)
    win = window(640, 200, 360, 440, "#0d1b2a", "#4a4e69", star_dots([(720, 300, 3), (900, 280, 2), (950, 520, 3)]))
    clk = clock_face(240, 420, 120, 90, 0, "#e9ecef", "#22223b") + text(240, 600, "3:00 AM", 36, "#e9ecef", 900)
    lamp_glow = glow(540, 1200, 460, "#ffd166", .35, "tabg")
    tbl = table(1300, "#6d597a", "#4a3f5c")
    bills = [L(f"b{i}", f'<rect x="{x-80}" y="{y-110}" width="160" height="220" fill="#f8f9fa" transform="rotate({r} {x} {y})"/>'
               f'<rect x="{x-60}" y="{y-80}" width="120" height="14" fill="#adb5bd" transform="rotate({r} {x} {y})"/>' + text(x, y + 60, lab, 30, "#d00000", 900), pivot=(x, y), pop=.2 + i * .3)
             for i, (x, y, r, lab) in enumerate([(240, 1200, -10, "DUE"), (420, 1180, 6, "₹₹₹"), (800, 1190, -4, "LATE"), (960, 1220, 12, "DUE")])]
    calc = '<rect x="560" y="1110" width="150" height="190" rx="14" fill="#343a40"/><rect x="576" y="1126" width="118" height="44" fill="#b7e4c7"/>' + text(635, 1162, "-4,200", 26, "#1b4332", 900)
    F = person(560, 1860, 1.0, pose="sit", expr="worried", shirt="#4895ef", arm_r=-70, arm_l=-80, flip=True, head_tilt=-8)
    worst = [L(f"w{i}", text(x, y, t, 34, "#ffadad", 800), alpha=(.3, 1.4 + i * .2), bob=(6, 2, i)) for i, (t, x, y) in enumerate([("what if…", 300, 820), ("what if…", 760, 760), ("what if…", 540, 940)])]
    return [L("bg", bg), L("win", win), L("clk", clk), L("lamp_glow", lamp_glow, pivot=(540, 1200), pulse=(.04, 2, 0)), *worst, *person_layers(F, "nervous"), L("tbl", tbl), *bills, L("calc", calc)]


def plate_juggler():
    bg = bg_rect("plj", [(0, "#ffbe0b"), (1, "#fb5607")])
    F = person(540, 1820, 1.1, pose="stand", expr="worried", shirt="#3a86ff", arm_l=150, arm_r=-150)
    labels = [("job", 220, 600), ("kids", 420, 380), ("rent", 660, 380), ("parents", 860, 600), ("health", 540, 220), ("friends", 160, 900), ("home", 920, 900)]
    plates = [L(f"p{i}", plate(x, y, 80, "#f8f9fa") + text(x, y + 70, t, 34, "#fff", 900), pivot=(x, y), bob=(40, 1.1 + i * .07, i * .2), sway=(12, .9, i)) for i, (t, x, y) in enumerate(labels)]
    sticks = "".join(f'<line x1="{x}" y1="{y+20}" x2="{x + (40 if x < 540 else -40)}" y2="{y+300}" stroke="#fff" stroke-width="4" stroke-dasharray="8 10" opacity=".5"/>' for t, x, y in labels[:4])
    crack = '<path d="M870 1700 L900 1640 L880 1620 L910 1560" stroke="#212529" stroke-width="5" fill="none"/>' + plate(900, 1740, 80, "#f8f9fa")
    alone = text(540, 1890, "all alone", 36, "#fff", 900)
    return [L("bg", bg), L("sticks", sticks), *plates, *person_layers(F, "nervous"), L("crack", crack, pop=2.2), L("alone", alone, wipe=(2.6, .6))]


def kurukshetra_dusk():
    sky = bg_rect("kkd", [(0, "#14213d"), (.4, "#5f0f40"), (.7, "#9a031e"), (1, "#fb8b24")])
    sun = '<circle cx="540" cy="1080" r="200" fill="#ffb703" opacity=".9"/>' + glow(540, 1080, 520, "#ffb703", .5, "kkds")
    ground = '<rect y="1140" width="1080" height="780" fill="#2b0a1a"/>'
    flags = "".join(f'<rect x="{x}" y="{y}" width="5" height="{1140-y}" fill="#3d0d22"/><path d="M{x+5} {y} l40 12 l-40 14 Z" fill="#3d0d22"/>' for x, y in
                    [(60, 980), (140, 1010), (220, 990), (840, 990), (920, 1010), (1000, 980), (300, 1030), (760, 1030)])
    sil = "#1f0712"
    ch = chariot(560, 1330, .8, silhouette=sil)
    horses = horse_silhouette(250, 1320, .72, sil) + horse_silhouette(170, 1330, .74, sil)
    conch_glow = glow(540, 700, 260, "#fff3c4", .3, "kkdc")
    return [L("sky", sky), L("sun", sun, pivot=(540, 1080), pulse=(.02, 4, 0)), L("birds", bird(220, 500, 1.1, "#14213d") + bird(300, 540, .8, "#14213d") + bird(800, 420, 1.0, "#14213d"), drift=(16, -3)),
            L("conch_glow", conch_glow, pivot=(540, 700), pulse=(.06, 3, 0)), L("flags", flags, bobx=(4, 6, 0)), L("ground", ground), L("horses", horses, bob=(3, 2, 0)), L("chariot", ch),
            PROC("dust", type="dust", n=50, color=(255, 190, 140), region=(0, 1000, 1080, 1600))]


def krishna_refuge_dusk():
    sky = bg_rect("krd", [(0, "#240046"), (.45, "#5a189a"), (.8, "#ff6d00"), (1, "#ff9e00")])
    halo = glow(380, 980, 560, "#ffd166", .55, "krdh")
    rays = "".join(f'<path d="M380 900 L{380+1500*math.cos(math.radians(a-2)):.0f} {900+1500*math.sin(math.radians(a-2)):.0f} L{380+1500*math.cos(math.radians(a+2)):.0f} {900+1500*math.sin(math.radians(a+2)):.0f} Z" fill="#fff3c4" opacity=".12"/>' for a in range(0, 360, 18))
    ground = '<path d="M-50 1500 Q540 1440 1130 1500 L1130 1920 L-50 1920 Z" fill="#3c096c"/>'
    wheel = '<circle cx="880" cy="1460" r="170" fill="none" stroke="#7b2cbf" stroke-width="22"/>' + "".join(f'<line x1="880" y1="1460" x2="{880+165*math.cos(math.radians(a)):.0f}" y2="{1460+165*math.sin(math.radians(a)):.0f}" stroke="#7b2cbf" stroke-width="10"/>' for a in range(0, 360, 30))
    bow = '<path d="M700 1780 Q760 1700 960 1730" stroke="#7a4a1d" stroke-width="12" fill="none"/>'
    K = krishna(380, 1620, 1.05, pose="bless")
    A = arjuna(700, 1640, .85, flip=True)
    return [L("sky", sky), L("rays", rays, pivot=(380, 900), rotate=3), L("halo", halo, pivot=(380, 980), pulse=(.05, 4, 0)), L("ground", ground), L("wheel", wheel), L("bow", bow),
            *a_layers(A), *k_layers(K, (380, 1620)), PROC("sparks", type="sparks", n=40, color=(255, 220, 150), region=(100, 500, 800, 1600))]


def bag_down_bench():
    sky = bg_rect("bdb", [(0, "#ffcad4"), (.5, "#ffe5d9"), (1, "#d8e2dc")])
    sun = sun_disc(800, 640, 140, "#fff8e7", "#fff1d6", "bdbs")
    park = '<rect y="1300" width="1080" height="620" fill="#95d5b2"/><path d="M-50 1320 Q540 1250 1130 1320 L1130 1360 L-50 1360 Z" fill="#74c69d"/>'
    trees = tree(140, 1320, 420, "#52b788") + tree(980, 1320, 380, "#40916c")
    bench = '<rect x="260" y="1440" width="560" height="30" rx="10" fill="#7f5539"/><rect x="260" y="1360" width="560" height="26" rx="10" fill="#7f5539"/><rect x="290" y="1470" width="20" height="160" fill="#495057"/><rect x="770" y="1470" width="20" height="160" fill="#495057"/>'
    F = person(560, 1640, 1.0, pose="sit", expr="calm", shirt="#e76f51", arm_l=-20, arm_r=20, eyes_closed=True)
    bag = '<g transform="translate(860 1680)"><rect x="-80" y="-180" width="160" height="200" rx="30" fill="#6d597a"/><rect x="-60" y="-120" width="120" height="60" rx="14" fill="#5a4a68"/></g>'
    rocks = "".join(boulder(x, y, r, "#adb5bd", "") for x, y, r in [(780, 1750, 40), (930, 1760, 34)])
    return [L("sky", sky), L("sun", sun, pivot=(800, 640), pulse=(.03, 4, 0)), L("birds", bird(260, 420, 1.0) + bird(330, 460, .7), drift=(14, 0)), L("park", park), L("trees", trees, pivot=(540, 1320), sway=(1, 4, 0)),
            L("bench", bench), *person_layers(F, "idle"), L("bag", bag, slide=(.2, -200, -160)), L("rocks", rocks, pop=1.4), PROC("breath", type="breath", center=(500, 1150))]


def window_diya_prayer():
    bg = room("#1b263b", "#22304a", "#0d1b2a", 1350)
    win = window(260, 260, 560, 700, "#14213d", "#e0e1dd", star_dots([(340, 360, 3), (560, 320, 2), (720, 420, 3), (460, 520, 2)]) + '<circle cx="680" cy="420" r="50" fill="#fff8e1"/>')
    sill = '<rect x="200" y="960" width="680" height="40" rx="8" fill="#e0e1dd"/>'
    halo = glow(540, 900, 380, "#ffb347", .55, "wdph")
    dy = diya(540, 950, 1.4)
    fl = flame(540, 900, 1.4)
    F = person(560, 1820, 1.05, pose="stand", expr="calm", shirt="#f4a261", sex="f", arm_l=-30, arm_r=30, eyes_closed=True)
    list_ = '<rect x="90" y="1100" width="200" height="240" rx="10" fill="#f8f9fa" transform="rotate(-6 190 1220)"/>' + text(190, 1180, "done ✓", 30, "#2d6a4f", 900) + text(190, 1240, "my part", 26, "#495057", 700)
    return [L("bg", bg), L("win", win), L("sill", sill), L("halo", halo, pivot=(540, 900), pulse=(.05, 3, 0)), L("dy", dy), L("fl", fl, pivot=(540, 900), sway=(3, 1.2, 0)),
            L("list", list_, pop=1.0), *person_layers(F, "idle"), PROC("dust", type="dust", n=20, color=(255, 210, 140), region=(300, 600, 800, 1200))]


def sofa_lift_friends():
    bg = room("#caf0f8", "#bde0fe", "#ced4da", 1500)
    boxes = parcel(150, 1500, 180, 160, "#c8a27a", "#a47148", "BOOKS") + parcel(900, 1500, 160, 200, "#c8a27a", "#a47148", "KITCHEN")
    A = person(260, 1800, .95, pose="stand", expr="happy", shirt="#ef476f", arm_l=-150, arm_r=150)
    B = person(820, 1800, .95, pose="stand", expr="happy", shirt="#118ab2", sex="f", arm_l=-150, arm_r=150, flip=True)
    so = sofa(540, 1240, "#ffd166", 1.0)
    ht = [L(f"h{i}", heart(x, y, .9, "#ff4d6d"), drift=(0, -50), alpha=(.3, 1.6 + i * .2)) for i, (x, y) in enumerate([(540, 900), (420, 820), (660, 860)])]
    banner = text(540, 400, "\"I've got this side!\"", 46, "#1d3557", 900)
    return [L("bg", bg), L("boxes", boxes), L("banner", banner, pop=.8), *person_layers(A, "happy", "a"), *person_layers(B, "happy", "b"), L("so", so, pivot=(540, 1200), bob=(10, 1.8, 0)), *ht]


# ================================================================== reel D: BG 2.11, the wise do not grieve
def advice_video_call():
    bg = room("#fff1e6", "#fde2e4", "#cdb4db", 1350)
    mon = monitor(120, 300, 840, 640, "#bde0fe",
                  '<rect x="140" y="320" width="800" height="600" fill="#a2d2ff"/>')
    friend = person(540, 1060, .7, pose="stand", expr="sad", shirt="#9d4edd", sex="f", arm_l=10, arm_r=-10, head_tilt=10)
    tear = '<path d="M520 690 q8 16 0 24 q-8 -8 0 -24 Z" fill="#48cae4"/>'
    d = desk(1350, "#b08968", "#ddb892")
    me = person(400, 1880, 1.0, pose="sit", expr="happy", shirt="#ffb703", arm_r=-60, arm_l=-60, flip=False)
    adv = bubble(560, 1000, 440, 140, ["Don't worry,", "it'll be okay!"], "#2a9d8f", "#2a9d8f", 38)
    return [L("bg", bg), L("mon", mon), *person_layers(friend, "idle", "f"), L("tear", tear, drift=(0, 30), alpha=(.2, 1.2)), L("adv", adv, pop=.8), L("d", d), *person_layers(me, "happy")]


def own_spiral_floor():
    bg = bg_rect("osf", [(0, "#5e548e"), (1, "#231942")])
    floor = '<rect y="1500" width="1080" height="420" fill="#2d2346"/>'
    F = person(540, 1720, 1.05, pose="sit", expr="sad", shirt="#ffb703", arm_l=-30, arm_r=30, head_tilt=16)
    tissues = "".join(f'<circle cx="{x}" cy="{y}" r="26" fill="#f8f9fa"/>' for x, y in [(200, 1700), (260, 1760), (820, 1720), (900, 1780), (760, 1820)])
    clouds = [L(f"c{i}", cloud(x, y, s, "#3d3456", .95) + text(x, y + 10, t, 34, "#e0aaff", 900), pivot=(x, y), pop=.3 + i * .4, bobx=(10, 3 + i * .3, i))
              for i, (x, y, s, t) in enumerate([(260, 400, 1.0, "why me?"), (800, 340, 1.0, "it's over"), (540, 640, 1.1, "I can't"), (220, 900, .9, "my fault")])]
    swirl = "".join(f'<circle cx="540" cy="1100" r="{r}" fill="none" stroke="#9f86c0" stroke-width="5" stroke-dasharray="20 30" opacity=".5"/>' for r in (300, 380, 460))
    return [L("bg", bg), L("swirl", swirl, pivot=(540, 1100), rotate=-25), *clouds, L("floor", floor), L("tissues", tissues), *person_layers(F, "idle"), PROC("rain", type="rain", n=40, color=(160, 140, 200), region=(0, 0, 1080, 1500))]


def rainy_photo_album():
    bg = room("#495867", "#577399", "#3d405b", 1350)
    win = window(560, 200, 440, 560, "#8d99ae", "#e9ecef")
    tbl = table(1350, "#6b4226", "#4a2c18")
    album = ('<rect x="160" y="1150" width="760" height="220" rx="12" fill="#7f5539"/><rect x="180" y="1160" width="350" height="190" fill="#fefae0"/><rect x="550" y="1160" width="350" height="190" fill="#fefae0"/>'
             + photo(210, 1180, 130, 100, '<circle cx="275" cy="1225" r="24" fill="#e76f51"/>', -4) + photo(380, 1190, 120, 90, '<circle cx="440" cy="1230" r="20" fill="#2a9d8f"/>', 5)
             + photo(590, 1180, 130, 100, '<rect x="610" y="1220" width="90" height="50" fill="#ffd166"/>', 3) + photo(760, 1185, 110, 95, '<circle cx="815" cy="1230" r="22" fill="#9d4edd"/>', -6))
    F = person(540, 1880, 1.0, pose="sit", expr="sad", shirt="#e0e1dd", sex="f", arm_r=-70, arm_l=-70, head_tilt=12)
    old = [L(f"o{i}", photo(x, y, 160, 120, f'<circle cx="{x+80}" cy="{y+60}" r="30" fill="{c}"/>', r), pivot=(x + 80, y + 60), drift=(0, -20), alpha=(.3, 3 + i))
           for i, (x, y, r, c) in enumerate([(120, 300, -8, "#e76f51"), (300, 500, 6, "#2a9d8f")])]
    return [L("bg", bg), L("win", win), PROC("rain", type="rain", n=50, color=(220, 230, 255), region=(560, 200, 1000, 760)), *old, *person_layers(F, "idle"), L("tbl", tbl), L("album", album)]


def conch_dawn_field():
    sky = bg_rect("cdf", [(0, "#ffcb69"), (.4, "#ffb4a2"), (.7, "#e5989b"), (1, "#6d6875")])
    sun = sun_disc(540, 980, 220, "#fff4d6", "#ffe8b0", "cdfs")
    armies = "".join(f'<rect x="{x}" y="{1080-h}" width="5" height="{h}" fill="#6d4c5a"/><path d="M{x+5} {1080-h} l36 10 l-36 12 Z" fill="#6d4c5a"/>' for x, h in
                     [(40, 160), (110, 130), (180, 170), (250, 120), (320, 150), (720, 150), (790, 120), (860, 170), (930, 130), (1000, 160)])
    ground = '<rect y="1080" width="1080" height="840" fill="#7d5a50"/><path d="M-50 1300 Q540 1260 1130 1300 L1130 1920 L-50 1920 Z" fill="#9c6644"/>'
    cloth = '<path d="M180 1620 Q540 1520 900 1620 L940 1760 Q540 1680 140 1760 Z" fill="#9d0208"/><path d="M180 1620 Q540 1520 900 1620" stroke="#ffd166" stroke-width="10" fill="none"/>'
    cs = conch(540, 1600, 1.6)
    petals = "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' for x, y, c in [(260, 1690, "#f77f00"), (300, 1710, "#ffb703"), (800, 1690, "#f77f00"), (760, 1712, "#ffb703"), (380, 1720, "#f77f00")])
    return [L("sky", sky), L("sun", sun, pivot=(540, 980), pulse=(.03, 4, 0)), L("birds", bird(300, 500) + bird(380, 460, .8) + bird(760, 420, 1.1), drift=(14, -2)), L("armies", armies, bobx=(4, 7, 0)),
            L("ground", ground), L("cloth", cloth), L("cs", cs, pivot=(540, 1580), bob=(6, 3, 0)), L("petals", petals), PROC("dust", type="dust", n=40, color=(255, 220, 170), region=(0, 900, 1080, 1500))]


def krishna_smile_chariot():
    sky = bg_rect("ksm", [(0, "#ffe5b4"), (.5, "#ffcf99"), (1, "#c97c5d")])
    halo = glow(380, 1000, 560, "#fff8e7", .6, "ksmh")
    sun = sun_disc(860, 420, 110, "#fffaf0", "#fff1d6", "ksms")
    flag = '<rect x="140" y="300" width="10" height="700" fill="#8a5a2b"/><path d="M150 300 Q240 290 300 330 Q240 360 150 370 Z" fill="#f77f00"/>'
    ground = '<path d="M-50 1500 Q540 1450 1130 1500 L1130 1920 L-50 1920 Z" fill="#a47148"/>'
    platform = '<path d="M60 1500 L760 1500 L720 1600 L100 1600 Z" fill="#8a1c1c"/><rect x="60" y="1490" width="700" height="20" fill="#ffd166"/>'
    wheel = '<circle cx="840" cy="1640" r="150" fill="none" stroke="#6b4226" stroke-width="20"/>' + "".join(f'<line x1="840" y1="1640" x2="{840+145*math.cos(math.radians(a)):.0f}" y2="{1640+145*math.sin(math.radians(a)):.0f}" stroke="#6b4226" stroke-width="9"/>' for a in range(0, 360, 30))
    K = krishna(330, 1500, 1.0, pose="bless")
    A = arjuna(620, 1500, .82, flip=True)
    return [L("sky", sky), L("sun", sun, pivot=(860, 420), pulse=(.03, 4, 0)), L("halo", halo, pivot=(380, 1000), pulse=(.05, 4, 0)), L("flag", flag, pivot=(150, 330), sway=(3, 2, 0)),
            L("ground", ground), L("wheel", wheel), L("platform", platform), *a_layers(A), *k_layers(K, (330, 1500)),
            PROC("sparks", type="sparks", n=30, color=(255, 240, 200), region=(100, 500, 700, 1500))]


def letter_to_self():
    bg = room("#edf6f9", "#e2ece9", "#83c5be", 1300)
    d = desk(1300, "#006d77", "#83c5be")
    paper = '<rect x="300" y="800" width="480" height="520" rx="10" fill="#fffdf7" transform="rotate(-3 540 1060)"/>'
    lines = [L(f"l{i}", text(340, 880 + i * 70, t, 36, "#264653", 700, "start", "Georgia, serif"), wipe=(.4 + i * .7, .6)) for i, t in enumerate(["Dear me,", "it's okay to hurt.", "You'll be okay.", "Be gentle.", "— me"])]
    pen = '<g transform="translate(760 1220) rotate(30)"><rect x="-10" y="-160" width="20" height="160" rx="6" fill="#e76f51"/><path d="M-10 0 L10 0 L0 30 Z" fill="#212529"/></g>'
    F = person(330, 1540, .95, pose="sit", expr="calm", shirt="#ffafcc", sex="f", style="bun", arm_r=-60, arm_l=-60)
    cup = mug(900, 1300, "#f4a261")
    return [L("bg", bg), *person_layers(F, "typing"), L("d", d), L("paper", paper), *lines, L("pen", pen, pivot=(760, 1220), sway=(4, .6, 0)), L("cup", cup)]


def ages_photo_wall():
    bg = room("#f4f1de", "#ece8d3", "#bc6c25", 1450)
    frames = []
    for i, (x, hs, sh, lab) in enumerate([(80, 1.45, "#ffb703", "age 5"), (400, 1.0, "#2a9d8f", "age 30"), (720, 1.0, "#6d597a", "age 75")]):
        P = person(x + 140, 820, .42, pose="stand", expr="happy", shirt=sh, hair="#bfbfbf" if i == 2 else "#21160f", head_scale=hs)
        inner = "".join(P.parts[k] for k in ("leg_l", "leg_r", "arm_l", "torso", "head", "arm_r") if k in P.parts)
        frames.append(L(f"fr{i}", f'<rect x="{x}" y="500" width="280" height="360" fill="#7f5539"/><rect x="{x+16}" y="516" width="248" height="328" fill="#caf0f8"/>'
                        f'<clipPath id="apw{i}"><rect x="{x+16}" y="516" width="248" height="328"/></clipPath><g clip-path="url(#apw{i})">{inner}</g>' + text(x + 140, 920, lab, 32, "#6b4226", 900), pop=.3 + i * .6))
    arrow = '<path d="M200 1000 Q540 1080 880 1000" stroke="#bc6c25" stroke-width="6" fill="none" stroke-dasharray="14 12"/><path d="M880 1000 l-30 -14 l6 30 Z" fill="#bc6c25"/>'
    glowc = glow(540, 1300, 300, "#ffd166", .5, "apwg")
    core = '<circle cx="540" cy="1300" r="70" fill="#ffd166"/>' + text(540, 1440, "the self stays", 38, "#6b4226", 900)
    leaves = [L(f"lf{i}", f'<ellipse cx="{x}" cy="{y}" rx="14" ry="6" fill="#e76f51" transform="rotate(20 {x} {y})"/>', drift=(20, 50), alpha=(.3, 2)) for i, (x, y) in enumerate([(100, 200), (500, 150), (900, 260)])]
    return [L("bg", bg), *frames, L("arrow", arrow, wipe=(2, .8)), L("glowc", glowc, pivot=(540, 1300), pulse=(.06, 3, 0)), L("core", core, pop=2.6), *leaves]


def sunrise_hill_walk():
    sky = bg_rect("shw", [(0, "#f9c74f"), (.5, "#f9844a"), (1, "#f8961e")])
    sun = sun_disc(780, 900, 200, "#fff3b0", "#ffe066", "shws")
    hill = '<path d="M-50 1920 L-50 1500 Q500 1300 1130 1050 L1130 1920 Z" fill="#577590"/><path d="M-50 1920 L-50 1700 Q500 1500 1130 1300 L1130 1920 Z" fill="#43aa8b"/>'
    path = '<path d="M-50 1880 Q400 1700 1130 1380" stroke="#f1faee" stroke-width="40" fill="none" opacity=".5"/>'
    F = person(520, 1700, .95, pose="walk", expr="calm", shirt="#f94144", arm_l=10, arm_r=-10)
    bench = '<rect x="90" y="1760" width="200" height="18" rx="6" fill="#7f5539"/><rect x="100" y="1778" width="12" height="80" fill="#495057"/><rect x="268" y="1778" width="12" height="80" fill="#495057"/>'
    return [L("sky", sky), L("sun", sun, pivot=(780, 900), pulse=(.04, 4, 0)), L("birds", bird(260, 500) + bird(340, 540, .8), drift=(16, -2)), L("hill", hill), L("path", path),
            L("bench", bench), *person_layers(F, "walk"), PROC("sparks", type="sparks", n=20, color=(255, 240, 180), region=(500, 600, 1080, 1300))]


NEW = {
    "shloka_ocean": {"vb": FULL, "layers": panel("#0b3c5d", "#021b2e", "#9be7ff"), "cam": PANEL_CAM},
    "takeaway_ocean": {"vb": FULL, "layers": panel("#0a3350", "#011627", "#c8f4ff"), "cam": PANEL_CAM},
    "shloka_moonstone": {"vb": FULL, "layers": panel("#4a4e69", "#1b1b2f", "#e0e7ff"), "cam": PANEL_CAM},
    "takeaway_moonstone": {"vb": FULL, "layers": panel("#3f4360", "#141428", "#f2e9e4"), "cam": PANEL_CAM},
    "shloka_peacock": {"vb": FULL, "layers": panel("#005f5f", "#1a0d3d", "#ffb347"), "cam": PANEL_CAM},
    "takeaway_peacock": {"vb": FULL, "layers": panel("#00504f", "#150a33", "#ffd27a"), "cam": PANEL_CAM},
    "shloka_jasmine": {"vb": FULL, "layers": panel("#2f4f3a", "#0f1f17", "#fff8e1"), "cam": PANEL_CAM},
    "takeaway_jasmine": {"vb": FULL, "layers": panel("#29452f", "#0b1912", "#ffffff"), "cam": PANEL_CAM},
}
_SCENES = [("cart_checkout_loop", (1.04, 1.12), ((0, 20), (0, -10))), ("neighbour_upgrade", (1.03, 1.10), ((-20, 0), (20, 0))),
           ("leaky_bucket", (1.03, 1.10), ((0, -10), (0, 10))), ("rivers_to_sea", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_sea_cliff", (1.03, 1.10), ((0, 10), (0, -20))), ("buy_button_pause", (1.04, 1.12), ((0, 0), (0, -20))),
           ("enough_shelf", (1.03, 1.10), ((0, 20), (0, -20))), ("beach_rock_calm", (1.04, 1.10), ((20, 0), (-20, 0))),
           ("comment_whiplash", (1.04, 1.12), ((0, 20), (0, -10))), ("praise_snub_week", (1.03, 1.08), ((0, 0), (0, -10))),
           ("mood_dial", (1.03, 1.10), ((0, -10), (0, 10))), ("sun_snow_peak", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_two_seasons", (1.03, 1.10), ((0, 10), (0, -20))), ("read_once_close", (1.04, 1.10), ((0, 20), (0, -20))),
           ("same_smile_door", (1.03, 1.08), ((0, 0), (0, -20))), ("balcony_weather", (1.04, 1.12), ((0, 20), (0, -10))),
           ("boulder_backpack", (1.03, 1.10), ((0, -10), (0, 10))), ("three_am_bills", (1.04, 1.12), ((0, 0), (0, -20))),
           ("plate_juggler", (1.03, 1.10), ((0, 10), (0, -10))), ("kurukshetra_dusk", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_refuge_dusk", (1.03, 1.10), ((0, 10), (0, -20))), ("bag_down_bench", (1.04, 1.10), ((20, 0), (-20, 0))),
           ("window_diya_prayer", (1.03, 1.10), ((0, 10), (0, -10))), ("sofa_lift_friends", (1.03, 1.08), ((0, 0), (0, -20))),
           ("advice_video_call", (1.04, 1.12), ((0, 20), (0, -10))), ("own_spiral_floor", (1.03, 1.10), ((0, -10), (0, 10))),
           ("rainy_photo_album", (1.03, 1.10), ((-20, 0), (20, 0))), ("conch_dawn_field", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_smile_chariot", (1.03, 1.10), ((0, 10), (0, -20))), ("letter_to_self", (1.04, 1.12), ((0, 20), (0, -10))),
           ("ages_photo_wall", (1.03, 1.10), ((0, 10), (0, -10))), ("sunrise_hill_walk", (1.04, 1.10), ((20, 0), (-20, 0)))]
for _n, _z, _p in _SCENES:
    assert _n not in V11, f"scene name {_n} already used"
    NEW[_n] = {"vb": FULL, "layers": globals()[_n](), "cam": cam(_z, _p)}
import os as _os
SHOTS = {**V11, **NEW} if _os.environ.get("ART_ALL") else dict(NEW)
ALL = {**V11, **NEW}
