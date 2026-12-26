"""v13 scene library: everything in art_v12 plus 32 new scenes (6 everyday + 1 sacred + 1 Krishna per reel) and 4 new
panel colour themes (sandalwood, tulsi, ruby, lagoon), for BG 3.19 (work without attachment), 9.27 (whatever you do,
offer it), 2.38 (alike in gain and loss, victory and defeat) and 2.66 (no peace without a steady mind)."""
import math
from kit import person, krishna, arjuna, shade, horse_silhouette
from art_flat import W, H, lin, chariot
from art_layers import L, PROC
from art_v4 import FULL, bg_rect, person_layers, glow, text, room, panel, chair
from art_v6 import phone, bubble, sticky, heart, tick, flame, tree, sun_disc, diya
from art_v7 import k_layers, a_layers, cloud, bird, mug, plant, desk, laptop, cam, PANEL_CAM, mountain_range, bed
from art_v8 import window, table, clock_face, star_dots, lotus, car
from art_v9 import monitor, book_open, parcel
from art_v10 import stars_field, stone, confetti, tent, banyan
from art_v11 import lamp_steady, flame_tall, chat_bubble, marigold_string
from art_v12 import ALL as V12, waves, plate, photo


# ================================================================== helpers
def spotlight(x, y_top, y_bot, w_top, w_bot, col="#fff8dc", op=.35):
    return (f'<path d="M{x-w_top/2} {y_top} L{x+w_top/2} {y_top} L{x+w_bot/2} {y_bot} L{x-w_bot/2} {y_bot} Z" fill="{col}" opacity="{op}"/>'
            f'<ellipse cx="{x}" cy="{y_bot}" rx="{w_bot/2}" ry="{w_bot/9:.0f}" fill="{col}" opacity="{op+.15:.2f}"/>')


def trophy(x, y, s=1.0, col="#ffd166"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -200 L60 -200 Q60 -110 0 -90 Q-60 -110 -60 -200 Z" fill="{col}"/>'
            f'<path d="M-60 -185 Q-110 -180 -95 -140 Q-85 -115 -50 -120" stroke="{col}" stroke-width="12" fill="none"/>'
            f'<path d="M60 -185 Q110 -180 95 -140 Q85 -115 50 -120" stroke="{col}" stroke-width="12" fill="none"/>'
            f'<rect x="-12" y="-92" width="24" height="50" fill="{shade(col, .8)}"/><rect x="-50" y="-44" width="100" height="44" rx="6" fill="#6b4226"/>'
            f'<path d="M-30 -180 Q-26 -130 -6 -110" stroke="#fff" stroke-width="7" fill="none" opacity=".5"/></g>')


def bug(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="34" ry="44" fill="#e63946"/><circle cx="0" cy="-48" r="20" fill="#9d0208"/>'
            '<line x1="0" y1="-40" x2="0" y2="44" stroke="#9d0208" stroke-width="4"/>'
            + "".join(f'<line x1="{sx*30}" y1="{dy}" x2="{sx*58}" y2="{dy-10}" stroke="#212529" stroke-width="5" stroke-linecap="round"/>' for sx in (-1, 1) for dy in (-14, 6, 26))
            + '<path d="M-8 -64 L-20 -86 M8 -64 L20 -86" stroke="#212529" stroke-width="4"/></g>')


def rain_lines(seed, n, region, col="#a9c6de"):
    import random
    r = random.Random(seed)
    x0, y0, x1, y1 = region
    return "".join(f'<line x1="{(x:=r.uniform(x0, x1)):.0f}" y1="{(y:=r.uniform(y0, y1)):.0f}" x2="{x-10:.0f}" y2="{y+44:.0f}" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity=".8"/>' for _ in range(n))


def cow(x, y, s=1.0, col="#f8f9fa", flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><rect x="-110" y="-150" width="220" height="100" rx="44" fill="{col}"/>'
            '<ellipse cx="-30" cy="-110" rx="34" ry="24" fill="#8d6e63"/><ellipse cx="50" cy="-90" rx="26" ry="18" fill="#8d6e63"/>'
            + "".join(f'<rect x="{lx}" y="-60" width="22" height="70" rx="8" fill="{shade(col, .85)}"/>' for lx in (-96, -60, 50, 84))
            + f'<ellipse cx="140" cy="-150" rx="44" ry="36" fill="{col}"/><ellipse cx="166" cy="-136" rx="24" ry="18" fill="#ffc8dd"/>'
            '<path d="M118 -180 q-12 -26 6 -34 M150 -184 q10 -26 26 -22" stroke="#d6ccc2" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<circle cx="138" cy="-158" r="6" fill="#212529"/><path d="M-110 -120 q-40 20 -30 70" stroke="#d6ccc2" stroke-width="6" fill="none"/></g>')


def tulsi_planter(x, y, s=1.0):
    leaves = "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="18" ry="10" fill="{c}" transform="rotate({r} {dx} {dy})"/>'
                     for dx, dy, r, c in [(-40, -250, -30, "#40916c"), (40, -260, 30, "#52b788"), (-20, -300, -20, "#2d6a4f"), (24, -310, 25, "#40916c"),
                                           (0, -350, 0, "#52b788"), (-50, -200, -40, "#2d6a4f"), (52, -210, 40, "#52b788"), (-10, -390, -10, "#40916c")])
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-160" width="220" height="160" fill="#e76f51"/>'
            '<rect x="-130" y="-180" width="260" height="30" fill="#f4a261"/><rect x="-130" y="-10" width="260" height="20" fill="#bc6c25"/>'
            '<path d="M-40 -100 L0 -140 L40 -100 L0 -60 Z" fill="#ffd166"/><circle cx="0" cy="-100" r="12" fill="#e63946"/>'
            '<path d="M0 -180 L0 -380 M0 -260 L-40 -300 M0 -230 L44 -270" stroke="#6b4226" stroke-width="6"/>' + leaves + '</g>')


def kolam(cx, cy, r, col="#fff"):
    dots = "".join(f'<circle cx="{cx+i*r/3:.0f}" cy="{cy+j*r/6:.0f}" r="5" fill="{col}"/>' for i in range(-2, 3) for j in range(-2, 3))
    loops = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*k:.0f}" ry="{r*k/2.2:.0f}" fill="none" stroke="{col}" stroke-width="5" transform="rotate({a} {cx} {cy})"/>'
                    for k, a in [(1, 0), (.7, 45), (.7, -45), (.45, 90)])
    return loops + dots


def pot_steam(x, y, s=1.0, col="#adb5bd"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-110" rx="140" ry="24" fill="{shade(col, .7)}"/>'
            f'<path d="M-140 -110 L-120 0 L120 0 L140 -110 Z" fill="{col}"/><rect x="-190" y="-100" width="60" height="18" rx="9" fill="#495057"/><rect x="130" y="-100" width="60" height="18" rx="9" fill="#495057"/>'
            '<ellipse cx="0" cy="-112" rx="120" ry="16" fill="#f4a261"/></g>')


def stove(x, y):
    return (f'<rect x="{x-260}" y="{y}" width="520" height="40" rx="8" fill="#343a40"/><rect x="{x-240}" y="{y+40}" width="480" height="400" fill="#adb5bd"/>'
            f'<ellipse cx="{x}" cy="{y+4}" rx="120" ry="14" fill="#4361ee" opacity=".6"/>')


def meter_dial(cx, cy, r, ang, labels=("quiet", "LOUD")):
    arc = f'<path d="M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy}" fill="none" stroke="#dee2e6" stroke-width="34"/>'
    seg = "".join(f'<path d="M{cx+r*math.cos(math.radians(180+a)):.0f} {cy+r*math.sin(math.radians(180+a)):.0f} A{r} {r} 0 0 1 {cx+r*math.cos(math.radians(180+a+36)):.0f} {cy+r*math.sin(math.radians(180+a+36)):.0f}" fill="none" stroke="{c}" stroke-width="34"/>'
                  for a, c in zip(range(0, 180, 36), ["#2a9d8f", "#8ac926", "#ffca3a", "#ff924c", "#ff595e"]))
    return arc + seg + text(cx - r, cy + 60, labels[0], 30, "#495057", 800) + text(cx + r, cy + 60, labels[1], 30, "#495057", 800)


def needle(cx, cy, r):
    return f'<path d="M{cx-10} {cy} L{cx} {cy-r} L{cx+10} {cy} Z" fill="#212529"/><circle cx="{cx}" cy="{cy}" r="22" fill="#212529"/>'


def elevator_panel(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#adb5bd"/><rect x="{x+20}" y="{y+20}" width="{w-40}" height="{h-40}" rx="10" fill="#ced4da"/>'
            f'<line x1="{x+w/2}" y1="{y+20}" x2="{x+w/2}" y2="{y+h-20}" stroke="#868e96" stroke-width="6"/>')


def screen_card(x, y, w, h, col, title):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#fff" stroke="{col}" stroke-width="6"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="20" fill="{col}"/><rect x="{x}" y="{y+26}" width="{w}" height="20" fill="{col}"/>'
            + text(x + w / 2, y + 34, title, 26, "#fff", 900)
            + "".join(f'<rect x="{x+20}" y="{y+70+i*30}" width="{w-40-(i%2)*40}" height="14" rx="7" fill="#dee2e6"/>' for i in range(max(1, int((h - 90) / 30)))))


def monkey(x, y, s=1.0, col="#a0522d"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M30 20 Q90 40 80 -30 Q76 -60 100 -70" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="0" rx="40" ry="50" fill="{col}"/><circle cx="0" cy="-66" r="38" fill="{col}"/><circle cx="-38" cy="-70" r="14" fill="{col}"/><circle cx="38" cy="-70" r="14" fill="{col}"/>'
            '<ellipse cx="0" cy="-58" rx="26" ry="22" fill="#f1c27d"/><circle cx="-10" cy="-68" r="5" fill="#212529"/><circle cx="10" cy="-68" r="5" fill="#212529"/>'
            '<path d="M-8 -50 Q0 -44 8 -50" stroke="#212529" stroke-width="3" fill="none"/>'
            f'<path d="M-30 -20 Q-80 -60 -70 -110" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M30 -20 Q70 -50 60 -100" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/></g>')


def waterfall(x, y0, y1, w):
    stripes = "".join(f'<rect x="{x-w/2+i*w/6:.0f}" y="{y0}" width="{w/12:.0f}" height="{y1-y0}" fill="#e0fbfc" opacity=".55"/>' for i in range(6))
    return f'<rect x="{x-w/2}" y="{y0}" width="{w}" height="{y1-y0}" fill="#90e0ef"/>' + stripes


def notebook(x, y, w, h, rot=0, lines=()):
    body = (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fffdf7"/>'
            + "".join(f'<line x1="{x+20}" y1="{y+70+i*56}" x2="{x+w-20}" y2="{y+70+i*56}" stroke="#bde0fe" stroke-width="3"/>' for i in range(int((h - 80) / 56)))
            + f'<line x1="{x+60}" y1="{y}" x2="{x+60}" y2="{y+h}" stroke="#ffadad" stroke-width="3"/>'
            + "".join(f'<circle cx="{x+24}" cy="{y+40+i*70}" r="9" fill="#adb5bd"/>' for i in range(int(h / 70))) + '</g>')
    return body


def city_skyline(y, col, seed=3):
    import random
    r = random.Random(seed)
    out, x = [], -20
    while x < 1100:
        w, h = r.randint(70, 150), r.randint(160, 460)
        out.append(f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{col}"/>')
        for wy in range(y - h + 30, y - 20, 60):
            for wx in range(x + 14, x + w - 20, 36):
                if r.random() < .45:
                    out.append(f'<rect x="{wx}" y="{wy}" width="16" height="24" fill="#ffe8a3" opacity=".8"/>')
        x += w + r.randint(4, 20)
    return "".join(out)


# ================================================================== reel A: BG 3.19, work without attachment
def late_fix_office():
    bg = bg_rect("lfo", [(0, "#14213d"), (1, "#283b5b")])
    win = window(620, 200, 400, 520, "#0b132b", "#3a506b", star_dots([(700, 300, 3), (900, 260, 2), (820, 420, 3)]) + '<circle cx="920" cy="360" r="40" fill="#fff8e1"/>')
    clock = clock_face(250, 360, 110, 0, 60)
    clk_lab = text(250, 520, "11:47 pm", 34, "#e0e1dd", 800)
    d = desk(1300, "#1b263b", "#415a77")
    lap = laptop(760, 1300, "#caf0f8", 1.2)
    glowl = glow(760, 1100, 380, "#caf0f8", .35, "lfog")
    bugs = [L(f"bug{i}", bug(x, y, .9), pivot=(x, y), pop=.3 + i * .35, bob=(8, 1.2, i)) for i, (x, y) in enumerate([(240, 900), (860, 880), (360, 760), (760, 720)])]
    ticks = [L(f"tk{i}", tick(x - 30, y + 20, 1.2, "#52b788", 16), pop=2.2 + i * .35) for i, (x, y) in enumerate([(240, 900), (860, 880), (360, 760), (760, 720)])]
    F = person(400, 1540, 1.0, pose="sit", expr="focused", shirt="#f4a261", arm_l=-70, arm_r=-70)
    cup = mug(120, 1300, "#e76f51") + mug(200, 1300, "#457b9d")
    return [L("bg", bg), L("win", win), L("clock", clock), L("clk_lab", clk_lab), L("glowl", glowl, pivot=(760, 1100), pulse=(.05, 2, 0)),
            *person_layers(F, "typing"), L("d", d), L("lap", lap), L("cup", cup), *bugs, *ticks]


def award_spotlight():
    bg = bg_rect("asp", [(0, "#10002b"), (1, "#3c096c")])
    curtain = ('<path d="M0 0 L240 0 Q200 600 260 1300 L0 1300 Z" fill="#9d0208"/><path d="M1080 0 L840 0 Q880 600 820 1300 L1080 1300 Z" fill="#9d0208"/>'
               '<path d="M0 0 L1080 0 L1080 120 Q540 190 0 120 Z" fill="#6a040f"/>')
    stage = '<rect y="1300" width="1080" height="620" fill="#3a0ca3"/><rect y="1290" width="1080" height="20" fill="#7b2cbf"/>'
    beam = spotlight(620, 0, 1560, 120, 520)
    hero = person(620, 1600, .95, pose="stand", expr="happy", shirt="#ffb703", arm_r=-160, arm_l=10)
    tr = trophy(700, 980, .8)
    banner = '<rect x="330" y="200" width="420" height="90" rx="14" fill="#ffd166"/>' + text(540, 262, "STAR OF THE MONTH", 34, "#3c096c", 900)
    us = person(180, 1700, .85, pose="stand", expr="sad", shirt="#4a4e69", arm_l=10, arm_r=-10, head_tilt=10)
    shadow_ov = '<rect x="0" y="1100" width="340" height="820" fill="#10002b" opacity=".35"/>'
    claps = [L(f"cl{i}", text(x, y, "👏", 56, "#fff"), pop=.6 + i * .3, bob=(10, .6, i * .2)) for i, (x, y) in enumerate([(860, 1500), (960, 1400), (900, 1680)])]
    return [L("bg", bg), L("curtain", curtain), L("stage", stage), L("beam", beam, alpha=(.6, 2.2)), L("banner", banner, pop=.2),
            *person_layers(hero, "happy", "h"), L("tr", tr, pivot=(700, 900), bob=(6, 1.2, 0)), *person_layers(us, "idle", "u"), L("shadow_ov", shadow_ov), *claps,
            PROC("sparks", type="sparks", n=30, color=(255, 230, 150), region=(400, 600, 860, 1400))]


def slump_desk_rain():
    bg = room("#5c677d", "#4a5568", "#33415c", 1350)
    win = window(140, 220, 800, 640, "#7d8597", "#979dac", '<rect x="140" y="660" width="800" height="200" fill="#5c677d"/>')
    rain = rain_lines(7, 60, (150, 230, 930, 850))
    d = desk(1350, "#2b2d42", "#5c677d")
    lap = laptop(780, 1350, "#8d99ae", 1.1)
    F = person(420, 1610, 1.0, pose="sit", expr="sad", shirt="#6c757d", arm_l=-80, arm_r=-80, head_tilt=28)
    th = bubble(560, 980, 380, 120, ["why even try?"], "#495057", "#495057", 40)
    drops = [L(f"dr{i}", rain_lines(20 + i, 12, (150, 230, 930, 850), "#cfe0ef"), drift=(-10, 120), alpha=(.4, .9 + i * .2)) for i in range(3)]
    return [L("bg", bg), L("win", win), L("rain", rain), *drops, *person_layers(F, "idle"), L("d", d), L("lap", lap), L("th", th, pop=1.4, bob=(6, 2, 0))]


def chariot_starlit_camp():
    sky = bg_rect("csc", [(0, "#03045e"), (.6, "#023e8a"), (1, "#0077b6")])
    stars = stars_field(70, 13, (0, 0, 1080, 1000))
    moon = '<circle cx="230" cy="330" r="80" fill="#fffbe6"/>' + glow(230, 330, 240, "#fffbe6", .35, "cscm")
    hills = mountain_range(1250, "#023047", [(120, 1040), (320, 1120), (560, 980), (800, 1100), (1000, 1020)])
    ground = '<rect y="1250" width="1080" height="670" fill="#0b2545"/>'
    tents = tent(160, 1330, 200, 140, "#264653") + tent(900, 1340, 220, 150, "#264653") + tent(720, 1300, 150, 100, "#1d3557")
    fires = "".join(glow(x, y, 120, "#ffb703", .6, f"cscf{i}") for i, (x, y) in enumerate([(300, 1380), (980, 1400)]))
    ch = chariot(540, 1560, .85, silhouette="#011627")
    flag = '<rect x="600" y="980" width="8" height="300" fill="#011627"/><path d="M608 980 L700 1004 L608 1030 Z" fill="#f77f00"/>'
    return [L("sky", sky), L("stars", stars), PROC("tw", type="twinkle", n=50, color=(255, 255, 230), region=(0, 0, 1080, 900)),
            L("moon", moon, pivot=(230, 330), pulse=(.03, 4, 0)), L("hills", hills), L("ground", ground), L("tents", tents), L("fires", fires, pivot=(640, 1390), pulse=(.08, 1.1, 0)),
            L("flag", flag, pivot=(604, 1000), sway=(3, 2.4, 0)), L("ch", ch), PROC("dust", type="dust", n=30, color=(255, 200, 120), region=(200, 1200, 1000, 1500))]


def krishna_wheel_noon():
    sky = bg_rect("kwn", [(0, "#ffe8a3"), (.6, "#ffd480"), (1, "#e9a84c")])
    wheel = ('<circle cx="760" cy="760" r="300" fill="none" stroke="#c9a227" stroke-width="26"/><circle cx="760" cy="760" r="60" fill="#c9a227"/>'
             + "".join(f'<line x1="760" y1="760" x2="{760+290*math.cos(math.radians(a)):.0f}" y2="{760+290*math.sin(math.radians(a)):.0f}" stroke="#c9a227" stroke-width="12"/>' for a in range(0, 360, 30)))
    halo = glow(380, 1000, 520, "#fff8e1", .6, "kwnh")
    palace = ('<g opacity=".55"><rect x="700" y="1250" width="340" height="200" fill="#d4a373"/><path d="M690 1250 L870 1120 L1050 1250 Z" fill="#bc6c25"/>'
              '<rect x="760" y="1320" width="40" height="80" fill="#6b4226"/><rect x="940" y="1320" width="40" height="80" fill="#6b4226"/>'
              '<rect x="866" y="1060" width="6" height="70" fill="#6b4226"/><path d="M872 1060 l40 14 l-40 14 Z" fill="#e63946"/></g>')
    ground = '<path d="M-50 1450 Q540 1400 1130 1450 L1130 1920 L-50 1920 Z" fill="#a98467"/>'
    K = krishna(340, 1560, 1.02, pose="bless")
    A = arjuna(660, 1580, .82, flip=True)
    return [L("sky", sky), L("wheel", wheel, pivot=(760, 760), rotate=8), L("halo", halo, pivot=(380, 1000), pulse=(.05, 4, 0)), L("palace", palace),
            L("ground", ground), *a_layers(A), *k_layers(K, (340, 1560)), PROC("sparks", type="sparks", n=30, color=(255, 240, 190), region=(100, 500, 700, 1500))]


def deploy_quiet_tick():
    bg = room("#e9f5db", "#cfe1b9", "#97a97c", 1320)
    mon = monitor(200, 300, 680, 520, "#f8f9fa",
                  '<rect x="240" y="340" width="600" height="60" rx="10" fill="#e9ecef"/>' + text(270, 382, "release v2.4", 32, "#495057", 800, "start"))
    btn = '<rect x="380" y="560" width="320" height="110" rx="55" fill="#2a9d8f"/>' + text(540, 630, "Deploy ✓", 44, "#fff", 900)
    big_tick = tick(470, 480, 2.4, "#2a9d8f", 22)
    d = desk(1320, "#6c584c", "#a98467")
    F = person(600, 1560, 1.0, pose="sit", expr="calm", shirt="#588157", arm_l=-60, arm_r=-60)
    pl = plant(940, 1320, 1.0)
    empty = text(540, 220, "no one watching. still done well.", 34, "#3a5a40", 800)
    return [L("bg", bg), L("mon", mon), L("btn", btn, pivot=(540, 615), pulse=(.05, 1, 0)), L("big_tick", big_tick, pop=1.6),
            *person_layers(F, "idle"), L("d", d), L("pl", pl, pivot=(940, 1320), sway=(2, 3, 0)), L("empty", empty, wipe=(2.4, .8))]


def applause_meter():
    bg = bg_rect("apm", [(0, "#fde2e4"), (1, "#e2ece9")])
    dial = meter_dial(540, 760, 300, 0)
    nd = needle(540, 760, 260)
    street = '<rect y="1450" width="1080" height="470" fill="#ced4da"/><rect y="1440" width="1080" height="16" fill="#adb5bd"/>'
    F = person(540, 1800, .95, pose="walk", expr="calm", shirt="#e76f51", sex="f", arm_l=10, arm_r=-10)
    caption = text(540, 1100, "loud or quiet: keep walking", 40, "#6d597a", 900)
    return [L("bg", bg), L("dial", dial), L("nd", nd, pivot=(540, 760), sway=(70, 2.2, 0)), L("street", street), L("caption", caption, wipe=(1.2, .8)),
            *person_layers(F, "walk")]


def roots_underground():
    sky = bg_rect("rug", [(0, "#caf0f8"), (.45, "#e9f5db"), (.46, "#7f5539"), (1, "#3d2817")])
    sun = sun_disc(860, 220, 100, "#fff8e1", "#ffe8a3", "rugs")
    grass = '<rect y="860" width="1080" height="30" fill="#52b788"/>'
    tr = tree(420, 880, 560, "#40916c")
    roots = "".join(f'<path d="M420 880 Q{420+dx*.4:.0f} {980+dy*.3:.0f} {420+dx} {880+dy}" stroke="#e9c46a" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
                    for dx, dy, w in [(-320, 640, 18), (-180, 820, 16), (40, 900, 20), (240, 760, 16), (380, 560, 14), (-400, 380, 12), (160, 420, 12)])
    stones = stone(160, 1500, 50, 30, "#6c584c") + stone(860, 1700, 60, 34, "#6c584c") + stone(620, 1300, 40, 24, "#6c584c")
    F = person(780, 880, .7, pose="stand", expr="happy", shirt="#ffb703", arm_r=-50, arm_l=10)
    can = '<g transform="translate(870 800) rotate(20)"><rect x="-40" y="-40" width="80" height="60" rx="10" fill="#4361ee"/><path d="M40 -30 L90 -60" stroke="#4361ee" stroke-width="12"/></g>'
    lab = text(540, 1840, "quiet growth", 46, "#ffe8a3", 900)
    return [L("sky", sky), L("sun", sun, pivot=(860, 220), pulse=(.03, 4, 0)), L("roots", roots, pop=.3), L("stones", stones), L("grass", grass),
            L("tr", tr, pivot=(420, 880), sway=(1.2, 4, 0)), *person_layers(F, "happy"), L("can", can), L("lab", lab, pop=2.6)]


# ================================================================== reel B: BG 9.27, whatever you do, offer it
def routine_wheel_loop():
    bg = bg_rect("rwl", [(0, "#dee2e6"), (1, "#adb5bd")])
    ring = '<circle cx="540" cy="900" r="360" fill="none" stroke="#6c757d" stroke-width="30" stroke-dasharray="40 24"/>'
    icons = ''.join(f'<g><circle cx="{540+360*math.cos(math.radians(a)):.0f}" cy="{900+360*math.sin(math.radians(a)):.0f}" r="80" fill="{c}"/>'
                    + text(540 + 360 * math.cos(math.radians(a)), 900 + 360 * math.sin(math.radians(a)) + 22, e, 64, "#fff") + '</g>'
                    for a, e, c in [(-90, "⏰", "#e63946"), (0, "🍳", "#f4a261"), (90, "🚌", "#2a9d8f"), (180, "💻", "#4361ee")])
    F = person(540, 1180, .7, pose="walk", expr="neutral", shirt="#8d99ae", arm_l=10, arm_r=-10)
    rep = text(540, 1500, "repeat · repeat · repeat", 46, "#495057", 900)
    floor = '<rect y="1640" width="1080" height="280" fill="#6c757d"/>'
    return [L("bg", bg), L("ring", ring, pivot=(540, 900), rotate=30), L("icons", icons, pivot=(540, 900), rotate=30), *person_layers(F, "walk"),
            L("floor", floor), L("rep", rep, wipe=(.6, 1.2))]


def grey_checklist_day():
    bg = room("#ced4da", "#adb5bd", "#868e96", 1450)
    board = '<rect x="160" y="200" width="760" height="980" rx="20" fill="#f8f9fa"/><rect x="160" y="200" width="760" height="100" rx="20" fill="#6c757d"/>' + text(540, 272, "TODAY", 54, "#fff", 900)
    items = ["wake up", "make lunch", "catch the bus", "reply emails", "meetings", "cook dinner"]
    rows = [L(f"it{i}", f'<rect x="210" y="{340+i*130}" width="64" height="64" rx="10" fill="none" stroke="#868e96" stroke-width="6"/>' + text(300, 392 + i * 130, t, 44, "#495057", 700, "start"), pop=.1 + i * .15)
            for i, t in enumerate(items)]
    ticks = [L(f"tk{i}", tick(214, 380 + i * 130, 1.0, "#6c757d", 12), pop=1.0 + i * .4) for i in range(6)]
    F = person(840, 1860, .85, pose="stand", expr="sad", shirt="#6c757d", sex="f", arm_l=10, arm_r=-10, head_tilt=-10)
    return [L("bg", bg), L("board", board), *rows, *ticks, *person_layers(F, "idle")]


def bus_window_grey():
    bg = bg_rect("bwg", [(0, "#495057"), (1, "#343a40")])
    city = '<g>' + city_skyline(1000, "#6c757d", 5) + '</g>'
    sky = '<rect x="80" y="260" width="920" height="760" fill="#adb5bd"/>'
    frame = ('<path d="M0 0 L1080 0 L1080 260 L80 260 L80 1020 L1080 1020 L1080 1920 L0 1920 Z" fill="#e9ecef"/>'
             '<rect x="80" y="260" width="920" height="760" fill="none" stroke="#868e96" stroke-width="22"/><line x1="540" y1="260" x2="540" y2="1020" stroke="#868e96" stroke-width="16"/>')
    rain = rain_lines(31, 40, (90, 270, 990, 1010), "#dee2e6")
    seat = '<rect x="80" y="1300" width="560" height="420" rx="40" fill="#457b9d"/><rect x="80" y="1080" width="120" height="500" rx="40" fill="#1d3557"/>'
    pole = '<rect x="880" y="0" width="24" height="1920" fill="#ffd166"/>'
    F = person(420, 1700, 1.0, pose="sit", expr="neutral", shirt="#9d8189", arm_l=-30, arm_r=-30, head_tilt=-6)
    q = text(760, 1200, "…is this it?", 44, "#495057", 900)
    return [L("bg", bg), L("sky", sky), L("city", city, bobx=(50, 9, 0)), L("rain", rain, drift=(-14, 60)), L("frame", frame), L("seat", seat),
            *person_layers(F, "idle"), L("pole", pole), L("q", q, pop=1.6)]


def tulsi_courtyard_dawn():
    sky = bg_rect("tcd", [(0, "#ffcdb2"), (.5, "#ffe5d9"), (1, "#f8edeb")])
    sun = sun_disc(820, 520, 130, "#fff8e1", "#ffe8a3", "tcds")
    walls = ('<rect y="700" width="1080" height="500" fill="#e9c46a"/><rect y="700" width="1080" height="40" fill="#bc6c25"/>'
             '<rect x="420" y="760" width="240" height="440" rx="120" fill="#6b4226"/><rect x="440" y="780" width="200" height="420" rx="100" fill="#8d5b3a"/>')
    floor = '<rect y="1200" width="1080" height="720" fill="#d6ccc2"/>'
    kl = kolam(540, 1700, 260, "#fff")
    tp = tulsi_planter(540, 1500, 1.15)
    dy = diya(380, 1490, 1.0) + diya(700, 1490, 1.0)
    fl = flame(380, 1460, 1.0) + flame(700, 1460, 1.0)
    garland = marigold_string(60, 1020, 720, 70, 22)
    return [L("sky", sky), L("sun", sun, pivot=(820, 520), pulse=(.03, 4, 0)), L("birds", bird(240, 340) + bird(320, 300, .8), drift=(14, -2)), L("walls", walls),
            L("garland", garland, pivot=(540, 720), sway=(1, 4, 0)), L("floor", floor), L("kl", kl, wipe=(.2, 1.6)), L("tp", tp, pivot=(540, 1500), sway=(.8, 4, 0)),
            L("dy", dy), L("fl", fl, alpha=(.15, .9)), PROC("dust", type="dust", n=30, color=(255, 220, 160), region=(100, 600, 1000, 1500))]


def krishna_leaf_flower():
    sky = bg_rect("klf", [(0, "#d8f3dc"), (.5, "#b7e4c7"), (1, "#74c69d")])
    halo = glow(400, 1000, 560, "#fff8e1", .65, "klfh")
    trees = tree(120, 1450, 600, "#40916c") + tree(980, 1450, 520, "#2d6a4f")
    ground = '<path d="M-50 1450 Q540 1400 1130 1450 L1130 1920 L-50 1920 Z" fill="#52b788"/>'
    K = krishna(400, 1580, 1.0, pose="bless")
    D = person(780, 1640, .8, pose="stand", expr="happy", shirt="#f4a261", sex="f", arm_l=-110, arm_r=-110, flip=True)
    offer_y = 1180
    items = [("leaf", f'<ellipse cx="560" cy="{offer_y}" rx="40" ry="18" fill="#2d6a4f" transform="rotate(-20 560 {offer_y})"/>'),
             ("flower", lotus(660, offer_y - 60, .5)),
             ("fruit", f'<circle cx="560" cy="{offer_y-150}" r="30" fill="#e63946"/><path d="M560 {offer_y-180} q6 -16 18 -18" stroke="#2d6a4f" stroke-width="5" fill="none"/>'),
             ("water", f'<path d="M650 {offer_y-230} q-30 40 0 60 q30 -20 0 -60 Z" fill="#48cae4"/>')]
    offs = [L(f"of_{n}", s, pop=.6 + i * .5, bob=(8, 1.6, i * .4)) for i, (n, s) in enumerate(items)]
    labs = text(540, 520, "a leaf · a flower · a fruit · water", 34, "#1b4332", 900)
    return [L("sky", sky), L("halo", halo, pivot=(400, 1000), pulse=(.05, 4, 0)), L("trees", trees, pivot=(540, 1450), sway=(1, 4, 0)), L("ground", ground),
            *person_layers(D, "happy", "d"), *k_layers(K, (400, 1580)), *offs, L("labs", labs, wipe=(2.6, .8)),
            PROC("sparks", type="sparks", n=30, color=(255, 245, 200), region=(200, 700, 900, 1500))]


def cook_with_love():
    bg = room("#ffe5d9", "#ffd7ba", "#d4a373", 1450)
    shelf = ('<rect x="80" y="380" width="920" height="20" fill="#bc6c25"/>' +
             "".join(f'<rect x="{x}" y="{300}" width="60" height="80" rx="10" fill="{c}"/>' for x, c in [(120, "#e63946"), (210, "#f4a261"), (300, "#2a9d8f"), (720, "#ffb703"), (810, "#6d597a")]))
    st = stove(540, 1260)
    pot = pot_steam(540, 1260, 1.2)
    steam = [L(f"st{i}", heart(x, 980, .9, c), drift=(0, -120), alpha=(.3, 1.0 + i * .3)) for i, (x, c) in enumerate([(460, "#ff8fab"), (560, "#ff4d6d"), (650, "#ffafcc")])]
    F = person(860, 1840, .95, pose="stand", expr="happy", shirt="#ef476f", sex="f", style="bun", arm_l=-120, arm_r=10, flip=True)
    kid = person(200, 1840, .65, pose="stand", expr="happy", shirt="#118ab2", head_scale=1.3, arm_r=-140)
    pl = plate(200, 1560, 70)
    return [L("bg", bg), L("shelf", shelf), L("st", st), L("pot", pot), *steam, *person_layers(F, "happy", "m"), *person_layers(kid, "happy", "k"), L("pl", pl, pop=1.4)]


def desk_flower_lamp():
    bg = room("#fefae0", "#faedcd", "#d4a373", 1320)
    win = window(620, 240, 360, 440, "#ffe8a3", "#fff", '<circle cx="800" cy="460" r="60" fill="#fff8e1"/>')
    halo = glow(840, 1100, 300, "#ffd166", .5, "dflh")
    d = desk(1320, "#a98467", "#ccd5ae")
    lap = laptop(620, 1320, "#e9f5db", 1.05)
    vase = '<path d="M820 1320 Q790 1250 820 1200 L880 1200 Q910 1250 880 1320 Z" fill="#457b9d"/>' + lotus(850, 1180, .55, "#ffafcc")
    lamp = lamp_steady(980, 1290, .6)
    fl = flame_tall(980, 1230, .45)
    F = person(330, 1560, 1.0, pose="sit", expr="focused", shirt="#2a9d8f", sex="f", arm_l=-70, arm_r=-70)
    note = sticky(170, 640, "with care", "#ffd166", -6, 1.1)
    return [L("bg", bg), L("win", win), L("halo", halo, pivot=(840, 1100), pulse=(.05, 3, 0)), L("note", note, pop=.8),
            *person_layers(F, "typing"), L("d", d), L("lap", lap), L("vase", vase, pivot=(850, 1320), sway=(1.5, 3, 0)), L("lamp", lamp), L("fl", fl, alpha=(.15, .8))]


def dusk_walk_bells():
    sky = bg_rect("dwb", [(0, "#3a0ca3"), (.45, "#7209b7"), (.8, "#f72585"), (1, "#ffb703")])
    temple = ('<g transform="translate(800 1200)"><path d="M-120 0 L-90 -280 L0 -420 L90 -280 L120 0 Z" fill="#480ca8"/>'
              '<path d="M-60 -280 L0 -380 L60 -280 Z" fill="#560bad"/><rect x="-4" y="-470" width="8" height="60" fill="#560bad"/><path d="M4 -470 l40 14 l-40 14 Z" fill="#f77f00"/></g>')
    houses = city_skyline(1300, "#3c096c", 11)
    street = '<rect y="1300" width="1080" height="620" fill="#2b2d42"/><rect y="1290" width="1080" height="14" fill="#8d99ae"/>'
    lights = "".join(f'<circle cx="{40+i*70}" cy="{1080+30*math.sin(i):.0f}" r="10" fill="{["#ffd166", "#ff8fab", "#8ecae6"][i%3]}"/>' for i in range(16))
    F = person(420, 1760, 1.0, pose="walk", expr="calm", shirt="#ffb703", arm_l=10, arm_r=-10)
    bell = '<g transform="translate(800 760)"><path d="M-40 0 Q-40 -70 0 -76 Q40 -70 40 0 Z" fill="#ffd166"/><rect x="-50" y="0" width="100" height="12" rx="6" fill="#e9c46a"/><circle cx="0" cy="20" r="10" fill="#e9c46a"/></g>'
    rings = [L(f"rg{i}", f'<path d="M{860+i*30} {700} q20 40 0 80 M{740-i*30} {700} q-20 40 0 80" stroke="#ffe8a3" stroke-width="5" fill="none"/>', alpha=(.4, .8 + i * .3)) for i in range(2)]
    return [L("sky", sky), L("birds", bird(200, 400, 1.0, "#240046") + bird(280, 440, .8, "#240046"), drift=(14, -2)), L("temple", temple), L("houses", houses),
            L("lights", lights, alpha=(.2, 1.5)), L("street", street), L("bell", bell, pivot=(800, 690), sway=(10, 1.4, 0)), *rings, *person_layers(F, "walk")]


# ================================================================== reel C: BG 2.38, alike in gain and loss
def deal_won_confetti():
    bg = room("#e0fbfc", "#c2dfe3", "#9db4c0", 1500)
    board = '<rect x="200" y="260" width="680" height="300" rx="24" fill="#2a9d8f"/>' + text(540, 450, "DEAL WON!", 110, "#fff", 900)
    conf = confetti(5, 70, (60, 120, 1020, 1300))
    A = person(540, 1820, 1.05, pose="stand", expr="happy", shirt="#4361ee", arm_l=150, arm_r=-150)
    chart = ('<rect x="760" y="900" width="240" height="300" rx="12" fill="#fff"/><path d="M780 1160 L840 1100 L890 1120 L980 940" stroke="#2a9d8f" stroke-width="12" fill="none"/>'
             '<path d="M980 940 l-36 6 l20 28 Z" fill="#2a9d8f"/>')
    return [L("bg", bg), L("board", board, pivot=(540, 410), pop=.1, pulse=(.03, .8, 0)), L("chart", chart, wipe=(.6, .8)), L("conf", conf, drift=(0, 160)),
            *person_layers(A, "happy", "a", extra={"torso": {"bob": (16, .5, 0)}, "head": {"bob": (16, .5, 0)}})]


def deal_lost_cloud():
    bg = room("#adb5bd", "#8d99ae", "#6c757d", 1500)
    board = '<rect x="200" y="260" width="680" height="300" rx="24" fill="#6c757d"/>' + text(540, 450, "DEAL LOST", 110, "#f8f9fa", 900)
    stamp = '<g transform="rotate(-14 540 900)"><rect x="330" y="820" width="420" height="160" rx="16" fill="none" stroke="#e63946" stroke-width="14"/>' + text(540, 935, "REJECTED", 72, "#e63946", 900) + '</g>'
    cl = cloud(540, 1060, 1.3, "#495057", 1)
    rain = rain_lines(9, 22, (380, 1110, 720, 1300), "#4cc9f0")
    A = person(540, 1820, 1.05, pose="stand", expr="sad", shirt="#4361ee", arm_l=10, arm_r=-10, head_tilt=16)
    return [L("bg", bg), L("board", board), L("stamp", stamp, pop=.6), L("cl", cl, bobx=(10, 3, 0)), L("rain", rain, alpha=(.4, .6)), *person_layers(A, "idle")]


def elevator_moods():
    bg = bg_rect("elm", [(0, "#f1faee"), (1, "#a8dadc")])
    doors = elevator_panel(240, 700, 600, 1000)
    disp = '<rect x="390" y="300" width="300" height="300" rx="30" fill="#1d3557"/>'
    up = '<path d="M470 330 L540 430 L400 430 Z" fill="#52b788"/>' + text(470, 540, "😀", 80, "#fff")
    down = '<path d="M610 430 L680 330 L540 330 Z" fill="#e63946"/>' + text(610, 540, "😞", 80, "#fff")
    F = person(540, 1640, .9, pose="stand", expr="worried", shirt="#e76f51", sex="f", arm_l=10, arm_r=-10)
    floor = '<rect y="1700" width="1080" height="220" fill="#457b9d"/>'
    btns = "".join(f'<circle cx="940" cy="{y}" r="30" fill="#ced4da" stroke="#6c757d" stroke-width="5"/>' for y in (1000, 1080)) + '<path d="M940 985 l16 22 l-32 0 Z" fill="#495057"/><path d="M940 1095 l16 -22 l-32 0 Z" fill="#495057"/>'
    lab = text(540, 230, "up · down · up · down", 42, "#1d3557", 900)
    return [L("bg", bg), L("doors", doors), L("disp", disp), L("up", up, alpha=(.1, 2.0)), L("down", down, alpha=(.1, 1.3)),
            L("btns", btns), L("floor", floor), *person_layers(F, "nervous", extra={"head": {"bob": (14, 1.0, 0)}}), L("lab", lab, wipe=(.4, 1))]


def armies_morning_mist():
    sky = bg_rect("amm", [(0, "#cdb4db"), (.5, "#ffc8dd"), (1, "#ffafcc")])
    sun = sun_disc(540, 860, 170, "#fff1e6", "#ffe5ec", "amms")
    ground = '<rect y="1100" width="1080" height="820" fill="#9d8189"/>'
    banners = "".join(f'<rect x="{x}" y="{y}" width="6" height="{1100-y}" fill="#6d597a"/><path d="M{x+6} {y} l50 14 l-50 16 Z" fill="{c}"/>'
                      for x, y, c in [(40, 900, "#e63946"), (110, 940, "#f77f00"), (180, 920, "#e63946"), (250, 960, "#ffb703"),
                                      (800, 960, "#4361ee"), (870, 920, "#3a0ca3"), (940, 940, "#4361ee"), (1010, 900, "#7209b7")])
    spears = "".join(f'<line x1="{x}" y1="1100" x2="{x+8}" y2="980" stroke="#6d597a" stroke-width="4"/>' for x in list(range(20, 330, 26)) + list(range(760, 1080, 26)))
    ch = chariot(540, 1330, .55, silhouette="#6d597a")
    mist = [L(f"mist{i}", f'<ellipse cx="{540}" cy="{y}" rx="900" ry="60" fill="#fff" opacity=".45"/>', bobx=(40, 8 + i * 2, i)) for i, y in enumerate([1060, 1150, 1260])]
    return [L("sky", sky), L("sun", sun, pivot=(540, 860), pulse=(.03, 4, 0)), L("birds", bird(300, 480) + bird(380, 520, .8) + bird(720, 440, 1.0), drift=(16, -2)),
            L("ground", ground), L("spears", spears), L("banners", banners, bobx=(3, 5, 0)), L("ch", ch), *mist]


def krishna_ridge_sunrise():
    sky = bg_rect("krs", [(0, "#ff9e00"), (.45, "#ffcf70"), (1, "#fff3d6")])
    sun = sun_disc(800, 1050, 220, "#fffaf0", "#ffe8a3", "krss")
    clouds = "".join(cloud(x, y, s, "#fff", .85) for x, y, s in [(160, 1250, 1.6), (520, 1300, 1.8), (900, 1260, 1.6), (300, 1400, 2.0), (800, 1420, 2.0)])
    ridge = '<path d="M-50 1920 L-50 1500 Q200 1440 420 1480 Q600 1520 700 1600 L760 1920 Z" fill="#6b4226"/><path d="M-50 1520 Q200 1460 420 1500 Q600 1540 690 1610" stroke="#8a5a2b" stroke-width="16" fill="none"/>'
    K = krishna(300, 1540, .95, pose="bless")
    A = arjuna(560, 1580, .75, flip=True)
    return [L("sky", sky), L("sun", sun, pivot=(800, 1050), pulse=(.03, 4, 0)), L("birds", bird(600, 500) + bird(680, 540, .8), drift=(14, -3)),
            L("clouds", clouds, bobx=(30, 8, 0)), L("ridge", ridge), *a_layers(A), *k_layers(K, (300, 1540)),
            PROC("sparks", type="sparks", n=30, color=(255, 240, 200), region=(100, 600, 700, 1500))]


def trophy_back_to_desk():
    bg = room("#fff3b0", "#ffe8a3", "#e09f3e", 1400)
    shelf = '<rect x="60" y="760" width="420" height="24" fill="#9e2a2b"/>'
    tr = trophy(270, 760, 1.0)
    d = desk(1400, "#335c67", "#540b0e")
    lap = laptop(800, 1400, "#e0fbfc", 1.1)
    F = person(480, 1640, 1.0, pose="sit", expr="focused", shirt="#335c67", arm_l=-70, arm_r=-70)
    star = text(270, 520, "★", 90, "#e09f3e")
    lab = sticky(780, 520, "next task", "#9ef01a", 5, 1.1)
    return [L("bg", bg), L("shelf", shelf), L("tr", tr), L("star", star, pivot=(270, 490), pulse=(.1, 1.4, 0)), L("lab", lab, pop=1.2),
            *person_layers(F, "typing"), L("d", d), L("lap", lap)]


def lessons_notebook():
    bg = room("#e2eafc", "#d7e3fc", "#abc4ff", 1350)
    win = window(660, 220, 340, 460, "#c1d3fe", "#fff", cloud(830, 400, .6))
    t = table(1350, "#b5838d", "#6d6875")
    nb = notebook(360, 860, 440, 480, -4)
    lines = [L(f"ln{i}", text(450, 980 + i * 64, s, 34, "#3a0ca3", 700, "start", "Georgia, serif"), wipe=(.4 + i * .8, .6)) for i, s in enumerate(["lessons:", "1. ask earlier", "2. listen more", "3. try again"])]
    F = person(220, 1780, 1.0, pose="sit", expr="calm", shirt="#6d597a", sex="f", arm_r=-70, arm_l=-70)
    cup = mug(900, 1350, "#ffafcc")
    return [L("bg", bg), L("win", win), *person_layers(F, "typing"), L("t", t), L("nb", nb), *lines, L("cup", cup)]


def steady_track_run():
    sky = bg_rect("str", [(0, "#8ecae6"), (1, "#e0fbfc")])
    stands = ('<rect y="500" width="1080" height="500" fill="#adb5bd"/>' + "".join(f'<rect y="{520+i*60}" width="1080" height="12" fill="#868e96"/>' for i in range(8)))
    crowd = "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' for i, (x, y, c) in enumerate((20 + (j * 47) % 1080, 560 + (j * 61) % 400, ["#e63946", "#4361ee", "#ffb703", "#2a9d8f"][j % 4]) for j in range(70)))
    board = '<rect x="360" y="200" width="360" height="200" rx="16" fill="#212529"/>'
    scores = [L(f"sc{i}", text(x, 330, s, 70, c, 900), alpha=(.2, 1.6 + i * .7)) for i, (s, c, x) in enumerate([("WIN", "#52b788", 450), ("LOSS", "#e63946", 625)])]
    track = '<rect y="1000" width="1080" height="920" fill="#d1495b"/>' + "".join(f'<rect y="{1100+i*180}" width="1080" height="10" fill="#fff"/>' for i in range(5))
    F = person(540, 1640, 1.0, pose="run", expr="calm", shirt="#ffb703", arm_l=20, arm_r=-20)
    lines = [L("lanes", "".join(f'<rect x="{x}" y="1500" width="60" height="10" fill="#fff" opacity=".6"/>' for x in range(0, 1200, 140)), bobx=(-140, .5, 0))]
    return [L("sky", sky), L("stands", stands), L("crowd", crowd, bob=(4, .6, 0)), L("board", board), *scores, L("track", track), *lines, *person_layers(F, "run")]


# ================================================================== reel D: BG 2.66, no peace without a steady mind
def ten_screens_chaos():
    bg = bg_rect("tsc", [(0, "#ffafcc"), (1, "#cdb4db")])
    cards = [("mail", "#e63946"), ("chat", "#2a9d8f"), ("news", "#4361ee"), ("shop", "#f77f00"), ("video", "#7209b7"),
             ("work", "#264653"), ("feed", "#ff006e"), ("bank", "#3a86ff"), ("game", "#8338ec"), ("map", "#06d6a0")]
    pos = [(60, 200), (580, 160), (120, 520), (640, 520), (40, 860), (720, 880), (300, 330), (400, 860), (760, 1220), (40, 1200)]
    lays = [L(f"c{i}", screen_card(x, y, 300, 220, c, t), pop=.1 + i * .18, bob=(10, 1.1 + i * .1, i * .3)) for i, ((t, c), (x, y)) in enumerate(zip(cards, pos))]
    F = person(540, 1860, 1.0, pose="stand", expr="worried", shirt="#3a86ff", sex="f", arm_r=-40, arm_l=10)
    buds = '<path d="M495 1320 q-12 10 -6 26" stroke="#fff" stroke-width="10" fill="none"/><path d="M585 1320 q12 10 6 26" stroke="#fff" stroke-width="10" fill="none"/>'
    notes = [L(f"n{i}", text(x, 1240, "♪", 48, "#3a0ca3"), drift=(0, -60), alpha=(.3, .8 + i * .3)) for i, x in enumerate([420, 660])]
    return [L("bg", bg), *lays, *person_layers(F, "nervous"), L("buds", buds), *notes]


def monkey_mind_branches():
    sky = bg_rect("mmb", [(0, "#d8f3dc"), (1, "#95d5b2")])
    trunk = '<path d="M500 1920 L520 600 L580 600 L620 1920 Z" fill="#7f5539"/>'
    branches = ('<path d="M540 900 Q300 860 80 760" stroke="#7f5539" stroke-width="34" fill="none" stroke-linecap="round"/>'
                '<path d="M560 700 Q800 640 1020 560" stroke="#7f5539" stroke-width="30" fill="none" stroke-linecap="round"/>'
                '<path d="M560 1100 Q820 1060 1000 980" stroke="#7f5539" stroke-width="30" fill="none" stroke-linecap="round"/>')
    leaves = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [(120, 720, 90, "#52b788"), (980, 520, 100, "#40916c"), (980, 950, 90, "#52b788"), (540, 520, 160, "#2d6a4f"), (340, 600, 110, "#40916c"), (760, 440, 110, "#52b788")])
    tags = [L(f"tg{i}", f'<rect x="{x-90}" y="{y}" width="180" height="56" rx="28" fill="#fff"/>' + text(x, y + 40, s, 28, "#1b4332", 900), pop=.4 + i * .4)
            for i, (s, x, y) in enumerate([("emails", 180, 800), ("bills", 900, 620), ("that chat", 880, 1050)])]
    m = monkey(0, 0, 1.0)
    jump = [L("monkey", f'<g transform="translate(180 700)">{m}</g>', slide=(.4, 700, -150), bob=(40, .6, 0))]
    F = person(380, 1860, 1.0, pose="sit", expr="worried", shirt="#e76f51", arm_l=-30, arm_r=-30)
    mat = '<rect x="120" y="1820" width="520" height="40" rx="14" fill="#6d597a"/>'
    return [L("sky", sky), L("trunk", trunk), L("branches", branches), L("leaves", leaves, pivot=(540, 900), sway=(1, 4, 0)), *tags, *jump,
            L("mat", mat), *person_layers(F, "nervous")]


def bed_scroll_glow():
    bg = room("#0d1b2a", "#1b263b", "#0b132b", 1500)
    win = window(620, 200, 380, 480, "#14213d", "#415a77", '<circle cx="880" cy="360" r="46" fill="#e0e1dd"/>')
    clock = '<rect x="120" y="1180" width="220" height="110" rx="16" fill="#212529"/>' + text(230, 1260, "1:47", 64, "#ff595e", 900)
    b = bed(60, 1500, 960, "#3d5a80", "#98c1d9")
    F = person(560, 1500, .9, pose="sit", expr="worried", shirt="#98c1d9", arm_l=-100, arm_r=-100)
    ph = phone(640, 1170, 90, 150, "#90e0ef", -10)
    glowp = glow(650, 1200, 340, "#4cc9f0", .45, "bsgg")
    feed = [L(f"fd{i}", f'<rect x="{605}" y="{1120+i*36}" width="80" height="22" rx="6" fill="#fff" opacity=".7"/>', drift=(0, -40), alpha=(.3, .5 + i * .15)) for i in range(3)]
    return [L("bg", bg), L("win", win), L("clock", clock, alpha=(.2, 1.2)), L("glowp", glowp, pivot=(650, 1200), pulse=(.08, .9, 0)),
            *person_layers(F, "idle"), L("b", b), L("ph", ph), *feed]


def cave_lamp_sage():
    bg = bg_rect("cls", [(0, "#3d2c2e"), (1, "#1a1214")])
    opening = ('<path d="M160 1500 Q160 520 540 460 Q920 520 920 1500 Z" fill="#a8dadc"/>'
               + mountain_range(1100, "#457b9d", [(260, 820), (420, 920), (600, 760), (800, 900)], "#f1faee") + '<rect x="160" y="1100" width="760" height="400" fill="#1d3557"/>')
    rock = '<path d="M0 0 L1080 0 L1080 1920 L0 1920 Z M160 1500 Q160 520 540 460 Q920 520 920 1500 Z" fill="#4a3b3c" fill-rule="evenodd"/>'
    floor = '<rect y="1500" width="1080" height="420" fill="#2b2022"/>'
    halo = glow(540, 1450, 380, "#ffb347", .55, "clsh")
    lamp = lamp_steady(540, 1560, 1.0)
    fl = flame_tall(540, 1470, .75)
    lt = lotus(300, 1640, .7) + lotus(780, 1650, .6)
    scroll = '<g transform="translate(780 1580)"><rect x="-110" y="-30" width="220" height="60" rx="10" fill="#e9c46a"/><circle cx="-110" cy="0" r="30" fill="#bc6c25"/><circle cx="110" cy="0" r="30" fill="#bc6c25"/></g>'
    return [L("bg", bg), L("opening", opening), L("rock", rock), L("floor", floor), L("halo", halo, pivot=(540, 1450), pulse=(.04, 4, 0)),
            L("lamp", lamp), L("fl", fl), L("lt", lt), L("scroll", scroll), PROC("dust", type="dust", n=24, color=(255, 210, 150), region=(200, 900, 900, 1600))]


def krishna_waterfall_pool():
    sky = bg_rect("kwp", [(0, "#caf0f8"), (1, "#90e0ef")])
    cliffs = ('<path d="M-50 1920 L-50 300 L380 300 L420 1300 L-50 1920 Z" fill="#2d6a4f"/><path d="M1130 1920 L1130 300 L700 300 L660 1300 Z" fill="#2d6a4f"/>'
              '<path d="M380 300 L700 300 L700 340 L380 340 Z" fill="#1b4332"/>')
    wf = waterfall(540, 320, 1260, 260)
    pool = '<ellipse cx="540" cy="1420" rx="520" ry="160" fill="#48cae4"/><ellipse cx="540" cy="1420" rx="380" ry="100" fill="#90e0ef" opacity=".6"/>'
    foam = '<ellipse cx="540" cy="1280" rx="200" ry="50" fill="#fff" opacity=".8"/>'
    bank = '<path d="M-50 1920 L-50 1520 Q540 1460 1130 1520 L1130 1920 Z" fill="#52b788"/>'
    K = krishna(330, 1760, .95, pose="flute")
    A = arjuna(720, 1780, .78, flip=True)
    return [L("sky", sky), L("cliffs", cliffs), L("wf", wf, alpha=(.15, .6)), L("pool", pool), PROC("rp", type="ripples", center=(540, 1420)),
            L("foam", foam, pivot=(540, 1280), pulse=(.08, .8, 0)), L("bank", bank), *a_layers(A), *k_layers(K, (330, 1760)),
            PROC("sparks", type="sparks", n=24, color=(230, 250, 255), region=(300, 400, 800, 1300))]


def tea_one_thing():
    bg = room("#f1e3d3", "#e6ccb2", "#b08968", 1350)
    win = window(180, 220, 720, 560, "#fde4cf", "#fff", sun_disc(540, 560, 90, "#fff8e1", "#ffe8a3", "tots"))
    t = table(1350, "#7f5539", "#5e3c21")
    F = person(540, 1820, 1.05, pose="stand", expr="calm", shirt="#9c6644", sex="f", arm_l=-120, arm_r=120, eyes_closed=True)
    cup = '<g transform="translate(540 1180)"><path d="M-70 -80 L70 -80 L56 0 L-56 0 Z" fill="#fefae0"/><path d="M70 -66 q36 6 6 46" stroke="#fefae0" stroke-width="12" fill="none"/></g>'
    steam = [L(f"stm{i}", f'<path d="M{510+i*30} 1080 q16 -30 0 -60 q-16 -30 0 -60" stroke="#fff" stroke-width="6" fill="none" opacity=".8"/>', drift=(0, -50), alpha=(.3, 1.0 + i * .3)) for i in range(3)]
    ph = '<rect x="800" y="1310" width="150" height="36" rx="10" fill="#212529"/>'
    lab = text(540, 980, "just this.", 48, "#7f5539", 900)
    return [L("bg", bg), L("win", win), *person_layers(F, "idle"), L("t", t), L("cup", cup), *steam, L("ph", ph), L("lab", lab, pop=1.8)]


def balcony_five_minutes():
    sky = bg_rect("bfm", [(0, "#ffb5a7"), (.5, "#fcd5ce"), (1, "#f8edeb")])
    sun = sun_disc(800, 760, 130, "#fff8e1", "#ffe8a3", "bfms")
    city = city_skyline(1280, "#e5989b", 21)
    rail = ('<rect y="1280" width="1080" height="20" fill="#6d6875"/>' + "".join(f'<rect x="{x}" y="1300" width="12" height="220" fill="#6d6875"/>' for x in range(20, 1080, 60))
            + '<rect y="1510" width="1080" height="20" fill="#6d6875"/>')
    floor = '<rect y="1530" width="1080" height="390" fill="#b5838d"/>'
    mat = '<ellipse cx="460" cy="1760" rx="300" ry="50" fill="#6d597a"/>'
    F = person(560, 1780, 1.0, pose="sit", expr="calm", shirt="#e5989b", arm_l=-20, arm_r=20, eyes_closed=True)
    timer = '<circle cx="880" cy="1100" r="110" fill="#fff"/><circle cx="880" cy="1100" r="110" fill="none" stroke="#6d597a" stroke-width="12"/>' + text(880, 1124, "5:00", 56, "#6d597a", 900)
    pl = plant(100, 1700, 1.2) + plant(980, 1720, 1.0)
    return [L("sky", sky), L("sun", sun, pivot=(800, 760), pulse=(.03, 4, 0)), L("birds", bird(260, 420) + bird(330, 460, .8), drift=(14, -2)), L("city", city), L("rail", rail),
            L("floor", floor), L("pl", pl, pivot=(540, 1700), sway=(1, 4, 0)), L("mat", mat), *person_layers(F, "idle"), L("timer", timer, pivot=(880, 1100), pop=.8, pulse=(.03, 2, 0)),
            PROC("breath", type="breath", center=(460, 1200))]


def stepping_stones_river():
    sky = bg_rect("ssr", [(0, "#e0fbfc"), (.4, "#c2dfe3"), (.41, "#5fa8d3"), (1, "#1b4965")])
    far = '<path d="M-50 780 Q540 700 1130 780 L1130 800 L-50 800 Z" fill="#52b788"/>' + tree(160, 790, 260, "#40916c") + tree(900, 790, 300, "#2d6a4f")
    flow = [L(f"fl{i}", "".join(f'<path d="M{x} {y} q30 -14 60 0" stroke="#bee9e8" stroke-width="5" fill="none"/>' for x in range(-60 + i * 40, 1100, 220)), bobx=(60, 3, i), alpha=(.3, 1 + i * .3))
            for i, y in enumerate([1000, 1250, 1550])]
    pts = [(260, 1700, "focus"), (540, 1380, "peace"), (800, 1080, "joy")]
    stones_ = [L(f"s{i}", stone(x, y, 130, 46, "#adb5bd") + text(x, y + 14, t, 40, "#1b4965", 900), pop=.4 + i * .8) for i, (x, y, t) in enumerate(pts)]
    F = person(260, 1690, .8, pose="walk", expr="calm", shirt="#ffb703", sex="f", arm_l=10, arm_r=-10)
    return [L("sky", sky), L("far", far), *flow, *stones_, *person_layers(F, "walk")]


NEW = {
    "shloka_sandalwood": {"vb": FULL, "layers": panel("#6f4518", "#2b1a0b", "#ffd9a0"), "cam": PANEL_CAM},
    "takeaway_sandalwood": {"vb": FULL, "layers": panel("#603c14", "#24150a", "#ffe8c2"), "cam": PANEL_CAM},
    "shloka_tulsi": {"vb": FULL, "layers": panel("#1e6b3a", "#0b2615", "#d9f99d"), "cam": PANEL_CAM},
    "takeaway_tulsi": {"vb": FULL, "layers": panel("#1a5c32", "#081f11", "#ecfccb"), "cam": PANEL_CAM},
    "shloka_ruby": {"vb": FULL, "layers": panel("#8b1e3f", "#2a0613", "#ffc2d1"), "cam": PANEL_CAM},
    "takeaway_ruby": {"vb": FULL, "layers": panel("#7a1a37", "#22040f", "#ffe0e9"), "cam": PANEL_CAM},
    "shloka_lagoon": {"vb": FULL, "layers": panel("#0e7c86", "#06283d", "#b8f2e6"), "cam": PANEL_CAM},
    "takeaway_lagoon": {"vb": FULL, "layers": panel("#0b6a73", "#041f30", "#e0fff8"), "cam": PANEL_CAM},
}
_SCENES = [("late_fix_office", (1.04, 1.12), ((0, 20), (0, -10))), ("award_spotlight", (1.03, 1.10), ((-20, 0), (20, 0))),
           ("slump_desk_rain", (1.03, 1.10), ((0, -10), (0, 10))), ("chariot_starlit_camp", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_wheel_noon", (1.03, 1.10), ((0, 10), (0, -20))), ("deploy_quiet_tick", (1.04, 1.12), ((0, 0), (0, -20))),
           ("applause_meter", (1.03, 1.10), ((0, 20), (0, -20))), ("roots_underground", (1.04, 1.10), ((0, -20), (0, 20))),
           ("routine_wheel_loop", (1.04, 1.12), ((0, 20), (0, -10))), ("grey_checklist_day", (1.03, 1.08), ((0, 0), (0, -10))),
           ("bus_window_grey", (1.03, 1.10), ((0, -10), (0, 10))), ("tulsi_courtyard_dawn", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_leaf_flower", (1.03, 1.10), ((0, 10), (0, -20))), ("cook_with_love", (1.04, 1.10), ((0, 20), (0, -20))),
           ("desk_flower_lamp", (1.03, 1.08), ((0, 0), (0, -20))), ("dusk_walk_bells", (1.04, 1.12), ((0, 20), (0, -10))),
           ("deal_won_confetti", (1.03, 1.10), ((0, -10), (0, 10))), ("deal_lost_cloud", (1.04, 1.12), ((0, 0), (0, -20))),
           ("elevator_moods", (1.03, 1.10), ((0, 10), (0, -10))), ("armies_morning_mist", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_ridge_sunrise", (1.03, 1.10), ((0, 10), (0, -20))), ("trophy_back_to_desk", (1.04, 1.10), ((20, 0), (-20, 0))),
           ("lessons_notebook", (1.03, 1.10), ((0, 10), (0, -10))), ("steady_track_run", (1.03, 1.08), ((0, 0), (0, -20))),
           ("ten_screens_chaos", (1.04, 1.12), ((0, 20), (0, -10))), ("monkey_mind_branches", (1.03, 1.10), ((0, -10), (0, 10))),
           ("bed_scroll_glow", (1.03, 1.10), ((-20, 0), (20, 0))), ("cave_lamp_sage", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_waterfall_pool", (1.03, 1.10), ((0, 10), (0, -20))), ("tea_one_thing", (1.04, 1.12), ((0, 20), (0, -10))),
           ("balcony_five_minutes", (1.03, 1.10), ((0, 10), (0, -10))), ("stepping_stones_river", (1.04, 1.10), ((0, 20), (0, -20)))]
for _n, _z, _p in _SCENES:
    assert _n not in V12, f"scene name {_n} already used"
    NEW[_n] = {"vb": FULL, "layers": globals()[_n](), "cam": cam(_z, _p)}
import os as _os
SHOTS = {**V12, **NEW} if _os.environ.get("ART_ALL") else dict(NEW)
ALL = {**V12, **NEW}
