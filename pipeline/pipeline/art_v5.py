"""v5 scene library: everything in art_v4 plus new sacred scenes, new panel colour themes and new everyday scenes,
so each video can use mostly fresh shots."""
import math, random
import kit
from kit import person, krishna, arjuna, horse_silhouette, rgrad, shade, face
from art_flat import W, H, P, lin, rad, mandala, horse, lotus
from art_layers import L, PROC, chariot_parts
from art_v4 import (SHOTS as V4, FULL, bg_rect, person_layers, hand_pos, glow, text, room, chair, wall_clock, panel)


def note(x, y, s=1.0, col="#3d405b"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="16" ry="12" fill="{col}" transform="rotate(-20)"/>'
            f'<rect x="12" y="-62" width="6" height="62" fill="{col}"/><path d="M18 -62 q24 10 18 34" stroke="{col}" stroke-width="6" fill="none"/></g>')


def guitar(cx, cy, s=1.0, rot=-28):
    return (f'<g transform="translate({cx} {cy}) rotate({rot}) scale({s})">'
            f'<rect x="-14" y="-330" width="28" height="250" rx="6" fill="#6b4226"/><rect x="-20" y="-360" width="40" height="40" rx="8" fill="#4a2c17"/>'
            f'<ellipse cx="0" cy="-40" rx="78" ry="64" fill="#d4892a"/><ellipse cx="0" cy="40" rx="98" ry="86" fill="#d4892a"/>'
            f'<circle cx="0" cy="0" r="28" fill="#3d2410"/><rect x="-30" y="60" width="60" height="12" rx="4" fill="#3d2410"/>'
            + "".join(f'<line x1="{-9+i*6}" y1="-350" x2="{-9+i*6}" y2="66" stroke="#f1e3c6" stroke-width="1.6"/>' for i in range(4)) + '</g>')


# ================================================================== sacred, new
def krishna_flute():
    sky = bg_rect("kf", [(0, "#1b2a4a"), (.45, "#5b4b8a"), (.75, "#e07a5f"), (1, "#f2cc8f")])
    moon = glow(820, 420, 220, "#fff6d8", .7, "kfm") + '<circle cx="820" cy="420" r="70" fill="#fff4d6"/>'
    river = (f'<defs>{lin("kfr", [(0, "#4f6d9a"), (1, "#22355c")])}</defs><path d="M0 1150 Q540 1100 1080 1160 L1080 1920 L0 1920 Z" fill="url(#kfr)"/>')
    shimmer = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="5" rx="2" fill="#fff6d8" opacity=".5"/>' for x, y, w in [(560, 1230, 120), (620, 1300, 90), (500, 1380, 150), (700, 1460, 70), (580, 1540, 110)])
    bank = '<path d="M0 1180 Q300 1120 620 1190 L620 1260 Q300 1240 0 1290 Z" fill="#2d4a2b"/>'
    trunk = '<path d="M150 1200 Q170 900 120 700 L200 700 Q230 900 230 1200 Z" fill="#4a2f1c"/><path d="M170 820 Q260 760 330 700" stroke="#4a2f1c" stroke-width="26" fill="none"/>'
    leaves = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [(160, 620, 170, "#2f5d3a"), (320, 640, 140, "#3b7046"), (60, 700, 120, "#2a5233"), (250, 520, 130, "#3f7a4b"), (380, 560, 100, "#2f5d3a")])
    K = krishna(560, 1240, 1.0, pose="flute")
    notes = "".join(note(x, y, s, "#ffe9a8") for x, y, s in [(780, 760, .9), (860, 660, .7), (920, 560, .8), (980, 460, .6)])
    cow = ('<g transform="translate(860 1230) scale(.9)"><ellipse cx="0" cy="-70" rx="110" ry="58" fill="#f4efe6"/><circle cx="-40" cy="-80" r="20" fill="#8d6e63"/>'
           '<rect x="-80" y="-30" width="18" height="70" fill="#f4efe6"/><rect x="60" y="-30" width="18" height="70" fill="#f4efe6"/><rect x="-40" y="-30" width="16" height="66" fill="#e6dccf"/>'
           '<path d="M-110 -95 L-160 -110 L-170 -70 L-130 -50 Z" fill="#f4efe6"/><path d="M-150 -112 l-12 -20 M-140 -110 l4 -22" stroke="#c9b28a" stroke-width="6"/></g>')
    return [L("sky", sky), PROC("stars", type="twinkle", n=30, color=(255, 255, 255), region=(0, 0, 1080, 700)),
            L("moon", moon, pivot=(820, 420), pulse=(.04, 3.5, 0)), L("river", river), L("shimmer", shimmer, bobx=(14, 2.6, 0), alpha=(.4, 1.6)),
            L("bank", bank), L("trunk", trunk), L("leaves", leaves, pivot=(230, 1200), sway=(1.4, 3.8, 0)),
            L("cow", cow, pivot=(860, 1230), breathe=(.02, 3.0)),
            L("k_hair", K.parts["hair"], pivot=K.piv["neck"], sway=(1.5, 3.4, 0)),
            L("k_body", K.parts["body"], pivot=(560, 1240), sway=(1.2, 3.4, 0)),
            L("k_head", K.parts["head"], pivot=K.piv["neck"], sway=(3, 3.4, 0)),
            L("k_feather", K.parts["feather"], pivot=K.piv["feather"], sway=(7, 2.2, 0)),
            L("k_arm_l", K.parts["arm_rest"], pivot=K.piv["neck"], sway=(3, 3.4, 0)),
            L("k_arm_r", K.parts["arm_bless"], pivot=K.piv["neck"], sway=(3, 3.4, 0)),
            L("notes", notes, drift=(16, -40), alpha=(.3, 1.4)),
            PROC("fireflies", type="fireflies", n=24, color=(255, 236, 160), region=(0, 600, 1080, 1300))]


def conch_dawn():
    sky = bg_rect("cd", [(0, "#ffb88c"), (.5, "#ffd6a5"), (1, "#fff1d6")])
    sun = glow(540, 1040, 480, "#fff3c4", .95, "cds") + '<circle cx="540" cy="1040" r="160" fill="#fff6d8"/>'
    rnd = random.Random(21)
    def army(yy, sc, col):
        f = []
        for i in range(24):
            x = i * 52 - 60 + rnd.uniform(-10, 10)
            h = rnd.uniform(110, 190) * sc
            f.append(f'<rect x="{x:.0f}" y="{yy-h:.0f}" width="{4*sc:.1f}" height="{h:.0f}" fill="{col}"/>')
            if i % 4 == 0:
                f.append(f'<path d="M{x+4*sc:.0f} {yy-h:.0f} q{30*sc:.0f} {6*sc:.0f} {40*sc:.0f} 0 q-{6*sc:.0f} {12*sc:.0f} -{40*sc:.0f} {14*sc:.0f}Z" fill="{col}"/>')
        f.append(f'<rect x="-60" y="{yy}" width="1200" height="80" fill="{col}"/>')
        return "".join(f)
    ground = '<rect y="1180" width="1080" height="740" fill="#8c5a3c"/>'
    arm = ('<path d="M1200 1500 Q900 1300 760 1060" stroke="#3f78c8" stroke-width="70" stroke-linecap="round" fill="none"/>'
           '<rect x="740" y="1030" width="80" height="26" rx="10" fill="#f0c24b" transform="rotate(-50 780 1043)"/>')
    conch = ('<g transform="translate(660 880) rotate(-35)">'
             '<path d="M-150 0 Q-120 -110 0 -120 Q140 -110 170 -20 Q180 60 90 90 Q-20 120 -150 0 Z" fill="#fffaf0" stroke="#e6d5bd" stroke-width="6"/>'
             '<path d="M-150 0 Q-60 -40 40 -30 Q120 -20 170 -20" stroke="#f6c7b6" stroke-width="14" fill="none"/>'
             '<path d="M60 40 q30 -30 60 0 q-30 30 -60 0" stroke="#e6d5bd" stroke-width="6" fill="none"/>'
             '<path d="M100 30 q14 -14 28 0" stroke="#e6d5bd" stroke-width="5" fill="none"/>'
             '<rect x="-60" y="-118" width="120" height="16" rx="6" fill="#f0c24b"/></g>')
    banners = "".join(f'<g><rect x="{x}" y="{y}" width="8" height="200" fill="#5e2338"/><path d="M{x+8} {y} q60 -10 90 30 q-40 20 -90 26Z" fill="{c}"/></g>' for x, y, c in [(120, 840, "#e76f51"), (300, 880, "#e9c46a"), (920, 860, "#2a9d8f")])
    birds = "".join(f'<path d="M{x} {y} q12 -10 24 0 q12 -10 24 0" stroke="#7a3b2e" stroke-width="5" fill="none"/>' for x, y in [(180, 420), (250, 380), (320, 440), (760, 330)])
    return [L("sky", sky), L("sun", sun, pivot=(540, 1040), pulse=(.03, 3, 0)), L("birds", birds, drift=(30, -10), bob=(6, 1.3, 0)),
            L("army_far", army(1120, .6, "#b07055"), bobx=(5, 7, 0)), L("ground", ground), L("army", army(1200, .9, "#6d3a2c"), bobx=(8, 6, 1)),
            L("banners", banners, pivot=(500, 1040), sway=(1.5, 1.6, 0)),
            PROC("waves", type="breath", center=(560, 760)),
            L("arm", arm, pivot=(1200, 1500), sway=(1.2, 2.6, 0)), L("conch", conch, pivot=(1200, 1500), sway=(1.2, 2.6, 0), bob=(4, 1.3, 0)),
            PROC("dust", type="dust", n=40, color=(255, 230, 200), region=(0, 900, 1080, 1500))]


def chariot_run():
    sky = bg_rect("cr", [(0, "#8ecae6"), (1, "#ffe8c2")])
    clouds = "".join(f'<g fill="#fff" opacity=".85"><ellipse cx="{x}" cy="{y}" rx="140" ry="44"/><circle cx="{x-40}" cy="{y-24}" r="46"/><circle cx="{x+30}" cy="{y-34}" r="56"/></g>' for x, y in [(200, 360), (760, 260), (1280, 420)])
    hills = '<path d="M-300 1050 Q0 900 300 1000 Q600 880 900 990 Q1200 900 1500 1000 L1500 1200 L-300 1200 Z" fill="#c9a66b"/>'
    ground = '<rect y="1150" width="1080" height="770" fill="#d9a05b"/>'
    stripes = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="8" rx="4" fill="#b98546"/>' for x, y, w in [(-200, 1300, 260), (200, 1360, 180), (600, 1280, 220), (1000, 1340, 260), (1400, 1300, 200), (1800, 1370, 240)])
    c = chariot_parts(640, 1300, .95)
    hub = (640 + 40 * .95, 1300 - 150 * .95)
    return [L("sky", sky), L("clouds", clouds, drift=(-30, 0)), L("hills", hills, drift=(-50, 0)), L("ground", ground),
            L("stripes", stripes, drift=(-420, 0)),
            L("horse2", horse(70, 1308, .92, body="#efe3cc", shade="#d2bf9f"), pivot=(160, 1308), sway=(3, .5, .25), bob=(9, .5, .25)),
            L("horse1", horse(150, 1288, .92, body="#fbf4e6", shade="#e2d3b8"), pivot=(240, 1288), sway=(3, .5, 0), bob=(9, .5, 0)),
            L("flag", c["flag"], pivot=c["flag_pivot"], sway=(6, .9, 0), bob=(4, .5, 0)),
            L("arjuna", c["arjuna"], bob=(4, .5, .1)), L("chariot", c["body"], bob=(4, .5, 0)),
            L("krishna", c["krishna"], bob=(4, .5, .1)), L("k_arm", c["k_arm"], bob=(4, .5, .1)),
            L("wheel", c["wheel"], pivot=hub, rotate=-260),
            PROC("dust", type="dust", n=70, color=(240, 210, 170), region=(0, 1100, 700, 1450))]


def krishna_portrait():
    bg = bg_rect("kp", [(0, "#14213d"), (1, "#3a0ca3")])
    halo = glow(540, 900, 640, "#ffd166", .55, "kph") + '<circle cx="540" cy="920" r="300" fill="none" stroke="#ffe7a3" stroke-width="6" opacity=".6"/>'
    rays = "".join(f'<path d="M540 920 L{540+1300*math.cos(math.radians(a-2)):.0f} {920+1300*math.sin(math.radians(a-2)):.0f} L{540+1300*math.cos(math.radians(a+2)):.0f} {920+1300*math.sin(math.radians(a+2)):.0f} Z" fill="#ffe7a3" opacity=".10"/>' for a in range(0, 360, 10))
    K = krishna(540, 2050, 2.0)
    petals = "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="20" fill="#ff8fab" transform="rotate({r} {x} {y})"/>' for x, y, r in [(150, 300, 20), (900, 420, -30), (250, 820, 50), (860, 1000, 10), (120, 1200, -40), (980, 1350, 70)])
    return [L("bg", bg), L("rays", rays, pivot=(540, 920), rotate=3), L("halo", halo, pivot=(540, 920), pulse=(.05, 3.2, 0)),
            L("k_hair", K.parts["hair"], pivot=K.piv["neck"], sway=(1, 4, 0)), L("k_body", K.parts["body"], pivot=(540, 2050), breathe=(.01, 4)),
            L("k_arm_rest", K.parts["arm_rest"], pivot=K.piv["arm_rest"], sway=(1.5, 4, 1)),
            L("k_head", K.parts["head"], pivot=K.piv["neck"], sway=(2, 4, 0)), L("k_feather", K.parts["feather"], pivot=K.piv["feather"], sway=(5, 2.4, 0)),
            L("k_arm", K.parts["arm_bless"], pivot=K.piv["arm_bless"], sway=(3, 2.8, 0)),
            L("petals", petals, drift=(20, 60), sway=(3, 4, 0)),
            PROC("sparks", type="sparks", n=60, color=(255, 220, 140), region=(60, 200, 1020, 1800))]


# ================================================================== everyday, for 2.40
def guitar_struggle():
    bg = room("#f6e3c8", "#e8c9a0", "#a47148", 1300) + '<rect x="620" y="260" width="360" height="430" rx="10" fill="#ffd6a5" stroke="#fff" stroke-width="16"/>' + glow(800, 470, 260, "#fff3c4", .8, "gsw")
    poster = '<rect x="140" y="320" width="300" height="400" rx="10" fill="#3d405b"/>' + text(290, 420, "LEARN", 52, "#f2cc8f") + text(290, 490, "GUITAR", 52, "#f2cc8f") + text(290, 560, "IN 30 DAYS", 34, "#e07a5f")
    stool = '<rect x="330" y="1080" width="240" height="26" rx="10" fill="#6b4226"/><rect x="350" y="1100" width="16" height="200" fill="#4a2c17"/><rect x="534" y="1100" width="16" height="200" fill="#4a2c17"/>'
    F = person(560, 1300, 1.1, pose="sit", expr="worried", shirt="#457b9d", arm_r=-70, arm_l=-30)
    gtr = guitar(470, 1050, 1.0)
    sour = note(700, 700, 1.0, "#9aa0a6") + note(780, 620, .8, "#9aa0a6") + '<path d="M820 560 l40 40 M860 560 l-40 40" stroke="#e63946" stroke-width="10" stroke-linecap="round"/>'
    return [L("bg", bg), L("poster", poster), L("stool", stool), *person_layers(F, "idle", extra={"arm_r": {"sway": (12, .35, 0)}, "head": {"sway": (4, 2, 0)}}),
            L("guitar", gtr, pivot=(470, 1050), sway=(1, 2.8, 0)), L("sour", sour, drift=(10, -30), alpha=(.3, 1.2)),
            PROC("dust", type="dust", n=20, color=(255, 246, 220), region=(500, 250, 1080, 900))]


def birthday():
    bg = room("#2b2d42", "#1d1e30", "#3d3f5c", 1240)
    banner = "".join(f'<path d="M{80+i*92} 260 l46 60 l46 -60 Z" fill="{c}"/>' for i, c in enumerate(["#e63946", "#f4a261", "#e9c46a", "#2a9d8f", "#457b9d", "#8e7dbe", "#e63946", "#f4a261", "#e9c46a", "#2a9d8f"]))
    sign = text(540, 430, "HAPPY 30TH", 72, "#f2cc8f", 800)
    balloons = "".join(f'<g><line x1="{x}" y1="{y+70}" x2="{x+10}" y2="{y+260}" stroke="#ccc" stroke-width="2"/><ellipse cx="{x}" cy="{y}" rx="50" ry="64" fill="{c}"/></g>' for x, y, c in [(120, 560, "#e63946"), (220, 620, "#2a9d8f"), (900, 560, "#f4a261"), (980, 650, "#8e7dbe")])
    F = person(540, 1500, 1.15, pose="stand", expr="sad", shirt="#e76f51", arm_l=8, arm_r=-8)
    table = '<rect x="200" y="1160" width="680" height="30" rx="8" fill="#8d5524"/><rect x="240" y="1190" width="600" height="400" fill="#6b4226"/>'
    cake = ('<rect x="390" y="1030" width="300" height="130" rx="16" fill="#f6bd60"/><rect x="390" y="1030" width="300" height="36" rx="16" fill="#fff1e6"/>'
            '<path d="M390 1066 q20 20 40 0 q20 20 40 0 q20 20 40 0 q20 20 40 0 q20 20 40 0 q20 20 40 0 q20 20 40 0 q20 20 20 0" fill="#fff1e6"/>'
            + text(540, 1135, "30", 64, "#e63946", 800) + '<rect x="480" y="970" width="14" height="60" fill="#8ecae6"/><rect x="586" y="970" width="14" height="60" fill="#8ecae6"/>')
    flames = '<ellipse cx="487" cy="958" rx="9" ry="16" fill="#ffd166"/><ellipse cx="593" cy="958" rx="9" ry="16" fill="#ffd166"/>' + glow(540, 960, 160, "#ffd166", .4, "bfl")
    thought = ('<ellipse cx="800" cy="760" rx="190" ry="90" fill="#fff"/><circle cx="660" cy="860" r="16" fill="#fff"/><circle cx="630" cy="900" r="10" fill="#fff"/>'
               + text(800, 750, "Too late", 40, "#2b2d42", 700) + text(800, 800, "to start?", 40, "#2b2d42", 700))
    return [L("bg", bg), L("banner", banner, pivot=(540, 260), sway=(1, 3, 0)), L("sign", sign), L("balloons", balloons, bob=(14, 2.4, 0), sway=(2, 3, 0), pivot=(540, 700)),
            *person_layers(F, "idle", extra={"head": {"sway": (3, 3.2, 0)}}), L("table", table), L("cake", cake),
            L("flames", flames, pivot=(540, 958), pulse=(.12, .3, 0)), L("thought", thought, pivot=(800, 760), pop=0.6, bob=(8, 2, 0))]


def race_track():
    sky = bg_rect("rt", [(0, "#a8dadc"), (1, "#f1faee")])
    stands = '<rect y="420" width="1080" height="260" fill="#457b9d"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' for x, y, c in [(i * 36 + 20, 460 + (i % 4) * 50, ["#e63946", "#f1faee", "#f4a261", "#1d3557"][i % 4]) for i in range(30)])
    track = '<path d="M-200 1920 L420 700 L660 700 L1280 1920 Z" fill="#c1440e"/>' + "".join(f'<path d="M{540+(i-2.5)*20} 700 L{540+(i-2.5)*330} 1920" stroke="#fff" stroke-width="4"/>' for i in range(6))
    grass = '<rect y="680" width="1080" height="1240" fill="#6a994e"/>'
    line_ = '<path d="M120 1500 L960 1500" stroke="#fff" stroke-width="18"/>'
    far = "".join(f'<g transform="translate({x} {y}) scale(.18)"><circle cx="0" cy="-520" r="48" fill="#c68a5e"/><rect x="-40" y="-470" width="80" height="210" rx="30" fill="{c}"/><rect x="-36" y="-262" width="30" height="250" fill="#2b2d42"/><rect x="6" y="-262" width="30" height="250" fill="#2b2d42"/></g>' for x, y, c in [(500, 820, "#2a9d8f"), (560, 790, "#e9c46a"), (600, 840, "#8e7dbe")])
    F = person(540, 1560, 1.1, pose="stand", expr="worried", shirt="#e76f51", arm_l=8, arm_r=-8)
    return [L("sky", sky), L("stands", stands, bob=(3, .8, 0)), L("grass", grass), L("track", track), L("far", far, drift=(0, -22), bob=(4, .3, 0)),
            L("line", line_), *person_layers(F, "nervous"), PROC("dust", type="dust", n=20, color=(255, 255, 255), region=(0, 300, 1080, 1200))]


def habit_calendar():
    bg = bg_rect("hc", [(0, "#e9f5db"), (1, "#cfe1b9")])
    board = '<rect x="120" y="260" width="840" height="1000" rx="24" fill="#fffdf7" stroke="#b5c99a" stroke-width="8"/><rect x="120" y="260" width="840" height="120" rx="24" fill="#718355"/>' + text(540, 340, "PRACTICE STREAK", 52, "#fff", 800)
    cells = "".join(f'<rect x="{160+(i%6)*130}" y="{420+(i//6)*160}" width="110" height="130" rx="14" fill="#f1f5e8" stroke="#cfe1b9" stroke-width="4"/>' + text(178 + (i % 6) * 130, 452 + (i // 6) * 160, str(i + 1), 26, "#87986a", 700, "start") for i in range(30))
    ticks = [L(f"tk{i}", f'<path d="M{185+(i%6)*130} {505+(i//6)*160} l22 22 l40 -46" stroke="#38a3a5" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>', pivot=(215 + (i % 6) * 130, 495 + (i // 6) * 160), pop=0.15 + i * 0.11) for i in range(26)]
    gtr = guitar(880, 1600, .7, 20)
    return [L("bg", bg), L("board", board), L("cells", cells), *ticks, L("gtr", gtr, pivot=(880, 1600), sway=(3, 2, 0)),
            PROC("sparks", type="sparks", n=30, color=(120, 200, 160), region=(120, 260, 960, 1260))]


def sapling():
    bg = room("#fdf6e3", "#f3e3c3", "#c9a37a", 1330) + '<rect x="160" y="240" width="760" height="760" rx="16" fill="#bde0fe" stroke="#fff" stroke-width="22"/><line x1="540" y1="240" x2="540" y2="1000" stroke="#fff" stroke-width="14"/>'
    sun = glow(760, 420, 260, "#fff3c4", .95, "sps") + '<circle cx="760" cy="420" r="80" fill="#ffe8a3"/>'
    sill = '<rect x="120" y="1000" width="840" height="40" rx="8" fill="#f8edeb"/>'
    pot = '<path d="M420 1000 L660 1000 L630 1200 L450 1200 Z" fill="#c8553d"/><rect x="400" y="980" width="280" height="40" rx="10" fill="#e07a5f"/><ellipse cx="540" cy="985" rx="120" ry="16" fill="#5c4033"/>'
    stem = '<path d="M540 985 Q520 820 550 640 Q570 520 540 420" stroke="#588157" stroke-width="18" fill="none" stroke-linecap="round"/>'
    leaf = lambda x, y, r, s: f'<ellipse cx="{x}" cy="{y}" rx="{70*s}" ry="{30*s}" fill="#6a994e" transform="rotate({r} {x} {y})"/>'
    leaves = [L(f"lf{i}", leaf(x, y, r, s), pivot=(x, y), pop=st, sway=(4, 2.4, i * .4)) for i, (x, y, r, s, st) in enumerate(
        [(480, 880, 30, .8, .6), (600, 820, -30, .9, 1.1), (490, 700, 25, 1.0, 1.6), (610, 620, -25, 1.0, 2.0), (500, 520, 20, 1.1, 2.4), (585, 450, -20, 1.0, 2.8)])]
    flower = '<circle cx="540" cy="410" r="26" fill="#ffb703"/>' + "".join(f'<ellipse cx="{540+40*math.cos(math.radians(a)):.0f}" cy="{410+40*math.sin(math.radians(a)):.0f}" rx="26" ry="16" fill="#ff8fab" transform="rotate({a} {540+40*math.cos(math.radians(a)):.0f} {410+40*math.sin(math.radians(a)):.0f})"/>' for a in range(0, 360, 45))
    days = [L("d1", text(250, 1120, "Day 1", 44, "#6b4226", 800), pop=0.3), L("d90", text(830, 1120, "Day 90", 44, "#6b4226", 800), pop=3.0)]
    return [L("bg", bg), L("sun", sun, pivot=(760, 420), pulse=(.05, 3, 0)), L("sill", sill), L("stem", stem, wipe_up=(0.3, 2.6)), *leaves,
            L("flower", flower, pivot=(540, 410), pop=3.2, sway=(4, 2, 0)), L("pot", pot), *days,
            PROC("sparks", type="sparks", n=25, color=(255, 240, 170), region=(300, 300, 800, 1000))]


def stage_show():
    bg = bg_rect("ss", [(0, "#10002b"), (1, "#240046")])
    curtain = '<path d="M0 0 L220 0 Q160 600 220 1400 L0 1400 Z" fill="#9d0208"/><path d="M1080 0 L860 0 Q920 600 860 1400 L1080 1400 Z" fill="#9d0208"/><rect width="1080" height="90" fill="#6a040f"/>'
    spot = '<path d="M440 0 L640 0 L860 1420 L220 1420 Z" fill="#fff3c4" opacity=".18"/>' + glow(540, 1350, 380, "#fff3c4", .5, "ssg")
    stage = '<rect y="1380" width="1080" height="80" fill="#7f5539"/><rect y="1460" width="1080" height="460" fill="#1b0f2e"/>'
    F = person(540, 1390, 1.05, pose="stand", expr="happy", shirt="#ffb703", arm_r=-70, arm_l=-40)
    gtr = guitar(520, 1130, .95, -60)
    heads = "".join(f'<circle cx="{x}" cy="{y}" r="44" fill="#2d1b45"/><rect x="{x-50}" y="{y+30}" width="100" height="120" rx="40" fill="#2d1b45"/>' for x, y in [(90, 1620), (260, 1660), (430, 1610), (620, 1650), (800, 1620), (980, 1660)])
    hands = "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="#3c2a5c"/>' for x, y in [(160, 1560), (340, 1590), (700, 1570), (880, 1550)])
    hearts = [L(f"h{i}", f'<path d="M{x} {y} c-20 -30 -60 -10 -40 20 l40 40 l40 -40 c20 -30 -20 -50 -40 -20Z" fill="#ff4d6d"/>', pivot=(x, y), pop=0.6 + i * .5, drift=(0, -50)) for i, (x, y) in enumerate([(200, 1300), (880, 1250), (300, 1000), (800, 950)])]
    return [L("bg", bg), L("spot", spot, pivot=(540, 0), sway=(2, 4, 0)), L("stage", stage), *person_layers(F, "happy", extra={"arm_r": {"sway": (10, .4, 0)}}),
            L("guitar", gtr, pivot=(520, 1130), sway=(2, 1.2, 0)), L("curtain", curtain), L("heads", heads, bob=(6, .7, 0)), L("hands", hands, bob=(16, .35, 0)), *hearts,
            PROC("sparks", type="sparks", n=40, color=(255, 230, 150), region=(220, 100, 860, 1400))]


# ================================================================== everyday, for 3.21
def dinner_phones():
    bg = room("#f7ede2", "#f5cac3", "#84a59d", 1400) + '<rect x="380" y="200" width="320" height="240" rx="10" fill="#fff" stroke="#c9a37a" stroke-width="10"/><path d="M400 420 L480 320 L540 380 L600 300 L680 420 Z" fill="#84a59d"/>'
    lamp = '<line x1="540" y1="0" x2="540" y2="520" stroke="#3d405b" stroke-width="6"/><path d="M440 600 L640 600 L590 520 L490 520 Z" fill="#f2cc8f"/>' + glow(540, 640, 300, "#fff3c4", .6, "dpl")
    people = []
    for i, (x, sh, sex, hs, sc) in enumerate([(230, "#457b9d", "m", 1.0, 1.0), (850, "#e07a5f", "f", 1.0, 1.0), (540, "#2a9d8f", "m", 1.35, .72)]):
        F = person(x, 1620 if sc == 1.0 else 1560, sc, pose="stand", expr="neutral", shirt=sh, sex=sex, arm_r=-118, arm_l=10, head_scale=hs)
        hx, hy = hand_pos(F, "arm_r", -118)
        ph = f'<rect x="{hx-26}" y="{hy-60}" width="52" height="92" rx="10" fill="#1b1b22"/><rect x="{hx-21}" y="{hy-54}" width="42" height="78" rx="6" fill="#9ad1ff"/>' + glow(hx, hy - 40, 150, "#7fc8ff", .45, f"dg{i}")
        people += person_layers(F, "idle", prefix=f"p{i}", t0=i * .7, extra={"head": {"sway": (1.5, 4, i)}}) + [L(f"ph{i}", ph, pivot=F.piv["arm_r"], sway=(3, 2.8, 1.4 + i))]
    table = '<rect x="40" y="1330" width="1000" height="40" rx="10" fill="#bc6c25"/><rect x="40" y="1370" width="1000" height="560" fill="#a0522d"/>'
    plates = "".join(f'<ellipse cx="{x}" cy="1320" rx="90" ry="20" fill="#fff"/><ellipse cx="{x}" cy="1312" rx="50" ry="12" fill="#e9c46a"/>' for x in (230, 540, 850))
    steam = "".join(f'<path d="M{x} 1290 q12 -20 0 -40 q-12 -20 0 -40" stroke="#fff" stroke-width="5" fill="none" opacity=".6"/>' for x in (230, 540, 850))
    return [L("bg", bg), L("lamp", lamp, pivot=(540, 0), sway=(1, 4, 0)), *people, L("table", table), L("plates", plates), L("steam", steam, drift=(0, -30), alpha=(.2, 1.4))]


def parent_kid():
    bg = room("#e0fbfc", "#c2dfe3", "#9db4c0", 1380) + '<rect x="660" y="300" width="300" height="420" rx="10" fill="#fff" stroke="#9db4c0" stroke-width="12"/>' + glow(810, 510, 220, "#fff8e1", .7, "pkw")
    rug = '<ellipse cx="660" cy="1500" rx="360" ry="70" fill="#ee6c4d" opacity=".7"/>'
    toys = '<rect x="860" y="1440" width="70" height="70" rx="8" fill="#ffd166"/><circle cx="980" cy="1490" r="30" fill="#118ab2"/><rect x="900" y="1395" width="50" height="50" rx="6" fill="#06d6a0"/>'
    P1 = person(300, 1480, 1.15, pose="stand", expr="angry", shirt="#3d5a80", arm_r=-150, arm_l=-60)
    hx, hy = hand_pos(P1, "arm_r", -150)
    ph = f'<rect x="{hx-28}" y="{hy-64}" width="56" height="98" rx="10" fill="#1b1b22"/><rect x="{hx-23}" y="{hy-58}" width="46" height="84" rx="6" fill="#9ad1ff"/>'
    K = person(700, 1500, .7, pose="sit", expr="neutral", shirt="#ee6c4d", sex="f", style="bun", arm_r=-70, arm_l=-60, head_scale=1.4)
    kx, ky = hand_pos(K, "arm_r", -70)
    tab = f'<rect x="{kx-10}" y="{ky-80}" width="120" height="90" rx="10" fill="#1b1b22" transform="rotate(-10 {kx} {ky})"/><rect x="{kx-2}" y="{ky-72}" width="104" height="74" rx="6" fill="#9ad1ff" transform="rotate(-10 {kx} {ky})"/>'
    bubble = '<rect x="80" y="520" width="520" height="150" rx="40" fill="#fff" stroke="#e63946" stroke-width="6"/><path d="M260 670 l20 60 l40 -60 Z" fill="#fff"/>' + text(340, 585, "Put that phone", 44, "#e63946", 800) + text(340, 640, "DOWN!", 44, "#e63946", 800)
    return [L("bg", bg), L("rug", rug), L("toys", toys), *person_layers(P1, "angry", prefix="p"), L("ph", ph, pivot=P1.piv["arm_r"], sway=(3, 2.8, 1.4)),
            *person_layers(K, "idle", prefix="k", t0=.5), L("tab", tab, pivot=K.piv["arm_r"], sway=(2, 2.8, 0)),
            L("bubble", bubble, pivot=(340, 600), pop=0.4, bobx=(4, .3, 0))]


def office_late():
    bg = bg_rect("ol", [(0, "#22223b"), (1, "#16161f")]) + '<rect x="60" y="160" width="960" height="520" rx="10" fill="#0d1b2a" stroke="#4a4e69" stroke-width="14"/>'
    city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{680-y}" fill="#1b263b"/>' + "".join(f'<rect x="{x+12+j*26}" y="{y+20+i*40}" width="12" height="18" fill="#ffd166" opacity="{.7 if (i+j)%3==0 else .15}"/>' for i in range(int((640-y)/40)) for j in range(int((w-20)/26))) for x, y, w in [(80, 360, 160), (260, 260, 140), (420, 420, 180), (620, 300, 160), (800, 380, 200)])
    clock = '<rect x="760" y="720" width="240" height="96" rx="14" fill="#111827"/>' + text(880, 785, "9:40 PM", 46, "#ef4444", 700, "middle", "Courier New, monospace")
    desks = []
    for i, (x, y, sc, sh) in enumerate([(240, 1180, .72, "#6c757d"), (560, 1180, .72, "#8d99ae"), (860, 1180, .72, "#adb5bd")]):
        F = person(x, y, sc, pose="sit", expr="sad", shirt=sh, arm_r=-62, arm_l=-55)
        desks += person_layers(F, "typing", prefix=f"t{i}", t0=i * .4)
        desks.append(L(f"dk{i}", f'<rect x="{x-140}" y="{y-40}" width="300" height="26" rx="6" fill="#6b705c"/><rect x="{x-20}" y="{y-140}" width="160" height="100" rx="8" fill="#2b2d42"/><rect x="{x-12}" y="{y-132}" width="144" height="84" rx="5" fill="#9ad1ff" opacity=".85"/>'))
    B = person(540, 1720, 1.15, pose="stand", expr="focused", shirt="#1d3557", arm_r=-40, arm_l=8)
    bdesk = '<rect x="140" y="1520" width="800" height="36" rx="10" fill="#495057"/><rect x="180" y="1556" width="720" height="400" fill="#343a40"/>' + '<rect x="560" y="1400" width="220" height="130" rx="10" fill="#2b2d42"/><rect x="572" y="1412" width="196" height="106" rx="6" fill="#9ad1ff"/>'
    return [L("bg", bg), L("city", city), L("clock", clock, alpha=(.75, 1)), *desks, *person_layers(B, "typing", prefix="b"), L("bdesk", bdesk),
            PROC("dust", type="dust", n=20, color=(200, 220, 255), region=(0, 700, 1080, 1500))]


def reading_together():
    bg = room("#fefae0", "#faedcd", "#d4a373", 1420) + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>' for x, y, w, h, c in [(700, 300, 40, 180, "#bc6c25"), (745, 320, 34, 160, "#606c38"), (784, 290, 44, 190, "#283618"), (833, 330, 30, 150, "#dda15e"), (868, 300, 40, 180, "#e63946")]) + '<rect x="680" y="480" width="260" height="20" fill="#8d5524"/>'
    lamp = '<rect x="140" y="560" width="16" height="860" fill="#6b4226"/><path d="M80 560 L216 560 L190 470 L106 470 Z" fill="#f2cc8f"/>' + glow(148, 620, 360, "#fff3c4", .7, "rtl")
    sofa = '<rect x="180" y="1000" width="820" height="300" rx="70" fill="#a3b18a"/><rect x="140" y="1180" width="900" height="240" rx="60" fill="#588157"/>'
    P1 = person(420, 1420, 1.05, pose="sit", expr="calm", shirt="#bc4749", arm_r=-80, arm_l=-70)
    K = person(800, 1420, .7, pose="sit", expr="calm", shirt="#f4a261", sex="m", arm_r=-80, arm_l=-70, head_scale=1.4)
    def book(F, col):
        hx, hy = hand_pos(F, "arm_r", -80)
        return f'<g transform="translate({hx-30} {hy-30})"><path d="M0 0 L90 -14 L90 70 L0 84 Z" fill="{col}"/><path d="M90 -14 L180 0 L180 84 L90 70 Z" fill="{shade(col,.85)}"/><path d="M8 6 L86 -6 L86 64 L8 76 Z M94 -6 L172 6 L172 76 L94 64 Z" fill="#fffdf7"/></g>'
    page = lambda F: f'<path d="M{hand_pos(F,"arm_r",-80)[0]+60} {hand_pos(F,"arm_r",-80)[1]-36} L{hand_pos(F,"arm_r",-80)[0]+140} {hand_pos(F,"arm_r",-80)[1]-24} L{hand_pos(F,"arm_r",-80)[0]+140} {hand_pos(F,"arm_r",-80)[1]+46} L{hand_pos(F,"arm_r",-80)[0]+60} {hand_pos(F,"arm_r",-80)[1]+34} Z" fill="#fff8e7"/>'
    cat = '<g transform="translate(960 1420)"><ellipse cx="0" cy="-40" rx="80" ry="40" fill="#495057"/><circle cx="-70" cy="-70" r="34" fill="#495057"/><path d="M-96 -96 l8 -30 l16 24 Z M-62 -100 l10 -28 l12 26 Z" fill="#495057"/><path d="M78 -40 q40 -20 30 -70" stroke="#495057" stroke-width="16" fill="none" stroke-linecap="round"/></g>'
    return [L("bg", bg), L("lamp", lamp, pivot=(148, 620), pulse=(.04, 3, 0)), L("sofa", sofa), *person_layers(P1, "idle", prefix="p"),
            L("book1", book(P1, "#bc4749"), pivot=P1.piv["arm_r"], sway=(1.5, 3, 0)), L("page1", page(P1), pivot=(hand_pos(P1, "arm_r", -80)[0] + 60, hand_pos(P1, "arm_r", -80)[1]), sway=(10, 3, 0)),
            *person_layers(K, "idle", prefix="k", t0=.6), L("book2", book(K, "#f4a261"), pivot=K.piv["arm_r"], sway=(1.5, 3, .5)),
            L("cat", cat, pivot=(960, 1420), breathe=(.06, 2.6)), PROC("dust", type="dust", n=20, color=(255, 240, 200), region=(100, 400, 700, 1200))]


def walk_kid():
    sky = bg_rect("wk", [(0, "#ffd6a5"), (1, "#fdffb6")])
    sun = glow(820, 420, 300, "#fff3c4", .9, "wks") + '<circle cx="820" cy="420" r="90" fill="#fff1c1"/>'
    trees = "".join(f'<g><rect x="{x-12}" y="{1150-h}" width="24" height="{h}" fill="#6b4226"/><circle cx="{x}" cy="{1150-h}" r="{h*.42:.0f}" fill="{c}"/><circle cx="{x+30}" cy="{1150-h+30}" r="{h*.3:.0f}" fill="{shade(c,1.1)}"/></g>' for x, h, c in [(-80, 300, "#e76f51"), (160, 340, "#f4a261"), (420, 280, "#e9c46a"), (700, 330, "#e76f51"), (960, 300, "#f4a261"), (1220, 340, "#e9c46a"), (1480, 300, "#e76f51")])
    ground = '<rect y="1150" width="1080" height="770" fill="#a7c957"/><path d="M-100 1380 Q540 1300 1180 1380 L1180 1460 L-100 1460 Z" fill="#e6c79c"/>'
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="8" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, r, c in [(120, 500, 20, "#e76f51"), (400, 700, -30, "#f4a261"), (700, 400, 40, "#e9c46a"), (950, 800, 10, "#e76f51"), (250, 1000, 60, "#f4a261")])
    P1 = person(440, 1420, 1.0, pose="walk", expr="happy", shirt="#264653", arm_l=20, arm_r=-28)
    K = person(640, 1430, .68, pose="walk", expr="happy", shirt="#e76f51", sex="f", style="bun", arm_l=28, arm_r=-20, head_scale=1.4)
    return [L("sky", sky), L("sun", sun, pivot=(820, 420), pulse=(.04, 3, 0)), L("trees", trees, drift=(-60, 0)), L("ground", ground),
            *person_layers(P1, "walk", prefix="p"), *person_layers(K, "walk", prefix="k", t0=.25), L("leaves", leaves, drift=(-30, 70), sway=(3, 3, 0))]


def mentor():
    bg = room("#edf2fb", "#d7e3fc", "#abc4ff", 1300) + '<rect x="120" y="240" width="380" height="300" rx="12" fill="#fff" stroke="#b6ccfe" stroke-width="8"/>' + text(310, 330, "Q4 PLAN", 40, "#3a506b", 800) + '<path d="M170 470 L250 420 L320 450 L420 360" stroke="#5390d9" stroke-width="10" fill="none"/>'
    desk = '<rect x="60" y="1230" width="960" height="40" rx="10" fill="#8d99ae"/><rect x="100" y="1270" width="880" height="700" fill="#6c757d"/>'
    laptop = '<path d="M400 1060 L700 1060 L680 1222 L420 1222 Z" fill="#2b2d42"/><path d="M416 1074 L684 1074 L668 1208 L432 1208 Z" fill="#9ad1ff"/><rect x="360" y="1214" width="380" height="16" rx="6" fill="#4a4e69"/>'
    J = person(300, 1235, 1.05, pose="sit", expr="focused", shirt="#f4a261", sex="f", arm_r=-62, arm_l=-55)
    M = person(820, 1500, 1.1, pose="stand", expr="happy", shirt="#3a506b", arm_r=-120, arm_l=10, flip=True)
    bulb = '<circle cx="300" cy="640" r="60" fill="#ffd166"/><rect x="278" y="696" width="44" height="34" rx="6" fill="#adb5bd"/>' + "".join(f'<line x1="{300+80*math.cos(math.radians(a)):.0f}" y1="{640+80*math.sin(math.radians(a)):.0f}" x2="{300+110*math.cos(math.radians(a)):.0f}" y2="{640+110*math.sin(math.radians(a)):.0f}" stroke="#ffd166" stroke-width="8" stroke-linecap="round"/>' for a in range(-160, 1, 40))
    return [L("bg", bg), *person_layers(J, "idle", prefix="j", extra={"head": {"sway": (4, 1.2, 0)}}), L("desk", desk), L("laptop", laptop),
            *person_layers(M, "idle", prefix="m", extra={"arm_r": {"sway": (6, 1.4, 0)}}), L("bulb", bulb, pivot=(300, 640), pop=1.2, pulse=(.06, .8, 0)),
            PROC("sparks", type="sparks", n=25, color=(255, 214, 102), region=(150, 450, 500, 800))]


NEW = {
    "krishna_flute": {"vb": FULL, "layers": krishna_flute(), "cam": {"zoom": (1.04, 1.12), "pan": ((0, 30), (0, -20))}},
    "conch_dawn": {"vb": FULL, "layers": conch_dawn(), "cam": {"zoom": (1.12, 1.04), "pan": ((30, -20), (0, 0))}},
    "chariot_run": {"vb": FULL, "layers": chariot_run(), "cam": {"zoom": (1.06, 1.10), "pan": ((-20, 0), (20, 0))}},
    "krishna_portrait": {"vb": FULL, "layers": krishna_portrait(), "cam": {"zoom": (1.02, 1.10), "pan": ((0, 0), (0, -20))}},
    "shloka_teal": {"vb": FULL, "layers": panel("#073b4c", "#021a24", "#8fd3c8"), "cam": {"zoom": (1.0, 1.04), "pan": ((0, 0), (0, 0))}},
    "takeaway_teal": {"vb": FULL, "layers": panel("#0b2e33", "#03161a", "#e9c46a"), "cam": {"zoom": (1.0, 1.04), "pan": ((0, 0), (0, 0))}},
    "shloka_plum": {"vb": FULL, "layers": panel("#3c096c", "#10002b", "#ffd166"), "cam": {"zoom": (1.0, 1.04), "pan": ((0, 0), (0, 0))}},
    "takeaway_plum": {"vb": FULL, "layers": panel("#240046", "#0b0014", "#f4a261"), "cam": {"zoom": (1.0, 1.04), "pan": ((0, 0), (0, 0))}},
    "guitar": {"vb": FULL, "layers": guitar_struggle(), "cam": {"zoom": (1.04, 1.12), "pan": ((-20, 20), (20, -10))}},
    "birthday": {"vb": FULL, "layers": birthday(), "cam": {"zoom": (1.04, 1.12), "pan": ((0, 30), (0, -10))}},
    "race_track": {"vb": FULL, "layers": race_track(), "cam": {"zoom": (1.02, 1.12), "pan": ((0, 40), (0, -20))}},
    "habit_calendar": {"vb": FULL, "layers": habit_calendar(), "cam": {"zoom": (1.04, 1.10), "pan": ((0, 20), (0, -20))}},
    "sapling": {"vb": FULL, "layers": sapling(), "cam": {"zoom": (1.06, 1.12), "pan": ((0, 20), (0, -30))}},
    "stage_show": {"vb": FULL, "layers": stage_show(), "cam": {"zoom": (1.10, 1.02), "pan": ((0, -30), (0, 0))}},
    "dinner_phones": {"vb": FULL, "layers": dinner_phones(), "cam": {"zoom": (1.04, 1.12), "pan": ((-20, 20), (20, -10))}},
    "parent_kid": {"vb": FULL, "layers": parent_kid(), "cam": {"zoom": (1.04, 1.12), "pan": ((-20, 0), (20, -10))}},
    "office_late": {"vb": FULL, "layers": office_late(), "cam": {"zoom": (1.04, 1.12), "pan": ((0, 30), (0, -10))}},
    "reading_together": {"vb": FULL, "layers": reading_together(), "cam": {"zoom": (1.04, 1.12), "pan": ((20, 20), (-20, -10))}},
    "walk_kid": {"vb": FULL, "layers": walk_kid(), "cam": {"zoom": (1.06, 1.12), "pan": ((-20, 0), (20, 0))}},
    "mentor": {"vb": FULL, "layers": mentor(), "cam": {"zoom": (1.04, 1.12), "pan": ((20, 20), (-20, -10))}},
}
SHOTS = {**V4, **NEW}
