"""v16 scene library: everything in art_v15 plus 32 new scenes (6 everyday + 1 sacred + 1 Krishna per reel) and 4 new
panel colour themes (monsoon, inkwell, hibiscus, pearl), for BG 2.67 (the wandering senses carry the mind away like
wind carries a boat), 4.38 (nothing purifies like knowledge), 9.26 (a leaf, a flower, a fruit, water, offered with
love) and 17.16 (austerity of the mind)."""
import math
import random
from kit import person, krishna, arjuna, shade
from art_flat import W, H
from art_layers import L, PROC
from art_v4 import FULL, bg_rect, person_layers, glow, text, room, panel, chair
from art_v6 import phone, bubble, sticky, heart, tick, flame, tree, sun_disc, diya, cam
from art_v7 import k_layers, a_layers, cloud, bird, mug, plant, desk, laptop, PANEL_CAM, mountain_range, bed, balloon
from art_v8 import window, table, clock_face, star_dots, lotus
from art_v9 import monitor, book_open
from art_v10 import stars_field, guitar
from art_v11 import palm_leaf_book, gift_box, banana_leaf, marigold_string, chat_bubble
from art_v12 import waves, plate, photo, sofa, flower_pot, conch
from art_v13 import tulsi_planter, kolam, city_skyline, notebook
from art_v14 import pillars, hut, hourglass, wind_lines
from art_v15 import ALL as V15, bench


# ================================================================== helpers
def seat(x, y, s=1.0, col="#8d99ae"):
    """Chair under a sitting/desk person placed at (x, y) with scale s."""
    return f'<g transform="translate({x} {y}) scale({s}) translate({-x} {-y})">{chair(x, y, col)}</g>'


def sailboat(x, y, s=1.0, tilt=0, hull="#7f4f24", sail="#fefae0"):
    """Wooden boat with one sail, waterline at (x, y)."""
    return (f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})">'
            f'<path d="M-200 -40 L200 -40 L150 30 L-150 30 Z" fill="{hull}"/><rect x="-200" y="-52" width="400" height="16" rx="6" fill="{shade(hull, .75)}"/>'
            f'<rect x="-6" y="-420" width="12" height="380" fill="#5c3d1e"/>'
            f'<path d="M10 -410 Q170 -260 150 -60 L10 -60 Z" fill="{sail}"/><path d="M-10 -360 Q-120 -220 -110 -70 L-10 -70 Z" fill="{shade(sail, .9)}"/>'
            f'<path d="M6 -420 l50 14 l-50 14 Z" fill="#e63946"/></g>')


def rowboat(x, y, s=1.0, col="#bc6c25"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-260 -30 Q0 -10 260 -30 L200 40 Q0 60 -200 40 Z" fill="{col}"/>'
            f'<path d="M-260 -30 Q0 -10 260 -30" stroke="{shade(col, .7)}" stroke-width="12" fill="none"/></g>')


def oar(x, y, ang, ln=360):
    return (f'<g transform="rotate({ang} {x} {y})"><rect x="{x-7}" y="{y}" width="14" height="{ln}" rx="6" fill="#8d6e63"/>'
            f'<ellipse cx="{x}" cy="{y+ln+30}" rx="26" ry="60" fill="#a1887f"/></g>')


def drawer_unit(x, y, w=420, open_=True):
    top = f'<rect x="{x-w/2-20}" y="{y-30}" width="{w+40}" height="30" rx="8" fill="#a47148"/>'
    body = f'<rect x="{x-w/2}" y="{y}" width="{w}" height="420" fill="#c08552"/>'
    dr = "".join(f'<rect x="{x-w/2+20}" y="{y+20+i*135}" width="{w-40}" height="115" rx="10" fill="#d4a373"/><rect x="{x-40}" y="{y+70+i*135}" width="80" height="14" rx="7" fill="#7f5539"/>' for i in range(1, 3))
    if open_:
        dr += (f'<path d="M{x-w/2+10} {y+20} L{x+w/2-10} {y+20} L{x+w/2+30} {y+150} L{x-w/2-30} {y+150} Z" fill="#b5835a"/>'
               f'<rect x="{x-w/2-30}" y="{y+150}" width="{w+60}" height="40" rx="8" fill="#d4a373"/><rect x="{x-40}" y="{y+160}" width="80" height="14" rx="7" fill="#7f5539"/>')
    return top + body + dr


def thumb_card(x, y, rot, col, w=250, h=150):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="14" fill="{col}"/>'
            f'<path d="M-24 -30 L30 0 L-24 30 Z" fill="#fff" opacity=".9"/><rect x="{-w/2+12}" y="{h/2-22}" width="{w*.6:.0f}" height="8" rx="4" fill="#fff" opacity=".7"/></g>')


def headphones(x, y, s=1.0, col="#e63946"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-58 0 Q-58 -80 0 -80 Q58 -80 58 0" stroke="{col}" stroke-width="12" fill="none"/>'
            f'<rect x="-74" y="-14" width="30" height="50" rx="12" fill="{col}"/><rect x="44" y="-14" width="30" height="50" rx="12" fill="{col}"/></g>')


def note_glyph(x, y, s=1.0, col="#fff"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="18" ry="13" fill="{col}" transform="rotate(-20)"/>'
            f'<rect x="14" y="-70" width="6" height="70" fill="{col}"/><path d="M20 -70 q30 10 20 40" stroke="{col}" stroke-width="6" fill="none"/></g>')


def bulb(x, y, s=1.0, col="#ffd166"):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="0" r="60" fill="{col}"/><rect x="-26" y="50" width="52" height="40" rx="8" fill="#adb5bd"/>'
            f'<path d="M-18 10 L-6 -14 L6 10 L18 -14" stroke="#f77f00" stroke-width="6" fill="none"/></g>')


def seedling(x, y, stage, pot="#c8553d"):
    """stage 0..3 growth in a pot, bottom at y."""
    out = f'<path d="M{x-60} {y-100} L{x+60} {y-100} L{x+46} {y} L{x-46} {y} Z" fill="{pot}"/><rect x="{x-66}" y="{y-116}" width="132" height="22" rx="6" fill="{shade(pot, .8)}"/>'
    out += f'<ellipse cx="{x}" cy="{y-108}" rx="52" ry="10" fill="#6b4226"/>'
    if stage >= 1:
        h = 40 + stage * 70
        out += f'<path d="M{x} {y-108} Q{x+8} {y-108-h/2} {x} {y-108-h}" stroke="#52b788" stroke-width="8" fill="none"/>'
        for i in range(stage):
            yy = y - 140 - i * 60
            out += (f'<ellipse cx="{x-28}" cy="{yy}" rx="28" ry="13" fill="#74c69d" transform="rotate(-25 {x-28} {yy})"/>'
                    f'<ellipse cx="{x+28}" cy="{yy-14}" rx="28" ry="13" fill="#52b788" transform="rotate(25 {x+28} {yy-14})"/>')
        if stage == 3:
            out += f'<circle cx="{x}" cy="{y-108-h-14}" r="18" fill="#ff8fab"/><circle cx="{x}" cy="{y-108-h-14}" r="7" fill="#ffd166"/>'
    return out


def price_tag(x, y, rot, label, col="#fff3b0"):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><path d="M-70 -40 L60 -40 L100 0 L60 40 L-70 40 Z" fill="{col}" stroke="#bc6c25" stroke-width="4"/>'
            f'<circle cx="66" cy="0" r="8" fill="#fff" stroke="#bc6c25" stroke-width="3"/>' + text(-6, 14, label, 38, "#9d0208", 900) + '</g>')


def bouquet(x, y, s=1.0):
    fl = "".join(f'<circle cx="{dx}" cy="{dy}" r="34" fill="{c}"/><circle cx="{dx}" cy="{dy}" r="12" fill="#ffd166"/>'
                 for dx, dy, c in [(-60, -160, "#ff4d6d"), (0, -200, "#ff8fab"), (60, -160, "#c9184a"), (-30, -110, "#ffb3c1"), (40, -110, "#ff758f"), (-80, -100, "#ffccd5"), (85, -105, "#ff4d6d")])
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -80 L40 -80 L14 80 L-14 80 Z" fill="#52b788"/>{fl}'
            '<path d="M-110 -120 L0 80 L110 -120 Z" fill="#fefae0" opacity=".65"/><path d="M-20 0 L20 0" stroke="#e63946" stroke-width="16"/></g>')


def dandelion(x, y, s=1.0):
    seeds = "".join(f'<line x1="0" y1="-160" x2="{40*math.cos(math.radians(a)):.0f}" y2="{-160+40*math.sin(math.radians(a)):.0f}" stroke="#fff" stroke-width="3"/>'
                    f'<circle cx="{40*math.cos(math.radians(a)):.0f}" cy="{-160+40*math.sin(math.radians(a)):.0f}" r="5" fill="#fff"/>' for a in range(0, 360, 24))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q6 -80 0 -160" stroke="#74c69d" stroke-width="6" fill="none"/>{seeds}<circle cx="0" cy="-160" r="10" fill="#ffd166"/></g>'


def mango(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -40 Q44 -40 40 6 Q34 44 -6 42 Q-44 38 -38 0 Q-34 -40 0 -40 Z" fill="#ffb703"/>'
            '<path d="M8 -30 Q30 -20 26 10" stroke="#fb8500" stroke-width="6" fill="none" opacity=".6"/><ellipse cx="14" cy="-44" rx="18" ry="7" fill="#52b788" transform="rotate(-20 14 -44)"/></g>')


def kalash(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-60" rx="70" ry="64" fill="#d4a017"/><rect x="-34" y="-140" width="68" height="30" fill="#b8861f"/>'
            '<ellipse cx="0" cy="-142" rx="46" ry="12" fill="#e9c46a"/><path d="M-50 -60 Q0 -40 50 -60" stroke="#e63946" stroke-width="8" fill="none"/>'
            '<path d="M-20 -150 Q-50 -200 -60 -220 M0 -150 Q0 -210 0 -235 M20 -150 Q50 -200 60 -220" stroke="#52b788" stroke-width="10" stroke-linecap="round" fill="none"/></g>')


def treadmill(x, y):
    return (f'<path d="M{x-300} {y} L{x+260} {y} L{x+240} {y-50} L{x-300} {y-50} Z" fill="#343a40"/><rect x="{x-290}" y="{y-66}" width="530" height="18" rx="9" fill="#212529"/>'
            f'<rect x="{x+220}" y="{y-520}" width="26" height="470" rx="10" fill="#495057"/><rect x="{x+150}" y="{y-560}" width="170" height="70" rx="14" fill="#212529"/>'
            f'<rect x="{x+166}" y="{y-548}" width="138" height="46" rx="8" fill="#2ec4b6"/>')


def smartwatch(x, y, s=1.0, label="10,000"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-130" width="80" height="260" rx="20" fill="#495057"/>'
            '<rect x="-90" y="-90" width="180" height="180" rx="40" fill="#212529"/><rect x="-76" y="-76" width="152" height="152" rx="30" fill="#0b090a"/>'
            '<circle cx="0" cy="-16" r="46" fill="none" stroke="#52b788" stroke-width="12" stroke-dasharray="230 80"/>' + text(0, 60, label, 28, "#fff", 800) + '</g>')


def tangle(x, y, r, col="#495057", seed=5, n=14):
    rr = random.Random(seed)
    d = f"M{x} {y}"
    for _ in range(n):
        d += f" Q{x+rr.randint(-r, r)} {y+rr.randint(-r, r)} {x+rr.randint(-r, r)} {y+rr.randint(-r, r)}"
    return f'<path d="{d}" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round"/>'


def grad_cap(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 0 L0 -50 L130 0 L0 50 Z" fill="#212529"/><path d="M-70 20 L-70 70 Q0 100 70 70 L70 20" fill="#343a40"/>'
            '<path d="M0 0 L100 24 L100 90" stroke="#ffd166" stroke-width="6" fill="none"/><circle cx="100" cy="96" r="12" fill="#ffd166"/></g>')


def water_tank(x, y, col="#343a40"):
    return f'<rect x="{x-80}" y="{y-180}" width="160" height="180" rx="18" fill="{col}"/><ellipse cx="{x}" cy="{y-180}" rx="80" ry="18" fill="{shade(col, 1.3)}"/><rect x="{x-60}" y="{y}" width="12" height="40" fill="#495057"/><rect x="{x+48}" y="{y}" width="12" height="40" fill="#495057"/>'


def moon(x, y, r=90, col="#fefae0"):
    return f'<circle cx="{x}" cy="{y}" r="{r*1.7}" fill="{col}" opacity=".12"/><circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/><circle cx="{x-24}" cy="{y-18}" r="{r*.16}" fill="#e9e3c9"/><circle cx="{x+30}" cy="{y+24}" r="{r*.11}" fill="#e9e3c9"/>'


# ================================================================== reel A: BG 2.67, the wind and the boat
def study_phone_buzz():
    bg = room("#cfe1f2", "#a9c7e3", "#8d6e63", 1240)
    shelf = '<rect x="600" y="360" width="400" height="20" fill="#7f5539"/>' + "".join(f'<rect x="{620+i*46}" y="{250+(i%3)*12}" width="38" height="{110-(i%3)*12}" fill="{c}"/>' for i, c in enumerate(["#e76f51", "#2a9d8f", "#264653", "#e9c46a", "#f4a261", "#457b9d", "#8d99ae", "#e63946"]))
    dk = desk(1240, "#6c584c", "#a98467")
    books = book_open(430, 1230, 1.1, "#2a9d8f") + '<rect x="600" y="1150" width="160" height="40" rx="6" fill="#e76f51"/><rect x="610" y="1110" width="140" height="40" rx="6" fill="#457b9d"/>'
    F = person(330, 1700, 1.0, pose="desk", expr="surprised", shirt="#f4a261", sex="f", arm_l=-60, arm_r=-110, head_tilt=12)
    ph = phone(760, 1200, 80, 140, "#4cc9f0")
    buzz = "".join(f'<path d="M{760+sx*70} {1090+i*36} l{sx*24} -10" stroke="#ffd166" stroke-width="8" stroke-linecap="round"/>' for i in range(3) for sx in (-1, 1))
    notif = chat_bubble(580, 880, 400, "#fff", "🔔 You'll love this video", 30)
    lamp = '<path d="M180 1240 L180 1000 L300 900" stroke="#495057" stroke-width="14" fill="none"/><path d="M260 880 L360 860 L340 960 Z" fill="#ffd166"/>'
    return [L("bg", bg), L("shelf", shelf), L("lamp", lamp), L("dk", dk), L("books", books), L("seat", seat(330, 1700, 1.0, "#6d597a")), *person_layers(F, "nervous"),
            L("ph", ph, pivot=(760, 1130), sway=(4, .18, 0)), L("buzz", buzz, alpha=(.1, .5)), L("notif", notif, pop=.6, bob=(6, 2, 0))]


def midnight_video_stack():
    bg = bg_rect("mvs", [(0, "#10002b"), (1, "#240046")])
    wn = window(80, 160, 300, 380, "#10002b", "#3c096c", star_dots([(150, 250, 4), (300, 220, 3), (230, 400, 3), (320, 470, 4)]))
    moonx = moon(230, 300, 50)
    b = bed(40, 1500, 1000, "#5a189a", "#e0aaff")
    F = person(560, 1660, .95, pose="sit", expr="neutral", shirt="#7b2cbf", arm_l=-70, arm_r=-100)
    screen_gl = glow(600, 1180, 300, "#4cc9f0", .35, "mvsg")
    ph = phone(650, 1220, 70, 120, "#4cc9f0")
    cards = "".join(thumb_card(x, y, r, c) for x, y, r, c in [(760, 420, 8, "#f72585"), (560, 600, -6, "#4361ee"), (820, 760, 5, "#4cc9f0"), (520, 330, -10, "#ff9e00"), (900, 560, 12, "#7209b7")])
    clk = text(540, 1840, "12:47 AM", 80, "#e0aaff", 900)
    return [L("bg", bg), L("wn", wn + moonx), L("b", b), L("sg", screen_gl, pivot=(600, 1180), pulse=(.12, 1.4, 0)), *person_layers(F, "idle"), L("ph", ph),
            L("cards", cards, drift=(0, -12), alpha=(.5, 2.5)), L("clk", clk, alpha=(.4, 1.6))]


def goal_balloon_drift():
    sky = bg_rect("gbd", [(0, "#a2d2ff"), (1, "#fefae0")])
    clouds = cloud(240, 360, 1.0) + cloud(820, 560, .8) + cloud(420, 760, .6)
    grass = '<path d="M-50 1920 L-50 1480 Q540 1420 1130 1480 L1130 1920 Z" fill="#90be6d"/>'
    city = city_skyline(1480, "#bde0fe", 7)
    bal = balloon(700, 520, "#e63946", "MY GOAL", 1.6)
    F = person(380, 1760, 1.0, pose="stand", expr="sad", shirt="#2a9d8f", arm_l=10, arm_r=-150, head_tilt=-14)
    wl = wind_lines(11, 6, (100, 400, 1000, 1100))
    return [L("sky", sky), L("clouds", clouds, drift=(20, 0)), L("city", city), L("grass", grass), L("wl", wl, bobx=(40, 2.5, 0), alpha=(.2, 2)),
            L("bal", bal, drift=(18, -26), sway=(5, 3, 0), pivot=(700, 820)), *person_layers(F, "idle")]


def ghat_sailboat_gale():
    sky = bg_rect("gsg", [(0, "#495867"), (.6, "#8d99ae"), (1, "#bfc0c0")])
    clouds = cloud(200, 300, 1.4, "#6c757d", .8) + cloud(760, 240, 1.6, "#5c677d", .8) + cloud(520, 480, 1.0, "#adb5bd", .6)
    temples = ('<path d="M40 1120 L40 900 L90 820 L140 900 L140 1120 Z" fill="#a44a3f"/><path d="M180 1120 L180 860 L250 740 L320 860 L320 1120 Z" fill="#bc6c25"/>'
               '<path d="M236 740 L250 690 L264 740 Z" fill="#ffd166"/><rect x="340" y="980" width="120" height="140" fill="#c08552"/>')
    steps = "".join(f'<rect x="0" y="{1120+i*28}" width="{560-i*40}" height="28" fill="{shade("#d4a373", 1-i*.06)}"/>' for i in range(6))
    river = '<rect y="1120" width="1080" height="800" fill="#577590"/>'
    boat = sailboat(720, 1380, 1.1, -14, sail="#fefae0")
    wl = wind_lines(4, 10, (100, 600, 1050, 1400), "#f8f9fa")
    return [L("sky", sky), L("clouds", clouds, drift=(40, 0)), L("river", river), L("temples", temples), L("steps", steps),
            L("wv", waves(1200, "#90a9c3", 22, 8), bobx=(40, 2, 0)), L("boat", boat, pivot=(720, 1380), sway=(7, 2.2, 0), drift=(22, 0)),
            L("wv2", waves(1460, "#a9bcd0", 26, 7), bobx=(-40, 2.4, 0)), L("wl", wl, bobx=(70, 1.5, 0), alpha=(.2, 1.2)),
            PROC("rain", type="rain", n=30, color=(220, 230, 240), region=(0, 0, 1080, 1500))]


def krishna_shore_boat():
    sky = bg_rect("ksb", [(0, "#f9c74f"), (.5, "#f8961e"), (1, "#f3722c")])
    sun = sun_disc(780, 640, 120, "#fff3c4", "#ffe8a3", "ksbs")
    sea = '<rect y="960" width="1080" height="500" fill="#277da1"/><path d="M780 960 L700 1400 L860 1400 Z" fill="#ffd166" opacity=".25"/>'
    boat = sailboat(800, 1100, .5, 10, sail="#fff3c4")
    shore = '<path d="M-50 1920 L-50 1380 Q400 1320 1130 1420 L1130 1920 Z" fill="#e9c46a"/><path d="M-50 1400 Q400 1340 1130 1440" stroke="#fefae0" stroke-width="14" fill="none" opacity=".7"/>'
    K = krishna(360, 1780, 1.0, pose="bless")
    A = arjuna(700, 1800, .82, flip=True)
    gulls = bird(300, 420, 1.4, "#6a040f") + bird(420, 360, 1.0, "#6a040f") + bird(560, 460, 1.2, "#6a040f")
    wl = wind_lines(9, 5, (560, 900, 1050, 1150), "#fff")
    return [L("sky", sky), L("sun", sun, pivot=(780, 640), pulse=(.03, 4, 0)), L("gulls", gulls, drift=(14, -4), bob=(8, 2, 0)), L("sea", sea),
            L("wv", waves(1000, "#4d908e", 14, 9), bobx=(30, 3, 0)), L("boat", boat, pivot=(800, 1100), sway=(9, 1.8, 0)), L("wl", wl, bobx=(50, 1.6, 0), alpha=(.2, 1.6)),
            L("shore", shore), *a_layers(A), *k_layers(K, (360, 1780)), PROC("sparks", type="sparks", n=20, color=(255, 240, 200), region=(150, 800, 950, 1500))]


def phone_drawer_close():
    bg = room("#fde4cf", "#ffcfd2", "#b08968", 1380)
    wn = window(640, 220, 340, 420, "#a2d2ff", "#fff", cloud(810, 360, .5))
    du = drawer_unit(560, 1100, 440, True)
    ph = phone(560, 1230, 70, 120, "#212529", rot=80)
    F = person(260, 1780, 1.0, pose="stand", expr="calm", shirt="#6a4c93", arm_l=10, arm_r=-70)
    zz = text(560, 1000, "later.", 64, "#6a4c93", 800, family="Georgia, serif")
    pl = plant(880, 1100, 1.1)
    return [L("bg", bg), L("wn", wn), L("du", du), L("pl", pl, pivot=(880, 1100), sway=(2, 4, 0)), L("ph", ph, slide=(.2, 0, 60)),
            *person_layers(F, "idle"), L("zz", zz, wipe=(.8, .8))]


def one_task_hourglass():
    bg = bg_rect("oth", [(0, "#f1faee"), (1, "#dde5b6")])
    dk = desk(1300, "#6c584c", "#adc178")
    nb = notebook(300, 1000, 360, 280, -4, ("1 thing:", "finish ch. 3"))
    hg = hourglass(720, 1180, 1.2)
    F = person(520, 1800, 1.0, pose="desk", expr="focused", shirt="#386641", arm_l=-50, arm_r=-70)
    ring = '<circle cx="720" cy="1040" r="190" fill="none" stroke="#a7c957" stroke-width="10" stroke-dasharray="20 18"/>'
    return [L("bg", bg), L("ring", ring, pivot=(720, 1040), rotate=10), L("dk", dk), L("nb", nb, pop=.3), L("hg", hg, pivot=(720, 1060), sway=(2, 3, 0)),
            L("seat", seat(520, 1800, 1.0, "#6c584c")), *person_layers(F, "typing"), PROC("dust", type="dust", n=20, color=(255, 255, 230), region=(100, 300, 1000, 1200))]


def rowing_calm_lake():
    sky = bg_rect("rcl", [(0, "#caf0f8"), (.6, "#ade8f4"), (1, "#fefae0")])
    sun = sun_disc(820, 420, 90, "#fffbe6", "#fff3c4", "rcls")
    hills = mountain_range(980, "#74c69d", [(160, 760), (480, 820), (860, 740)]) + mountain_range(1000, "#52b788", [(300, 880), (700, 900)])
    lake = '<rect y="1000" width="1080" height="920" fill="#48cae4"/>'
    rb = rowboat(540, 1500, 1.3) + '<rect x="360" y="1440" width="300" height="26" rx="8" fill="#7f4f24"/>'
    F = person(600, 1660, .9, pose="sit", expr="calm", shirt="#ffb703", arm_l=-80, arm_r=-60)
    oars = oar(260, 1440, 62, 300) + oar(820, 1440, -62, 300)
    ripples = "".join(f'<ellipse cx="540" cy="1560" rx="{300+i*110}" ry="{40+i*16}" fill="none" stroke="#caf0f8" stroke-width="5" opacity="{.6-i*.15}"/>' for i in range(3))
    return [L("sky", sky), L("sun", sun, pivot=(820, 420), pulse=(.03, 4, 0)), L("hills", hills), L("lake", lake), L("rip", ripples, pivot=(540, 1560), pulse=(.05, 3, 0)),
            L("wv", waves(1100, "#90e0ef", 8, 10), bobx=(20, 4, 0)), L("rb", rb, bob=(5, 3, 0)), *person_layers(F, "idle"),
            L("oars", oars, pivot=(540, 1440), sway=(5, 3, 0)), L("birds", bird(300, 500, 1.2) + bird(380, 460, .9), drift=(16, 0))]


# ================================================================== reel B: BG 4.38, nothing purifies like knowledge
def dusty_grad_cap():
    bg = room("#e9edc9", "#ccd5ae", "#a98467", 1300)
    shelf = '<rect x="560" y="520" width="440" height="22" fill="#7f5539"/><rect x="560" y="820" width="440" height="22" fill="#7f5539"/>'
    cap = grad_cap(720, 470, .8)
    diploma = '<rect x="860" y="400" width="120" height="120" rx="8" fill="#fefae0" stroke="#bc6c25" stroke-width="6"/>'
    dust = "".join(f'<circle cx="{620+i*37 % 360}" cy="{500+(i*13) % 40}" r="4" fill="#b7b7a4"/>' for i in range(14))
    web = '<path d="M1000 542 L940 542 M1000 542 L1000 602 M1000 542 L952 590 M970 542 Q972 572 1000 572 M952 542 Q958 590 1000 590" stroke="#fff" stroke-width="3" fill="none" opacity=".8"/>'
    so = sofa(360, 1560, "#6b705c", 1.0)
    F = person(380, 1640, 1.0, pose="couch", expr="neutral", shirt="#cb997e", arm_l=-60, arm_r=-90)
    tv = '<rect x="740" y="1080" width="280" height="180" rx="12" fill="#212529"/><rect x="754" y="1094" width="252" height="152" fill="#8ecae6"/>'
    return [L("bg", bg), L("shelf", shelf + diploma), L("cap", cap + dust), L("web", web, alpha=(.4, 3)), L("tv", tv, alpha=(.8, 1.5)), L("so", so), *person_layers(F, "idle"),
            PROC("dust", type="dust", n=30, color=(230, 225, 200), region=(540, 300, 1040, 900))]


def new_system_popup():
    bg = bg_rect("nsp", [(0, "#e0e1dd"), (1, "#c9ccd1")])
    wall = '<rect y="0" width="1080" height="1240" fill="#e0e1dd"/>' + "".join(f'<rect x="{x}" y="200" width="200" height="500" rx="8" fill="#bde0fe" opacity=".6"/>' for x in (60, 440, 820))
    dk = desk(1240, "#415a77", "#778da9")
    mon = monitor(280, 760, 520, 380, "#f8f9fa", "")
    popup = ('<rect x="340" y="830" width="400" height="200" rx="14" fill="#fff" stroke="#e63946" stroke-width="6"/>'
             + text(540, 900, "NEW SYSTEM", 40, "#e63946", 900) + text(540, 960, "v2.0 · 48 features", 30, "#343a40", 700)
             + '<rect x="420" y="982" width="240" height="34" rx="17" fill="#e63946"/>')
    F = person(420, 1860, 1.0, pose="desk", expr="worried", shirt="#1b263b", arm_l=-50, arm_r=-140, head_tilt=-8)
    co = person(900, 1560, .8, pose="stand", expr="happy", shirt="#52b788", sex="f", arm_l=10, arm_r=-40)
    q = text(200, 560, "???", 110, "#415a77", 900)
    return [L("bg", bg), L("wall", wall), *person_layers(co, "happy", "c"), L("dk", dk), L("mon", mon), L("popup", popup, pop=.4), L("q", q, pop=1.0, bob=(8, 1.2, 0)), L("seat", seat(420, 1860, 1.0, "#415a77")), *person_layers(F, "nervous")]


def guitar_corner_doubt():
    bg = bg_rect("gcd", [(0, "#ffe5d9"), (1, "#ffcad4")])
    floor = '<rect y="1440" width="1080" height="480" fill="#d8a48f"/>'
    gt = guitar(780, 1300, 1.3, -12)
    cal = ('<rect x="680" y="300" width="300" height="320" rx="10" fill="#fff"/><rect x="680" y="300" width="300" height="80" rx="10" fill="#e5989b"/>'
           + text(830, 360, "2027", 46, "#fff", 900) + "".join(f'<circle cx="{720+(i%6)*44}" cy="{420+(i//6)*44}" r="10" fill="#b5838d"/>' for i in range(24)))
    F = person(340, 1760, 1.0, pose="stand", expr="worried", shirt="#6d6875", sex="f", arm_l=20, arm_r=-50, head_tilt=10)
    th = bubble(300, 560, 420, 140, ["too late", "to start?"], "#6d6875", "#6d6875", 48)
    return [L("bg", bg), L("cal", cal, alpha=(.7, 3)), L("floor", floor), L("gt", gt, pivot=(780, 1440), sway=(1, 4, 0)), *person_layers(F, "nervous"),
            L("th", th, pop=.6, bob=(6, 2.2, 0))]


def palm_leaf_library():
    bg = bg_rect("pll", [(0, "#3d2914"), (1, "#1a1008")])
    arches = "".join(f'<path d="M{x} 1500 L{x} 700 Q{x+150} 480 {x+300} 700 L{x+300} 1500" fill="#2a1a0a" stroke="#8b5e34" stroke-width="12"/>' for x in (30, 390, 750))
    shelves = "".join(f'<rect x="{x+30}" y="{y}" width="240" height="14" fill="#8b5e34"/>' + "".join(f'<rect x="{x+40+j*56}" y="{y-44}" width="48" height="44" rx="6" fill="{c}"/>' for j, c in enumerate(["#c9a227", "#a47148", "#d4a373", "#bc8a5f"]))
                      for x in (30, 390, 750) for y in (900, 1050, 1200, 1350))
    floor = '<rect y="1500" width="1080" height="420" fill="#4a3520"/>'
    low = '<rect x="300" y="1560" width="480" height="40" rx="10" fill="#8b5e34"/><rect x="330" y="1600" width="30" height="120" fill="#6b4423"/><rect x="720" y="1600" width="30" height="120" fill="#6b4423"/>'
    bk = palm_leaf_book(540, 1550, 1.4)
    lamps = diya(200, 1520, 1.2) + flame(200, 1516, 1.4) + diya(880, 1520, 1.2) + flame(880, 1516, 1.4)
    gl = glow(540, 1400, 480, "#ffd166", .35, "pllg")
    return [L("bg", bg), L("arches", arches), L("shelves", shelves), L("floor", floor), L("gl", gl, pivot=(540, 1400), pulse=(.08, 2.5, 0)), L("low", low),
            L("bk", bk), L("lamps", lamps, alpha=(.85, 1.1)), PROC("sparks", type="sparks", n=30, color=(255, 210, 120), region=(100, 600, 980, 1500))]


def krishna_rock_dawn():
    sky = bg_rect("krd", [(0, "#4361ee"), (.45, "#f72585"), (.75, "#ff9e00"), (1, "#ffd166")])
    sun = sun_disc(540, 1060, 170, "#fff3c4", "#ffd166", "krds")
    hills = mountain_range(1120, "#7209b7", [(120, 900), (420, 960), (760, 880), (1000, 940)])
    ground = '<rect y="1120" width="1080" height="800" fill="#3a0ca3"/>'
    rock = '<path d="M120 1920 L160 1560 Q300 1480 520 1520 Q620 1560 640 1920 Z" fill="#6c757d"/><path d="M160 1560 Q300 1480 520 1520 L500 1560 Q300 1530 170 1600 Z" fill="#adb5bd"/>'
    K = krishna(360, 1560, .9, pose="bless")
    A = arjuna(800, 1840, .85, flip=True)
    birds = bird(300, 500, 1.5, "#fff") + bird(420, 440, 1.1, "#fff") + bird(700, 560, 1.3, "#fff")
    return [L("sky", sky), L("sun", sun, pivot=(540, 1060), pulse=(.04, 4, 0), slide=(0, 0, 40)), L("birds", birds, drift=(20, -6), bob=(6, 2, 0)),
            L("hills", hills), L("ground", ground), L("rock", rock), *k_layers(K, (360, 1560)), *a_layers(A),
            PROC("sparks", type="sparks", n=26, color=(255, 230, 190), region=(100, 700, 980, 1600))]


def podcast_morning_walk():
    sky = bg_rect("pmw", [(0, "#ffd6a5"), (1, "#fdffb6")])
    sun = sun_disc(200, 420, 100, "#fff", "#fff3c4", "pmws")
    trees = tree(120, 1500, 520, "#52b788") + tree(940, 1500, 600, "#40916c")
    path = '<rect y="1500" width="1080" height="420" fill="#b5e48c"/><path d="M380 1920 L500 1500 L580 1500 L700 1920 Z" fill="#e9c46a"/>'
    F = person(540, 1800, 1.0, pose="walk", expr="happy", shirt="#ef476f", arm_l=20, arm_r=-20)
    hp = headphones(540, 1290, 1.0, "#118ab2")
    notes = note_glyph(700, 1100, 1.2, "#118ab2") + note_glyph(800, 950, .9, "#ef476f") + note_glyph(360, 1000, 1.0, "#06d6a0")
    bl = bulb(760, 700, 1.2)
    return [L("sky", sky), L("sun", sun, pivot=(200, 420), pulse=(.04, 4, 0)), L("trees", trees), L("path", path), *person_layers(F, "walk"),
            L("hp", hp, bob=(5, .5, 0)), L("notes", notes, drift=(6, -20), alpha=(.3, 2)), L("bl", bl, pop=1.0, pivot=(760, 700), pulse=(.08, 1.2, 0))]


def hand_raised_workshop():
    bg = room("#d8e2dc", "#ffe5d9", "#9d8189", 1300)
    board = '<rect x="160" y="200" width="760" height="420" rx="12" fill="#2d6a4f"/><rect x="150" y="190" width="780" height="440" rx="14" fill="none" stroke="#bc8a5f" stroke-width="16"/>'
    chalk = text(540, 330, "Intro to Python", 56, "#fff", 800) + text(540, 420, "print(\"hello\")", 44, "#ffd166", 700, family="Courier New, monospace")
    T = person(900, 1300, .8, pose="stand", expr="happy", shirt="#264653", sex="f", arm_l=10, arm_r=-120)
    back = "".join(f'<circle cx="{x}" cy="{1380}" r="48" fill="{c}"/><path d="M{x-60} 1480 Q{x} 1400 {x+60} 1480 L{x+60} 1920 L{x-60} 1920 Z" fill="{s}"/>' for x, c, s in [(140, "#3d2b1f", "#457b9d"), (340, "#adb5bd", "#e76f51")])
    F = person(700, 1880, 1.0, pose="desk", expr="happy", shirt="#f4a261", arm_l=-10, arm_r=-170)
    q = bubble(600, 700, 260, 120, ["a question!"], "#f4a261", "#f4a261", 40)
    return [L("bg", bg), L("board", board + chalk), *person_layers(T, "happy", "t"), L("back", back), L("seat", seat(700, 1880, 1.0, "#6d6875")), *person_layers(F, "happy"), L("q", q, pop=.5, bob=(5, 2, 0))]


def seedling_windowsill():
    bg = bg_rect("sws", [(0, "#fefae0"), (1, "#faedcd")])
    wn = window(140, 240, 800, 760, "#bde0fe", "#fff", cloud(400, 500, .8) + sun_disc(780, 420, 70, "#fff3c4", "#ffe8a3", "swss"))
    sill = '<rect x="100" y="1000" width="880" height="40" rx="8" fill="#d4a373"/>'
    pots = seedling(260, 1000, 1) + seedling(540, 1000, 2) + seedling(820, 1000, 3)
    arrows = "".join(f'<path d="M{x} 1170 l60 0 m-20 -16 l20 16 l-20 16" stroke="#bc6c25" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in (370, 650))
    stack = '<rect x="180" y="1300" width="340" height="60" rx="8" fill="#457b9d"/><rect x="200" y="1240" width="300" height="60" rx="8" fill="#e76f51"/><rect x="170" y="1180" width="330" height="60" rx="8" fill="#2a9d8f"/>'
    mg = mug(700, 1360, "#e9c46a")
    labels = text(260, 1100, "day 1", 34, "#6c584c", 700) + text(540, 1100, "day 30", 34, "#6c584c", 700) + text(820, 1100, "day 90", 34, "#6c584c", 700)
    return [L("bg", bg), L("wn", wn), L("sill", sill), L("p1", seedling(260, 1000, 1), pop=.2), L("p2", seedling(540, 1000, 2), pop=.8, pivot=(540, 1000), sway=(2, 3, 0)),
            L("p3", seedling(820, 1000, 3), pop=1.4, pivot=(820, 1000), sway=(3, 3, .5)), L("arrows", arrows, wipe=(.6, 1.2)), L("labels", labels, alpha=(.7, 3)),
            L("table", '<rect y="1380" width="1080" height="540" fill="#bc8a5f"/>'), L("stack", stack), L("mg", mg),
            PROC("dust", type="dust", n=24, color=(255, 250, 220), region=(140, 240, 940, 1000))]


# ================================================================== reel C: BG 9.26, a leaf, a flower, a fruit, water
def gift_price_tags():
    bg = bg_rect("gpt", [(0, "#fff0f3"), (1, "#ffccd5")])
    shelf = "".join(f'<rect x="60" y="{y}" width="960" height="20" fill="#c9184a"/>' for y in (620, 1020))
    gifts = gift_box(200, 600, 1.1, "#ff4d6d") + gift_box(480, 600, .9, "#4361ee", "#fff") + gift_box(780, 600, 1.2, "#2a9d8f") + gift_box(300, 1000, 1.0, "#ffb703", "#e63946") + gift_box(700, 1000, 1.0, "#7209b7", "#ffd166")
    tags = price_tag(260, 420, -10, "₹4,999") + price_tag(820, 380, 8, "₹9,999") + price_tag(720, 840, -6, "₹2,499")
    F = person(460, 1820, 1.0, pose="stand", expr="worried", shirt="#457b9d", arm_l=10, arm_r=-40, head_tilt=-10)
    wal = '<rect x="560" y="1370" width="110" height="80" rx="10" fill="#6b4226"/><rect x="560" y="1390" width="110" height="10" fill="#4a2c17"/>'
    return [L("bg", bg), L("shelf", shelf), L("gifts", gifts), L("tags", tags, pivot=(540, 400), sway=(2, 2.2, 0)), *person_layers(F, "nervous"), L("wal", wal)]


def call_mom_hesitate():
    bg = room("#e2ece9", "#bee1e6", "#8e7dbe", 1300)
    wn = window(680, 240, 300, 360, "#f08080", "#fff", sun_disc(830, 470, 60, "#ffd6a5", "#ffe8a3", "cmhs"))
    ph_big = ('<rect x="380" y="500" width="320" height="600" rx="40" fill="#212529"/><rect x="396" y="540" width="288" height="520" rx="22" fill="#f8f9fa"/>'
              '<circle cx="540" cy="680" r="80" fill="#ffc8dd"/><circle cx="540" cy="660" r="34" fill="#c68a5e"/><path d="M490 730 Q540 690 590 730" fill="#e76f51"/>'
              + text(540, 820, "Amma", 48, "#212529", 800) + '<circle cx="470" cy="960" r="44" fill="#52b788"/><circle cx="610" cy="960" r="44" fill="#e63946"/>')
    F = person(540, 1820, 1.0, pose="sit", expr="worried", shirt="#588157", arm_l=-50, arm_r=-140, head_tilt=10)
    so = sofa(540, 1720, "#8e7dbe", 1.0)
    th = bubble(300, 300, 400, 140, ["nothing big", "to say…"], "#588157", "#588157", 44)
    return [L("bg", bg), L("wn", wn), L("so", so), *person_layers(F, "idle"), L("ph", ph_big, pivot=(540, 800), bob=(6, 2.4, 0)), L("th", th, pop=.7, bob=(5, 2, 0))]


def bouquet_feed_compare():
    bg = bg_rect("bfc", [(0, "#cdb4db"), (1, "#a2d2ff")])
    card = ('<rect x="170" y="160" width="740" height="1000" rx="30" fill="#fff"/><rect x="200" y="260" width="680" height="700" rx="18" fill="#ffe5ec"/>'
            '<circle cx="240" cy="210" r="30" fill="#ffafcc"/>' + text(290, 222, "@perfect.couple", 32, "#212529", 800, "start")
            + text(210, 1030, "♥ 48.2k", 40, "#e63946", 900, "start") + text(210, 1100, "biggest surprise ever 😍", 32, "#495057", 700, "start"))
    bq = bouquet(540, 860, 2.0)
    bl = balloon(300, 420, "#ff4d6d", None, .9) + balloon(780, 400, "#ffafcc", None, .9)
    F = person(540, 1860, 1.0, pose="stand", expr="sad", shirt="#6d597a", sex="f", arm_l=10, arm_r=-130, head_tilt=-6)
    small = '<g transform="translate(720 1560)"><path d="M0 0 Q4 -40 0 -80" stroke="#52b788" stroke-width="6" fill="none"/><circle cx="0" cy="-90" r="18" fill="#ffd166"/></g>'
    return [L("bg", bg), L("card", card, pop=.1), L("bl", bl, bob=(8, 3, 0)), L("bq", bq, pivot=(540, 860), pulse=(.03, 2.4, 0)), *person_layers(F, "idle"), L("small", small, pivot=(720, 1560), sway=(4, 2, 0))]


def roadside_shrine_offering():
    sky = bg_rect("rso", [(0, "#ffe8d6"), (1, "#ffd7ba")])
    tr = tree(820, 1300, 900, "#588157")
    wall = '<rect y="1100" width="1080" height="200" fill="#e9c46a"/>'
    road = '<rect y="1300" width="1080" height="620" fill="#cb997e"/>'
    shrine = ('<rect x="340" y="820" width="400" height="480" fill="#f4f1de"/><path d="M300 840 L540 620 L780 840 Z" fill="#e07a5f"/><path d="M520 620 L540 560 L560 620 Z" fill="#ffd166"/>'
              '<rect x="410" y="900" width="260" height="300" rx="120" fill="#3d405b"/><rect x="360" y="1260" width="360" height="40" fill="#e07a5f"/>')
    inner_glow = glow(540, 1060, 200, "#ffd166", .45, "rsog")
    offerings = (banana_leaf(540, 1250, .8) + mango(470, 1232, .9) + '<circle cx="540" cy="1225" r="22" fill="#ff8fab"/><circle cx="540" cy="1225" r="8" fill="#ffd166"/>'
                 + kalash(630, 1250, .5))
    lamp = diya(540, 1180, 1.0) + flame(540, 1176, 1.2)
    mg = marigold_string(340, 740, 880, 50, 16)
    child = person(230, 1760, 1.0, pose="stand", expr="happy", shirt="#f2cc8f", sex="f", arm_l=10, arm_r=-80, head_scale=1.25)
    return [L("sky", sky), L("tr", tr, pivot=(820, 1300), sway=(.8, 4, 0)), L("wall", wall), L("road", road), L("shrine", shrine), L("ig", inner_glow, pivot=(540, 1060), pulse=(.1, 1.5, 0)),
            L("mg", mg, pivot=(540, 880), sway=(1, 3, 0)), L("off", offerings), L("lamp", lamp, alpha=(.8, 1)), *person_layers(child, "happy"),
            PROC("sparks", type="sparks", n=16, color=(255, 220, 140), region=(360, 860, 720, 1260))]


def krishna_tulsi_courtyard():
    bg = bg_rect("ktc", [(0, "#f6bd60"), (1, "#f7ede2")])
    walls = '<rect y="0" width="1080" height="1200" fill="#f5cac3"/>' + pillars([80, 1000], 300, 1200, "#e9c46a", "#bc6c25")
    arch = '<path d="M200 1200 L200 600 Q540 300 880 600 L880 1200 Z" fill="#84a59d"/><path d="M240 1200 L240 630 Q540 370 840 630 L840 1200 Z" fill="#a3c4bc"/>'
    floor = '<rect y="1200" width="1080" height="720" fill="#f28482"/>' + kolam(560, 1830, 90, "#fff")
    tp = tulsi_planter(830, 1400, 1.1)
    K = krishna(380, 1700, .95, pose="bless")
    child = person(640, 1760, .85, pose="stand", expr="happy", shirt="#ffd166", sex="m", arm_l=10, arm_r=-110, head_scale=1.3)
    fl = '<g transform="translate(700 1390)"><circle cx="0" cy="0" r="26" fill="#ff4d6d"/><circle cx="0" cy="0" r="10" fill="#ffd166"/><path d="M0 26 L0 80" stroke="#52b788" stroke-width="6"/></g>'
    leaf = '<ellipse cx="480" cy="1400" rx="40" ry="18" fill="#52b788" transform="rotate(-30 480 1400)"/>'
    return [L("bg", bg), L("walls", walls), L("arch", arch), L("floor", floor), L("tp", tp, pivot=(830, 1400), sway=(1, 4, 0)), *k_layers(K, (380, 1700)),
            *person_layers(child, "happy"), L("fl", fl, pivot=(700, 1390), bob=(6, 1.6, 0)), L("leaf", leaf, pop=1.0),
            PROC("sparks", type="sparks", n=24, color=(255, 230, 170), region=(150, 700, 950, 1600))]


def message_heart_sent():
    bg = bg_rect("mhs", [(0, "#ffafcc"), (1, "#ffc8dd")])
    hand = '<path d="M330 1920 L360 1500 Q370 1440 430 1440 L650 1440 Q710 1440 720 1500 L760 1920 Z" fill="#c68a5e"/>'
    ph = ('<rect x="300" y="300" width="480" height="1220" rx="60" fill="#212529"/><rect x="322" y="360" width="436" height="1100" rx="36" fill="#f8f9fa"/>'
          '<rect x="322" y="360" width="436" height="120" rx="36" fill="#e9ecef"/>' + text(540, 440, "Amma ❤", 44, "#212529", 800))
    msg1 = chat_bubble(380, 900, 360, "#4361ee", "Thinking of you 🙂", 32, "#fff", True)
    msg2 = chat_bubble(360, 1120, 300, "#e9ecef", "Made my day ❤️", 32, "#212529")
    hearts = heart(680, 760, 1.0) + heart(460, 700, .7, "#ff8fab") + heart(600, 640, .5)
    seen = text(740, 1024, "Delivered ✓✓", 26, "#4361ee", 700, "end")
    return [L("bg", bg), L("ph", ph), L("msg1", msg1, slide=(.2, 60, 0)), L("seen", seen, alpha=(.6, 2)), L("msg2", msg2, pop=1.2), L("hearts", hearts, pop=1.4, drift=(0, -20)), L("hand", hand)]


def dandelion_for_grandma():
    sky = bg_rect("dfg", [(0, "#d8f3dc"), (1, "#b7e4c7")])
    porch = '<rect x="560" y="700" width="520" height="860" fill="#ffe8d6"/><path d="M520 720 L1080 520 L1080 720 Z" fill="#cb997e"/><rect x="620" y="900" width="200" height="300" fill="#ddbea9"/>'
    grass = '<path d="M-50 1920 L-50 1500 Q540 1460 1130 1520 L1130 1920 Z" fill="#74c69d"/>'
    flowers = "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#ffd166"/>' for x, y in [(100, 1620), (200, 1700), (160, 1820), (960, 1700), (880, 1800)])
    chair = '<rect x="700" y="1400" width="260" height="30" rx="10" fill="#9c6644"/><rect x="700" y="1200" width="30" height="400" fill="#9c6644"/><rect x="930" y="1430" width="30" height="170" fill="#9c6644"/>'
    G = person(780, 1640, .95, pose="sit", expr="happy", shirt="#b5838d", sex="f", hair="#e9ecef", arm_l=-60, arm_r=-40, flip=True)
    kid = person(360, 1800, .8, pose="stand", expr="happy", shirt="#ff8fab", sex="f", arm_l=10, arm_r=-100, head_scale=1.3)
    dl = dandelion(490, 1420, 1.0)
    seeds = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>' for x, y in [(560, 1200), (620, 1120), (520, 1080), (680, 1020)])
    return [L("sky", sky), L("porch", porch), L("grass", grass), L("flowers", flowers, alpha=(.6, 2)), L("chair", chair), *person_layers(G, "happy", "g"),
            *person_layers(kid, "happy"), L("dl", dl, pivot=(490, 1420), sway=(5, 2, 0)), L("seeds", seeds, drift=(12, -18), alpha=(.3, 2))]


def mango_over_fence():
    sky = bg_rect("mof", [(0, "#90e0ef"), (1, "#caf0f8")])
    houses = '<rect x="0" y="700" width="420" height="700" fill="#ffddd2"/><path d="M-20 720 L210 500 L440 720 Z" fill="#e29578"/><rect x="660" y="740" width="420" height="660" fill="#d8e2dc"/><path d="M640 760 L870 540 L1100 760 Z" fill="#83c5be"/>'
    mt = tree(540, 1300, 880, "#2d6a4f")
    fruits = "".join(mango(x, y, .8) for x, y in [(460, 620), (620, 700), (520, 800), (680, 560)])
    fence = "".join(f'<rect x="{x}" y="1260" width="50" height="340" rx="10" fill="#f4f1de"/>' for x in range(0, 1080, 70)) + '<rect y="1330" width="1080" height="24" fill="#e9e5cd"/><rect y="1480" width="1080" height="24" fill="#e9e5cd"/>'
    ground = '<rect y="1560" width="1080" height="360" fill="#95d5b2"/>'
    A = person(280, 1800, 1.0, pose="stand", expr="happy", shirt="#e76f51", arm_l=10, arm_r=-100)
    B = person(820, 1800, 1.0, pose="stand", expr="happy", shirt="#264653", sex="f", arm_l=20, arm_r=-100, flip=True)
    basket = '<path d="M460 1220 L620 1220 L600 1300 L480 1300 Z" fill="#bc8a5f"/>' + mango(500, 1210, .7) + mango(560, 1200, .7) + mango(590, 1215, .6)
    return [L("sky", sky), L("houses", houses), L("mt", mt, pivot=(540, 1300), sway=(.6, 4, 0)), L("fruits", fruits, pivot=(540, 700), sway=(1, 3, 0)), L("ground", ground), L("fence", fence),
            *person_layers(A, "happy", "a"), *person_layers(B, "happy", "b"), L("basket", basket, bob=(6, 2, 0)), L("hearts", heart(540, 1100, .8), pop=1.2, drift=(0, -16))]


# ================================================================== reel D: BG 17.16, austerity of the mind
def treadmill_step_watch():
    bg = bg_rect("tsw", [(0, "#212529"), (1, "#343a40")])
    wn = "".join(f'<rect x="{x}" y="200" width="300" height="600" fill="#0f4c75" opacity=".6"/>' for x in (60, 390, 720)) + city_skyline(800, "#1b262c", 4)
    floor = '<rect y="1500" width="1080" height="420" fill="#495057"/>'
    tm = treadmill(540, 1620)
    F = person(480, 1560, 1.0, pose="run", expr="focused", shirt="#2ec4b6", arm_l=30, arm_r=-30)
    sw = smartwatch(840, 520, 1.2, "10,000 ✓")
    meal = '<rect x="80" y="1380" width="200" height="30" rx="10" fill="#adb5bd"/>' + plate(180, 1370, 70, "#fff") + '<circle cx="160" cy="1350" r="20" fill="#52b788"/><circle cx="200" cy="1356" r="16" fill="#e76f51"/>'
    return [L("bg", bg), L("wn", wn), L("floor", floor), L("tm", tm), *person_layers(F, "run"), L("sw", sw, pop=.3, pivot=(840, 520), pulse=(.04, 1.2, 0)), L("meal", meal)]


def group_chat_snap():
    bg = bg_rect("gcs", [(0, "#ff595e"), (1, "#8a1c1c")])
    ph = ('<rect x="240" y="180" width="600" height="1240" rx="60" fill="#212529"/><rect x="262" y="240" width="556" height="1120" rx="36" fill="#f8f9fa"/>'
          '<rect x="262" y="240" width="556" height="110" rx="36" fill="#e9ecef"/>' + text(540, 312, "Family 👨‍👩‍👧 (12)", 38, "#212529", 800))
    m1 = chat_bubble(300, 460, 380, "#e9ecef", "Who finished the milk?", 30)
    m2 = chat_bubble(380, 620, 420, "#ff595e", "NOT ME. As usual 🙄🙄", 30, "#fff", True)
    m3 = chat_bubble(300, 800, 330, "#e9ecef", "no need for that tone", 30)
    m4 = chat_bubble(380, 980, 420, "#ff595e", "whatever. I'm DONE 😤", 30, "#fff", True)
    F_hand = '<path d="M620 1920 L660 1500 Q680 1440 740 1450 L900 1480 Q950 1500 940 1560 L900 1920 Z" fill="#c68a5e"/>'
    zig = "".join(f'<path d="M{x} {y} l24 -30 l12 30 l24 -30" stroke="#ffd166" stroke-width="9" fill="none" stroke-linecap="round"/>' for x, y in [(100, 500), (880, 400), (120, 1200), (900, 1300)])
    return [L("bg", bg), L("ph", ph), L("m1", m1, pop=.1), L("m2", m2, pop=.6), L("m3", m3, pop=1.1), L("m4", m4, pop=1.6), L("zig", zig, alpha=(.2, .5)), L("hand", F_hand, bob=(4, .4, 0))]


def bus_tangled_thoughts():
    bg = bg_rect("btt", [(0, "#ffe066"), (1, "#f4d35e")])
    interior = '<rect y="0" width="1080" height="1920" fill="#e9ecef"/><rect y="200" width="1080" height="560" fill="#adb5bd"/>'
    wins = "".join(f'<rect x="{x}" y="260" width="300" height="440" rx="20" fill="#a2d2ff"/>' for x in (40, 390, 740)) + city_skyline(700, "#8ecae6", 9)
    rail = '<rect y="180" width="1080" height="20" fill="#6c757d"/>' + "".join(f'<path d="M{x} 200 L{x} 300" stroke="#6c757d" stroke-width="6"/><circle cx="{x}" cy="320" r="24" fill="none" stroke="#495057" stroke-width="8"/>' for x in (200, 540, 880))
    crowd = "".join(f'<circle cx="{x}" cy="1060" r="52" fill="{c}"/><path d="M{x-80} 1200 Q{x} 1100 {x+80} 1200 L{x+80} 1920 L{x-80} 1920 Z" fill="{s}"/>' for x, c, s in [(120, "#3d2b1f", "#6c757d"), (960, "#212529", "#8d99ae")])
    F = person(540, 1820, 1.05, pose="stand", expr="worried", shirt="#e76f51", sex="f", arm_l=10, arm_r=-170)
    cl = '<ellipse cx="540" cy="620" rx="330" ry="200" fill="#fff" opacity=".92"/><circle cx="560" cy="900" r="30" fill="#fff" opacity=".9"/><circle cx="560" cy="980" r="18" fill="#fff" opacity=".9"/>'
    tg = tangle(540, 620, 240, "#495057", 7, 18)
    words = text(360, 520, "deadline", 30, "#e63946", 800) + text(720, 560, "bills", 30, "#e63946", 800) + text(560, 760, "what did she mean?", 28, "#e63946", 800)
    return [L("interior", interior), L("wins", wins, bobx=(-20, 3, 0)), L("rail", rail, bob=(4, 1, 0)), L("crowd", crowd, bob=(4, 1.1, 0)), *person_layers(F, "nervous"),
            L("cl", cl, pop=.3), L("tg", tg, pivot=(540, 620), rotate=12), L("words", words, pop=.8, alpha=(.5, 1))]


def snow_hermitage_lamp():
    sky = bg_rect("shl", [(0, "#0d1b2a"), (.6, "#1b263b"), (1, "#415a77")])
    st = stars_field(60, 16, (0, 0, 1080, 900))
    mn = moon(820, 300, 70)
    peaks = mountain_range(1200, "#778da9", [(120, 700), (460, 560), (800, 640), (1040, 760)], "#e0e1dd")
    slope = '<path d="M-50 1920 L-50 1300 Q540 1180 1130 1320 L1130 1920 Z" fill="#e0e1dd"/><path d="M-50 1420 Q540 1300 1130 1440" stroke="#fff" stroke-width="20" fill="none" opacity=".6"/>'
    h = hut(540, 1460, 360, 300, "#8d6e63", "#5d4037", True)
    snowroof = '<path d="M340 1170 Q540 1090 740 1170 L720 1190 Q540 1120 360 1190 Z" fill="#fff"/>'
    gl = glow(540, 1380, 260, "#ffd166", .4, "shlg")
    pines = "".join(f'<path d="M{x} {y} l-50 120 l100 0 Z M{x} {y+60} l-60 130 l120 0 Z" fill="#2d6a4f"/>' for x, y in [(160, 1400), (240, 1460), (880, 1420), (960, 1480)])
    return [L("sky", sky), L("st", st, alpha=(.5, 3)), L("mn", mn, pivot=(820, 300), pulse=(.03, 5, 0)), L("peaks", peaks), L("slope", slope), L("pines", pines),
            L("gl", gl, pivot=(540, 1380), pulse=(.1, 2, 0)), L("h", h + snowroof), PROC("snow", type="dust", n=60, color=(255, 255, 255), region=(0, 0, 1080, 1920))]


def krishna_moon_courtyard():
    sky = bg_rect("kmc", [(0, "#03045e"), (.6, "#023e8a"), (1, "#0077b6")])
    st = stars_field(50, 22, (0, 0, 1080, 800))
    mn = moon(540, 420, 130)
    walls = '<rect y="1000" width="1080" height="300" fill="#48cae4" opacity=".25"/>' + pillars([90, 990], 700, 1300, "#90e0ef", "#caf0f8")
    floor = '<rect y="1300" width="1080" height="620" fill="#0096c7"/><ellipse cx="540" cy="1600" rx="420" ry="110" fill="#caf0f8" opacity=".18"/>'
    K = krishna(400, 1720, 1.0, pose="flute")
    A = arjuna(760, 1760, .82, flip=True)
    lotus_pool = '<ellipse cx="860" cy="1380" rx="180" ry="40" fill="#023e8a"/>' + lotus(820, 1380, .5) + lotus(900, 1390, .4, "#ffffff")
    notes = note_glyph(560, 1100, 1.1, "#caf0f8") + note_glyph(640, 1000, .8, "#caf0f8")
    return [L("sky", sky), L("st", st, alpha=(.5, 3)), L("mn", mn, pivot=(540, 420), pulse=(.03, 5, 0)), L("walls", walls), L("floor", floor), L("lp", lotus_pool, bob=(3, 3, 0)),
            *a_layers(A), *k_layers(K, (400, 1720)), L("notes", notes, drift=(8, -16), alpha=(.2, 2.4)), PROC("ff", type="fireflies", n=20, color=(200, 240, 255), region=(100, 900, 980, 1700))]


def rooftop_dawn_sit():
    sky = bg_rect("rds", [(0, "#ffcdb2"), (.5, "#ffb4a2"), (1, "#e5989b")])
    sun = sun_disc(780, 1000, 130, "#fff3c4", "#ffe8a3", "rdss")
    city = city_skyline(1180, "#b5838d", 12)
    roof = '<rect y="1180" width="1080" height="740" fill="#cdb4db"/><rect y="1180" width="1080" height="40" fill="#b8a1c9"/>'
    tanks = water_tank(160, 1260, "#495057") + '<path d="M900 1180 L900 900 M860 940 L940 940 M880 900 L920 900" stroke="#6d6875" stroke-width="8"/>'
    mat = '<ellipse cx="540" cy="1720" rx="280" ry="50" fill="#e76f51"/>'
    F = person(590, 1720, 1.0, pose="sit", expr="calm", shirt="#fefae0", sex="f", arm_l=-40, arm_r=-30, eyes_closed=True)
    mg = mug(300, 1740, "#6d597a")
    birds = bird(280, 620, 1.4, "#6d597a") + bird(380, 560, 1.0, "#6d597a")
    return [L("sky", sky), L("sun", sun, pivot=(780, 1000), pulse=(.03, 4, 0), slide=(0, 0, 30)), L("city", city), L("roof", roof), L("tanks", tanks), L("birds", birds, drift=(16, -4)),
            L("mat", mat), L("ledge", '<rect x="330" y="1505" width="300" height="215" rx="12" fill="#b8a1c9"/><rect x="330" y="1495" width="300" height="24" rx="10" fill="#e5989b"/>'), *person_layers(F, "idle"), L("mg", mg), PROC("br", type="breath", center=(560, 1240))]


def sofa_gentle_talk():
    bg = room("#f1faee", "#e9f5db", "#cdb4db", 1300)
    lamp = '<path d="M900 1300 L900 800" stroke="#6c757d" stroke-width="10"/><path d="M820 800 L980 800 L940 700 L860 700 Z" fill="#ffd166"/>'
    lg = glow(900, 760, 260, "#ffd166", .35, "sgtl")
    pic = photo(300, 480, 280, 200, '<circle cx="0" cy="0" r="40" fill="#ffd166"/>', -3)
    so = sofa(540, 1640, "#a3b18a", 1.2)
    A = person(380, 1700, .95, pose="couch", expr="calm", shirt="#588157", arm_l=-60, arm_r=-90)
    B = person(720, 1700, .95, pose="couch", expr="neutral", shirt="#e5989b", sex="f", arm_l=-60, arm_r=-80, flip=True)
    b1 = bubble(320, 900, 380, 120, ["I hear you."], "#588157", "#588157", 42)
    hrt = heart(560, 1040, 1.0, "#ff8fab")
    return [L("bg", bg), L("pic", pic), L("lg", lg, pivot=(900, 760), pulse=(.05, 3, 0)), L("lamp", lamp), L("so", so), *person_layers(A, "idle", "a"), *person_layers(B, "idle", "b"),
            L("b1", b1, pop=.5, bob=(5, 2.4, 0)), L("hrt", hrt, pop=1.4, pivot=(560, 1040), pulse=(.08, 1.2, 0))]


def foggy_window_wipe():
    bg = bg_rect("fww", [(0, "#ced4da"), (1, "#adb5bd")])
    wall = '<rect y="0" width="1080" height="1920" fill="#dee2e6"/>'
    view = ('<rect x="160" y="300" width="760" height="900" fill="#8ecae6"/>' + mountain_range(1200, "#52b788", [(300, 900), (640, 860), (900, 940)])
            + sun_disc(720, 520, 80, "#fff3c4", "#ffe8a3", "fwws") + cloud(360, 480, .6))
    fog = '<rect x="160" y="300" width="760" height="900" fill="#f8f9fa" opacity=".82"/>'
    clear = ('<defs><clipPath id="fwwc"><circle cx="560" cy="720" r="300"/></clipPath></defs>'
             f'<g clip-path="url(#fwwc)"><rect x="160" y="300" width="760" height="900" fill="#8ecae6"/>{mountain_range(1200, "#52b788", [(300, 900), (640, 860), (900, 940)])}'
             f'{sun_disc(720, 520, 80, "#fff3c4", "#ffe8a3", "fwws2")}{cloud(360, 480, .6)}</g>')
    frame = '<rect x="140" y="280" width="800" height="940" fill="none" stroke="#fff" stroke-width="40"/><rect x="530" y="300" width="20" height="900" fill="#fff"/><rect x="100" y="1210" width="880" height="40" rx="8" fill="#f8f9fa"/>'
    F = person(300, 1820, 1.0, pose="stand", expr="happy", shirt="#4361ee", arm_l=10, arm_r=-150)
    cloth = '<ellipse cx="420" cy="1060" rx="50" ry="36" fill="#ffd166"/>'
    return [L("wall", wall), L("view", view), L("fog", fog, alpha=(.75, 4)), L("clear", clear, wipe=(.4, 1.6)), L("frame", frame), *person_layers(F, "happy"),
            L("cloth", cloth, pivot=(560, 720), sway=(14, 1.2, 0)), PROC("sparks", type="sparks", n=16, color=(255, 255, 240), region=(300, 420, 820, 1000))]


NEW = {
    "shloka_monsoon": {"vb": FULL, "layers": panel("#2f4858", "#0b141a", "#9be7ff"), "cam": PANEL_CAM},
    "takeaway_monsoon": {"vb": FULL, "layers": panel("#294050", "#091116", "#e0f7ff"), "cam": PANEL_CAM},
    "shloka_inkwell": {"vb": FULL, "layers": panel("#1e2a78", "#070a24", "#ffe08a"), "cam": PANEL_CAM},
    "takeaway_inkwell": {"vb": FULL, "layers": panel("#1a246a", "#05081d", "#fff2c2"), "cam": PANEL_CAM},
    "shloka_hibiscus": {"vb": FULL, "layers": panel("#9d174d", "#2a0616", "#fde2f3"), "cam": PANEL_CAM},
    "takeaway_hibiscus": {"vb": FULL, "layers": panel("#8a1444", "#220512", "#fff0f8"), "cam": PANEL_CAM},
    "shloka_pearl": {"vb": FULL, "layers": panel("#6b6478", "#1a1720", "#f3eefc"), "cam": PANEL_CAM},
    "takeaway_pearl": {"vb": FULL, "layers": panel("#5e5869", "#15121a", "#fffaf0"), "cam": PANEL_CAM},
}
_Z = [((1.03, 1.10), ((0, 20), (0, -10))), ((1.04, 1.12), ((0, -10), (0, 10))), ((1.03, 1.10), ((-20, 0), (20, 0))), ((1.12, 1.03), ((0, -20), (0, 0))),
      ((1.03, 1.10), ((0, 10), (0, -20))), ((1.04, 1.10), ((0, 20), (0, -20))), ((1.03, 1.08), ((0, 0), (0, -20))), ((1.04, 1.12), ((0, 20), (0, -10)))]
_SCENES = ["study_phone_buzz", "midnight_video_stack", "goal_balloon_drift", "ghat_sailboat_gale", "krishna_shore_boat", "phone_drawer_close", "one_task_hourglass", "rowing_calm_lake",
           "dusty_grad_cap", "new_system_popup", "guitar_corner_doubt", "palm_leaf_library", "krishna_rock_dawn", "podcast_morning_walk", "hand_raised_workshop", "seedling_windowsill",
           "gift_price_tags", "call_mom_hesitate", "bouquet_feed_compare", "roadside_shrine_offering", "krishna_tulsi_courtyard", "message_heart_sent", "dandelion_for_grandma", "mango_over_fence",
           "treadmill_step_watch", "group_chat_snap", "bus_tangled_thoughts", "snow_hermitage_lamp", "krishna_moon_courtyard", "rooftop_dawn_sit", "sofa_gentle_talk", "foggy_window_wipe"]
for _i, _n in enumerate(_SCENES):
    assert _n not in V15, f"scene name {_n} already used"
    _z, _p = _Z[_i % 8]
    NEW[_n] = {"vb": FULL, "layers": globals()[_n](), "cam": cam(_z, _p)}
import os as _os
SHOTS = {**V15, **NEW} if _os.environ.get("ART_ALL") else dict(NEW)
ALL = {**V15, **NEW}
