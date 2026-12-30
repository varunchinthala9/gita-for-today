"""v15 scene library: everything in art_v14 plus 32 new scenes (6 everyday + 1 sacred + 1 Krishna per reel) and 4 new
panel colour themes (pomegranate, sage, turquoise, bronze), for BG 3.37 (desire and anger, the enemy within),
6.16 (yoga is not for extremes of eating or sleeping), 2.55 (content in the Self) and
18.63 (reflect fully, then do as you wish)."""
import math
import random
from kit import person, krishna, arjuna, shade
from art_flat import W, H, chariot
from art_layers import L, PROC
from art_v4 import FULL, bg_rect, person_layers, glow, text, room, panel
from art_v6 import phone, bubble, sticky, heart, tick, flame, tree, sun_disc, diya
from art_v7 import k_layers, a_layers, cloud, bird, mug, plant, desk, laptop, cam, PANEL_CAM, mountain_range, bed
from art_v8 import window, table, clock_face, star_dots, lotus
from art_v9 import monitor, book_open
from art_v10 import stars_field, stone, banyan
from art_v11 import palm_leaf_book
from art_v12 import waves, plate, photo, sofa, flower_pot, conch
from art_v13 import city_skyline, notebook
from art_v14 import ALL as V14, pendant_lamp, pillars, hut


# ================================================================== helpers
def thermometer(x, y, level, col="#e63946"):
    """Big thermometer, bulb at (x, y); level 0..1."""
    h = 520
    return (f'<rect x="{x-38}" y="{y-h}" width="76" height="{h}" rx="38" fill="#fff" stroke="#495057" stroke-width="8"/>'
            f'<rect x="{x-18}" y="{y-h*level:.0f}" width="36" height="{h*level:.0f}" rx="18" fill="{col}"/>'
            f'<circle cx="{x}" cy="{y+30}" r="64" fill="{col}" stroke="#495057" stroke-width="8"/>'
            + "".join(f'<line x1="{x+40}" y1="{y-60-i*80}" x2="{x+70}" y2="{y-60-i*80}" stroke="#495057" stroke-width="6"/>' for i in range(6)))


def fridge(x, y, open_=True):
    body = f'<rect x="{x-170}" y="{y-780}" width="340" height="780" rx="24" fill="#dee2e6"/><rect x="{x-150}" y="{y-760}" width="300" height="740" rx="14" fill="#fff8e1"/>'
    shelves = "".join(f'<rect x="{x-150}" y="{y-560+i*180}" width="300" height="12" fill="#ced4da"/>' for i in range(3))
    food = (f'<rect x="{x-120}" y="{y-640}" width="70" height="80" rx="8" fill="#e76f51"/><rect x="{x-30}" y="{y-620}" width="60" height="60" rx="30" fill="#90be6d"/>'
            f'<rect x="{x+50}" y="{y-660}" width="60" height="100" rx="10" fill="#4cc9f0"/><rect x="{x-110}" y="{y-450}" width="220" height="70" rx="10" fill="#f4a261"/>'
            f'<rect x="{x-100}" y="{y-270}" width="80" height="90" rx="8" fill="#ffd166"/>')
    door = f'<path d="M{x+170} {y-780} L{x+300} {y-740} L{x+300} {y-40} L{x+170} {y} Z" fill="#ced4da"/><rect x="{x+190}" y="{y-500}" width="16" height="140" rx="8" fill="#adb5bd"/>'
    return body + shelves + food + (door if open_ else "")


def box_choc(x, y, s=1.0, empty=6):
    cells = "".join(f'<circle cx="{-90+c*60}" cy="{-30+r*60}" r="22" fill="{"#6f4518" if r*4+c >= empty else "#e9d8c4"}"/>' for r in range(2) for c in range(4))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-130" y="-70" width="260" height="140" rx="16" fill="#9d0208"/>'
            f'<rect x="-120" y="-60" width="240" height="120" rx="12" fill="#f8edeb"/>{cells}</g>')


def door(x, y, w, h, col="#7f5539", open_=0.0, light="#fff3b0"):
    """Door in a wall, bottom at y. open_ 0..1 shows light inside."""
    inner = f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" fill="{light}"/>'
    leaf_w = w * (1 - open_ * .75)
    return (inner + f'<rect x="{x-w/2-16}" y="{y-h-16}" width="{w+32}" height="{h+16}" fill="none" stroke="{shade(col, .7)}" stroke-width="16"/>'
            f'<rect x="{x-w/2}" y="{y-h}" width="{leaf_w:.0f}" height="{h}" fill="{col}"/><circle cx="{x-w/2+leaf_w-30:.0f}" cy="{y-h/2}" r="12" fill="#ffd166"/>')


def battery(x, y, level, s=1.0):
    col = "#e63946" if level < .3 else ("#ffd166" if level < .6 else "#52b788")
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-80" width="300" height="160" rx="24" fill="#fff" stroke="#343a40" stroke-width="12"/>'
            f'<rect x="150" y="-34" width="30" height="68" rx="8" fill="#343a40"/><rect x="-134" y="-64" width="{268*level:.0f}" height="128" rx="14" fill="{col}"/></g>')


def coffee_cup(x, y, s=1.0, col="#fff"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -90 L40 -90 L32 0 L-32 0 Z" fill="{col}"/><rect x="-44" y="-100" width="88" height="16" rx="6" fill="#6b4226"/>'
            f'<rect x="-40" y="-60" width="80" height="26" fill="#bc6c25"/></g>')


def kite(x, y, s=1.0, col="#e63946", col2="#ffd166"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -110 L80 0 L0 130 L-80 0 Z" fill="{col}"/><path d="M0 -110 L80 0 L0 0 Z" fill="{col2}"/>'
            '<path d="M0 -110 L0 130 M-80 0 L80 0" stroke="#fff" stroke-width="4"/>'
            '<path d="M0 130 q20 40 0 80 q-20 40 0 80" stroke="#fff" stroke-width="4" fill="none"/>'
            + "".join(f'<path d="M{-14 if i % 2 else 2} {170+i*40} l12 -10 l0 20 Z" fill="{col2 if i % 2 else col}"/>' for i in range(3)) + '</g>')


def ladder(x, y_bot, y_top, w=180, col="#bc6c25"):
    rungs = "".join(f'<rect x="{x-w/2}" y="{y}" width="{w}" height="14" rx="6" fill="{col}"/>' for y in range(int(y_top) + 40, int(y_bot), 110))
    return (f'<rect x="{x-w/2-14}" y="{y_top}" width="20" height="{y_bot-y_top}" rx="8" fill="{shade(col, .8)}"/>'
            f'<rect x="{x+w/2-6}" y="{y_top}" width="20" height="{y_bot-y_top}" rx="8" fill="{shade(col, .8)}"/>' + rungs)


def post_card(x, y, rot, inner, w=260, h=300, likes="♥ 2.4k"):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="20" fill="#fff"/>'
            f'<rect x="{-w/2+16}" y="{-h/2+16}" width="{w-32}" height="{h-90}" rx="12" fill="#caf0f8"/>{inner}'
            + text(-w / 2 + 24, h / 2 - 26, likes, 30, "#e63946", 800, "start") + '</g>')


def megaphone(x, y, s=1.0, col="#e63946"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -40 L180 -120 L180 120 L0 40 Z" fill="{col}"/><rect x="-60" y="-46" width="70" height="92" rx="14" fill="{shade(col, .7)}"/>'
            f'<ellipse cx="180" cy="0" rx="30" ry="120" fill="{shade(col, 1.25)}"/><rect x="-30" y="40" width="30" height="80" rx="10" fill="#343a40"/></g>')


def sound_arcs(x, y, col="#e63946", n=3):
    return "".join(f'<path d="M{x+i*50} {y-60-i*30} Q{x+40+i*60} {y} {x+i*50} {y+60+i*30}" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round"/>' for i in range(n))


def embroidery_hoop(x, y, r=110):
    flowers = "".join(f'<circle cx="{x+dx}" cy="{y+dy}" r="16" fill="{c}"/><circle cx="{x+dx}" cy="{y+dy}" r="6" fill="#ffd166"/>' for dx, dy, c in [(-40, -20, "#ff8fab"), (30, 10, "#ffafcc"), (-10, 40, "#e5989b")])
    leaves = f'<path d="M{x-60} {y+40} Q{x} {y} {x+60} {y-40}" stroke="#52b788" stroke-width="7" fill="none"/>'
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fefae0"/>{leaves}{flowers}<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#bc8a5f" stroke-width="18"/>'
            f'<rect x="{x-14}" y="{y-r-34}" width="28" height="30" rx="6" fill="#9c6644"/>')


def yarn_basket(x, y):
    return (f'<path d="M{x-110} {y-90} L{x+110} {y-90} L{x+90} {y} L{x-90} {y} Z" fill="#d4a373"/>'
            f'<circle cx="{x-50}" cy="{y-100}" r="40" fill="#e76f51"/><circle cx="{x+20}" cy="{y-110}" r="44" fill="#2a9d8f"/><circle cx="{x+70}" cy="{y-96}" r="32" fill="#ffd166"/>'
            f'<rect x="{x-110}" y="{y-96}" width="220" height="18" rx="8" fill="#bc8a5f"/>')


def fire_pit(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 0 L-120 -70 L120 -70 L160 0 Z" fill="#6c584c"/>'
            '<rect x="-170" y="-10" width="340" height="30" rx="8" fill="#463f3a"/></g>')


def fire_flames(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -70 Q-120 -200 -40 -280 Q-50 -200 0 -170 Q-10 -300 60 -360 Q60 -240 110 -200 Q130 -130 110 -70 Z" fill="#f77f00"/>'
            '<path d="M-70 -70 Q-70 -170 -10 -210 Q-10 -150 30 -140 Q30 -220 70 -250 Q90 -150 80 -70 Z" fill="#ffd166"/>'
            '<path d="M-30 -70 Q-30 -120 10 -150 Q30 -110 40 -70 Z" fill="#fff3c4"/></g>')


def smoke_puffs(x, y, n=5, col="#adb5bd", seed=3):
    r = random.Random(seed)
    return "".join(f'<circle cx="{x+r.randint(-120, 120)}" cy="{y-i*80}" r="{r.randint(50, 90)}" fill="{col}" opacity=".55"/>' for i in range(n))


def deer(x, y, s=1.0, flip=False, col="#bc6c25"):
    sx = -s if flip else s
    return (f'<g transform="translate({x} {y}) scale({sx} {s})"><ellipse cx="0" cy="-150" rx="110" ry="54" fill="{col}"/>'
            + "".join(f'<rect x="{lx}" y="-120" width="16" height="120" rx="6" fill="{shade(col, .8)}"/>' for lx in (-80, -50, 50, 80))
            + f'<path d="M80 -180 L130 -280 L160 -270 L120 -170 Z" fill="{col}"/><ellipse cx="160" cy="-290" rx="40" ry="26" fill="{col}"/>'
            f'<circle cx="170" cy="-296" r="5" fill="#212529"/><path d="M140 -310 L120 -370 M120 -350 L100 -370 M150 -312 L160 -372 M158 -350 L180 -366" stroke="#6b4226" stroke-width="6" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="9" fill="#fefae0"/>' for dx, dy in [(-40, -170), (0, -180), (30, -160), (-10, -150)]) + '</g>')


def bench(x, y, w=360, col="#7f5539"):
    return (f'<rect x="{x-w/2}" y="{y-80}" width="{w}" height="22" rx="8" fill="{col}"/><rect x="{x-w/2}" y="{y-150}" width="{w}" height="18" rx="8" fill="{col}"/>'
            f'<rect x="{x-w/2+20}" y="{y-58}" width="14" height="58" fill="{shade(col, .6)}"/><rect x="{x+w/2-34}" y="{y-58}" width="14" height="58" fill="{shade(col, .6)}"/>')


def cow_simple(x, y, s=1.0, flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x} {y}) scale({sx} {s})"><ellipse cx="0" cy="-130" rx="130" ry="64" fill="#f8f9fa"/>'
            '<ellipse cx="-30" cy="-140" rx="40" ry="26" fill="#495057"/><ellipse cx="60" cy="-110" rx="30" ry="20" fill="#495057"/>'
            + "".join(f'<rect x="{lx}" y="-90" width="22" height="90" rx="8" fill="#e9ecef"/>' for lx in (-100, -60, 50, 90))
            + '<ellipse cx="160" cy="-150" rx="50" ry="40" fill="#f8f9fa"/><ellipse cx="190" cy="-130" rx="26" ry="20" fill="#ffc8dd"/>'
            '<path d="M140 -186 Q130 -220 110 -224 M180 -186 Q196 -220 214 -222" stroke="#dda15e" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<circle cx="164" cy="-158" r="6" fill="#212529"/><path d="M-130 -140 Q-170 -100 -160 -60" stroke="#e9ecef" stroke-width="8" fill="none"/></g>')


def sage(x, y, s=1.0):
    """Seated rishi in meditation (cross-legged), origin on the ground."""
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-40" rx="150" ry="50" fill="#f4a261"/>'
            '<path d="M-80 -60 Q-90 -230 0 -250 Q90 -230 80 -60 Z" fill="#f4a261"/><path d="M-80 -200 Q0 -150 80 -200 L80 -150 Q0 -110 -80 -150 Z" fill="#e76f51" opacity=".6"/>'
            '<circle cx="0" cy="-300" r="56" fill="#c68a5e"/><path d="M-50 -280 Q0 -170 50 -280 Q40 -220 0 -200 Q-40 -220 -50 -280 Z" fill="#f8f9fa"/>'
            '<circle cx="0" cy="-360" r="34" fill="#f8f9fa"/><path d="M-26 -308 q8 6 16 0 M10 -308 q8 6 16 0" stroke="#2a1a10" stroke-width="4" fill="none"/>'
            '<path d="M-14 -340 L14 -340" stroke="#e63946" stroke-width="5"/>'
            '<path d="M-70 -110 Q-30 -70 0 -80 Q30 -70 70 -110" stroke="#c68a5e" stroke-width="26" fill="none" stroke-linecap="round"/></g>')


def butterfly(x, y, col="#ff8fab"):
    return (f'<g transform="translate({x} {y})"><ellipse cx="-16" cy="-8" rx="18" ry="24" fill="{col}"/><ellipse cx="16" cy="-8" rx="18" ry="24" fill="{col}"/>'
            f'<ellipse cx="-12" cy="16" rx="12" ry="14" fill="{shade(col, .8)}"/><ellipse cx="12" cy="16" rx="12" ry="14" fill="{shade(col, .8)}"/><rect x="-3" y="-20" width="6" height="44" rx="3" fill="#343a40"/></g>')


def scales(x, y, tilt=0, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-10" y="-300" width="20" height="300" fill="#b8861f"/><rect x="-80" y="-10" width="160" height="20" rx="8" fill="#9c6644"/>'
            f'<g transform="rotate({tilt} 0 -300)"><rect x="-220" y="-306" width="440" height="14" rx="6" fill="#d4a017"/>'
            '<path d="M-200 -300 L-260 -170 M-200 -300 L-140 -170 M200 -300 L140 -170 M200 -300 L260 -170" stroke="#d4a017" stroke-width="4"/>'
            '<path d="M-270 -170 Q-200 -120 -130 -170 Z M130 -170 Q200 -120 270 -170 Z" fill="#d4a017"/></g></g>')


def option_card(x, y, title, pros, col):
    body = f'<rect x="{x-200}" y="{y}" width="400" height="560" rx="22" fill="#fff"/><rect x="{x-200}" y="{y}" width="400" height="90" rx="22" fill="{col}"/>'
    body += text(x, y + 62, title, 46, "#fff", 900)
    for i, (sign, t) in enumerate(pros):
        c = "#2a9d8f" if sign == "+" else "#e63946"
        body += text(x - 160, y + 170 + i * 90, sign, 54, c, 900, "start") + text(x - 110, y + 166 + i * 90, t, 34, "#343a40", 700, "start")
    return body


# ================================================================== reel A: BG 3.37, desire and anger
def kitchen_shout_spill():
    bg = room("#ffd6a5", "#fdbb84", "#9c6644", 1360)
    cab = "".join(f'<rect x="{x}" y="200" width="230" height="330" rx="12" fill="#e9c46a"/><circle cx="{x+200}" cy="370" r="10" fill="#9c6644"/>' for x in (60, 310, 560, 810))
    counter = '<rect x="0" y="1060" width="1080" height="40" fill="#6b4226"/><rect x="0" y="1100" width="1080" height="260" fill="#bc8a5f"/>'
    cup_spill = ('<g transform="translate(560 1060)"><path d="M-40 -100 L40 -100 L32 0 L-32 0 Z" fill="#fff" transform="rotate(80 0 0)"/></g>'
                 '<path d="M600 1062 Q700 1050 780 1066 Q720 1080 610 1072 Z" fill="#fefae0"/>')
    a = person(300, 1760, 1.0, pose="stand", expr="angry", shirt="#d62828", arm_l=40, arm_r=-120)
    b = person(800, 1780, 1.0, pose="stand", expr="surprised", shirt="#457b9d", sex="f", arm_l=20, arm_r=-30, flip=True)
    shout = bubble(250, 360, 380, 150, ["WHY ALWAYS", "ME?!"], "#d62828", "#d62828", 50)
    zig = "".join(f'<path d="M{x} {y} l20 -30 l10 30 l20 -30" stroke="#d62828" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, y in [(120, 640), (470, 600), (180, 760)])
    heat = glow(300, 1250, 320, "#ff4d00", .35, "kssh")
    return [L("bg", bg), L("cab", cab), L("counter", counter), L("spill", cup_spill), L("heat", heat, pivot=(300, 1250), pulse=(.15, .8, 0)),
            *person_layers(b, "nervous", "b"), *person_layers(a, "angry", "a"), L("shout", shout, pop=.4, pivot=(440, 440), bob=(6, .5, 0)),
            L("zig", zig, alpha=(.2, .4), pop=.7)]


def fridge_midnight_glow():
    bg = bg_rect("fmg", [(0, "#0b090a"), (1, "#161a1d")])
    floor = '<rect y="1500" width="1080" height="420" fill="#1b1b1e"/><path d="M560 1500 L1080 1920 L240 1920 Z" fill="#fff3b0" opacity=".12"/>'
    clock = text(200, 300, "1:12 AM", 70, "#e63946", 900)
    fr = fridge(560, 1500)
    gl = glow(560, 1100, 520, "#fff3b0", .35, "fmgl")
    F = person(320, 1800, 1.0, pose="stand", expr="worried", shirt="#6d597a", arm_l=10, arm_r=-70, head_tilt=10)
    box = box_choc(520, 1250, .9, empty=8)
    crumbs = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#6f4518"/>' for x, y in [(430, 1830), (470, 1850), (520, 1820), (380, 1860)])
    thought = bubble(140, 520, 300, 110, ["just one…"], "#adb5bd", "#adb5bd", 44, fill="#212529")
    return [L("bg", bg), L("clock", clock, alpha=(.5, 1.0)), L("floor", floor), L("gl", gl, pivot=(560, 1100), pulse=(.05, 3, 0)), L("fr", fr),
            *person_layers(F, "idle"), L("box", box, pivot=(520, 1250), bob=(4, 2, 0)), L("crumbs", crumbs, pop=1.5), L("thought", thought, pop=.5, bob=(6, 2.4, 0))]


def stairs_after_slam():
    bg = bg_rect("sas", [(0, "#4a4e69"), (1, "#22223b")])
    wall = '<rect x="0" y="0" width="1080" height="1300" fill="#4a4e69"/>'
    d = door(720, 1300, 300, 620, "#6b4226", 0, "#22223b")
    steps = "".join(f'<rect x="{-40+i*0}" y="{1300+i*110}" width="1160" height="110" fill="{shade("#9a8c98", 1-i*.08)}"/>' for i in range(6))
    F = person(380, 1600, .95, pose="sit", expr="sad", shirt="#d62828", arm_l=-50, arm_r=-30, head_tilt=20)
    wham = text(780, 600, "SLAM", 90, "#ffd166", 900)
    lines = "".join(f'<path d="M{560+i*20} {700+i*60} l-60 0" stroke="#ffd166" stroke-width="7" stroke-linecap="round"/>' for i in range(4))
    q = text(280, 700, "why did I…?", 64, "#f2e9e4", 800, family="Georgia, serif")
    rainw = window(80, 240, 300, 340, "#22223b", "#9a8c98", "")
    return [L("bg", bg), L("wall", wall), L("win", rainw), PROC("rain", type="rain", n=40, color=(200, 210, 240), region=(80, 240, 380, 580)),
            L("door", d), L("wham", wham + lines, pop=.1, alpha=(.0, 1.2)), L("steps", steps), *person_layers(F, "idle"), L("q", q, wipe=(1.2, .8))]


def temple_fire_veil():
    sky = bg_rect("tfv", [(0, "#370617"), (.6, "#9d0208"), (1, "#e85d04")])
    temple = ('<g fill="#2b0a0a"><rect x="300" y="460" width="480" height="560"/><path d="M330 460 Q540 60 750 460 Z"/>'
              '<rect x="536" y="80" width="8" height="80"/></g><path d="M544 80 l60 18 l-60 18 Z" fill="#f48c06"/>')
    ground = '<rect y="1240" width="1080" height="680" fill="#3d0c02"/>' + pillars([150, 930], 900, 1240, "#6a040f", "#9d0208")
    pit = fire_pit(540, 1400, 1.2)
    fl = fire_flames(540, 1400, 1.2)
    smoke = smoke_puffs(540, 1000, 6, "#6c757d", 7)
    lab = text(540, 1740, "like smoke over fire", 46, "#ffd6a5", 800, family="Georgia, serif")
    return [L("sky", sky), L("temple", temple), L("ground", ground), L("smoke", smoke, drift=(0, -30), alpha=(.4, 3)), L("pit", pit),
            L("fl", fl, pivot=(540, 1400), pulse=(.06, .7, 0), sway=(2, 1.1, 0)), PROC("sparks", type="sparks", n=40, color=(255, 190, 90), region=(300, 700, 780, 1400)),
            L("lab", lab, wipe=(1.0, .8))]


def krishna_ember_field():
    sky = bg_rect("kef", [(0, "#1a0505"), (.5, "#6a040f"), (.8, "#dc2f02"), (1, "#f48c06")])
    sun = sun_disc(540, 1080, 220, "#ffba08", "#faa307", "kefs")
    armies = "".join(f'<rect x="{x}" y="{1120-h}" width="10" height="{h}" fill="#2b0a0a"/><path d="M{x+10} {1120-h} l30 10 l-30 10 Z" fill="#2b0a0a"/>'
                     for x, h in zip(range(20, 1080, 46), [60, 90, 70, 100, 60, 80, 110, 70, 90, 60, 100, 80, 70, 90, 60, 100, 80, 70, 90, 60, 80, 100, 70, 60]))
    ground = '<rect y="1120" width="1080" height="800" fill="#370617"/><path d="M0 1120 Q540 1080 1080 1120 L1080 1200 L0 1200 Z" fill="#6a040f"/>'
    ch = chariot(860, 1500, .5, silhouette="#1a0505")
    K = krishna(360, 1780, 1.0, pose="bless")
    A = arjuna(660, 1800, .8, flip=True)
    return [L("sky", sky), L("sun", sun, pivot=(540, 1080), pulse=(.03, 4, 0)), L("armies", armies), L("ground", ground),
            PROC("dust", type="dust", n=30, color=(255, 150, 80), region=(0, 900, 1080, 1500)), L("ch", ch), *a_layers(A), *k_layers(K, (360, 1780)),
            PROC("sparks", type="sparks", n=36, color=(255, 180, 90), region=(100, 600, 1000, 1700))]


def heat_meter_pause():
    bg = bg_rect("hmp", [(0, "#fff1e6"), (1, "#fde2e4")])
    th = thermometer(270, 1200, .82)
    F = person(700, 1820, 1.0, pose="stand", expr="focused", shirt="#2a9d8f", sex="f", arm_l=10, arm_r=-150)
    palm = '<rect x="885" y="1070" width="70" height="90" rx="26" fill="#d39a6e"/>' + "".join(f'<rect x="{888+i*17}" y="1020" width="14" height="60" rx="7" fill="#d39a6e"/>' for i in range(4))
    lab = '<rect x="570" y="300" width="420" height="140" rx="30" fill="#2a9d8f"/>' + text(780, 395, "PAUSE", 80, "#fff", 900)
    steam = "".join(f'<path d="M{230+i*40} 640 q16 -30 0 -60 q-16 -30 0 -60" stroke="#e63946" stroke-width="7" fill="none" opacity=".7"/>' for i in range(3))
    count = text(270, 1440, "3 … 2 … 1", 56, "#6d6875", 800)
    return [L("bg", bg), L("th", th), L("steam", steam, drift=(0, -40), alpha=(.2, 1.2)), *person_layers(F, "idle"), 
            L("lab", lab, pop=.6, pivot=(780, 370), pulse=(.04, 1.6, 0)), L("count", count, wipe=(1.4, 1.2))]


def balcony_water_breath():
    sky = bg_rect("bwb", [(0, "#a2d2ff"), (.7, "#cdb4db"), (1, "#ffc8dd")])
    city = city_skyline(1150, "#8e9aaf", 71)
    rail = ('<rect y="1300" width="1080" height="620" fill="#6d6875"/><rect y="1180" width="1080" height="20" fill="#b5838d"/>'
            + "".join(f'<rect x="{x}" y="1200" width="14" height="100" fill="#b5838d"/>' for x in range(20, 1080, 70)))
    plants = flower_pot(130, 1300, 1.1) + flower_pot(960, 1300, .9)
    F = person(520, 1760, 1.0, pose="stand", expr="calm", shirt="#ffafcc", sex="f", arm_l=10, arm_r=-100)
    glass = '<g transform="translate(60 120)"><path d="M680 1090 L740 1090 L732 1190 L688 1190 Z" fill="#caf0f8" opacity=".85" stroke="#90e0ef" stroke-width="4"/><rect x="690" y="1130" width="40" height="56" fill="#90e0ef" opacity=".7"/></g>'
    breath = glow(500, 1000, 160, "#ffffff", .5, "bwbg")
    return [L("sky", sky), L("cl", cloud(260, 380, 1.0) + cloud(820, 300, .7), drift=(10, 0)), L("city", city), L("rail", rail), L("plants", plants),
            *person_layers(F, "idle"), L("glass", glass, pivot=(770, 1260), bob=(4, 3, 0)), PROC("breath", type="breath", center=(520, 1000))]


def journal_name_want():
    bg = room("#e9edc9", "#ccd5ae", "#a98467", 1340)
    d = desk(1240, "#7f5539", "#a98467")
    nb = notebook(250, 640, 580, 600, -3)
    lines = (text(340, 760, "I got angry because", 36, "#495057", 700, "start", "Georgia, serif")
             + text(340, 830, "I wanted to be heard.", 40, "#2a9d8f", 800, "start", "Georgia, serif"))
    underline = '<path d="M340 850 Q520 860 760 845" stroke="#e76f51" stroke-width="6" fill="none" stroke-linecap="round"/>'
    pen = '<g transform="rotate(-35 820 1020)"><rect x="800" y="860" width="30" height="220" rx="10" fill="#264653"/><path d="M800 1080 L815 1120 L830 1080 Z" fill="#e9c46a"/></g>'
    lamp = '<path d="M940 1240 L940 700 L800 600" stroke="#343a40" stroke-width="14" fill="none"/><path d="M720 560 L880 560 L840 640 L760 640 Z" fill="#343a40"/>' + glow(800, 760, 300, "#fff3b0", .35, "jnwl")
    m = mug(160, 1240, "#e76f51")
    return [L("bg", bg), L("lamp", lamp), L("d", d), L("nb", nb), L("l1", text(340, 760, "I got angry because", 36, "#495057", 700, "start", "Georgia, serif"), wipe=(.3, .9)),
            L("l2", text(340, 830, "I wanted to be heard.", 40, "#2a9d8f", 800, "start", "Georgia, serif"), wipe=(1.3, .9)), L("ul", underline, wipe=(2.3, .6)),
            L("pen", pen, pivot=(815, 1100), sway=(3, .5, 0)), L("m", m), PROC("steam", type="dust", n=8, color=(255, 255, 255), region=(120, 1080, 200, 1200))]


# ================================================================== reel B: BG 6.16, balance
def all_nighter_cups():
    bg = bg_rect("anc", [(0, "#03045e"), (1, "#023e8a")])
    win = window(620, 160, 360, 420, "#000814", "#0077b6", star_dots([(700, 260, 3), (900, 330, 2), (760, 460, 2)]) + '<circle cx="880" cy="270" r="40" fill="#fff8e1"/>')
    d = desk(1420, "#264653", "#2a9d8f")
    lap = laptop(330, 1420, "#caf0f8", 1.0)
    cups = coffee_cup(560, 1420, .9) + coffee_cup(650, 1420, .9) + coffee_cup(605, 1330, .8) + coffee_cup(960, 1420, .9)
    F = person(800, 1720, 1.0, pose="sit", expr="worried", shirt="#ffb703", arm_l=-70, arm_r=-70, head_tilt=8)
    clock = text(220, 360, "4:03 AM", 76, "#ffb703", 900)
    zz = text(760, 760, "deadline 9 AM", 40, "#ff6b6b", 900)
    return [L("bg", bg), L("win", win), L("clock", clock, alpha=(.6, 1.0)), *person_layers(F, "typing"), L("d", d), L("lap", lap), L("glow", glow(330, 1270, 300, "#caf0f8", .35, "ancg"), pivot=(330, 1270), pulse=(.08, 1.4, 0)),
            L("cups", cups), L("zz", zz, pop=.8, bob=(5, 1.6, 0))]


def lunch_skipped_clock():
    bg = room("#edf6f9", "#d8e2dc", "#83c5be", 1360)
    wc = clock_face(830, 360, 150, 0, 60)
    lab = text(830, 580, "lunch?", 44, "#e29578", 800)
    d = desk(1420, "#006d77", "#83c5be")
    mon = monitor(80, 940, 480, 360, "#fff", "".join(f'<rect x="{120}" y="{980+i*50}" width="{380-i*40}" height="20" rx="8" fill="#adb5bd"/>' for i in range(5)))
    box = '<rect x="700" y="1330" width="220" height="90" rx="14" fill="#ffddd2"/><rect x="700" y="1320" width="220" height="24" rx="10" fill="#e29578"/>' + text(810, 1395, "untouched", 26, "#6d6875", 800)
    F = person(560, 1720, 1.0, pose="sit", expr="focused", shirt="#e29578", sex="f", arm_l=-70, arm_r=-70)
    tummy = text(760, 1180, "grrr…", 46, "#e29578", 900, family="Georgia, serif")
    return [L("bg", bg), L("wc", wc), L("lab", lab, pop=1.0), L("mon", mon), *person_layers(F, "typing"), L("d", d), L("box", box), L("tummy", tummy, pop=1.4, bob=(4, .6, 0))]


def battery_crash_swing():
    bg = bg_rect("bcs", [(0, "#f8f9fa"), (1, "#e9ecef")])
    full = battery(300, 500, 1.0, .9)
    empty = battery(780, 500, .08, .9)
    lab = text(300, 680, "Mon", 50, "#52b788", 900) + text(780, 680, "Sat", 50, "#e63946", 900)
    arrow = '<path d="M450 500 Q540 400 630 500" stroke="#495057" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M630 500 l-36 -6 l20 -30 Z" fill="#495057"/>'
    pivot = '<path d="M490 1500 L540 1400 L590 1500 Z" fill="#495057"/>'
    plank = '<rect x="120" y="1380" width="840" height="30" rx="12" fill="#bc6c25"/>'
    a = person(220, 1380, .7, pose="stand", expr="surprised", shirt="#4361ee", arm_l=60, arm_r=-60)
    b = '<rect x="820" y="1250" width="120" height="130" rx="10" fill="#adb5bd"/>' + text(880, 1330, "WORK", 26, "#212529", 900)
    floor = '<rect y="1500" width="1080" height="420" fill="#ced4da"/>'
    return [L("bg", bg), L("full", full, pop=.2), L("arrow", arrow, wipe=(.8, .6)), L("empty", empty, pop=1.4, alpha=(.6, .5)), L("lab", lab),
            L("floor", floor), L("pivot", pivot), L("see", plank + b + "".join(x["svg"] for x in person_layers(a, "idle")), pivot=(540, 1400), sway=(9, 2.2, 0))]


def temple_sun_moon_hill():
    sky = bg_rect("tsm", [(0, "#14213d"), (.5, "#5e548e"), (1, "#f4a261")])
    sun = sun_disc(820, 620, 110, "#ffd166", "#ffb703", "tsms")
    moon = '<circle cx="250" cy="420" r="80" fill="#f8f9fa"/><circle cx="285" cy="400" r="70" fill="#2a2d5a"/>'
    stars = stars_field(30, 151, (0, 0, 600, 700))
    hill = '<path d="M-50 1920 L-50 1220 Q540 860 1130 1220 L1130 1920 Z" fill="#3a5a40"/>'
    temple = ('<g fill="#f2e8cf"><rect x="440" y="840" width="200" height="200"/><path d="M460 840 Q540 620 620 840 Z"/></g>'
              '<rect x="510" y="940" width="60" height="100" rx="30" fill="#6b4226"/><rect x="536" y="600" width="6" height="50" fill="#bc6c25"/><path d="M542 600 l40 12 l-40 12 Z" fill="#f77f00"/>')
    path_ = '<path d="M440 1920 Q520 1400 540 1040 Q560 1400 700 1920 Z" fill="#dda15e"/>'
    lamps = "".join(diya(x, y, .9) + flame(x, y - 2, 1.0) for x, y in [(480, 1220), (600, 1220), (440, 1440), (650, 1440)])
    lab = text(540, 1780, "the middle path", 48, "#fefae0", 800, family="Georgia, serif")
    return [L("sky", sky), L("stars", stars), PROC("tw", type="twinkle", n=20, color=(255, 255, 230), region=(0, 0, 600, 700)),
            L("moon", moon, pivot=(250, 420), pulse=(.03, 4, 0)), L("sun", sun, pivot=(820, 620), pulse=(.03, 4, 1)), L("hill", hill), L("path", path_), L("temple", temple),
            L("lamps", lamps, alpha=(.6, 1.6)), L("lab", lab, wipe=(1.0, .8))]


def krishna_forest_seat():
    sky = bg_rect("kfs", [(0, "#d8f3dc"), (.6, "#b7e4c7"), (1, "#74c69d")])
    rays = "".join(f'<path d="M{200+i*160} 0 L{120+i*160} 1600 L{180+i*160} 1600 L{240+i*160} 0 Z" fill="#fff" opacity=".14"/>' for i in range(5))
    trees = "".join(f'<rect x="{x-24}" y="0" width="48" height="1500" fill="{c}"/>' for x, c in [(60, "#2d6a4f"), (240, "#40916c"), (880, "#40916c"), (1020, "#2d6a4f")])
    canopy = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [(60, 120, 200, "#1b4332"), (300, 40, 220, "#2d6a4f"), (800, 60, 230, "#2d6a4f"), (1040, 160, 200, "#1b4332")])
    ground = '<rect y="1500" width="1080" height="420" fill="#52b788"/><ellipse cx="560" cy="1720" rx="260" ry="50" fill="#95d5b2"/>'
    seat = '<ellipse cx="560" cy="1700" rx="200" ry="34" fill="#bc8a5f"/><ellipse cx="560" cy="1690" rx="180" ry="24" fill="#dda15e"/>'
    dr = deer(880, 1700, .8, flip=True)
    K = krishna(420, 1760, 1.0, pose="bless")
    A = arjuna(700, 1790, .78, flip=True)
    return [L("sky", sky), L("rays", rays, alpha=(.5, 3)), L("trees", trees), L("canopy", canopy, pivot=(540, 0), sway=(.6, 5, 0)), L("ground", ground), L("seat", seat),
            L("deer", dr, pivot=(880, 1700), bob=(3, 3, 0)), *a_layers(A), *k_layers(K, (420, 1760)),
            PROC("ff", type="fireflies", n=20, color=(255, 255, 200), region=(100, 600, 1000, 1600))]


def bedtime_lamp_book():
    bg = bg_rect("blb", [(0, "#22223b"), (1, "#4a4e69")])
    win = window(660, 220, 300, 380, "#0b0a2a", "#9a8c98", '<circle cx="860" cy="320" r="34" fill="#fff8e1"/>' + star_dots([(720, 300, 3), (760, 480, 2)]))
    wc = clock_face(260, 380, 110, 300, 0)
    lab = text(260, 560, "10:00", 48, "#f2e9e4", 900)
    b = bed(60, 1400, 960, "#9a8c98", "#f2e9e4")
    lamp = ('<rect x="880" y="1150" width="140" height="250" fill="#6b4226"/><rect x="930" y="1020" width="12" height="130" fill="#343a40"/>'
            '<path d="M870 1020 L1000 1020 L970 940 L900 940 Z" fill="#ffd6a5"/>')
    lg = glow(935, 1040, 380, "#ffd166", .4, "blbg")
    F = person(560, 1500, .85, pose="sit", expr="calm", shirt="#c9ada7", sex="f", arm_l=-60, arm_r=-60)
    bk = book_open(470, 1180, .8, "#4a4e69")
    blanket = '<rect x="100" y="1340" width="920" height="120" rx="30" fill="#c9ada7"/>'
    return [L("bg", bg), L("win", win), L("wc", wc), L("lab", lab), L("lg", lg, pivot=(935, 1040), pulse=(.05, 3, 0)), L("lamp", lamp),
            *person_layers(F, "idle"), L("b", b), L("blanket", blanket), L("bk", bk, pivot=(470, 1180), bob=(3, 3, 0))]


def park_lunch_break():
    sky = bg_rect("plb", [(0, "#caf0f8"), (1, "#90e0ef")])
    office = '<rect x="700" y="300" width="380" height="1000" fill="#adb5bd"/>' + "".join(f'<rect x="{730+c*90}" y="{340+r*110}" width="60" height="70" fill="#e9ecef"/>' for c in range(4) for r in range(8))
    trees = tree(160, 1320, 500, "#52b788") + tree(560, 1300, 420, "#40916c")
    grass = '<rect y="1300" width="1080" height="620" fill="#95d5b2"/>'
    bn = bench(480, 1600, 420)
    F = person(520, 1620, .92, pose="sit", expr="happy", shirt="#ff6b6b", arm_l=-60, arm_r=-60)
    box = '<rect x="380" y="1380" width="180" height="70" rx="14" fill="#fff"/><circle cx="420" cy="1400" r="20" fill="#f4a261"/><circle cx="470" cy="1405" r="18" fill="#90be6d"/><rect x="500" y="1390" width="40" height="30" rx="8" fill="#e9c46a"/>'
    ph = '<rect x="760" y="1560" width="60" height="100" rx="12" fill="#343a40"/>' + text(790, 1700, "later", 26, "#495057", 800)
    return [L("sky", sky), L("cl", cloud(300, 300, .9), drift=(12, 0)), L("office", office), L("trees", trees, pivot=(360, 1300), sway=(.8, 4, 0)), L("grass", grass), L("bn", bn),
            *person_layers(F, "happy"), L("box", box), L("ph", ph), L("birds", bird(300, 500) + bird(380, 540, .8), drift=(18, -3))]


def terrace_kite_evening():
    sky = bg_rect("tke", [(0, "#4361ee"), (.55, "#f72585"), (1, "#ffb703")])
    sun = sun_disc(820, 1000, 140, "#fff1c1", "#ffd166", "tkes")
    roofs = '<rect x="0" y="1100" width="300" height="300" fill="#7209b7"/><rect x="760" y="1060" width="340" height="340" fill="#560bad"/><rect x="320" y="1180" width="400" height="220" fill="#480ca8"/>'
    terrace = '<rect y="1400" width="1080" height="520" fill="#b5838d"/><rect y="1380" width="1080" height="30" fill="#e5989b"/>'
    k = kite(560, 420, 1.0, "#ffd60a", "#ff006e")
    k2 = kite(240, 640, .5, "#4cc9f0", "#fff")
    a = person(380, 1800, 1.0, pose="stand", expr="happy", shirt="#ff006e", arm_l=10, arm_r=-150)
    b = person(700, 1820, .95, pose="stand", expr="happy", shirt="#3a0ca3", sex="f", arm_l=30, arm_r=-20)
    string = '<path d="M527 1207 Q580 900 560 640" stroke="#fff" stroke-width="3" fill="none"/>'
    return [L("sky", sky), L("sun", sun, pivot=(820, 1000), pulse=(.03, 4, 0)), L("roofs", roofs), L("k2", k2, pivot=(240, 640), sway=(10, 2.2, 0), drift=(8, -4)),
            L("string", string), L("k", k, pivot=(560, 640), sway=(8, 1.8, 0)), L("terrace", terrace), *person_layers(b, "happy", "b", .4), *person_layers(a, "happy", "a"),
            L("birds", bird(840, 300) + bird(900, 340, .8), drift=(14, -2))]


# ================================================================== reel C: BG 2.55, content in the Self
def feed_postcards_float():
    bg = bg_rect("fpf", [(0, "#f1faee"), (1, "#a8dadc")])
    beach = '<rect x="-114" y="-134" width="228" height="100" fill="#90e0ef"/><rect x="-114" y="-50" width="228" height="56" fill="#ffe8a3"/><circle cx="60" cy="-100" r="24" fill="#ffd166"/>'
    carp = '<rect x="-90" y="-60" width="180" height="50" rx="18" fill="#e63946"/><circle cx="-50" cy="-8" r="20" fill="#212529"/><circle cx="50" cy="-8" r="20" fill="#212529"/>'
    wed = '<path d="M-60 0 L-30 -100 L0 0 Z" fill="#fff"/><circle cx="-30" cy="-110" r="18" fill="#d39a6e"/><rect x="20" y="-100" width="40" height="100" fill="#1d3557"/><circle cx="40" cy="-118" r="18" fill="#c68a5e"/>'
    cards = [(270, 520, -8, beach, "♥ 12k"), (790, 620, 7, carp, "♥ 8.1k"), (430, 1020, 4, wed, "♥ 30k")]
    cl = [L(f"c{i}", post_card(x, y, r, inn, likes=lk), pop=.2 + i * .5, bob=(10, 3 + i * .4, i), pivot=(x, y)) for i, (x, y, r, inn, lk) in enumerate(cards)]
    F = person(700, 1840, 1.0, pose="stand", expr="sad", shirt="#457b9d", arm_l=10, arm_r=-110, head_tilt=14)
    ph = phone(860, 1300, 70, 120, "#caf0f8", -10)
    floor = '<rect y="1700" width="1080" height="220" fill="#457b9d" opacity=".3"/>'
    return [L("bg", bg), L("floor", floor), *cl, *person_layers(F, "idle"), L("ph", ph), PROC("dust", type="dust", n=20, color=(255, 255, 255), region=(0, 200, 1080, 1400))]


def good_day_scroll_drop():
    sky = bg_rect("gds", [(0, "#ffe5ec"), (.5, "#ffc2d1"), (1, "#8d99ae")])
    sun = sun_disc(220, 320, 100, "#fff8e1", "#ffe8a3", "gdss")
    grey = '<rect x="540" y="0" width="540" height="1920" fill="#495057" opacity=".55"/>'
    rain_c = cloud(820, 340, 1.0, "#6c757d", 1)
    ground = '<rect y="1500" width="1080" height="420" fill="#adb5bd"/><rect x="0" y="1500" width="540" height="420" fill="#90be6d"/>'
    a = person(270, 1800, .9, pose="walk", expr="happy", shirt="#ffb703", arm_l=20, arm_r=-20)
    b = person(800, 1800, .9, pose="stand", expr="sad", shirt="#ffb703", arm_l=10, arm_r=-110, head_tilt=16)
    ph = phone(950, 1290, 64, 110, "#caf0f8", -10)
    split = '<line x1="540" y1="0" x2="540" y2="1920" stroke="#fff" stroke-width="10" stroke-dasharray="30 20"/>'
    l1 = text(270, 720, "9 AM", 64, "#e76f51", 900)
    l2 = text(810, 720, "9:05 AM", 64, "#f8f9fa", 900)
    return [L("sky", sky), L("sun", sun, pivot=(220, 320), pulse=(.04, 3, 0)), L("grey", grey), L("rc", rain_c, drift=(-6, 0)),
            PROC("rain", type="rain", n=40, color=(220, 230, 240), region=(560, 400, 1080, 1500)), L("ground", ground), *person_layers(a, "walk", "a"), *person_layers(b, "idle", "b"),
            L("ph", ph), L("split", split), L("l1", l1), L("l2", l2, pop=.8)]


def ladder_to_more():
    sky = bg_rect("ltm", [(0, "#cdb4db"), (1, "#ffc8dd")])
    clouds = cloud(540, 330, 1.6, "#fff", 1) + cloud(240, 520, .8) + cloud(880, 600, .7)
    sign = '<rect x="400" y="160" width="280" height="110" rx="20" fill="#7209b7"/>' + text(540, 240, "MORE", 70, "#fff", 900)
    lad = ladder(540, 1720, 360, 200)
    ground = '<rect y="1720" width="1080" height="200" fill="#b5838d"/>'
    F = person(540, 1100, .8, pose="stand", expr="worried", shirt="#3a0ca3", arm_l=150, arm_r=-150)
    goals = [("car", 220, 900), ("house", 860, 1000), ("promotion", 260, 1300), ("likes", 830, 1400)]
    gl = [L(f"g{i}", '<rect x="{0}" y="{1}" width="230" height="70" rx="35" fill="#fff" opacity=".85"/>'.format(x - 115, y - 50) + text(x, y, g, 34, "#7209b7", 800), pop=.3 + i * .4, drift=(0, -12))
          for i, (g, x, y) in enumerate(goals)]
    return [L("sky", sky), L("clouds", clouds, drift=(6, 0)), L("sign", sign, pivot=(540, 215), bob=(10, 2, 0)), L("lad", lad), L("ground", ground),
            *person_layers(F, "nervous"), *gl]


def rishi_meadow_tree():
    sky = bg_rect("rmt", [(0, "#ffe8a3"), (.5, "#fefae0"), (1, "#ccd5ae")])
    sun = sun_disc(820, 420, 120, "#fff8e1", "#ffd166", "rmts")
    hills = mountain_range(1150, "#a3b18a", [(150, 900), (500, 980), (900, 880)])
    meadow = '<rect y="1150" width="1080" height="770" fill="#90a955"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' for x, y, c in
                                                                              [(120, 1400, "#ffafcc"), (300, 1500, "#fff"), (760, 1450, "#ffd166"), (920, 1600, "#ffafcc"), (200, 1750, "#fff"), (860, 1800, "#ffd166"), (520, 1820, "#ffafcc")])
    bny = banyan(300, 1360, .9)
    sg = sage(560, 1620, 1.1)
    bfl = [L(f"bf{i}", butterfly(x, y, c), pivot=(x, y), bob=(18, 1.6 + i * .3, i), drift=(10, -4)) for i, (x, y, c) in enumerate([(780, 1200, "#ff8fab"), (880, 1350, "#ffd166"), (360, 1100, "#cdb4db")])]
    return [L("sky", sky), L("sun", sun, pivot=(820, 420), pulse=(.03, 4, 0)), L("hills", hills), L("meadow", meadow), L("bny", bny, pivot=(300, 1360), sway=(.5, 5, 0)),
            L("sg", sg, pivot=(560, 1620), breathe=(.01, 4)), *bfl, PROC("ff", type="sparks", n=16, color=(255, 240, 180), region=(300, 900, 900, 1600))]


def krishna_grass_plain():
    sky = bg_rect("kgp", [(0, "#48cae4"), (.6, "#ade8f4"), (1, "#fefae0")])
    clouds = cloud(260, 360, 1.0) + cloud(820, 260, .8)
    far = mountain_range(1150, "#90e0ef", [(160, 980), (520, 1020), (900, 960)])
    plain = '<rect y="1150" width="1080" height="770" fill="#b5c99a"/><path d="M0 1150 Q540 1110 1080 1150 L1080 1220 L0 1220 Z" fill="#97a97c"/>'
    grass = "".join(f'<path d="M{x} {y} q-6 -40 4 -70 M{x+10} {y} q10 -40 0 -60" stroke="#718355" stroke-width="5" fill="none"/>' for x, y in
                    [(80, 1500), (180, 1620), (900, 1520), (980, 1680), (140, 1840), (960, 1880), (820, 1800)])
    ch = chariot(860, 1420, .45, silhouette="#4f772d")
    K = krishna(380, 1760, 1.0, pose="bless")
    A = arjuna(680, 1780, .8, flip=True)
    return [L("sky", sky), L("clouds", clouds, drift=(8, 0)), L("far", far), L("plain", plain), L("grass", grass, pivot=(540, 1700), sway=(.8, 2.6, 0)),
            L("ch", ch), *a_layers(A), *k_layers(K, (380, 1760)), PROC("sparks", type="sparks", n=24, color=(255, 250, 210), region=(150, 700, 900, 1600))]


def phone_down_tea_window():
    bg = room("#ffedd8", "#f3d5b5", "#a47148", 1360)
    win = window(160, 220, 760, 700, "#bde0fe", "#fff", sun_disc(700, 420, 80, "#fff8e1", "#ffe8a3", "pdts") + '<path d="M160 760 Q500 680 920 760 L920 920 L160 920 Z" fill="#95d5b2"/>')
    sill = '<rect x="120" y="920" width="840" height="40" rx="10" fill="#e7bc91"/>'
    t = table(1300, "#8b5e34", "#6f4518")
    ph = '<rect x="230" y="1260" width="150" height="40" rx="10" fill="#343a40"/><rect x="240" y="1266" width="130" height="10" rx="4" fill="#495057"/>'
    cup = '<path d="M600 1180 L700 1180 L690 1290 L610 1290 Z" fill="#fff"/><path d="M700 1200 q40 10 0 60" stroke="#fff" stroke-width="12" fill="none"/>'
    F = person(560, 1640, .92, pose="sit", expr="calm", shirt="#bc6c25", sex="f", arm_l=-60, arm_r=-70)
    steam = [L(f"st{i}", f'<path d="M{630+i*24} 1160 q14 -26 0 -52 q-14 -26 0 -52" stroke="#fff" stroke-width="6" fill="none" opacity=".8"/>', drift=(0, -40), alpha=(.3, 1.2 + i * .3)) for i in range(2)]
    return [L("bg", bg), L("win", win), L("cl", cloud(400, 420, .6), drift=(10, 0)), L("sill", sill), L("plant", plant(860, 920, .8)), *person_layers(F, "idle"),
            L("t", t), L("ph", ph), L("cup", cup), *steam]


def three_good_fridge_note():
    bg = room("#e0fbfc", "#c2dfe3", "#9db4c0", 1500)
    fr = '<rect x="240" y="200" width="600" height="1300" rx="30" fill="#f8f9fa"/><rect x="240" y="720" width="600" height="14" fill="#dee2e6"/><rect x="780" y="380" width="20" height="200" rx="10" fill="#adb5bd"/>'
    note = '<rect x="320" y="270" width="400" height="420" fill="#fff3b0" transform="rotate(-3 520 480)"/>'
    lines = [("1. Mom called", 370), ("2. Rain on the roof", 470), ("3. My own bed", 570)]
    ll = [L(f"n{i}", text(350, y, t, 36, "#3d405b", 800, "start", "Georgia, serif"), wipe=(.4 + i * .9, .7)) for i, (t, y) in enumerate(lines)]
    mag = '<circle cx="520" cy="280" r="22" fill="#e63946"/>'
    pic = photo(330, 820, 220, 180, '<circle cx="440" cy="900" r="40" fill="#f4a261"/>', rot=5)
    pic2 = sticky(680, 900, "milk", "#caffbf", -6)
    F = person(880, 1860, .9, pose="stand", expr="happy", shirt="#5c6b73", arm_l=10, arm_r=-30)
    hearts = [L(f"h{i}", heart(x, y, .6, "#ff4d6d"), pop=2.2 + i * .4, drift=(0, -30)) for i, (x, y) in enumerate([(760, 300), (800, 420)])]
    return [L("bg", bg), L("fr", fr), L("note", note), *ll, L("mag", mag), L("pic", pic), L("pic2", pic2), *person_layers(F, "happy"), *hearts]


def embroidery_sunny_corner():
    bg = room("#fefae0", "#faedcd", "#d4a373", 1400)
    win = window(560, 180, 420, 560, "#ffe8a3", "#fff", sun_disc(780, 380, 90, "#fff8e1", "#ffd166", "escs"))
    rays = '<path d="M560 740 L200 1400 L700 1400 L980 740 Z" fill="#fff3b0" opacity=".35"/>'
    chair_ = '<rect x="140" y="1000" width="420" height="440" rx="40" fill="#ccd5ae"/><rect x="110" y="1180" width="480" height="180" rx="40" fill="#e9edc9"/>'
    F = person(450, 1640, .95, pose="sit", expr="calm", shirt="#bc6c25", sex="f", style="bun", arm_l=-50, arm_r=-80)
    hoop = embroidery_hoop(540, 1340, 90)
    bask = yarn_basket(820, 1560)
    pl = plant(960, 1400, .9)
    return [L("bg", bg), L("win", win), L("rays", rays, alpha=(.6, 3)), L("chair", chair_), *person_layers(F, "idle"),
            L("hoop", hoop, pivot=(540, 1340), sway=(2, 3, 0)), L("bask", bask), L("pl", pl), PROC("dust", type="dust", n=18, color=(255, 240, 200), region=(300, 700, 900, 1400))]


# ================================================================== reel D: BG 18.63, reflect, then choose
def advice_crowd_bubbles():
    bg = bg_rect("acb", [(0, "#f8f9fa"), (1, "#dee2e6")])
    me = person(540, 1820, 1.0, pose="stand", expr="worried", shirt="#7f5539", arm_l=20, arm_r=-20)
    folks = [person(x, 1880, .7, pose="stand", expr=e, shirt=c, sex=sx, arm_l=30, arm_r=-120 if i % 2 else -20, flip=(x > 540))
             for i, (x, e, c, sx) in enumerate([(130, "angry", "#e63946", "m"), (310, "happy", "#457b9d", "f"), (770, "focused", "#2a9d8f", "m"), (950, "surprised", "#f4a261", "f")])]
    says = [("Be a doctor!", 220, 470, "#e63946"), ("Move abroad!", 820, 360, "#457b9d"), ("Marry now!", 230, 760, "#f4a261"), ("Stay safe!", 820, 680, "#2a9d8f"), ("Quit!", 540, 260, "#6d597a")]
    bl = [L(f"s{i}", bubble(x, y - 60, 340, 110, [t], c, c, 40), pop=.15 + i * .3, pivot=(x, y), bob=(6, 1.4 + i * .2, i)) for i, (t, x, y, c) in enumerate(says)]
    fl = []
    for i, F in enumerate(folks):
        fl += person_layers(F, "angry" if i == 0 else "idle", f"f{i}", i * .3)
    return [L("bg", bg), *fl, *person_layers(me, "nervous", "me"), *bl]


def forum_tabs_stuck():
    bg = bg_rect("fts", [(0, "#14213d"), (1, "#000000")])
    tabs = [(140, 260, "Should I quit?"), (300, 420, "Top 10 careers"), (460, 580, "Reddit: help"), (620, 740, "Is it too late?")]
    tl = [L(f"t{i}", f'<rect x="{x-60}" y="{y-60}" width="640" height="420" rx="18" fill="#e5e5e5" stroke="#fca311" stroke-width="5"/><rect x="{x-60}" y="{y-60}" width="640" height="60" rx="18" fill="#fca311"/>'
            + text(x - 30, y - 16, ttl, 32, "#14213d", 900, "start") + "".join(f'<rect x="{x-30}" y="{y+30+j*60}" width="{560-j*70}" height="22" rx="8" fill="#adb5bd"/>' for j in range(4)),
            pop=.2 + i * .35) for i, (x, y, ttl) in enumerate(tabs)]
    d = desk(1500, "#2b2d42", "#4a4e69")
    F = person(640, 1760, 1.0, pose="sit", expr="worried", shirt="#fca311", arm_l=-70, arm_r=-70, head_tilt=-10)
    loop = '<circle cx="900" cy="1380" r="60" fill="none" stroke="#fca311" stroke-width="12" stroke-dasharray="260 120"/>'
    return [L("bg", bg), *tl, *person_layers(F, "typing"), L("d", d), L("loop", loop, pivot=(900, 1380), rotate=180)]


def megaphone_loudest():
    bg = bg_rect("mlo", [(0, "#ffbe0b"), (1, "#fb5607")])
    big = person(250, 1800, 1.15, pose="stand", expr="angry", shirt="#3a0ca3", arm_l=20, arm_r=-80)
    mg = megaphone(560, 1250, 1.0, "#ff006e")
    arcs = sound_arcs(800, 1250, "#fff", 3)
    small = person(970, 1820, .72, pose="stand", expr="worried", shirt="#8338ec", sex="f", arm_l=10, arm_r=-10, flip=True)
    word = text(780, 640, "DO THIS!", 90, "#fff", 900)
    quiet = [L(f"q{i}", text(x, y, "…", 60, "#fff", 900), alpha=(.2, 2 + i)) for i, (x, y) in enumerate([(160, 500), (980, 820), (120, 900)])]
    floor = '<rect y="1780" width="1080" height="140" fill="#9d0208" opacity=".4"/>'
    return [L("bg", bg), L("floor", floor), *quiet, *person_layers(big, "angry", "b"), L("mg", mg, pivot=(560, 1250), sway=(3, .5, 0)), L("arcs", arcs, alpha=(.2, .45)),
            L("word", word, pop=.3, pivot=(780, 610), pulse=(.06, .45, 0)), *person_layers(small, "nervous", "s")]


def manuscript_conch_altar():
    bg = bg_rect("mca", [(0, "#3c1518"), (1, "#69140e")])
    arch = '<path d="M140 1920 L140 600 Q540 140 940 600 L940 1920 Z" fill="#a44200"/><path d="M200 1920 L200 640 Q540 230 880 640 L880 1920 Z" fill="#3c1518"/>'
    orn = "".join(f'<circle cx="{540+380*math.cos(math.radians(a)):.0f}" cy="{640-420*math.sin(math.radians(a)):.0f}" r="12" fill="#f2c14e"/>' for a in range(10, 171, 16))
    altar = '<rect x="240" y="1300" width="600" height="60" rx="10" fill="#d58936"/><rect x="280" y="1360" width="520" height="560" fill="#a44200"/>'
    cloth = '<path d="M260 1300 L820 1300 L780 1500 L300 1500 Z" fill="#f2c14e" opacity=".9"/>'
    book = palm_leaf_book(540, 1240, 1.1)
    cn = conch(380, 1230, .9)
    lamps = diya(760, 1290, 1.2) + flame(760, 1286, 1.4)
    lg = glow(760, 1240, 260, "#ffd166", .45, "mcal")
    petals = "".join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="8" fill="{c}"/>' for x, y, c in [(320, 1290, "#ff9f1c"), (660, 1296, "#e63946"), (700, 1286, "#ff9f1c"), (450, 1294, "#e63946")])
    return [L("bg", bg), L("arch", arch), L("orn", orn, alpha=(.6, 2)), L("altar", altar), L("cloth", cloth), L("book", book), L("cn", cn), L("petals", petals),
            L("lg", lg, pivot=(760, 1240), pulse=(.1, 1.2, 0)), L("lamps", lamps), PROC("sparks", type="sparks", n=24, color=(255, 210, 120), region=(250, 700, 830, 1300))]


def krishna_choice_chariot():
    sky = bg_rect("kcc", [(0, "#ffb703"), (.5, "#ffd60a"), (1, "#fefae0")])
    sun = sun_disc(540, 360, 140, "#fffbe6", "#fff3b0", "kccs")
    field = '<rect y="1200" width="1080" height="720" fill="#ddb892"/><path d="M0 1200 Q540 1160 1080 1200 L1080 1260 L0 1260 Z" fill="#b08968"/>'
    banners = "".join(f'<rect x="{x}" y="{1200-h}" width="8" height="{h}" fill="#7f5539"/><path d="M{x+8} {1200-h} l40 12 l-40 12 Z" fill="{c}"/>'
                      for x, h, c in [(60, 120, "#e63946"), (160, 90, "#f77f00"), (900, 110, "#457b9d"), (1000, 80, "#2a9d8f")])
    ch = chariot(850, 1460, .5, silhouette="#7f5539")
    K = krishna(380, 1760, 1.0, pose="bless")
    A = arjuna(680, 1790, .8, flip=True)
    paths = ('<path d="M540 1920 L380 1300" stroke="#fefae0" stroke-width="20" opacity=".5" stroke-dasharray="40 30"/>'
             '<path d="M540 1920 L760 1300" stroke="#fefae0" stroke-width="20" opacity=".5" stroke-dasharray="40 30"/>')
    return [L("sky", sky), L("sun", sun, pivot=(540, 360), pulse=(.03, 4, 0)), L("rays", "".join(f'<path d="M540 360 L{540+900*math.cos(math.radians(a)):.0f} {360+900*math.sin(math.radians(a)):.0f}" stroke="#fff" stroke-width="30" opacity=".18"/>' for a in range(0, 360, 30)), pivot=(540, 360), rotate=3),
            L("field", field), L("banners", banners, pivot=(540, 1200), sway=(.6, 3, 0)), L("paths", paths, alpha=(.4, 3)), L("ch", ch), *a_layers(A), *k_layers(K, (380, 1760)),
            PROC("sparks", type="sparks", n=24, color=(255, 250, 220), region=(150, 700, 900, 1600))]


def lake_bench_reflect():
    sky = bg_rect("lbr", [(0, "#cdb4db"), (.5, "#ffafcc"), (1, "#ffc8dd")])
    sun = sun_disc(780, 820, 110, "#fff1c1", "#ffe8a3", "lbrs")
    hills = mountain_range(1000, "#9d8189", [(200, 800), (560, 860), (920, 780)])
    lake = '<rect y="1000" width="1080" height="500" fill="#a2d2ff"/><ellipse cx="780" cy="1100" rx="120" ry="20" fill="#fff1c1" opacity=".6"/>'
    bank = '<path d="M-50 1920 L-50 1460 Q540 1420 1130 1480 L1130 1920 Z" fill="#6a994e"/>'
    bn = bench(540, 1700, 440, "#6b4226")
    F = person(580, 1700, .95, pose="sit", expr="calm", shirt="#6d597a", arm_l=-40, arm_r=-30, head_tilt=-6)
    tr = tree(140, 1600, 560, "#386641")
    duck = '<ellipse cx="300" cy="1220" rx="40" ry="20" fill="#fff"/><circle cx="330" cy="1196" r="16" fill="#fff"/><path d="M344 1196 l18 4 l-18 4 Z" fill="#f77f00"/>'
    return [L("sky", sky), L("sun", sun, pivot=(780, 820), pulse=(.03, 4, 0)), L("hills", hills), L("lake", lake), L("wv", waves(1060, "#cde7ff", 8, 10), bobx=(30, 4, 0), alpha=(.4, 3)),
            L("duck", duck, drift=(14, 0), bob=(4, 2, 0)), PROC("rp", type="ripples", center=(300, 1230)), L("bank", bank), L("tr", tr, pivot=(140, 1600), sway=(.8, 4, 0)), L("bn", bn), *person_layers(F, "idle")]


def two_column_paper():
    bg = bg_rect("tcp", [(0, "#f1faee"), (1, "#e9ecef")])
    a = option_card(300, 300, "Stay", [("+", "stable"), ("+", "near family"), ("-", "same role")], "#457b9d")
    b = option_card(780, 300, "Move", [("+", "growth"), ("+", "new city"), ("-", "far away")], "#e76f51")
    sc = scales(540, 1500, -6, 1.0)
    F = person(160, 1880, .8, pose="stand", expr="focused", shirt="#1d3557", arm_l=10, arm_r=-150)
    pen = '<rect x="250" y="1250" width="24" height="150" rx="8" fill="#264653" transform="rotate(30 262 1325)"/>'
    return [L("bg", bg), L("a", a, pop=.2), L("b", b, pop=.8), L("sc", sc, pivot=(540, 1200), sway=(4, 3, 0)), *person_layers(F, "idle")]


def door_step_light():
    bg = bg_rect("dsl", [(0, "#212529"), (1, "#343a40")])
    d = door(540, 1500, 420, 900, "#7f5539", 1.0, "#fff3b0")
    out = '<path d="M330 600 L750 600 L750 1500 L330 1500 Z" fill="url(#dslo)"/><defs><linearGradient id="dslo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd166"/><stop offset="1" stop-color="#fefae0"/></linearGradient></defs>'
    beam = '<path d="M330 1500 L750 1500 L1000 1920 L80 1920 Z" fill="#fff3b0" opacity=".35"/>'
    floor = '<rect y="1500" width="1080" height="420" fill="#495057"/>'
    F = person(560, 1780, 1.0, pose="walk", expr="happy", shirt="#2a9d8f", arm_l=20, arm_r=-20)
    gl = glow(540, 1050, 520, "#ffd166", .35, "dslg")
    bag = '<rect x="720" y="1520" width="110" height="140" rx="20" fill="#bc6c25"/><rect x="745" y="1500" width="60" height="30" rx="12" fill="none" stroke="#7f5539" stroke-width="8"/>'
    return [L("bg", bg), L("out", out), L("sunrise", sun_disc(540, 1200, 120, "#fff", "#fff3c4", "dsls")), L("d", d), L("gl", gl, pivot=(540, 1050), pulse=(.08, 3, 0)),
            L("floor", floor), L("beam", beam, alpha=(.5, 3)), *person_layers(F, "walk"), L("bag", bag), PROC("sparks", type="sparks", n=20, color=(255, 240, 200), region=(330, 600, 750, 1500))]


NEW = {
    "shloka_pomegranate": {"vb": FULL, "layers": panel("#8a1538", "#2a0512", "#ffc2d1"), "cam": PANEL_CAM},
    "takeaway_pomegranate": {"vb": FULL, "layers": panel("#7a1230", "#22040f", "#ffe0e8"), "cam": PANEL_CAM},
    "shloka_sage": {"vb": FULL, "layers": panel("#4a6352", "#141f18", "#e9f5db"), "cam": PANEL_CAM},
    "takeaway_sage": {"vb": FULL, "layers": panel("#405848", "#101a13", "#fff3c4"), "cam": PANEL_CAM},
    "shloka_turquoise": {"vb": FULL, "layers": panel("#0b7a75", "#032b29", "#c9fff7"), "cam": PANEL_CAM},
    "takeaway_turquoise": {"vb": FULL, "layers": panel("#096a66", "#022321", "#fff1c9"), "cam": PANEL_CAM},
    "shloka_bronze": {"vb": FULL, "layers": panel("#7a5230", "#24170b", "#ffdcb0"), "cam": PANEL_CAM},
    "takeaway_bronze": {"vb": FULL, "layers": panel("#6b4728", "#1e1309", "#fff0d6"), "cam": PANEL_CAM},
}
_Z = [((1.03, 1.10), ((0, 20), (0, -10))), ((1.04, 1.12), ((0, -10), (0, 10))), ((1.03, 1.10), ((-20, 0), (20, 0))), ((1.12, 1.03), ((0, -20), (0, 0))),
      ((1.03, 1.10), ((0, 10), (0, -20))), ((1.04, 1.10), ((0, 20), (0, -20))), ((1.03, 1.08), ((0, 0), (0, -20))), ((1.04, 1.12), ((0, 20), (0, -10)))]
_SCENES = ["kitchen_shout_spill", "fridge_midnight_glow", "stairs_after_slam", "temple_fire_veil", "krishna_ember_field", "heat_meter_pause", "balcony_water_breath", "journal_name_want",
           "all_nighter_cups", "lunch_skipped_clock", "battery_crash_swing", "temple_sun_moon_hill", "krishna_forest_seat", "bedtime_lamp_book", "park_lunch_break", "terrace_kite_evening",
           "feed_postcards_float", "good_day_scroll_drop", "ladder_to_more", "rishi_meadow_tree", "krishna_grass_plain", "phone_down_tea_window", "three_good_fridge_note", "embroidery_sunny_corner",
           "advice_crowd_bubbles", "forum_tabs_stuck", "megaphone_loudest", "manuscript_conch_altar", "krishna_choice_chariot", "lake_bench_reflect", "two_column_paper", "door_step_light"]
for _i, _n in enumerate(_SCENES):
    assert _n not in V14, f"scene name {_n} already used"
    _z, _p = _Z[_i % 8]
    NEW[_n] = {"vb": FULL, "layers": globals()[_n](), "cam": cam(_z, _p)}
import os as _os
SHOTS = {**V14, **NEW} if _os.environ.get("ART_ALL") else dict(NEW)
ALL = {**V14, **NEW}
