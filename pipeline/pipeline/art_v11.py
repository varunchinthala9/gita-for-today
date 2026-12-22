"""v11 scene library: everything in art_v10 plus 28 new scenes (5 everyday + 1 sacred + 1 Krishna per reel) and 4 new
panel colour themes (lamplight, lotuspond, marigold, wisteria), for BG 6.19 (a lamp in a windless place: focus),
5.10 (the lotus leaf: let it roll off), 17.20 (pure giving) and 4.39 (faith, focus, practice: knowledge and peace).
Each reel also reuses one spare v8 scene (lights_out, road_rage, home_meal, court_practice)."""
import math
from kit import person, krishna, arjuna, shade
from art_flat import W, H, lin
from art_layers import L, PROC
from art_v4 import FULL, bg_rect, person_layers, hand_pos, glow, text, room, panel, chair
from art_v6 import phone, bubble, sticky, heart, tick, flame, tree, sun_disc, diya
from art_v7 import k_layers, a_layers, cloud, bird, mug, plant, desk, laptop, cam, PANEL_CAM
from art_v8 import window, table, clock_face, star_dots, lotus, big_phone_hand, flame_big
from art_v9 import monitor, book_open
from art_v10 import ALL as V10, stars_field, guitar, stone, banyan


# ================================================================== helpers
def lamp_steady(x, y, s=1.0, gid="ls"):
    """Brass oil lamp with a tall, perfectly still flame (flame drawn separately by flame_tall)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="40" rx="90" ry="18" fill="#7f5539"/>'
            '<path d="M-40 40 L-20 -10 L20 -10 L40 40 Z" fill="#b8861f"/><rect x="-12" y="-60" width="24" height="54" fill="#d4a017"/>'
            '<path d="M-80 -60 Q0 -20 80 -60 Q60 -100 0 -100 Q-60 -100 -80 -60 Z" fill="#e9b949"/>'
            '<path d="M-70 -70 Q0 -40 70 -70" stroke="#fff3b0" stroke-width="5" fill="none" opacity=".6"/></g>')


def flame_tall(x, y, s=1.0):
    return (f'<path d="M{x} {y-150*s} Q{x+34*s} {y-60*s} {x+22*s} {y-8*s} Q{x} {y+8*s} {x-22*s} {y-8*s} Q{x-34*s} {y-60*s} {x} {y-150*s} Z" fill="#f77f00"/>'
            f'<path d="M{x} {y-110*s} Q{x+18*s} {y-50*s} {x+12*s} {y-12*s} Q{x} {y-2*s} {x-12*s} {y-12*s} Q{x-18*s} {y-50*s} {x} {y-110*s} Z" fill="#ffd166"/>'
            f'<ellipse cx="{x}" cy="{y-26*s}" rx="{6*s}" ry="{14*s}" fill="#fff"/>')


def tab_strip(x, y, w, n, col="#dee2e6", act="#fff"):
    tw = w / n
    return "".join(f'<path d="M{x+i*tw:.0f} {y} l8 -34 l{tw-16:.0f} 0 l8 34 Z" fill="{act if i == n-3 else col}" stroke="#adb5bd" stroke-width="2"/>'
                   f'<circle cx="{x+i*tw+18:.0f}" cy="{y-17}" r="6" fill="{["#e63946", "#4361ee", "#2a9d8f", "#f4a261"][i % 4]}"/>' for i in range(n))


def chat_bubble(x, y, w, col, txt, size=30, tc="#212529", right=False):
    tail = f'M{x+w-30} {y+70} l30 26 l-6 -26 Z' if right else f'M{x+30} {y+70} l-30 26 l6 -26 Z'
    return (f'<rect x="{x}" y="{y}" width="{w}" height="80" rx="28" fill="{col}"/><path d="{tail}" fill="{col}"/>'
            + text(x + 30, y + 52, txt, size, tc, 700, "start"))


def gift_box(x, y, s=1.0, col="#e63946", rib="#ffd166"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-120" width="180" height="120" rx="8" fill="{col}"/>'
            f'<rect x="-104" y="-150" width="208" height="40" rx="8" fill="{shade(col, 1.15)}"/><rect x="-14" y="-150" width="28" height="150" fill="{rib}"/>'
            f'<path d="M0 -150 Q-60 -220 -70 -170 Q-60 -150 0 -150 Q60 -220 70 -170 Q60 -150 0 -150 Z" fill="{rib}"/></g>')


def banana_leaf(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 0 Q-160 -70 0 -76 Q170 -70 180 0 Q170 60 0 66 Q-160 60 -170 0 Z" fill="#2d6a4f"/>'
            '<path d="M-160 0 L170 0" stroke="#95d5b2" stroke-width="5"/>'
            + "".join(f'<path d="M{x0} 0 Q{x0+20} -30 {x0+40} -60 M{x0} 0 Q{x0+20} 30 {x0+40} 56" stroke="#52b788" stroke-width="2" fill="none"/>' for x0 in range(-130, 140, 40))
            + '<ellipse cx="-30" cy="-6" rx="60" ry="30" fill="#fdfcdc"/><circle cx="60" cy="-20" r="24" fill="#f4a261"/><circle cx="96" cy="16" r="20" fill="#e9c46a"/>'
              '<circle cx="40" cy="26" r="18" fill="#bc4749"/></g>')


def marigold_string(x0, x1, y, sag=60, n=18):
    out = []
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        yy = y + sag * 4 * t * (1 - t)
        out.append(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="16" fill="{"#f77f00" if i % 2 else "#ffb703"}"/>')
    return "".join(out)


def palm_leaf_book(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + "".join(f'<rect x="-150" y="{-30+i*12}" width="300" height="34" rx="16" fill="{["#e9c46a", "#ddb85b", "#d4a94e"][i % 3]}"/>' for i in range(4))
            + '<line x1="-150" y1="-10" x2="150" y2="-10" stroke="#8a5a2b" stroke-width="2"/><circle cx="-90" cy="0" r="6" fill="#6b4226"/><circle cx="90" cy="0" r="6" fill="#6b4226"/>'
            + "".join(f'<path d="M{xx} -18 q6 -6 12 0 q6 6 12 0" stroke="#6b4226" stroke-width="2" fill="none"/>' for xx in range(-60, 70, 30)) + '</g>')


# ================================================================== reel A: BG 6.19, the lamp in a windless place (focus)
def inbox_chaos():
    bg = room("#e0e1dd", "#d6d7d2", "#9a8c98", 1400)
    mon = monitor(120, 380, 840, 620, "#ffffff",
                  tab_strip(140, 450, 800, 14) + '<rect x="138" y="450" width="804" height="40" fill="#f1f3f5"/>'
                  + '<rect x="160" y="520" width="380" height="24" rx="8" fill="#ced4da"/><rect x="160" y="570" width="560" height="16" rx="8" fill="#e9ecef"/>'
                    '<rect x="160" y="604" width="500" height="16" rx="8" fill="#e9ecef"/><rect x="160" y="638" width="300" height="16" rx="8" fill="#e9ecef"/>'
                  + text(600, 760, "Draft: Re: budget|", 30, "#adb5bd", 700))
    d = desk(1300, "#6d6875", "#b5838d")
    F = person(540, 1900, 1.1, pose="sit", expr="worried", shirt="#457b9d", arm_r=-50, arm_l=-60, flip=True)
    pings = [L(f"pg{i}", chat_bubble(x, y, 300, c, t, 28, "#fff", r), pop=.3 + i * .5, bob=(6, 1.2, i * .3))
             for i, (x, y, c, t, r) in enumerate([(40, 180, "#2a9d8f", "Team: quick q?", False), (700, 220, "#e76f51", "Mom: call me", True),
                                                   (60, 1060, "#4361ee", "Boss: update?", False), (720, 1100, "#6a4c93", "+9 new", True)])]
    count = text(860, 360, "47 tabs", 40, "#d00000", 900)
    return [L("bg", bg), L("mon", mon), L("count", count, pivot=(860, 345), pop=1.8, pulse=(.05, 1, 0)), L("d", d), *person_layers(F, "nervous"), *pings]


def notif_tug():
    bg = bg_rect("ntg", [(0, "#4cc9f0"), (1, "#4361ee")])
    F = person(540, 1640, 1.2, pose="stand", expr="worried", shirt="#ffbe0b", arm_l=60, arm_r=-60)
    hl, hr = hand_pos(F, "arm_l", 60), hand_pos(F, "arm_r", -60)
    hc = F.piv["head_c"]
    icons = [("✉", 140, 520, "#e63946"), ("💬", 940, 560, "#2a9d8f"), ("🔔", 150, 1250, "#ff9f1c"), ("📅", 930, 1250, "#7209b7")]
    ropes = []
    for i, (ic, x, y, c) in enumerate(icons):
        sx, sy = (hl if x < 540 else hr) if y > 900 else (hc[0] + (-40 if x < 540 else 40), hc[1] - 30)
        ropes.append(L(f"r{i}", f'<path d="M{sx:.0f} {sy:.0f} Q{(sx+x)/2:.0f} {(sy+y)/2+40:.0f} {x} {y}" stroke="#fff" stroke-width="6" fill="none" stroke-dasharray="14 10"/>',
                       alpha=(.5, 1 + i * .2)))
    bubbles = [L(f"i{i}", f'<circle cx="{x}" cy="{y}" r="80" fill="{c}"/>' + text(x, y + 26, ic, 70, "#fff", 700), pivot=(x, y), pop=.2 + i * .3, bobx=(14, .7 + i * .1, i * .2))
               for i, (ic, x, y, c) in enumerate(icons)]
    badges = "".join(f'<circle cx="{x+60}" cy="{y-60}" r="26" fill="#d00000"/>' + text(x + 60, y - 50, str(n), 28, "#fff", 900) for (ic, x, y, c), n in zip(icons, (3, 12, 5, 2)))
    return [L("bg", bg), PROC("dust", type="dust", n=30, color=(255, 255, 255), region=(0, 0, 1080, 1920)), *ropes,
            *person_layers(F, "nervous", extra={"torso": {"pivot": F.piv["hip"], "sway": (3, .6, 0)}}), *bubbles, L("badges", badges, pop=1.4)]


def scattered_evening():
    bg = room("#3d348b", "#433a91", "#2b2d42", 1350) + window(620, 200, 380, 460, "#1b1b3a", "#5f5aa2", star_dots([(700, 300, 3), (880, 260, 2), (940, 520, 3)]))
    moon = '<circle cx="900" cy="360" r="44" fill="#fff4d6"/>'
    clk = clock_face(240, 420, 120, 270 + 15, 0, "#f8f9fa", "#2b2d42")
    clkt = text(240, 600, "9:00 PM", 34, "#f8f9fa", 800)
    tbl = table(1250, "#6d597a", "#4a3f5c")
    items = ('<rect x="160" y="1150" width="220" height="100" rx="10" fill="#f1faee"/><rect x="180" y="1170" width="180" height="14" fill="#adb5bd"/>'
             + laptop(560, 1250, "#9ad1ff", .8) + mug(820, 1250, "#e76f51"))
    stickies = [L(f"s{i}", sticky(x, y, lab, c, r, .9), pivot=(x, y), pop=.3 + i * .35, sway=(3, 2, i)) for i, (x, y, lab, c, r) in enumerate(
        [(140, 760, "call", "#ffd166", -8), (360, 820, "slides", "#ff8fab", 6), (580, 760, "email", "#8ecae6", -4), (420, 980, "gym?", "#b9fbc0", 9), (180, 1000, "50%", "#ffd166", -12)])]
    F = person(860, 1800, 1.0, pose="sit", expr="sad", shirt="#ef476f", sex="f", arm_r=-20, arm_l=10, head_tilt=-12, flip=True)
    half = text(540, 1500, "busy… but nothing finished", 40, "#f8f9fa", 800)
    return [L("bg", bg), L("moon", moon), L("clk", clk), L("clkt", clkt), *stickies, L("tbl", tbl), L("items", items), *person_layers(F, "idle"),
            L("half", half, wipe=(1.4, .8))]


def still_shrine_lamp():
    bg = bg_rect("ssl", [(0, "#140c06"), (.6, "#2a1708"), (1, "#3b2210")])
    arch = ('<path d="M180 1500 L180 700 Q540 300 900 700 L900 1500 Z" fill="#4a2c12"/><path d="M240 1500 L240 730 Q540 400 840 730 L840 1500 Z" fill="#1c0f05"/>'
            + "".join(f'<circle cx="{540+380*math.cos(math.radians(a)):.0f}" cy="{740-360*math.sin(math.radians(a)):.0f}" r="10" fill="#b8861f"/>' for a in range(10, 171, 16)))
    halo = glow(540, 1060, 420, "#ffb347", .55, "sslh")
    lamp = lamp_steady(540, 1240, 1.4)
    fl = flame_tall(540, 1100, 1.2)
    # outside the shrine wind bends the grass and leaves fly; inside, stillness
    grass = "".join(f'<path d="M{x} 1920 Q{x+30} 1800 {x+70} 1740" stroke="#3a5a40" stroke-width="10" fill="none"/>' for x in list(range(0, 180, 30)) + list(range(900, 1080, 30)))
    leaves = [L(f"lf{i}", f'<ellipse cx="{x}" cy="{y}" rx="18" ry="8" fill="#bc6c25" transform="rotate(30 {x} {y})"/>', drift=(120, 20), alpha=(.3, 2 + i * .2))
              for i, (x, y) in enumerate([(30, 500), (60, 900), (20, 1300), (900, 400), (950, 1100), (980, 1600)])]
    floor = '<rect y="1500" width="1080" height="420" fill="#2a1708"/><ellipse cx="540" cy="1520" rx="420" ry="40" fill="#4a2c12"/>'
    petals = "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="#f77f00"/>' for x, y in [(400, 1300), (430, 1320), (660, 1300), (690, 1318), (460, 1330), (630, 1330)])
    return [L("bg", bg), L("arch", arch), L("floor", floor), L("grass", grass, pivot=(540, 1920), sway=(2, 1, 0)), *leaves, L("halo", halo, pivot=(540, 1060), pulse=(.03, 4, 0)),
            L("lamp", lamp), L("petals", petals), L("fl", fl, pivot=(540, 1100), pulse=(.01, 3, 0)), PROC("dust", type="dust", n=20, color=(255, 210, 140), region=(260, 700, 820, 1450))]


def krishna_hermit_lamp():
    bg = bg_rect("khl", [(0, "#0b132b"), (.6, "#1c2541"), (1, "#3a506b")])
    stars = stars_field(80, 61, (0, 0, 1080, 700))
    mtn = '<path d="M-50 900 L200 520 L380 760 L560 440 L760 740 L920 560 L1130 900 Z" fill="#1d2d44"/><path d="M500 520 L560 440 L620 520 L590 500 L560 530 L530 500 Z" fill="#e0e1dd"/>'
    cave = ('<path d="M-60 1920 L-60 700 Q300 560 540 640 Q800 560 1140 700 L1140 1920 Z" fill="#3e2c23"/>'
            '<path d="M60 1920 L60 900 Q300 780 540 800 Q780 780 1020 900 L1020 1920 Z" fill="#20150f"/>')
    halo = glow(540, 1350, 520, "#ffb347", .45, "khlh")
    mat = '<ellipse cx="540" cy="1760" rx="460" ry="70" fill="#6b4226"/><ellipse cx="540" cy="1750" rx="420" ry="56" fill="#8b5e34"/>'
    K = krishna(320, 1760, .92, pose="bless")
    A = arjuna(800, 1770, .78, flip=True)
    lamp = lamp_steady(560, 1640, .8)
    fl = flame_tall(560, 1560, .8)
    return [L("bg", bg), L("stars", stars), PROC("tw", type="twinkle", n=40, color=(255, 255, 230), region=(0, 0, 1080, 700)), L("mtn", mtn), L("cave", cave),
            L("halo", halo, pivot=(540, 1350), pulse=(.04, 4, 0)), L("mat", mat), *a_layers(A), *k_layers(K, (320, 1760)), L("lamp", lamp), L("fl", fl, pivot=(560, 1560), pulse=(.01, 3, 0))]


def phone_drawer():
    bg = room("#f1e3d3", "#e9d5c1", "#a98467", 1300)
    plantl = plant(160, 1000, 1.3, "#bc6c25", "#52b788")
    cab = '<rect x="140" y="1000" width="800" height="900" rx="16" fill="#8d6346"/><rect x="140" y="990" width="800" height="30" rx="10" fill="#a47148"/>'
    drawer_back = '<rect x="200" y="1080" width="680" height="260" fill="#3d2817"/>'
    drawer = ('<rect x="180" y="1300" width="720" height="240" rx="12" fill="#b07d57"/><rect x="460" y="1400" width="160" height="26" rx="13" fill="#f1e3d3"/>'
              '<rect x="180" y="1580" width="720" height="240" rx="12" fill="#a47148"/><rect x="460" y="1680" width="160" height="26" rx="13" fill="#f1e3d3"/>')
    ph = phone(540, 1080, 90, 160, "#9ad1ff", 80)
    zz = text(760, 620, "🌙 Do not disturb", 40, "#3d2817", 900)
    lap = laptop(700, 990, "#e9ecef", .9) + '<rect x="600" y="840" width="200" height="22" rx="6" fill="#adb5bd"/>' + text(700, 900, "1 tab", 28, "#495057", 900)
    hand = '<g transform="translate(540 1050)"><rect x="-60" y="-260" width="120" height="240" rx="50" fill="#c68a5e"/><rect x="-70" y="-420" width="140" height="200" rx="20" fill="#2a9d8f"/></g>'
    return [L("bg", bg), L("plant", plantl, pivot=(160, 1000), sway=(2, 3, 0)), L("cab", cab), L("lap", lap), L("drawer_back", drawer_back), L("ph", ph, slide=(.3, 0, 120)),
            L("hand", hand, slide=(.3, 0, 120)), L("drawer", drawer, slide=(1.4, 0, -20)), L("zz", zz, pop=1.8)]


def focus_timer():
    bg = bg_rect("fct", [(0, "#fefae0"), (1, "#e9edc9")])
    d = desk(1250, "#a3b18a", "#ccd5ae")
    tomato = ('<circle cx="820" cy="1110" r="130" fill="#e63946"/><path d="M780 990 l40 30 l40 -30 l-20 40 l30 10 l-50 0 l-20 30 l-20 -30 l-50 0 l30 -10 Z" fill="#2d6a4f"/>'
              '<circle cx="820" cy="1120" r="80" fill="#fff" opacity=".9"/>')
    hand = '<line x1="820" y1="1120" x2="820" y2="1060" stroke="#212529" stroke-width="8" stroke-linecap="round"/>'
    label = text(820, 1290, "25:00", 50, "#283618", 900)
    bookl = book_open(560, 1250, 1.1, "#457b9d")
    F = person(440, 1600, 1.1, pose="sit", expr="focused", shirt="#606c38", sex="f", style="bun", arm_r=-40, arm_l=-50)
    halo = glow(380, 1000, 360, "#ffd166", .3, "fcth")
    lampx = '<path d="M160 1250 L160 820 L300 760" stroke="#283618" stroke-width="12" fill="none"/><path d="M260 720 L360 760 L300 820 Z" fill="#dda15e"/>'
    return [L("bg", bg), L("halo", halo, pivot=(380, 1000), pulse=(.04, 3, 0)), L("lampx", lampx), *person_layers(F, "typing"), L("d", d), L("tomato", tomato), L("hand", hand, pivot=(820, 1120), rotate=30),
            L("label", label), L("book", bookl)]


# ================================================================== reel B: BG 5.10, the lotus leaf (let it roll off)
def group_chat_drama():
    bg = bg_rect("gcd", [(0, "#ff595e"), (1, "#6a040f")])
    ph = big_phone_hand("#ece5dd")
    head = '<rect x="256" y="276" width="568" height="110" fill="#075e54"/>' + text(300, 345, "Family + Friends (32)", 32, "#fff", 800, "start")
    msgs = [L(f"m{i}", chat_bubble(x, y, w, c, t, 28, "#212529", r), pop=.2 + i * .45)
            for i, (x, y, w, c, t, r) in enumerate([(280, 420, 420, "#fff", "Who ate my lunch?!", False), (380, 540, 420, "#dcf8c6", "Not me. Again.", True),
                                                    (280, 660, 470, "#fff", "Why is nobody replying", False), (330, 780, 470, "#dcf8c6", "Seriously?? 😡😡", True),
                                                    (280, 900, 440, "#fff", "I'm leaving this group", False), (380, 1020, 420, "#dcf8c6", "ALL CAPS NOW", True)])]
    count = '<circle cx="820" cy="300" r="40" fill="#d00000"/>' + text(820, 314, "99+", 30, "#fff", 900)
    sparks = PROC("sparks", type="sparks", n=30, color=(255, 120, 90), region=(60, 300, 1020, 1500))
    angry = [L(f"a{i}", text(x, y, "😠", 80, "#fff"), pivot=(x, y - 30), pop=.6 + i * .4, bob=(10, .5, i * .2)) for i, (x, y) in enumerate([(130, 600), (950, 760), (140, 1100)])]
    return [L("bg", bg), sparks, L("ph", ph), L("head", head), *msgs, L("count", count, pivot=(820, 300), pulse=(.08, .6, 0)), *angry]


def sponge_soak():
    bg = bg_rect("spg", [(0, "#8d99ae"), (1, "#4a4e69")])
    clouds = [L(f"c{i}", cloud(x, y, s, "#3d405b", .95) + text(x, y + 10, w, 34, "#f8f9fa", 900), pivot=(x, y), bobx=(10, 3 + i * .4, i))
              for i, (x, y, s, w) in enumerate([(220, 300, 1.0, "deadline"), (800, 380, 1.1, "gossip"), (500, 200, .9, "bad news"), (160, 620, .8, "rude boss")])]
    drops = "".join(f'<path d="M{x} {y} q12 22 0 32 q-12 -10 0 -32 Z" fill="#212529" opacity=".7"/>' for x, y in [(200, 760), (300, 880), (440, 740), (560, 860), (700, 760), (820, 900), (900, 800), (380, 1000), (640, 980)])
    F = person(540, 1800, 1.15, pose="stand", expr="sad", shirt="#ffd60a", arm_l=20, arm_r=-20, head_tilt=8)
    holes = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c9a227" opacity=".7"/>' for x, y, r in [(500, 1440, 10), (560, 1380, 8), (590, 1480, 12), (470, 1360, 7), (540, 1520, 9)])
    grey = '<rect x="476" y="1340" width="128" height="200" rx="20" fill="#495057" opacity=".55"/>'
    puddle = '<ellipse cx="540" cy="1800" rx="300" ry="36" fill="#343a40" opacity=".7"/>'
    return [L("bg", bg), PROC("rain", type="rain", n=70, color=(60, 60, 80), region=(0, 0, 1080, 1920)), *clouds, L("drops", drops, drift=(0, 60), alpha=(.4, 1)),
            L("puddle", puddle, pivot=(540, 1800), pulse=(.05, 2, 0)), *person_layers(F, "idle"), L("holes", holes), L("grey", grey, alpha=(.4, 2.5))]


def lotus_leaf_macro():
    bg = bg_rect("llm", [(0, "#ffcad4"), (.4, "#f4acb7"), (.55, "#9d8189"), (1, "#0b3d3a")])
    sun = sun_disc(540, 560, 120, "#fff1e6", "#ffe5ec", "llms")
    temple = ('<path d="M120 860 L170 700 L220 860 Z" fill="#6d4c5a"/><rect x="100" y="850" width="140" height="40" fill="#6d4c5a"/>'
              '<path d="M880 870 L930 740 L980 870 Z" fill="#6d4c5a"/><rect x="860" y="860" width="140" height="30" fill="#6d4c5a"/>')
    water = f'<defs>{lin("llmw", [(0, "#5e6472"), (1, "#0b3d3a")])}</defs><rect y="880" width="1080" height="1040" fill="url(#llmw)"/>'
    leaf = ('<ellipse cx="540" cy="1380" rx="470" ry="230" fill="#2d6a4f"/><ellipse cx="540" cy="1370" rx="440" ry="206" fill="#40916c"/>'
            '<path d="M540 1370 L540 1170" stroke="#2d6a4f" stroke-width="10"/>'
            + "".join(f'<path d="M540 1370 L{540+430*math.cos(math.radians(a)):.0f} {1370+200*math.sin(math.radians(a)):.0f}" stroke="#52b788" stroke-width="5"/>' for a in range(0, 360, 30))
            + '<ellipse cx="460" cy="1300" rx="160" ry="60" fill="#74c69d" opacity=".35"/>')
    drops = [L(f"d{i}", f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.85:.0f}" fill="#caf0f8" opacity=".9"/><ellipse cx="{x-r*.3:.0f}" cy="{y-r*.35:.0f}" rx="{r*.3:.0f}" ry="{r*.22:.0f}" fill="#fff"/>'
               f'<ellipse cx="{x}" cy="{y+r*.75:.0f}" rx="{r*.7:.0f}" ry="{r*.18:.0f}" fill="#1b4332" opacity=".35"/>',
               pivot=(x, y), bobx=(18, 2.4 + i * .3, i * .5), pop=.2 + i * .25) for i, (x, y, r) in enumerate([(420, 1320, 46), (620, 1400, 34), (720, 1300, 26), (340, 1430, 22), (560, 1280, 18)])]
    bloom = lotus(860, 1180, 2.0, "#ffafcc", "#ffd166")
    rain = PROC("rain", type="rain", n=40, color=(230, 240, 255), region=(0, 0, 1080, 1300))
    return [L("bg", bg), L("sun", sun, pivot=(540, 560), pulse=(.03, 4, 0)), L("temple", temple), L("water", water), PROC("rp", type="ripples", center=(540, 1650)),
            rain, L("leaf", leaf, pivot=(540, 1380), sway=(1, 4, 0)), *drops, L("bloom", bloom, pivot=(860, 1180), sway=(2, 3, 0))]


def krishna_lotus_pond():
    bg = bg_rect("klp", [(0, "#ffafcc"), (.45, "#ffc8dd"), (.62, "#bde0fe"), (1, "#1d6f6a")])
    sun = sun_disc(820, 520, 90, "#fff8e7", "#fff1d6", "klps")
    hills = '<path d="M-50 1000 Q200 860 420 960 Q640 860 860 940 Q980 900 1130 960 L1130 1060 L-50 1060 Z" fill="#7a9e9f"/>'
    pond = f'<defs>{lin("klpw", [(0, "#4f9d9a"), (1, "#0f4c5c")])}</defs><path d="M-50 1300 Q540 1220 1130 1300 L1130 1920 L-50 1920 Z" fill="url(#klpw)"/>'
    bank = '<path d="M-50 1060 L1130 1060 L1130 1320 Q540 1240 -50 1320 Z" fill="#95d5b2"/>'
    pads = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.3:.0f}" fill="#2d6a4f"/>' for x, y, rx in [(160, 1500, 90), (420, 1650, 110), (760, 1560, 100), (950, 1760, 80), (260, 1820, 90)])
    flowers = lotus(420, 1630, 1.2) + lotus(760, 1540, 1.0, "#ffc8dd") + lotus(160, 1480, .9)
    swans = ('<g transform="translate(860 1420)"><ellipse cx="0" cy="0" rx="60" ry="26" fill="#fff"/><path d="M40 -6 Q60 -70 40 -90 Q30 -96 26 -84" stroke="#fff" stroke-width="14" fill="none"/>'
             '<path d="M24 -86 l-16 6 l14 6 Z" fill="#f77f00"/></g>')
    K = krishna(330, 1300, .95, pose="flute")
    A = arjuna(640, 1310, .72, flip=True)
    return [L("bg", bg), L("sun", sun, pivot=(820, 520), pulse=(.03, 4, 0)), L("birds", bird(200, 420, 1.2) + bird(280, 470, .9), drift=(12, 0)), L("hills", hills), L("bank", bank),
            L("pond", pond), PROC("rp", type="ripples", center=(600, 1700)), L("pads", pads, bobx=(4, 4, 0)), L("flowers", flowers, bob=(4, 3, 0)), L("swans", swans, bobx=(30, 8, 0), bob=(4, 2, 0)),
            *a_layers(A), *k_layers(K, (330, 1300)), PROC("sparks", type="sparks", n=24, color=(255, 230, 200), region=(150, 600, 750, 1300))]


def umbrella_walk():
    bg = bg_rect("umw", [(0, "#495867"), (1, "#577399")])
    city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1300-y}" fill="{c}"/>' + "".join(f'<rect x="{x+20+j*44}" y="{y+40+k*70}" width="22" height="34" fill="#fde68a" opacity=".6"/>' for j in range(int(w // 44) - 1) for k in range(3))
                   for x, y, w, c in [(0, 600, 220, "#2f3e46"), (240, 480, 200, "#354f52"), (460, 640, 180, "#2f3e46"), (660, 520, 220, "#354f52"), (900, 660, 180, "#2f3e46")])
    street = '<rect y="1300" width="1080" height="620" fill="#3a3f47"/>' + "".join(f'<rect x="{x}" y="1600" width="120" height="14" fill="#adb5bd"/>' for x in range(20, 1080, 240))
    F = person(540, 1760, 1.15, pose="walk", expr="calm", shirt="#2a9d8f", sex="f", arm_r=-150, arm_l=10)
    hx, hy = hand_pos(F, "arm_r", -150)
    umb = (f'<line x1="{hx:.0f}" y1="{hy:.0f}" x2="{hx:.0f}" y2="{hy-330:.0f}" stroke="#212529" stroke-width="8"/>'
           f'<path d="M{hx-260:.0f} {hy-300:.0f} Q{hx:.0f} {hy-560:.0f} {hx+260:.0f} {hy-300:.0f} Q{hx+195:.0f} {hy-330:.0f} {hx+130:.0f} {hy-300:.0f} Q{hx+65:.0f} {hy-330:.0f} {hx:.0f} {hy-300:.0f} '
           f'Q{hx-65:.0f} {hy-330:.0f} {hx-130:.0f} {hy-300:.0f} Q{hx-195:.0f} {hy-330:.0f} {hx-260:.0f} {hy-300:.0f} Z" fill="#ffafcc"/>')
    words = [L(f"w{i}", text(x, y, s, 34, "#e9ecef", 800), drift=(0, 90), alpha=(.3, 1.5 + i * .2)) for i, (s, x, y) in enumerate(
        [("blame", 260, 300), ("drama", 700, 260), ("gossip", 480, 180), ("rumours", 860, 420), ("complaints", 180, 480)])]
    bounce = "".join(f'<path d="M{hx+dx:.0f} {hy-330:.0f} q{dx*.15:.0f} -30 {dx*.3:.0f} 0" stroke="#caf0f8" stroke-width="4" fill="none"/>' for dx in (-240, -160, 160, 240))
    return [L("bg", bg), L("city", city), L("street", street), PROC("rain", type="rain", n=110, color=(200, 220, 255), region=(0, 0, 1080, 1920)), *words,
            *person_layers(F, "walk"), L("umb", umb, pivot=(hx, hy), sway=(2, 1, 0)), L("bounce", bounce, alpha=(.2, .5))]


def mute_chat():
    bg = bg_rect("mtc", [(0, "#d8f3dc"), (1, "#95d5b2")])
    ph = big_phone_hand("#f8f9fa")
    row = ('<rect x="280" y="460" width="520" height="120" rx="20" fill="#fff"/>' + text(310, 515, "Group chat", 32, "#212529", 800, "start") + text(310, 555, "99+ messages", 24, "#adb5bd", 600, "start"))
    toggle_off = '<rect x="660" y="490" width="110" height="60" rx="30" fill="#ced4da"/>'
    toggle_on = '<rect x="660" y="490" width="110" height="60" rx="30" fill="#2d6a4f"/><circle cx="740" cy="520" r="24" fill="#fff"/>' + text(715, 615, "Muted 🔕", 28, "#2d6a4f", 800)
    dm = ('<rect x="280" y="720" width="520" height="300" rx="20" fill="#fff"/>' + text(310, 780, "To Priya", 30, "#212529", 800, "start")
          + chat_bubble(320, 820, 440, "#dcf8c6", "Hope your exam went well 💛", 26))
    hearts = [L(f"h{i}", heart(x, y, .8, c), drift=(0, -40), alpha=(.3, 1.6 + i * .2)) for i, (x, y, c) in enumerate([(160, 900, "#ff4d6d"), (920, 800, "#ffafcc"), (140, 500, "#ffafcc"), (930, 1200, "#ff4d6d")])]
    tea = mug(160, 1500, "#52b788")
    return [L("bg", bg), L("tea", tea), L("ph", ph), L("row", row), L("toggle_off", toggle_off), L("toggle_on", toggle_on, pop=.9), L("dm", dm, pop=1.6), *hearts]


def calm_desk_storm():
    bg = room("#cfd8dc", "#c5ced2", "#78909c", 1350)
    d = desk(1350, "#546e7a", "#90a4ae")
    swirl = "".join(f'<path d="M{540+r*math.cos(math.radians(a)):.0f} {1050+r*.6*math.sin(math.radians(a)):.0f} a{r} {r*.6:.0f} 0 0 1 {r*.8:.0f} {r*.3:.0f}" stroke="#90a4ae" stroke-width="6" fill="none"/>'
                    for r, a in [(380, 0), (420, 120), (460, 240), (500, 60)])
    papers = [L(f"p{i}", f'<rect x="{x-40}" y="{y-50}" width="80" height="100" fill="#fff" stroke="#b0bec5" stroke-width="3" transform="rotate({r} {x} {y})"/>',
                pivot=(x, y), rotate=40 + i * 10, bobx=(40, 3 + i * .3, i), bob=(30, 2.5, i)) for i, (x, y, r) in enumerate([(160, 600, 20), (900, 560, -15), (180, 1100, 35), (920, 1050, -30), (520, 380, 10), (760, 300, 25)])]
    bubbles = [L(f"b{i}", bubble(x, y, 220, 90, [t], "#c62828", "#c62828", 34), pop=.5 + i * .5) for i, (x, y, t) in enumerate([(130, 760, "Urgent!!"), (800, 760, "Who did it?"), (420, 220, "Not fair!")])]
    F = person(430, 1700, 1.1, pose="sit", expr="calm", shirt="#ffafcc", sex="f", style="bun", arm_r=-50, arm_l=-55, flip=True)
    halo = glow(540, 1200, 300, "#fff", .5, "cdsh")
    lap = laptop(800, 1350, "#e3f2fd", .9)
    lot = lotus(220, 1340, .8)
    return [L("bg", bg), L("swirl", swirl, pivot=(540, 1050), rotate=20), *papers, *bubbles, L("halo", halo, pivot=(540, 1200), pulse=(.05, 3, 0)),
            *person_layers(F, "typing"), L("d", d), L("lap", lap), L("lot", lot)]


# ================================================================== reel C: BG 17.20, pure giving
def favor_ledger():
    bg = room("#fff1e6", "#fde2e4", "#cdb4db", 1350)
    boxes = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#d4a373" stroke="#a47148" stroke-width="4"/><line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" stroke="#a47148" stroke-width="3"/>'
                    for x, y, w, h in [(60, 1100, 260, 250), (100, 900, 200, 200), (780, 1150, 240, 200)])
    book = ('<rect x="300" y="420" width="480" height="640" rx="16" fill="#fefae0" stroke="#bc6c25" stroke-width="6"/>' + text(540, 500, "Favours", 46, "#bc6c25", 900)
            + '<line x1="540" y1="530" x2="540" y2="1030" stroke="#dda15e" stroke-width="4"/>' + text(420, 570, "I did", 32, "#2a9d8f", 800) + text(660, 570, "They did", 32, "#e76f51", 800))
    rows = [L(f"r{i}", text(330, 640 + i * 80, s, 28, "#3d405b", 700, "start"), wipe=(.4 + i * .5, .5)) for i, s in enumerate(["helped move ✓", "airport drop ✓", "lent charger ✓", "birthday cake ✓", "edited CV ✓"])]
    zero = text(660, 680, "…", 60, "#e76f51", 900)
    F = person(860, 1880, 1.0, pose="stand", expr="worried", shirt="#7b2cbf", arm_r=-30, arm_l=20, flip=True)
    return [L("bg", bg), L("boxes", boxes), L("book", book, pivot=(540, 740), pop=.1), *rows, L("zero", zero, pop=3.0, pulse=(.08, 1, 0)), *person_layers(F, "idle")]


def gift_tracking():
    bg = bg_rect("gft", [(0, "#ffe5ec"), (1, "#ffc2d1")])
    ph = big_phone_hand("#fff")
    chat = (text(540, 340, "Ria", 34, "#212529", 800) + '<rect x="420" y="440" width="380" height="320" rx="24" fill="#ffafcc"/>'
            + gift_box(610, 720, 1.2) + text(780, 800, "Seen 9:41", 22, "#6c757d", 700, "end"))
    dots = '<rect x="290" y="860" width="160" height="70" rx="35" fill="#e9ecef"/>' + "".join(f'<circle cx="{x}" cy="895" r="10" fill="#adb5bd"/>' for x in (330, 370, 410))
    check = [L(f"q{i}", text(540, 1050 + i * 80, s, 32, "#c9184a", 800), pop=1 + i * .6) for i, s in enumerate(["Posted it? ✗", "Said thanks? ✗", "Liked it? ✗"])]
    eyes = [L("eye", text(160, 600, "👀", 90, "#fff"), bobx=(10, 1.2, 0))]
    return [L("bg", bg), L("ph", ph), L("chat", chat), L("dots", dots, alpha=(.3, .8)), *check, *eyes]


def charity_selfie():
    bg = bg_rect("chs", [(0, "#ffd6a5"), (1, "#fdffb6")])
    street = '<rect y="1350" width="1080" height="570" fill="#adb5bd"/><rect y="1340" width="1080" height="20" fill="#6c757d"/>'
    wall = "".join(f'<rect x="{x}" y="{y}" width="118" height="56" fill="#e5989b" stroke="#b5838d" stroke-width="3"/>' for y in range(500, 1340, 60) for x in range(-60 + (y // 60 % 2) * 60, 1080, 120))
    G = person(300, 1800, 1.05, pose="stand", expr="happy", shirt="#4361ee", arm_r=-150, arm_l=60)
    hx, hy = hand_pos(G, "arm_r", -150)
    stick = f'<line x1="{hx:.0f}" y1="{hy:.0f}" x2="{hx+160:.0f}" y2="{hy-200:.0f}" stroke="#212529" stroke-width="8"/>' + phone(hx + 170, hy - 230, 70, 120, "#9ad1ff", 30)
    R = person(780, 1800, .95, pose="sit", expr="neutral", shirt="#8d99ae", pants="#495057", arm_r=-60, arm_l=-20, flip=True)
    curb = '<rect x="620" y="1600" width="400" height="40" rx="8" fill="#6c757d"/><rect x="640" y="1640" width="360" height="200" fill="#868e96"/>'
    food = '<rect x="520" y="1440" width="120" height="90" rx="10" fill="#fff"/><path d="M540 1440 q40 -40 80 0" fill="#f4a261"/>'
    flash = '<circle cx="0" cy="0" r="0"/>' + glow(hx + 170, hy - 230, 300, "#fff", .9, "chsf")
    hashtag = text(540, 360, "#blessed #giving", 52, "#bc4749", 900)
    likes = text(540, 440, "♥ 2.3k", 40, "#ff006e", 900)
    return [L("bg", bg), L("wall", wall), L("street", street), L("curb", curb), *person_layers(R, "idle", prefix="r"), L("food", food), *person_layers(G, "happy"), L("stick", stick),
            L("flash", flash, alpha=(0, .9)), L("hashtag", hashtag, pop=1.0), L("likes", likes, pop=1.6)]


def temple_annadanam():
    bg = bg_rect("tan", [(0, "#ffd166"), (.4, "#f9c74f"), (1, "#c97c1b")])
    gop = ('<path d="M380 760 L420 260 L660 260 L700 760 Z" fill="#b5651d"/>'
           + "".join(f'<rect x="{400+i*6}" y="{300+i*80}" width="{280-i*12+i*24}" height="14" fill="#7f4f24"/>' for i in range(6))
           + '<path d="M440 260 Q540 160 640 260 Z" fill="#e09f3e"/><circle cx="540" cy="170" r="16" fill="#ffd700"/>')
    hall = ('<rect x="0" y="760" width="1080" height="300" fill="#e9c46a"/>' + "".join(f'<rect x="{x}" y="760" width="40" height="300" fill="#bc6c25"/>' for x in range(40, 1080, 180))
            + marigold_string(0, 1080, 780, 40, 24))
    floor = '<rect y="1060" width="1080" height="860" fill="#d9a066"/>' + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#c48a52" stroke-width="3"/>' for y in range(1100, 1920, 80))
    diners = []
    for i, x in enumerate((200, 540, 880)):
        P = person(x, 1640, .7, pose="sit", expr="happy", shirt=["#f77f00", "#e63946", "#2a9d8f"][i], sex="m" if i != 1 else "f", arm_r=-50, arm_l=-40)
        diners += person_layers(P, "happy", prefix=f"d{i}")
    leaves = '<rect x="0" y="1480" width="1080" height="160" fill="#a47148"/><rect x="0" y="1480" width="1080" height="12" fill="#7f5539"/>' + "".join(banana_leaf(x, 1560, .75) for x in (200, 540, 880))
    S = person(700, 1900, .95, pose="walk", expr="happy", shirt="#f8f9fa", pants="#f4a261", arm_r=-80, arm_l=10)
    sx, sy = hand_pos(S, "arm_r", -80)
    pot = f'<path d="M{sx-70:.0f} {sy-10:.0f} Q{sx:.0f} {sy+90:.0f} {sx+70:.0f} {sy-10:.0f} Z" fill="#b87333"/><ellipse cx="{sx:.0f}" cy="{sy-10:.0f}" rx="70" ry="16" fill="#fefae0"/>'
    steam = f'<path d="M{sx-20:.0f} {sy-40:.0f} q14 -30 0 -60 M{sx+20:.0f} {sy-40:.0f} q14 -30 0 -60" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>'
    return [L("bg", bg), L("gop", gop), L("hall", hall), L("floor", floor), *diners, L("leaves", leaves), *person_layers(S, "walk", prefix="s"), L("pot", pot),
            L("steam", steam, drift=(0, -20), alpha=(.2, 1.5)), PROC("sparks", type="sparks", n=20, color=(255, 240, 200), region=(100, 300, 980, 1100))]


def krishna_offering_arch():
    bg = bg_rect("koa", [(0, "#ff9e00"), (.5, "#ffb703"), (1, "#6a040f")])
    sun = sun_disc(540, 700, 230, "#fff3b0", "#ffe8a3", "koas")
    arch = ('<path d="M120 1800 L120 760 Q540 300 960 760 L960 1800 L880 1800 L880 790 Q540 410 200 790 L200 1800 Z" fill="#7f1d1d"/>'
            + marigold_string(160, 920, 760, -280, 30) + marigold_string(200, 880, 860, -220, 26))
    hang = "".join(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+140}" stroke="#f77f00" stroke-width="6"/><circle cx="{x}" cy="{y+150}" r="14" fill="#ffb703"/>' for x, y in [(260, 760), (380, 640), (540, 600), (700, 640), (820, 760)])
    ground = '<rect y="1800" width="1080" height="120" fill="#3c0a0a"/><path d="M0 1800 L1080 1800" stroke="#ffb703" stroke-width="6"/>'
    rangoli = ('<g transform="translate(540 1830)"><ellipse rx="300" ry="50" fill="#ffd6a5"/>' + "".join(f'<ellipse cx="{200*math.cos(math.radians(a)):.0f}" cy="{30*math.sin(math.radians(a)):.0f}" rx="40" ry="10" fill="{c}"/>'
               for a, c in zip(range(0, 360, 30), ["#e63946", "#2a9d8f", "#ffb703"] * 4)) + '<circle r="20" fill="#e63946"/></g>')
    K = krishna(400, 1790, 1.0, pose="bless")
    A = arjuna(720, 1800, .8, flip=True)
    bowl = '<path d="M560 1700 Q610 1770 660 1700 Z" fill="#d4a017"/><circle cx="590" cy="1690" r="14" fill="#f77f00"/><circle cx="620" cy="1686" r="14" fill="#e63946"/><circle cx="640" cy="1694" r="12" fill="#ffb703"/>'
    petals = PROC("sparks", type="sparks", n=40, color=(255, 170, 40), region=(150, 400, 930, 1700))
    return [L("bg", bg), L("sun", sun, pivot=(540, 700), pulse=(.03, 4, 0)), L("arch", arch), L("hang", hang, pivot=(540, 600), sway=(.8, 3, 0)), petals, L("ground", ground),
            L("rangoli", rangoli), *a_layers(A), *k_layers(K, (400, 1790)), L("bowl", bowl)]


def doorstep_gift():
    bg = bg_rect("dsg", [(0, "#a2d2ff"), (1, "#cdb4db")])
    house = ('<rect x="200" y="500" width="680" height="1050" fill="#f1faee"/><path d="M160 520 L540 260 L920 520 Z" fill="#e76f51"/>'
             '<rect x="420" y="980" width="240" height="570" rx="10" fill="#457b9d"/><circle cx="620" cy="1280" r="14" fill="#ffd166"/>'
             + window(240, 640, 200, 220, "#ffe8a3", "#fff") + window(640, 640, 200, 220, "#ffe8a3", "#fff"))
    steps = '<rect x="380" y="1550" width="320" height="50" fill="#adb5bd"/><rect x="340" y="1600" width="400" height="60" fill="#8d99ae"/>'
    ground = '<rect y="1660" width="1080" height="260" fill="#74c69d"/>'
    bag = ('<rect x="480" y="1430" width="120" height="120" rx="10" fill="#bc6c25"/><path d="M500 1430 q40 -50 80 0" stroke="#7f4f24" stroke-width="8" fill="none"/>'
           + sticky(600, 1420, "for you :)", "#ffd166", 8, .6))
    F = person(900, 1900, 1.0, pose="walk", expr="happy", shirt="#2a9d8f", arm_r=-10, arm_l=10, flip=True)
    stars = [L(f"s{i}", text(x, y, "✦", 40, "#fff"), pivot=(x, y - 14), pop=.4 + i * .3, pulse=(.2, 1, i * .2)) for i, (x, y) in enumerate([(470, 1400), (630, 1360), (560, 1340)])]
    noname = text(260, 400, "no name", 44, "#3d405b", 900) + text(260, 450, "no post", 34, "#3d405b", 800)
    return [L("bg", bg), L("clouds", cloud(200, 260, .9) + cloud(860, 200, .7), drift=(10, 0)), L("house", house), L("ground", ground), L("steps", steps), L("bag", bag, pop=.2),
            *stars, *person_layers(F, "walk"), L("noname", noname, pop=1.6)]


def groceries_help():
    bg = bg_rect("grh", [(0, "#ffcdb2"), (1, "#ffb4a2")])
    shop = ('<rect x="0" y="420" width="1080" height="900" fill="#e5989b"/><rect x="0" y="420" width="1080" height="140" fill="#6d6875"/>' + text(540, 520, "FRESH MART", 70, "#fff", 900)
            + "".join(f'<path d="M{x} 560 l60 0 l-10 80 l-40 0 Z" fill="{c}"/>' for x, c in zip(range(0, 1080, 60), ["#fff", "#e63946"] * 9)))
    glass = '<rect x="80" y="700" width="420" height="500" fill="#bde0fe" opacity=".6"/><rect x="580" y="700" width="420" height="500" fill="#bde0fe" opacity=".6"/>'
    sidewalk = '<rect y="1320" width="1080" height="600" fill="#ced4da"/>' + "".join(f'<line x1="{x}" y1="1320" x2="{x-80}" y2="1920" stroke="#adb5bd" stroke-width="4"/>' for x in range(100, 1200, 200))
    E = person(330, 1800, 1.0, pose="walk", expr="happy", shirt="#b5838d", sex="f", hair="#dee2e6", style="bun", arm_r=-10, arm_l=10)
    cane = '<line x1="250" y1="1500" x2="220" y2="1800" stroke="#6b4226" stroke-width="10" stroke-linecap="round"/>'
    Y = person(700, 1800, 1.05, pose="walk", expr="happy", shirt="#06d6a0", arm_r=-20, arm_l=10)
    bags = ('<path d="M770 1480 L860 1480 L850 1620 L780 1620 Z" fill="#dda15e"/><circle cx="790" cy="1470" r="20" fill="#e63946"/><path d="M810 1480 l10 -50 l10 50" stroke="#2d6a4f" stroke-width="8"/>'
            '<path d="M560 1500 L640 1500 L632 1620 L568 1620 Z" fill="#dda15e"/><circle cx="600" cy="1488" r="18" fill="#ffb703"/>')
    hearts = [L(f"h{i}", heart(x, y, .7, "#ff4d6d"), drift=(0, -30), alpha=(.3, 1.5 + i * .3)) for i, (x, y) in enumerate([(500, 1100), (560, 1000)])]
    return [L("bg", bg), L("shop", shop), L("glass", glass), L("sidewalk", sidewalk), L("cane", cane, pivot=(250, 1500), sway=(3, 1, 0)), *person_layers(E, "walk", prefix="e"),
            *person_layers(Y, "walk", prefix="y"), L("bags", bags, bob=(5, .5, 0)), *hearts]


# ================================================================== reel D: BG 4.39, faith, focus, practice
def course_graveyard():
    bg = bg_rect("cgy", [(0, "#2b2d42"), (1, "#1b1b2f")])
    d = desk(1350, "#3d405b", "#5c677d")
    mon = monitor(110, 300, 860, 760, "#f8f9fa", text(150, 380, "My courses", 40, "#212529", 900, "start"))
    cards = []
    for i, (t, p, c) in enumerate([("Python in 30 days", 12, "#3a86ff"), ("Learn Spanish", 4, "#ff006e"), ("Guitar basics", 7, "#fb5607"), ("Design pro", 0, "#8338ec")]):
        x, y = 150 + (i % 2) * 400, 420 + (i // 2) * 300
        cards.append(L(f"c{i}", f'<rect x="{x}" y="{y}" width="370" height="260" rx="14" fill="#fff" stroke="#dee2e6" stroke-width="3"/><rect x="{x}" y="{y}" width="370" height="120" rx="14" fill="{c}"/>'
                       + text(x + 20, y + 170, t, 28, "#212529", 800, "start") + f'<rect x="{x+20}" y="{y+200}" width="330" height="16" rx="8" fill="#e9ecef"/>'
                       f'<rect x="{x+20}" y="{y+200}" width="{max(6, 330*p/100):.0f}" height="16" rx="8" fill="#2a9d8f"/>' + text(x + 350, y + 245, f"{p}%", 26, "#6c757d", 800, "end"),
                       pop=.2 + i * .35))
    dust = PROC("dust", type="dust", n=40, color=(200, 200, 220), region=(100, 300, 980, 1100))
    F = person(540, 1950, 1.1, pose="sit", expr="sad", shirt="#ef476f", arm_r=-30, arm_l=-30, flip=True, head_tilt=-10)
    cobweb = '<path d="M970 300 L870 300 M970 300 L970 400 M970 300 L900 370 M890 300 Q910 330 970 320 M970 360 Q930 340 920 300" stroke="#adb5bd" stroke-width="3" fill="none"/>'
    return [L("bg", bg), L("mon", mon), *cards, L("cobweb", cobweb), dust, L("d", d), *person_layers(F, "idle")]


def dusty_guitar():
    bg = room("#e9edc9", "#dde5b6", "#a98467", 1450)
    corner = '<path d="M700 0 L700 1450" stroke="#ccd5ae" stroke-width="6"/>'
    gt = guitar(820, 1450, 1.2, -12)
    dust = '<path d="M770 1420 q60 -24 120 0" stroke="#ced4da" stroke-width="12" fill="none" opacity=".8"/><ellipse cx="840" cy="1500" rx="140" ry="16" fill="#adb5bd" opacity=".45"/>'
    web = '<path d="M690 120 L590 120 M690 120 L690 220 M690 120 L620 190 M610 120 Q630 150 690 140 M690 180 Q650 160 640 120" stroke="#adb5bd" stroke-width="3" fill="none"/>'
    ph = ('<rect x="160" y="520" width="380" height="680" rx="40" fill="#212529"/><rect x="180" y="550" width="340" height="620" rx="26" fill="#fff"/>'
          + text(350, 640, "🦉 Language app", 30, "#2d6a4f", 800) + text(350, 800, "🔥 0", 120, "#adb5bd", 900) + text(350, 900, "streak lost", 34, "#d00000", 800)
          + text(350, 1000, "Day 1 again?", 28, "#6c757d", 700))
    crack = '<path d="M250 760 l40 40 l-30 30 l50 50" stroke="#d00000" stroke-width="5" fill="none"/>'
    clock = clock_face(380, 280, 90, 120, 300, "#6c584c", "#fefae0")
    motes = PROC("dust", type="dust", n=30, color=(255, 255, 230), region=(600, 600, 1080, 1450))
    return [L("bg", bg), L("corner", corner), L("web", web, sway=(2, 3, 0), pivot=(690, 120)), L("clock", clock), L("gt", gt), L("dust", dust), motes,
            L("ph", ph, pivot=(350, 860), sway=(1.5, 3, 0)), L("crack", crack, wipe=(1.2, .4))]


def skill_hopper():
    bg = bg_rect("skh", [(0, "#c77dff"), (1, "#7b2cbf")])
    pads = [("🎸", 180, 1500), ("🧑‍💻", 420, 1200), ("🎨", 700, 1450), ("📷", 900, 1100), ("🗣", 560, 820), ("🏋", 200, 900)]
    plat = [L(f"pl{i}", f'<ellipse cx="{x}" cy="{y+70}" rx="110" ry="26" fill="#e0aaff"/><circle cx="{x}" cy="{y}" r="74" fill="#fff" opacity=".9"/>' + text(x, y + 26, e, 70, "#000"),
              pivot=(x, y), bob=(14, 2 + i * .3, i * .4)) for i, (e, x, y) in enumerate(pads)]
    path = '<path d="M180 1430 Q300 1100 420 1130 Q560 1160 700 1380 Q800 1000 900 1030 Q760 700 560 750 Q380 760 200 830" stroke="#fff" stroke-width="6" fill="none" stroke-dasharray="4 20" stroke-linecap="round"/>'
    F = person(560, 1650, .8, pose="run", expr="surprised", shirt="#ffd60a", arm_r=-120, arm_l=120)
    newb = '<rect x="660" y="300" width="300" height="100" rx="50" fill="#ff006e"/>' + text(810, 365, "NEW! ✨", 46, "#fff", 900)
    return [L("bg", bg), PROC("tw", type="twinkle", n=40, color=(255, 255, 255), region=(0, 0, 1080, 1920)), L("path", path, alpha=(.4, 1.5)), *plat,
            *person_layers(F, "run"), L("newb", newb, pivot=(810, 350), pop=1, pulse=(.06, .8, 0))]


def gurukul_dawn():
    bg = bg_rect("gkd", [(0, "#ffcb77"), (.5, "#fef9ef"), (1, "#c9e4ca")])
    sun = sun_disc(800, 520, 110, "#fff3b0", "#ffe8a3", "gkds")
    hills = '<path d="M-50 980 Q260 820 520 940 Q780 840 1130 960 L1130 1100 L-50 1100 Z" fill="#87bba2"/>'
    hut = '<rect x="60" y="860" width="260" height="200" fill="#bc8a5f"/><path d="M30 880 L190 720 L350 880 Z" fill="#8b5e34"/><rect x="160" y="940" width="70" height="120" fill="#6b4226"/>'
    ground = '<rect y="1080" width="1080" height="840" fill="#a7c957"/><ellipse cx="560" cy="1600" rx="460" ry="120" fill="#c9a66b"/>'
    trunk, crown = banyan(700, 1500, .8)
    teacher = person(700, 1560, .85, pose="sit", expr="calm", shirt="#fefae0", pants="#f4a261", hair="#e9ecef", arm_r=-70, arm_l=-30, flip=True)
    seats = ('<rect x="720" y="1380" width="180" height="180" rx="20" fill="#8d99ae"/><rect x="720" y="1380" width="180" height="24" rx="10" fill="#adb5bd"/>'
             '<rect x="90" y="1590" width="480" height="44" rx="20" fill="#7f5539"/><rect x="130" y="1634" width="40" height="90" fill="#6b4226"/><rect x="490" y="1634" width="40" height="90" fill="#6b4226"/>')
    kids = []
    for i, (x, sh) in enumerate([(240, "#ffb703"), (390, "#fb8500"), (540, "#ffd166")]):
        Kd = person(x, 1720, .6, pose="sit", expr="happy", shirt=sh, head_scale=1.25, arm_r=-40, arm_l=-40)
        kids += person_layers(Kd, "idle", prefix=f"k{i}", t0=i * .5)
    book = palm_leaf_book(640, 1660, .6)
    lamp = diya(870, 1600, 1.0)
    fl = flame(870, 1565, 1.0)
    return [L("bg", bg), L("sun", sun, pivot=(800, 520), pulse=(.03, 4, 0)), L("birds", bird(200, 400, 1.2) + bird(300, 460, .8), drift=(12, 0)), L("hills", hills), L("hut", hut), L("ground", ground),
            L("trunk", trunk), L("crown", crown, pivot=(700, 900), sway=(.6, 5, 0)), L("seats", seats), *person_layers(teacher, "idle", prefix="t"), *kids, L("book", book), L("lamp", lamp),
            L("fl", fl, pivot=(870, 1585), sway=(4, 1.2, 0)), PROC("dust", type="dust", n=20, color=(255, 240, 200), region=(100, 600, 1000, 1500))]


def krishna_lamp_scroll():
    bg = bg_rect("kls", [(0, "#1b1b3a"), (.5, "#693668"), (1, "#a74482")])
    stars = stars_field(70, 91, (0, 0, 1080, 800))
    moon = '<circle cx="820" cy="300" r="70" fill="#fff4d6"/>'
    rock = '<path d="M-50 1500 Q200 1380 540 1420 Q860 1380 1130 1500 L1130 1920 L-50 1920 Z" fill="#3c1642"/><path d="M-50 1650 Q540 1560 1130 1650 L1130 1920 L-50 1920 Z" fill="#2a0e30"/>'
    river = '<path d="M-50 1300 Q540 1260 1130 1300 L1130 1420 Q540 1380 -50 1420 Z" fill="#8e6c88" opacity=".7"/>'
    K = krishna(380, 1560, 1.0, pose="bless")
    A = arjuna(760, 1570, .8, flip=True)
    halo = glow(380, 1000, 380, "#ffd6a5", .55, "klsh")
    scroll = ('<g transform="translate(620 1080) scale(.8)"><rect x="-130" y="-70" width="260" height="140" fill="#fefae0"/><rect x="-150" y="-80" width="24" height="160" rx="10" fill="#bc6c25"/>'
              '<rect x="126" y="-80" width="24" height="160" rx="10" fill="#bc6c25"/>' + "".join(f'<line x1="-100" y1="{-40+i*24}" x2="100" y2="{-40+i*24}" stroke="#dda15e" stroke-width="5"/>' for i in range(4)) + '</g>')
    sglow = glow(620, 1080, 200, "#fff3b0", .6, "klsg")
    lamp = diya(560, 1500, 1.1) + flame(560, 1460, 1.1)
    return [L("bg", bg), L("stars", stars), PROC("tw", type="twinkle", n=40, color=(255, 255, 230), region=(0, 0, 1080, 800)), L("moon", moon), L("river", river), PROC("rp", type="ripples", center=(540, 1360)),
            L("rock", rock), L("halo", halo, pivot=(380, 1000), pulse=(.05, 4, 0)), *a_layers(A), *k_layers(K, (380, 1560)), L("sglow", sglow, pivot=(620, 1080), pulse=(.08, 2, 0)),
            L("scroll", scroll, pivot=(620, 1080), bob=(10, 3, 0)), L("lamp", lamp), PROC("sparks", type="sparks", n=30, color=(255, 230, 180), region=(300, 800, 800, 1450))]


def one_page_desk():
    bg = room("#e7ecef", "#dfe6ea", "#8b8c89", 1350) + window(620, 220, 380, 460, "#bde0fe", "#fff", sun_disc(820, 380, 50, "#fff3b0", "#fff3c4", "opdw"))
    d = desk(1350, "#6c757d", "#a3a3a3")
    bk = book_open(400, 1290, 1.6, "#6a4c93")
    pen = '<rect x="560" y="1240" width="160" height="16" rx="8" fill="#1d3557" transform="rotate(-20 640 1248)"/>'
    box = ('<rect x="820" y="1180" width="180" height="170" rx="12" fill="#adb5bd"/><rect x="820" y="1180" width="180" height="30" rx="8" fill="#868e96"/>' + phone(910, 1170, 60, 100, "#1b1b22", 0)
           + text(910, 1300, "later", 30, "#495057", 800))
    F = person(400, 1950, 1.1, pose="sit", expr="focused", shirt="#e76f51", sex="f", arm_r=-40, arm_l=-45)
    plan = [L(f"t{i}", sticky(x, 700 + i * 0, lab, c, r, .8), pivot=(x, 700), pop=.4 + i * .5) for i, (x, lab, c, r) in enumerate([(160, "1 page", "#ffd166", -6), (330, "1 chord", "#b9fbc0", 4), (500, "1 lesson", "#8ecae6", -3)])]
    ticks = [L(f"k{i}", tick(x, 820, .6, "#2a9d8f", 10), pivot=(x, 820), pop=1.6 + i * .5) for i, x in enumerate((160, 330, 500))]
    return [L("bg", bg), *plan, *ticks, L("d", d), L("box", box, pop=.2), *person_layers(F, "typing"), L("bk", bk), L("pen", pen)]


def skill_tree_bloom():
    sky = bg_rect("stb", [(0, "#cdb4db"), (.6, "#ffc8dd"), (1, "#ffafcc")])
    sun = sun_disc(540, 500, 150, "#fff1e6", "#ffe5ec", "stbs")
    ground = '<path d="M-50 1500 Q540 1420 1130 1500 L1130 1920 L-50 1920 Z" fill="#83c5be"/>'
    trunk = '<path d="M500 1500 Q510 1200 470 1000 L540 960 L610 1000 Q570 1200 580 1500 Z" fill="#7f5539"/><path d="M520 1100 Q420 1000 360 920 M560 1060 Q680 980 740 900" stroke="#7f5539" stroke-width="22" fill="none" stroke-linecap="round"/>'
    blossoms = []
    for i, (x, y, r) in enumerate([(360, 880, 110), (740, 860, 110), (540, 760, 140), (440, 700, 90), (650, 680, 90), (540, 600, 80)]):
        blossoms.append(L(f"bl{i}", f'<circle cx="{x}" cy="{y}" r="{r}" fill="{["#ff8fab", "#fb6f92", "#ffc2d1"][i % 3]}"/>'
                          + "".join(f'<circle cx="{x+r*.6*math.cos(math.radians(a)):.0f}" cy="{y+r*.6*math.sin(math.radians(a)):.0f}" r="10" fill="#fff"/>' for a in range(0, 360, 72)),
                          pivot=(x, y), pop=.3 + i * .45, pulse=(.02, 3, i)))
    labels = [L(f"lb{i}", text(x, y, s, 30, "#5a189a", 800), pop=.6 + i * .5) for i, (s, x, y) in enumerate([("day 1", 200, 1400), ("day 30", 900, 1120), ("day 100", 540, 470)])]
    F = person(820, 1760, .9, pose="sit", expr="calm", shirt="#6a4c93", sex="f", arm_r=-60, arm_l=-60, flip=True)
    bk = book_open(760, 1640, .8, "#2a9d8f")
    rock = stone(930, 1610, 120, 46, "#6c757d")
    petals = PROC("sparks", type="sparks", n=30, color=(255, 200, 220), region=(200, 500, 900, 1500))
    return [L("sky", sky), L("sun", sun, pivot=(540, 500), pulse=(.03, 4, 0)), L("ground", ground), L("trunk", trunk), *blossoms, petals, *labels, L("rock", rock), *person_layers(F, "idle"), L("bk", bk)]


NEW = {
    "shloka_lamplight": {"vb": FULL, "layers": panel("#1a1f4a", "#3a1a05", "#ffd27a"), "cam": PANEL_CAM},
    "takeaway_lamplight": {"vb": FULL, "layers": panel("#151a3e", "#2e1404", "#ffe6a8"), "cam": PANEL_CAM},
    "shloka_lotuspond": {"vb": FULL, "layers": panel("#7a2c5e", "#043a3a", "#ffd1e6"), "cam": PANEL_CAM},
    "takeaway_lotuspond": {"vb": FULL, "layers": panel("#6a244f", "#032e2e", "#ffe6a0"), "cam": PANEL_CAM},
    "shloka_marigold": {"vb": FULL, "layers": panel("#8a4a00", "#3a0a12", "#ffe08a"), "cam": PANEL_CAM},
    "takeaway_marigold": {"vb": FULL, "layers": panel("#7a4000", "#30080f", "#fff0b0"), "cam": PANEL_CAM},
    "shloka_wisteria": {"vb": FULL, "layers": panel("#5b4b8a", "#0f2a3a", "#e6dcff"), "cam": PANEL_CAM},
    "takeaway_wisteria": {"vb": FULL, "layers": panel("#4e407a", "#0c2230", "#ffe39a"), "cam": PANEL_CAM},
}
_SCENES = [("inbox_chaos", (1.03, 1.10), ((0, 0), (0, -20))), ("notif_tug", (1.04, 1.12), ((0, 10), (0, -20))),
           ("scattered_evening", (1.03, 1.10), ((-20, 0), (20, 0))), ("still_shrine_lamp", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_hermit_lamp", (1.03, 1.10), ((0, 10), (0, -20))), ("phone_drawer", (1.04, 1.12), ((0, 20), (0, -10))),
           ("focus_timer", (1.03, 1.10), ((0, 0), (0, -20))),
           ("group_chat_drama", (1.04, 1.12), ((0, 20), (0, -10))), ("sponge_soak", (1.03, 1.10), ((0, -10), (0, 10))),
           ("lotus_leaf_macro", (1.12, 1.03), ((0, -20), (0, 0))), ("krishna_lotus_pond", (1.03, 1.10), ((0, 10), (0, -20))),
           ("umbrella_walk", (1.04, 1.10), ((20, 0), (-20, 0))), ("mute_chat", (1.03, 1.10), ((0, 10), (0, -10))),
           ("calm_desk_storm", (1.04, 1.12), ((0, 0), (0, -20))),
           ("favor_ledger", (1.03, 1.10), ((0, 10), (0, -10))), ("gift_tracking", (1.04, 1.12), ((0, 20), (0, -10))),
           ("charity_selfie", (1.03, 1.10), ((-20, 0), (20, 0))), ("temple_annadanam", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_offering_arch", (1.03, 1.10), ((0, 10), (0, -20))), ("doorstep_gift", (1.04, 1.10), ((0, 20), (0, -20))),
           ("groceries_help", (1.03, 1.10), ((20, 0), (-20, 0))),
           ("course_graveyard", (1.03, 1.10), ((0, 0), (0, -20))), ("dusty_guitar", (1.04, 1.12), ((-20, 10), (20, -10))),
           ("skill_hopper", (1.03, 1.10), ((0, 20), (0, -20))), ("gurukul_dawn", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_lamp_scroll", (1.03, 1.10), ((0, 10), (0, -20))), ("one_page_desk", (1.04, 1.10), ((0, 20), (0, -20))),
           ("skill_tree_bloom", (1.04, 1.12), ((0, 20), (0, -10)))]
for _n, _z, _p in _SCENES:
    assert _n not in V10, f"scene name {_n} already used"
    NEW[_n] = {"vb": FULL, "layers": globals()[_n](), "cam": cam(_z, _p)}
import os as _os
SHOTS = {**V10, **NEW} if _os.environ.get("ART_ALL") else dict(NEW)
ALL = {**V10, **NEW}
