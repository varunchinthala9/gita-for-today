"""v8 scene library: everything in art_v7 plus 32 new scenes (6 everyday + 1 sacred + 1 Krishna per reel) and 4 new
panel colour themes, for BG 2.3 (arise), 16.21 (three gates), 4.40 (doubt) and 6.32 (feel others' joy and sorrow as your own).
Also holds spare scenes drawn for this batch but not used in a reel yet (chips_midnight, energy_cans, home_meal, lights_out,
krishna_daynight, road_rage, exam_door, penalty_kick, results_refresh, court_practice, result_letter)."""
import math
from kit import person, krishna, arjuna, shade
from art_flat import W, H, lin
from art_layers import L, PROC
from art_v4 import FULL, bg_rect, person_layers, hand_pos, glow, text, room, panel, chair
from art_v6 import phone, bubble, sticky, heart, tick, flame, tree, sun_disc
from art_v7 import (ALL as V7, k_layers, a_layers, cloud, bird, mug, plant, bed, desk, laptop, mountain_range, cam, PANEL_CAM)


# ================================================================== shared helpers
def can(x, y, col="#00b4d8", s=1.0, label="ZAP"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-34" y="-130" width="68" height="130" rx="10" fill="{col}"/>'
            f'<rect x="-34" y="-130" width="68" height="14" rx="6" fill="#ced4da"/><rect x="-34" y="-14" width="68" height="14" rx="6" fill="#adb5bd"/>'
            f'<path d="M-6 -100 l-14 36 l16 0 l-10 34 l28 -44 l-16 0 l10 -26 Z" fill="#ffd60a"/>'
            + text(0, -30, label, 18, "#fff", 900) + '</g>')


def clock_face(cx, cy, r, h_ang, m_ang, rim="#4a4e69", face="#fff"):
    ticks = "".join(f'<line x1="{cx+(r-16)*math.cos(math.radians(a)):.0f}" y1="{cy+(r-16)*math.sin(math.radians(a)):.0f}" '
                    f'x2="{cx+(r-6)*math.cos(math.radians(a)):.0f}" y2="{cy+(r-6)*math.sin(math.radians(a)):.0f}" stroke="{rim}" stroke-width="5"/>' for a in range(0, 360, 30))
    hx, hy = cx + r * .5 * math.sin(math.radians(h_ang)), cy - r * .5 * math.cos(math.radians(h_ang))
    mx, my = cx + r * .75 * math.sin(math.radians(m_ang)), cy - r * .75 * math.cos(math.radians(m_ang))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{face}" stroke="{rim}" stroke-width="10"/>{ticks}'
            f'<line x1="{cx}" y1="{cy}" x2="{hx:.0f}" y2="{hy:.0f}" stroke="{rim}" stroke-width="10" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{mx:.0f}" y2="{my:.0f}" stroke="{rim}" stroke-width="6" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="8" fill="{rim}"/>')


def window(x, y, w, h, sky, frame="#fff", inner=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{sky}"/>{inner}'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="{frame}" stroke-width="16"/>'
            f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="{frame}" stroke-width="10"/>')


def table(y=1300, top="#a47148", leg="#7f5539"):
    return (f'<rect x="60" y="{y}" width="960" height="34" rx="12" fill="{top}"/>'
            f'<rect x="120" y="{y+34}" width="26" height="420" fill="{leg}"/><rect x="934" y="{y+34}" width="26" height="420" fill="{leg}"/>')


def star_dots(pts, col="#fff"):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>' for x, y, r in pts)


def lotus(x, y, s=1.0, col="#ffafcc", core="#ffd166"):
    pet = "".join(f'<ellipse cx="{x}" cy="{y-34*s}" rx="{18*s}" ry="{40*s}" fill="{shade(col, k)}" transform="rotate({a} {x} {y})"/>'
                  for a, k in [(-60, .85), (60, .85), (-30, .95), (30, .95), (0, 1.05)])
    return f'<ellipse cx="{x}" cy="{y+4*s}" rx="{70*s}" ry="{16*s}" fill="#2d6a4f"/>' + pet + f'<circle cx="{x}" cy="{y-10*s}" r="{9*s}" fill="{core}"/>'


def ball(x, y, r=46):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#212529" stroke-width="4"/>'
            f'<path d="M{x} {y-r*.38} l{r*.36} {r*.26} l-{r*.14} {r*.42} l-{r*.44} 0 l-{r*.14} -{r*.42} Z" fill="#212529"/>'
            f'<path d="M{x-r*.92} {y-r*.2} l{r*.3} {r*.1} M{x+r*.92} {y-r*.2} l-{r*.3} {r*.1} M{x-r*.5} {y+r*.82} l{r*.12} -{r*.3} M{x+r*.5} {y+r*.82} l-{r*.12} -{r*.3}" stroke="#212529" stroke-width="4"/>')


def flame_big(x, y, s=1.0, outer="#e63946", mid="#f77f00", core="#ffd166"):
    return (f'<path d="M{x} {y-170*s} Q{x+80*s} {y-70*s} {x+56*s} {y} Q{x} {y+26*s} {x-56*s} {y} Q{x-80*s} {y-70*s} {x} {y-170*s} Z" fill="{outer}"/>'
            f'<path d="M{x} {y-110*s} Q{x+46*s} {y-40*s} {x+30*s} {y} Q{x} {y+12*s} {x-30*s} {y} Q{x-46*s} {y-40*s} {x} {y-110*s} Z" fill="{mid}"/>'
            f'<ellipse cx="{x}" cy="{y-20*s}" rx="{16*s}" ry="{34*s}" fill="{core}"/>')


def car(x, y, col, s=1.0, flip=False):
    sc = -s if flip else s
    return (f'<g transform="translate({x} {y}) scale({sc} {s})"><path d="M-230 -40 L-200 -110 Q-180 -150 -120 -150 L60 -150 Q110 -150 140 -110 L190 -60 L230 -50 Q250 -44 250 -20 L250 10 L-240 10 L-240 -20 Z M-170 -110 L-150 -136 L-40 -136 L-40 -96 L-176 -96 Z M-20 -136 L60 -136 Q90 -134 116 -96 L-20 -96 Z" fill="{col}" fill-rule="evenodd"/>'
            f'<path d="M-170 -110 L-150 -136 L-40 -136 L-40 -96 L-176 -96 Z" fill="#cde6f5"/><path d="M-20 -136 L60 -136 Q90 -134 116 -96 L-20 -96 Z" fill="#cde6f5"/>'
            f'<rect x="200" y="-50" width="40" height="18" rx="6" fill="#ffd166"/><circle cx="-140" cy="12" r="44" fill="#212529"/><circle cx="-140" cy="12" r="18" fill="#adb5bd"/>'
            f'<circle cx="150" cy="12" r="44" fill="#212529"/><circle cx="150" cy="12" r="18" fill="#adb5bd"/></g>')


def chip(x, y, s=1.0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{18*s}" ry="{12*s}" fill="#f4c542" transform="rotate({(x*7)%60-30} {x} {y})"/>'


# ================================================================== reel A: BG 6.16, balance
def chips_midnight():
    bg = room("#141a2e", "#1e2640", "#2b2d42", 1400)
    fridge = ('<rect x="640" y="420" width="380" height="1000" rx="20" fill="#adb5bd"/><rect x="660" y="440" width="340" height="960" fill="#fff8e1"/>'
              + "".join(f'<rect x="660" y="{y}" width="340" height="10" fill="#e9ecef"/>' for y in (640, 860, 1080))
              + '<rect x="700" y="560" width="60" height="80" rx="8" fill="#e63946"/><rect x="800" y="780" width="120" height="80" rx="16" fill="#90be6d"/><rect x="720" y="1000" width="80" height="80" rx="10" fill="#f9c74f"/>')
    fglow = '<path d="M660 1400 L1000 1400 L1080 1920 L300 1920 Z" fill="#fff8e1" opacity=".18"/>' + glow(830, 900, 520, "#fff8e1", .35, "cmg")
    clock = '<rect x="120" y="300" width="250" height="100" rx="14" fill="#0b0f19"/>' + text(245, 370, "12:04", 60, "#ff6b6b", 700, "middle", "Courier New, monospace")
    F = person(400, 1700, 1.1, pose="sit", expr="neutral", shirt="#7209b7", arm_r=-55, arm_l=-20)
    hx, hy = hand_pos(F, "arm_r", -55)
    stool = '<rect x="150" y="1440" width="260" height="34" rx="14" fill="#6c757d"/><rect x="180" y="1474" width="22" height="240" fill="#495057"/><rect x="360" y="1474" width="22" height="240" fill="#495057"/>'
    bag = ('<g transform="translate(560 1560) rotate(10) scale(.8)"><path d="M-110 -200 L110 -200 L130 120 L-130 120 Z" fill="#f94144"/><path d="M-110 -200 L110 -200 L104 -170 L-104 -170 Z" fill="#c1121f"/>'
           + text(0, -60, "FAMILY", 34, "#ffd166", 900) + text(0, -20, "SIZE", 40, "#fff", 900) + '<ellipse cx="0" cy="50" rx="60" ry="40" fill="#f9c74f"/></g>')
    held = chip(hx, hy - 10, 1.4)
    crumbs = "".join(chip(x, y, .6) for x, y in [(160, 1560), (520, 1600), (300, 1640), (620, 1580), (220, 1700), (700, 1660)])
    empty = "".join(f'<g transform="translate({x} 1690) rotate({r})"><path d="M-40 -60 L40 -60 L46 40 L-46 40 Z" fill="#577590"/></g>' for x, r in [(820, 80), (930, 70)])
    return [L("bg", bg), L("fridge", fridge), L("fglow", fglow, alpha=(.7, 2.5)), L("clock", clock, alpha=(.6, 1.2)), L("empty", empty),
            L("stool", stool), *person_layers(F, "idle", extra={"arm_r": {"pivot": F.piv["arm_r"], "sway": (10, .9, 0)}}), L("bag", bag, pivot=(560, 1560), sway=(2, 2.4, 0)),
            L("held", chip(hx - 40, hy - 150, 1.4), pivot=F.piv["arm_r"], sway=(10, .9, 0)), L("crumbs", crumbs, pivot=(400, 1640), pop=.4),
            PROC("dust", type="dust", n=16, color=(249, 199, 79), region=(150, 1250, 700, 1650))]


def energy_cans():
    bg = bg_rect("ec", [(0, "#0f1a2b"), (1, "#1b2a41")]) + window(640, 200, 360, 440, "#0b1324", "#2c3e57", star_dots([(700, 280, 3), (900, 320, 3), (800, 500, 2)]))
    moon = '<circle cx="900" cy="420" r="40" fill="#fff4d6"/>'
    d = desk(1260, "#3d405b", "#577590")
    lap = laptop(560, 1260, "#cfe8ff", 1.3)
    code = "".join(f'<rect x="{410+(i%3)*10}" y="{1080+i*22}" width="{120+(i*53)%160}" height="10" rx="5" fill="{c}"/>' for i, c in enumerate(["#3a86ff", "#8338ec", "#ff006e", "#3a86ff", "#06d6a0"]))
    F = person(560, 1260, .95, pose="sit", expr="worried", shirt="#ef476f", sex="f", arm_r=-50, arm_l=-20)
    note = sticky(220, 560, "DUE 9AM", "#ff8fab", -6, 1.3)
    cans = [L(f"can{i}", can(x, 1258, c, 1.0), pivot=(x, 1200), pop=.3 + i * .55) for i, (x, c) in enumerate([(840, "#00b4d8"), (920, "#80ed99"), (1000, "#ffd60a")])]
    tired = text(220, 760, "4:12 AM", 46, "#90e0ef", 700, "middle", "Courier New, monospace")
    return [L("bg", bg), L("moon", moon), L("note", note, pivot=(220, 560), sway=(2, 3, 0)), L("tired", tired, alpha=(.5, 1.4)),
            *person_layers(F, "typing"), L("d", d), L("lap", lap), L("code", code, alpha=(.6, .9)), *cans,
            PROC("sparks", type="sparks", n=20, color=(144, 224, 239), region=(380, 900, 740, 1240))]


def sunday_snooze():
    bg = room("#ffe8d6", "#ffd7ba", "#b08968", 1500)
    sunwin = window(620, 200, 400, 520, "#8ecae6", "#fff", sun_disc(880, 330, 70, "#fff3b0", "#fff3c4", "ssw"))
    beam = '<path d="M620 720 L1020 720 L700 1500 L120 1500 Z" fill="#fff3c4" opacity=".28"/>'
    b = bed(40, 1500, 1000, "#bc6c25", "#fefae0")
    sleeper = ('<path d="M120 1460 Q300 1330 700 1360 Q960 1370 1030 1450 L1030 1520 L120 1520 Z" fill="#dda15e"/>'
               '<circle cx="240" cy="1380" r="62" fill="#c68a5e"/><path d="M180 1360 Q240 1290 304 1360 Q270 1330 240 1336 Q210 1330 180 1360 Z" fill="#21160f"/>'
               '<path d="M214 1392 q10 6 20 0 M252 1392 q10 6 20 0" stroke="#5a3a26" stroke-width="4" fill="none"/>')
    clock = clock_face(240, 520, 110, 70, 90)
    pm = text(240, 690, "2:15 PM", 46, "#6c584c", 800)
    ph = phone(860, 1260, 80, 140, "#ffadad") + text(860, 1180, "Snooze ×7", 34, "#d00000", 800)
    zs = [L(f"z{i}", text(320 + i * 60, 1260 - i * 70, "Z", 40 + i * 16, "#6c584c", 900), drift=(14, -20), alpha=(.2, 2 + i * .3)) for i in range(3)]
    return [L("bg", bg), L("sunwin", sunwin), L("beam", beam, alpha=(.6, 4)), L("clock", clock), L("pm", pm), L("bed", b),
            L("sleeper", sleeper, pivot=(500, 1460), breathe=(.02, 3.4)), L("ph", ph, pivot=(860, 1260), bobx=(5, .2, 0)), *zs]


def forest_ashram():
    sky = bg_rect("fa", [(0, "#ffb385"), (.45, "#ffd6a5"), (1, "#c7e8ca")])
    sun = sun_disc(540, 760, 120, "#fff4cc", "#ffe3a3", "fas")
    rays = "".join(f'<path d="M540 760 L{540+1400*math.cos(math.radians(a-1.5)):.0f} {760+1400*math.sin(math.radians(a-1.5)):.0f} L{540+1400*math.cos(math.radians(a+1.5)):.0f} {760+1400*math.sin(math.radians(a+1.5)):.0f} Z" fill="#fff" opacity=".14"/>' for a in range(180, 361, 12))
    far = "".join(tree(x, 1150, h, c, "#3e2c1c") for x, h, c in [(60, 380, "#52796f"), (200, 300, "#84a98c"), (880, 340, "#52796f"), (1020, 420, "#354f52")])
    ground = '<path d="M0 1120 Q540 1060 1080 1120 L1080 1920 L0 1920 Z" fill="#6a994e"/><path d="M0 1300 Q540 1240 1080 1300 L1080 1920 L0 1920 Z" fill="#588157"/>'
    hut = ('<rect x="560" y="1020" width="340" height="220" fill="#c9a66b"/><path d="M520 1040 L730 860 L940 1040 Z" fill="#8a5a44"/>'
           + "".join(f'<line x1="{730+(x-730)*.0}" y1="860" x2="{x}" y2="1040" stroke="#6b4226" stroke-width="3"/>' for x in range(540, 941, 40))
           + '<rect x="690" y="1110" width="80" height="130" rx="40" fill="#5c3d2e"/>')
    altar = '<path d="M240 1420 L440 1420 L410 1500 L270 1500 Z" fill="#9c6644"/><rect x="230" y="1400" width="220" height="24" fill="#7f5539"/>'
    fire = flame_big(340, 1400, .9, "#f77f00", "#fcbf49", "#fff3b0") + glow(340, 1340, 220, "#ffb347", .55, "faf")
    smoke = "".join(f'<circle cx="{340+dx}" cy="{1180-i*90}" r="{30+i*12}" fill="#fff" opacity="{.28-i*.05:.2f}"/>' for i, dx in enumerate([0, 20, -10, 30]))
    deer = ('<g transform="translate(820 1500)"><ellipse cx="0" cy="0" rx="90" ry="44" fill="#b5651d"/><rect x="-70" y="20" width="14" height="100" fill="#8b4513"/><rect x="-30" y="20" width="14" height="100" fill="#8b4513"/>'
            '<rect x="30" y="20" width="14" height="100" fill="#8b4513"/><rect x="60" y="20" width="14" height="100" fill="#8b4513"/><path d="M70 -20 L110 -110 L140 -100 L104 -10 Z" fill="#b5651d"/>'
            '<ellipse cx="130" cy="-116" rx="40" ry="26" fill="#b5651d"/><circle cx="140" cy="-122" r="5" fill="#212529"/><path d="M110 -136 l-20 -50 M110 -170 l-20 -10 M124 -138 l10 -54 M130 -176 l18 -8" stroke="#6b4226" stroke-width="6"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" opacity=".7"/>' for x, y in [(-40, -10), (-10, -20), (20, -8)]) + '</g>')
    return [L("sky", sky), L("rays", rays, pivot=(540, 760), rotate=2), L("sun", sun, pivot=(540, 760), pulse=(.03, 3.5, 0)), L("far", far, pivot=(540, 1150), sway=(.6, 4, 0)),
            L("ground", ground), L("hut", hut), L("smoke", smoke, drift=(8, -16), alpha=(.4, 4)), L("altar", altar), L("fire", fire, pivot=(340, 1400), pulse=(.05, .7, 0)),
            L("deer", deer, pivot=(820, 1500), bob=(3, 2.5, 0)), PROC("sparks", type="sparks", n=24, color=(255, 200, 120), region=(260, 1100, 420, 1400)),
            PROC("dust", type="dust", n=24, color=(255, 245, 220), region=(0, 700, 1080, 1500))]


def krishna_daynight():
    day = f'<defs>{lin("kdd", [(0, "#4ea8de"), (1, "#bde0fe")])}{lin("kdn", [(0, "#0b132b"), (1, "#3a506b")])}</defs><rect x="0" y="0" width="540" height="1920" fill="url(#kdd)"/><rect x="540" y="0" width="540" height="1920" fill="url(#kdn)"/>'
    sun = sun_disc(250, 380, 90, "#fff3b0", "#fff3c4", "kds")
    moon = glow(830, 380, 220, "#e0e1dd", .35, "kdm") + '<circle cx="830" cy="380" r="80" fill="#f8f9fa"/><circle cx="800" cy="360" r="14" fill="#dee2e6"/><circle cx="850" cy="410" r="10" fill="#dee2e6"/>'
    beam = '<rect x="536" y="0" width="8" height="1300" fill="#ffd166" opacity=".7"/>'
    ground = '<path d="M-100 1300 Q540 1220 1180 1300 L1180 1920 L-100 1920 Z" fill="#6a994e"/><path d="M540 1260 Q860 1250 1180 1300 L1180 1920 L540 1920 Z" fill="#2d4a3e" opacity=".55"/>'
    mat = '<ellipse cx="540" cy="1700" rx="300" ry="60" fill="#bc4749"/><ellipse cx="540" cy="1700" rx="240" ry="40" fill="#f2e8cf" opacity=".4"/>'
    K = krishna(380, 1640, 1.0, pose="bless")
    A = arjuna(780, 1660, .85, flip=True)
    tags = [L("t_food", '<rect x="90" y="560" width="300" height="80" rx="40" fill="#fff" fill-opacity=".85"/>' + text(240, 614, "food", 38, "#bc4749", 800), pivot=(240, 600), pop=.8, bob=(5, 2.2, 0)),
            L("t_sleep", '<rect x="690" y="560" width="300" height="80" rx="40" fill="#fff" fill-opacity=".85"/>' + text(840, 614, "sleep", 38, "#3a506b", 800), pivot=(840, 600), pop=1.4, bob=(5, 2.2, .5)),
            L("t_bal", '<rect x="370" y="760" width="340" height="90" rx="45" fill="#ffd166"/>' + text(540, 820, "balance", 44, "#5a3e00", 900), pivot=(540, 805), pop=2.2)]
    return [L("day", day), L("sun", sun, pivot=(250, 380), pulse=(.04, 3, 0)), L("moon", moon, pivot=(830, 380), pulse=(.03, 4, 0)),
            PROC("stars", type="twinkle", n=26, color=(255, 255, 255), region=(560, 60, 1060, 1100)), L("beam", beam, alpha=(.5, 3)), L("ground", ground), L("mat", mat),
            *a_layers(A), *k_layers(K, (380, 1640)), *tags, PROC("sparks", type="sparks", n=30, color=(255, 230, 170), region=(100, 900, 1000, 1700))]


def home_meal():
    bg = room("#fdf0d5", "#f8e1c1", "#bc6c25", 1250) + window(80, 220, 360, 460, "#a8dadc", "#fff", sun_disc(300, 340, 50, "#fff3b0", "#fff3c4", "hmw"))
    plantl = plant(900, 1250, 1.4, "#e07a5f", "#52b788")
    F = person(600, 1640, 1.05, pose="sit", expr="happy", shirt="#2a9d8f", sex="f", style="bun", arm_r=-60, arm_l=-20)
    ch = chair(600, 1640, "#6d4c41")
    t = table(1300, "#d4a373", "#a47148")
    plate = ('<ellipse cx="540" cy="1330" rx="250" ry="70" fill="#e9ecef"/><ellipse cx="540" cy="1324" rx="220" ry="56" fill="#fff"/>'
             '<ellipse cx="440" cy="1316" rx="70" ry="26" fill="#f4f1de"/><ellipse cx="560" cy="1300" rx="44" ry="18" fill="#e9c46a"/><ellipse cx="640" cy="1320" rx="50" ry="20" fill="#90be6d"/>'
             '<ellipse cx="540" cy="1346" rx="40" ry="16" fill="#e76f51"/><circle cx="420" cy="1310" r="10" fill="#fff"/>')
    steam = "".join(f'<path d="M{x} 1250 q14 -30 0 -60 q-14 -30 0 -60" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>' for x in (460, 540, 620))
    glass = '<path d="M820 1180 L900 1180 L890 1300 L830 1300 Z" fill="#caf0f8" opacity=".8"/><path d="M826 1220 L894 1220 L890 1300 L830 1300 Z" fill="#90e0ef" opacity=".8"/>'
    ok = '<circle cx="860" cy="760" r="70" fill="#2a9d8f"/>' + tick(860, 770, 1.2, "#fff", 12)
    tag = text(860, 880, "satisfied", 36, "#2a9d8f", 800)
    return [L("bg", bg), L("plant", plantl, pivot=(900, 1250), sway=(1, 3, 0)), L("ch", ch), *person_layers(F, "happy"), L("t", t), L("plate", plate), L("glass", glass),
            L("steam", steam, drift=(0, -14), alpha=(.3, 2)), L("ok", ok, pivot=(860, 760), pop=1.6), L("tag", tag, pivot=(860, 870), pop=2.0)]


def lights_out():
    bg = room("#1d2d44", "#15243a", "#3e5c76", 1450) + window(640, 220, 360, 460, "#0d1b2a", "#3e5c76", star_dots([(700, 300, 3), (950, 280, 2), (760, 560, 2), (930, 600, 3)]))
    moon = '<circle cx="840" cy="400" r="54" fill="#fff4d6"/><circle cx="866" cy="384" r="48" fill="#0d1b2a"/>'
    shelf = '<rect x="90" y="760" width="320" height="18" fill="#748cab"/>' + phone(250, 712, 52, 90, "#1b1b22") + '<rect x="244" y="760" width="12" height="80" fill="#adb5bd"/><path d="M250 840 q0 60 -60 80" stroke="#adb5bd" stroke-width="5" fill="none"/>'
    charge = '<circle cx="290" cy="680" r="20" fill="#06d6a0"/>' + text(290, 688, "⚡", 22, "#fff", 900)
    clock = '<rect x="110" y="900" width="230" height="84" rx="14" fill="#0b0f19"/>' + text(225, 960, "10:30", 50, "#80ffdb", 700, "middle", "Courier New, monospace")
    b = bed(260, 1500, 780, "#4361ee", "#e0fbfc")
    F = person(700, 1520, 1.0, pose="sit", expr="calm", shirt="#f4a261", arm_r=-75, arm_l=-40)
    hx, hy = hand_pos(F, "arm_r", -75)
    book = f'<path d="M{hx-90} {hy-60} L{hx} {hy-40} L{hx+90} {hy-60} L{hx+90} {hy+40} L{hx} {hy+60} L{hx-90} {hy+40} Z" fill="#e63946"/><path d="M{hx-80} {hy-50} L{hx} {hy-32} L{hx} {hy+52} L{hx-80} {hy+34} Z" fill="#fff"/><path d="M{hx+80} {hy-50} L{hx} {hy-32} L{hx} {hy+52} L{hx+80} {hy+34} Z" fill="#fff"/>'
    lamp = '<rect x="140" y="1360" width="12" height="100" fill="#adb5bd"/><path d="M90 1360 L200 1360 L180 1290 L110 1290 Z" fill="#ffd6a5"/>' + glow(146, 1340, 260, "#ffd6a5", .5, "log")
    blanket = '<path d="M300 1520 Q640 1470 1040 1510 L1040 1620 L300 1620 Z" fill="#3a0ca3"/>'
    return [L("bg", bg), L("moon", moon), L("shelf", shelf), L("charge", charge, pivot=(290, 680), pulse=(.08, 1.6, 0)), L("clock", clock), L("lamp", lamp, alpha=(.85, 3)),
            L("bed", b), *person_layers(F, "idle", extra={"head": {"pivot": F.piv["neck"], "sway": (1.5, 4.5, 0)}}), L("book", book, pivot=F.piv["arm_r"], sway=(1.5, 4, 0)), L("blanket", blanket)]


def morning_stretch():
    bg = room("#fff1e6", "#ffe5d9", "#d6a77a", 1450)
    win = window(200, 180, 680, 760, "#ffcfd2", "#fff", sun_disc(540, 700, 120, "#fff3b0", "#ffd6a5", "msw")
                 + '<path d="M200 820 Q400 740 540 790 Q700 740 880 800 L880 940 L200 940 Z" fill="#b5838d"/>')
    beam = '<path d="M200 940 L880 940 L1080 1920 L0 1920 Z" fill="#fff3c4" opacity=".2"/>'
    F = person(540, 1720, 1.15, pose="stand", expr="happy", shirt="#f15bb5", sex="f", style="bun", arm_r=-165, arm_l=165)
    mat = '<rect x="240" y="1700" width="600" height="50" rx="12" fill="#00bbf9"/>'
    plants = plant(130, 1450, 1.3, "#e76f51", "#52b788") + plant(960, 1450, 1.1, "#9c6644", "#2d6a4f")
    birds = "".join(bird(x, y, 1.0, "#6d597a") for x, y in [(380, 420), (440, 380), (640, 460)])
    return [L("bg", bg), L("win", win), L("birds", birds, drift=(16, -6), bob=(6, 1.2, 0)), L("beam", beam, alpha=(.6, 4)), L("plants", plants, pivot=(540, 1450), sway=(.8, 3, 0)),
            L("mat", mat), *person_layers(F, "happy", extra={"arm_r": {"pivot": F.piv["arm_r"], "sway": (8, 2.4, 0)}, "arm_l": {"pivot": F.piv["arm_l"], "sway": (8, 2.4, 0)}}),
            PROC("dust", type="dust", n=30, color=(255, 240, 210), region=(200, 900, 900, 1700))]


# ================================================================== reel B: BG 16.21, three gates
def road_rage():
    sky = bg_rect("rr", [(0, "#ffbe76"), (1, "#f9e0c0")])
    city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1150-y}" fill="{c}"/>' for x, y, w, c in [(0, 560, 200, "#c9ada7"), (210, 460, 160, "#9a8c98"), (380, 620, 220, "#c9ada7"), (610, 500, 170, "#9a8c98"), (790, 580, 290, "#c9ada7")])
    road = '<rect y="1150" width="1080" height="770" fill="#495057"/>' + "".join(f'<rect x="{x}" y="1500" width="120" height="16" fill="#f8f9fa"/>' for x in range(0, 1080, 220)) + '<rect y="1140" width="1080" height="20" fill="#adb5bd"/>'
    car1 = '<rect x="60" y="1540" width="780" height="80" rx="20" fill="#343a40"/>' + car(420, 1540, "#e63946", 1.6).replace('fill="#cde6f5"', 'fill="#cde6f5" fill-opacity=".3"')
    car2 = car(830, 1330, "#4361ee", .7)
    F = person(599, 1779, .9, pose="sit", expr="angry", shirt="#f1faee", arm_r=-20, arm_l=-10)
    honk = bubble(560, 1020, 360, 140, ["HONK!!"], "#d00000", "#d00000", 60)
    hcx, hcy = F.piv["head_c"]
    steam = "".join(f'<path d="M{hcx+dx} {hcy-50} q12 -20 0 -40 q-12 -20 0 -40" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>' for dx in (-26, 0, 26))
    marks = '<path d="M840 1300 l40 -30 M860 1340 l50 -10 M850 1380 l40 20" stroke="#d00000" stroke-width="8" stroke-linecap="round"/>'
    return [L("sky", sky), L("city", city), L("road", road), L("car2", car2, pivot=(820, 1340), bobx=(30, 2, 0)), *[l for l in person_layers(F, "angry", prefix="f") if not l["id"].endswith("legs")],
            L("car1", car1, pivot=(420, 1540), bob=(3, .3, 0)), L("steam", steam, drift=(0, -14), alpha=(.2, .8)), L("marks", marks, alpha=(.2, .5)),
            L("honk", honk, pivot=(560, 1020), pop=.4, bobx=(6, .25, 0))]


def trade_chart():
    bg = bg_rect("tc", [(0, "#0b090a"), (1, "#161a1d")])
    mon = '<rect x="90" y="260" width="900" height="640" rx="24" fill="#212529"/><rect x="116" y="286" width="848" height="588" rx="10" fill="#0d1117"/><rect x="500" y="900" width="80" height="120" fill="#343a40"/><rect x="380" y="1010" width="320" height="24" rx="10" fill="#343a40"/>'
    grid = "".join(f'<line x1="130" y1="{y}" x2="950" y2="{y}" stroke="#21262d" stroke-width="2"/>' for y in range(340, 860, 80))
    candles = ""
    vals = [360, 420, 400, 470, 450, 520, 500, 580, 560, 640, 620, 700, 680, 760]
    for i in range(len(vals) - 1):
        x = 160 + i * 58
        a, b2 = vals[i], vals[i + 1]
        up = b2 < a
        col = "#2ea043" if (i % 3 == 1) else "#f85149"
        top, bot = min(a, b2) - 20, max(a, b2) + 20
        candles += f'<line x1="{x+16}" y1="{top}" x2="{x+16}" y2="{bot}" stroke="{col}" stroke-width="4"/><rect x="{x}" y="{min(a,b2)}" width="32" height="{abs(a-b2)+8}" fill="{col}"/>'
    line = '<path d="M160 360 L940 820" stroke="#f85149" stroke-width="6" stroke-dasharray="20 14" opacity=".6"/>'
    loss = '<rect x="660" y="320" width="270" height="90" rx="14" fill="#f85149"/>' + text(795, 382, "−42%", 56, "#fff", 900)
    F = person(560, 1720, 1.1, pose="stand", expr="worried", shirt="#6c757d", arm_r=-30, arm_l=30)
    note = sticky(180, 1180, "1 MORE", "#ffd166", -8, 1.2)
    glowm = glow(540, 600, 600, "#f85149", .18, "tcg")
    return [L("bg", bg), L("glowm", glowm, alpha=(.5, 1.2)), L("mon", mon), L("grid", grid), L("candles", candles, wipe=(.1, 2.4)), L("line", line, wipe=(.6, 2.0)),
            L("loss", loss, pivot=(795, 365), pop=1.8, pulse=(.04, .8, 0)), L("note", note, pivot=(180, 1180), sway=(3, 2, 0)), *person_layers(F, "nervous", prefix="f")]


def phone_upgrade():
    bg = room("#e0e1dd", "#c9cbd0", "#778da9", 1450)
    board = ('<rect x="100" y="180" width="880" height="620" rx="30" fill="#1b263b"/><defs>' + lin("pub", [(0, "#7209b7"), (1, "#f72585")]) + '</defs>'
             '<rect x="130" y="210" width="820" height="560" rx="20" fill="url(#pub)"/>' + text(360, 380, "NEW", 90, "#fff", 900) + text(360, 470, "Phone X+", 60, "#fff", 800)
             + text(360, 540, "Pre-order now", 34, "#ffd6ff", 600)
             + '<rect x="660" y="260" width="200" height="420" rx="34" fill="#111"/><rect x="674" y="276" width="172" height="388" rx="24" fill="#4cc9f0"/><circle cx="760" cy="420" r="60" fill="#f72585" opacity=".7"/>')
    shine = glow(760, 470, 260, "#fff", .25, "pus")
    F = person(400, 1760, 1.1, pose="stand", expr="neutral", shirt="#ffb703", arm_r=-40, arm_l=10)
    hx, hy = hand_pos(F, "arm_r", -40)
    box = f'<rect x="{hx-10}" y="{hy-70}" width="140" height="190" rx="12" fill="#fff" stroke="#adb5bd" stroke-width="4"/>' + text(hx + 60, hy + 30, "NEW", 26, "#212529", 900)
    tag = '<rect x="640" y="1060" width="380" height="96" rx="48" fill="#fff"/>' + text(830, 1122, "bought: 3 days ago", 32, "#6c757d", 700)
    thought = bubble(680, 900, 300, 110, ["next one…"], "#7209b7", "#7209b7", 40)
    return [L("bg", bg), L("board", board), L("shine", shine, pivot=(760, 470), pulse=(.06, 2, 0)), *person_layers(F, "idle", prefix="f"),
            L("box", box, pivot=F.piv["arm_r"], sway=(2, 3, 0)), L("tag", tag, pivot=(830, 1108), pop=.6), L("thought", thought, pivot=(680, 900), pop=1.6, bob=(6, 2, 0))]


def three_gates():
    sky = bg_rect("tg", [(0, "#2b1d3a"), (.5, "#6d3b54"), (.85, "#c2675a"), (1, "#e9a46a")])
    moon = glow(540, 360, 260, "#ffe8d6", .35, "tgm") + '<circle cx="540" cy="360" r="60" fill="#ffe8d6"/>'
    ground = '<rect y="1300" width="1080" height="620" fill="#3c2a2a"/><path d="M380 1920 L500 1340 L580 1340 L700 1920 Z" fill="#6b4f45"/>'
    wall = '<rect x="0" y="900" width="1080" height="420" fill="#5a3a3a"/><rect x="0" y="880" width="1080" height="30" fill="#7a4e48"/>'
    gates = ""
    for x, c in [(200, "#e63946"), (540, "#ff7b00"), (880, "#9d4edd")]:
        gates += (f'<path d="M{x-120} 1320 L{x-120} 1000 Q{x} 820 {x+120} 1000 L{x+120} 1320 Z" fill="#2a1a1a"/>'
                  f'<path d="M{x-90} 1320 L{x-90} 1020 Q{x} 880 {x+90} 1020 L{x+90} 1320 Z" fill="{c}" opacity=".35"/>'
                  f'<path d="M{x-140} 1000 Q{x} 790 {x+140} 1000" stroke="#c9a227" stroke-width="16" fill="none"/>'
                  f'<rect x="{x-150}" y="1000" width="30" height="320" fill="#7a4e48"/><rect x="{x+120}" y="1000" width="30" height="320" fill="#7a4e48"/>')
    glows = "".join(glow(x, 1150, 200, c, .45, f"tgg{i}") for i, (x, c) in enumerate([(200, "#e63946"), (540, "#ff7b00"), (880, "#9d4edd")]))
    labels = [L(f"lb{i}", f'<rect x="{x-100}" y="1360" width="200" height="70" rx="35" fill="#1a0f0f" fill-opacity=".8" stroke="{c}" stroke-width="5"/>' + text(x, 1408, lab, 34, "#fff", 800), pivot=(x, 1395), pop=.6 + i * .6)
              for i, (x, c, lab) in enumerate([(200, "#e63946", "desire"), (540, "#ff7b00", "anger"), (880, "#9d4edd", "greed")])]
    lamps = "".join(f'<rect x="{x-14}" y="1260" width="28" height="60" fill="#c9a227"/>' + flame(x, 1262, 1.5) for x in (370, 710))
    mist = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="34" fill="#fff" opacity=".18"/>' for x, y, rx in [(200, 1320, 300), (760, 1340, 340)])
    return [L("sky", sky), PROC("stars", type="twinkle", n=24, color=(255, 255, 255), region=(0, 0, 1080, 700)), L("moon", moon, pivot=(540, 360), pulse=(.03, 4, 0)),
            L("wall", wall), L("ground", ground), L("glows", glows, alpha=(.4, 2.2)), L("gates", gates), L("lamps", lamps), *labels, L("mist", mist, bobx=(40, 7, 0), alpha=(.5, 5))]


def krishna_three_flames():
    sky = bg_rect("ktf", [(0, "#14213d"), (.55, "#3d2c5e"), (1, "#f6bd60")])
    sun = sun_disc(800, 1080, 120, "#fff3d6", "#ffd6a5", "ktfs")
    ground = '<path d="M-100 1260 Q540 1180 1180 1260 L1180 1920 L-100 1920 Z" fill="#5e503f"/><path d="M-100 1420 Q540 1360 1180 1430 L1180 1920 L-100 1920 Z" fill="#463f3a"/>'
    K = krishna(560, 1660, 1.0, pose="bless")
    A = arjuna(880, 1680, .82, flip=True)
    fl = []
    for i, (x, y, lab, c) in enumerate([(150, 820, "desire", "#e63946"), (330, 620, "anger", "#d62828"), (150, 420, "greed", "#9d0208")]):
        fl.append(L(f"fl{i}", f'<rect x="{x-60}" y="{y-10}" width="120" height="20" rx="8" fill="#3c2f2f"/>' + flame_big(x, y - 10, .7, c, "#f77f00", "#ffd166"), pivot=(x, y), pulse=(.08, .6 + i * .1, i * .2), alpha=(.15, 3 + i)))
        fl.append(L(f"fll{i}", text(x, y + 60, lab, 34, "#ffe8d6", 800), pivot=(x, y + 50), pop=.5 + i * .5))
    lotus_light = glow(560, 980, 260, "#fff3b0", .5, "ktfl")
    return [L("sky", sky), PROC("stars", type="twinkle", n=20, color=(255, 255, 255), region=(0, 0, 1080, 600)), L("sun", sun, pivot=(800, 1080), pulse=(.03, 3, 0)), L("ground", ground),
            L("lotus_light", lotus_light, pivot=(560, 980), pulse=(.06, 3, 0)), *fl, *a_layers(A), *k_layers(K, (560, 1660)),
            PROC("sparks", type="sparks", n=30, color=(255, 220, 160), region=(300, 800, 1000, 1700))]


def count_breath():
    bg = bg_rect("cb", [(0, "#d8f3dc"), (1, "#b7e4c7")])
    rings = "".join(f'<circle cx="540" cy="900" r="{r}" fill="none" stroke="#fff" stroke-width="5" opacity=".5"/>' for r in (260, 360))
    F = person(640, 1500, 1.15, pose="sit", expr="calm", shirt="#40916c", arm_r=-40, arm_l=-30)
    stool = '<rect x="380" y="1500" width="380" height="40" rx="16" fill="#95d5b2"/><rect x="420" y="1540" width="300" height="300" fill="#74c69d"/>'
    ph = phone(860, 1480, 90, 150, "#ffadad") + '<rect x="820" y="1430" width="80" height="20" rx="8" fill="#e63946"/>'
    unsent = text(860, 1610, "unsent", 30, "#6c757d", 700)
    nums = [L(f"n{i}", f'<circle cx="{270+i*180}" cy="360" r="70" fill="#fff" fill-opacity=".7"/>' + text(270 + i * 180, 396, str(i + 1), 100, "#2d6a4f", 900), pivot=(270 + i * 180, 360), pop=.3 + i * .9) for i in range(4)]
    label = text(540, 560, "breathe in · breathe out", 44, "#1b4332", 800)
    return [L("bg", bg), L("rings", rings, pivot=(540, 900), pulse=(.1, 4, 0)), PROC("breath", type="breath", center=(540, 900)), *nums, L("label", label, alpha=(.6, 4)),
            L("stool", stool), *person_layers(F, "idle", extra={"torso": {"pivot": F.piv["hip"], "breathe": (.04, 4)}}), L("ph", ph), L("unsent", unsent)]


def close_app():
    bg = bg_rect("ca", [(0, "#fde2e4"), (1, "#fad2e1")])
    hand = '<g transform="translate(540 1560)"><rect x="-230" y="-120" width="460" height="600" rx="150" fill="#c68a5e"/></g>'
    ph = ('<rect x="230" y="260" width="620" height="1260" rx="70" fill="#111"/><rect x="256" y="296" width="568" height="1188" rx="48" fill="#0d1117"/>'
          + text(540, 400, "TradeMax", 44, "#fff", 900)
          + '<path d="M300 760 L380 700 L440 740 L520 620 L600 660 L680 560 L780 600" stroke="#2ea043" stroke-width="8" fill="none"/>')
    dialog = ('<rect x="200" y="760" width="680" height="440" rx="40" fill="#fff"/>' + text(540, 860, "Close the app?", 48, "#212529", 900)
              + text(540, 920, "You set a limit for today.", 30, "#6c757d", 600)
              + '<rect x="250" y="1000" width="270" height="110" rx="55" fill="#e9ecef"/>' + text(385, 1068, "One more", 34, "#6c757d", 800)
              + '<rect x="560" y="1000" width="270" height="110" rx="55" fill="#2a9d8f"/>' + text(695, 1068, "Enough", 38, "#fff", 900))
    thumb = '<g transform="translate(700 1150)"><ellipse cx="0" cy="0" rx="58" ry="74" fill="#d39a6e"/><ellipse cx="-6" cy="-32" rx="36" ry="30" fill="#e0b08a"/></g>'
    jar = ('<rect x="70" y="1180" width="160" height="200" rx="30" fill="#caf0f8" opacity=".85"/><rect x="90" y="1160" width="120" height="30" rx="10" fill="#adb5bd"/>'
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="10" fill="#ffd166" stroke="#b8861f" stroke-width="3"/>' for x, y in [(130, 1360), (170, 1350), (150, 1330), (120, 1310)])
           + text(150, 1430, "enough", 28, "#2a9d8f", 800))
    return [L("bg", bg), L("hand", hand), L("ph", ph), L("dialog", dialog, pivot=(540, 980), pop=.5), L("thumb", thumb, pivot=(700, 1150), bob=(12, .9, 0), bobx=(6, 1.8, 0)),
            L("jar", jar, pivot=(150, 1380), bob=(4, 2.5, 0))]


def gratitude_list():
    bg = room("#fefae0", "#faedcd", "#d4a373", 1300) + window(660, 200, 340, 420, "#bde0fe", "#fff", sun_disc(830, 330, 50, "#fff3b0", "#fff3c4", "glw"))
    book = '<rect x="120" y="260" width="500" height="700" rx="16" fill="#fff" stroke="#ccd5ae" stroke-width="8"/><rect x="120" y="260" width="500" height="110" rx="16" fill="#e9edc9"/>' + text(370, 334, "I already have:", 44, "#606c38", 900)
    items = ["a home", "good friends", "family", "a phone that works", "today"]
    rows = [L(f"r{i}", tick(180, 448 + i * 110, .8, "#2a9d8f", 10) + text(230, 460 + i * 110, it, 38, "#283618", 700, "start"), pivot=(300, 450 + i * 110), wipe=(.3 + i * .55, .5)) for i, it in enumerate(items)]
    t = table(1300, "#bc6c25", "#99582a")
    F = person(760, 1640, 1.05, pose="sit", expr="happy", shirt="#606c38", sex="f", arm_r=-60, arm_l=-20)
    hx, hy = hand_pos(F, "arm_r", -60)
    ch = chair(760, 1640, "#99582a")
    pen = f'<rect x="{hx-6}" y="{hy-60}" width="12" height="80" rx="4" fill="#283618" transform="rotate(30 {hx} {hy})"/>'
    m = mug(300, 1300, "#e76f51")
    hearts = "".join(heart(x, y, .5, "#ff8fab") for x, y in [(860, 820), (920, 760)])
    return [L("bg", bg), L("book", book), *rows, L("ch", ch), *person_layers(F, "happy"), L("pen", pen, pivot=F.piv["arm_r"], sway=(4, .8, 0)), L("t", t), L("mug", m),
            L("hearts", hearts, drift=(4, -16), alpha=(.3, 2.2))]


# ================================================================== reel C: BG 4.40, doubt
def draft_delete():
    bg = bg_rect("dd", [(0, "#e7ecef"), (1, "#c9d6df")])
    hand = '<g transform="translate(540 1600)"><rect x="-220" y="-120" width="440" height="600" rx="150" fill="#c68a5e"/></g>'
    ph = ('<rect x="240" y="240" width="600" height="1300" rx="70" fill="#111"/><rect x="266" y="276" width="548" height="1228" rx="48" fill="#f8f9fa"/>'
          '<rect x="266" y="276" width="548" height="120" rx="48" fill="#4361ee"/><circle cx="340" cy="336" r="34" fill="#ffd6a5"/>' + text(400, 348, "Riya", 36, "#fff", 800, "start")
          + '<rect x="300" y="460" width="320" height="80" rx="30" fill="#e9ecef"/>' + text(460, 512, "Hey, long time!", 30, "#495057", 600)
          + text(540, 600, "seen 3 weeks ago", 24, "#adb5bd", 600))
    field = '<rect x="290" y="1060" width="500" height="90" rx="45" fill="#fff" stroke="#ced4da" stroke-width="4"/>'
    typed = text(320, 1118, "Hey, I wanted to say…", 32, "#212529", 600, "start")
    keys = "".join(f'<rect x="{290+c*72}" y="{1190+r*80}" width="62" height="66" rx="10" fill="#dee2e6"/>' for r in range(3) for c in range(7))
    back = '<rect x="650" y="1350" width="134" height="66" rx="10" fill="#adb5bd"/>' + text(717, 1395, "⌫", 40, "#212529", 900)
    count = '<rect x="330" y="740" width="420" height="110" rx="24" fill="#ef476f"/>' + text(540, 812, "Draft deleted ×5", 40, "#fff", 900)
    return [L("bg", bg), L("hand", hand), L("ph", ph), L("field", field), L("typed", typed, wipe=(.2, 1.2), alpha=(.3, 1.6)), L("keys", keys), L("back", back, pivot=(717, 1383), pulse=(.08, .5, 0)),
            L("count", count, pivot=(540, 795), pop=1.6, bob=(5, 2, 0))]


def menu_freeze():
    bg = room("#f1dca7", "#e8c48e", "#7f5539", 1450)
    board = '<rect x="100" y="160" width="880" height="760" rx="20" fill="#2b2d42" stroke="#8d6e63" stroke-width="18"/>' + text(540, 250, "MENU", 60, "#ffd166", 900)
    items = "".join(f'<rect x="{150+(i%2)*420}" y="{300+(i//2)*100}" width="{200+(i*37)%160}" height="14" rx="7" fill="#f8f9fa" opacity=".8"/><circle cx="{140+(i%2)*420}" cy="{307+(i//2)*100}" r="6" fill="#ffd166"/>'
                    f'<rect x="{150+(i%2)*420}" y="{330+(i//2)*100}" width="{120+(i*29)%120}" height="10" rx="5" fill="#adb5bd" opacity=".6"/>' for i in range(12))
    counter = '<rect x="0" y="1180" width="1080" height="60" fill="#a47148"/><rect x="0" y="1240" width="1080" height="210" fill="#7f5539"/>'
    F = person(330, 1800, 1.05, pose="stand", expr="worried", shirt="#3a86ff", arm_r=-20, arm_l=40)
    B = person(820, 1240, .9, pose="stand", expr="neutral", shirt="#212529", sex="f", style="bun", arm_r=-30, arm_l=30, flip=True)
    qs = [L(f"q{i}", text(x, y, "?", 90, "#e63946", 900), pivot=(x, y - 30), pop=.4 + i * .5, bob=(8, 1.6, i * .3)) for i, (x, y) in enumerate([(220, 1080), (340, 1010), (460, 1090)])]
    clk = clock_face(640, 1060, 55, 200, 120, "#212529")
    return [L("bg", bg), L("board", board), L("items", items), L("clk", clk), *person_layers(B, "idle", prefix="w"), L("counter", counter),
            *person_layers(F, "nervous", prefix="f"), *qs]


def whatif_ceiling():
    bg = bg_rect("wc", [(0, "#10002b"), (1, "#240046")]) + window(80, 200, 300, 380, "#0b0418", "#3c096c", star_dots([(140, 260, 3), (300, 320, 2), (200, 480, 3)]))
    b = bed(40, 1520, 1000, "#5a189a", "#e0aaff")
    F = person(560, 1540, 1.05, pose="sit", expr="worried", shirt="#7b2cbf", arm_r=-20, arm_l=-30)
    blanket = '<path d="M40 1540 Q500 1480 1040 1530 L1040 1660 L40 1660 Z" fill="#3c096c"/>'
    clk = '<rect x="760" y="1290" width="220" height="80" rx="12" fill="#0b0f19"/>' + text(870, 1346, "3:12", 46, "#ff6b6b", 700, "middle", "Courier New, monospace")
    whats = [("what if they're angry?", 520, 300), ("what if I fail?", 660, 470), ("what if it's wrong?", 440, 640), ("what if…", 700, 800)]
    bubs = [L(f"w{i}", bubble(x, y, 40 + len(s) * 19, 100, [s], "#3c096c", "#c77dff", 34, fill="#f3e8ff"), pivot=(x, y), pop=.3 + i * .6, bob=(6, 2 + i * .3, i * .4)) for i, (s, x, y) in enumerate(whats)]
    return [L("bg", bg), L("bed", b), *person_layers(F, "nervous"), L("blanket", blanket), L("clk", clk, alpha=(.6, 1.2)), *bubs]


def banyan_shrine():
    sky = bg_rect("bs", [(0, "#fec89a"), (.5, "#ffd7ba"), (1, "#f8edeb")])
    sun = sun_disc(820, 820, 90, "#fff4cc", "#ffe3a3", "bss")
    ground = '<path d="M0 1380 Q540 1320 1080 1380 L1080 1920 L0 1920 Z" fill="#a98467"/><path d="M0 1520 Q540 1480 1080 1530 L1080 1920 L0 1920 Z" fill="#8a6c51"/>'
    trunk = '<path d="M380 1420 Q400 1100 360 900 L560 900 Q520 1100 600 1420 Z" fill="#6f4e37"/><path d="M300 1420 Q340 1250 380 1200 L400 1420 Z" fill="#5c4033"/><path d="M640 1420 Q600 1250 560 1200 L580 1420 Z" fill="#5c4033"/>'
    canopy = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [(460, 600, 300, "#386641"), (180, 760, 220, "#4f772d"), (760, 720, 240, "#4f772d"), (320, 480, 200, "#6a994e"), (640, 460, 210, "#6a994e"), (980, 860, 160, "#386641"), (40, 900, 150, "#386641")])
    roots = "".join(f'<path d="M{x} {y} Q{x+8} {y+300} {x-4} {1400}" stroke="#7f5539" stroke-width="7" fill="none"/>' for x, y in [(160, 900), (220, 880), (280, 860), (680, 860), (760, 880), (840, 900), (920, 940), (100, 960)])
    threads = "".join(f'<path d="M370 {y} Q470 {y+30} 570 {y}" stroke="{c}" stroke-width="6" fill="none"/>' for y, c in [(1180, "#e63946"), (1210, "#ffd166"), (1240, "#e63946")])
    shrine = ('<rect x="700" y="1280" width="220" height="160" fill="#f2e8cf"/><path d="M680 1280 L810 1170 L940 1280 Z" fill="#bc4749"/><rect x="780" y="1340" width="60" height="100" fill="#6a040f"/>'
              + flame(810, 1400, 1.4) + glow(810, 1380, 120, "#ffb347", .6, "bsg"))
    birds = "".join(bird(x, y, 1, "#5c4033") for x, y in [(700, 260), (760, 220), (820, 280)])
    return [L("sky", sky), L("sun", sun, pivot=(820, 820), pulse=(.03, 3.5, 0)), L("birds", birds, drift=(-16, -8), bob=(6, 1.2, 0)), L("ground", ground), L("roots", roots, pivot=(500, 880), sway=(.6, 4, 0)),
            L("trunk", trunk), L("threads", threads), L("canopy", canopy, pivot=(500, 900), sway=(.8, 4.5, 0)), L("shrine", shrine),
            PROC("leaves", type="dust", n=24, color=(106, 153, 78), region=(0, 400, 1080, 1400))]


def krishna_sword_light():
    sky = bg_rect("ksl", [(0, "#22223b"), (.5, "#4a4e69"), (1, "#c9ada7")])
    ground = '<path d="M-100 1340 Q540 1260 1180 1340 L1180 1920 L-100 1920 Z" fill="#4a4e69"/><path d="M-100 1500 Q540 1440 1180 1510 L1180 1920 L-100 1920 Z" fill="#3a3d5c"/>'
    fog_l = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#adb5bd" opacity=".55"/>' for x, y, rx, ry in [(240, 500, 300, 110), (150, 700, 260, 90), (330, 880, 240, 80)])
    fog_r = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#adb5bd" opacity=".55"/>' for x, y, rx, ry in [(840, 480, 300, 110), (930, 690, 260, 90), (760, 860, 240, 80)])
    doubt = [L("dl", text(250, 520, "doubt", 48, "#495057", 800), drift=(-30, 0), alpha=(.3, 4)), L("dr", text(850, 500, "what if", 44, "#495057", 800), drift=(30, 0), alpha=(.3, 4))]
    blade = ('<defs>' + lin("kbl", [(0, "#fffbe6"), (1, "#ffd166")]) + '</defs><path d="M540 260 L566 330 L566 940 L514 940 L514 330 Z" fill="url(#kbl)"/>'
             '<rect x="440" y="940" width="200" height="30" rx="12" fill="#c9a227"/><rect x="524" y="970" width="32" height="110" fill="#8a5a00"/><circle cx="540" cy="1090" r="20" fill="#c9a227"/>')
    bglow = glow(540, 620, 360, "#fff3b0", .55, "ksg")
    K = krishna(380, 1700, 1.0, pose="bless")
    A = arjuna(800, 1720, .85, flip=True)
    return [L("sky", sky), L("bglow", bglow, pivot=(540, 620), pulse=(.08, 2.5, 0)), L("fog_l", fog_l, drift=(-40, 0), alpha=(.4, 5)), L("fog_r", fog_r, drift=(40, 0), alpha=(.4, 5)), *doubt,
            L("blade", blade, pivot=(540, 1090), wipe_up=(.2, 1.2)), L("ground", ground), *a_layers(A), *k_layers(K, (380, 1700)),
            PROC("sparks", type="sparks", n=40, color=(255, 236, 170), region=(400, 250, 680, 1100))]


def study_lamp():
    bg = room("#e0e7ff", "#c7d2fe", "#6d6875", 1300)
    shelf = '<rect x="620" y="320" width="380" height="16" fill="#8d99ae"/>' + "".join(f'<rect x="{640+i*52}" y="{220+(i%3)*10}" width="42" height="{100-(i%3)*10}" rx="4" fill="{c}"/>' for i, c in enumerate(["#e63946", "#457b9d", "#2a9d8f", "#e9c46a", "#6d597a", "#f4a261", "#264653"]))
    note = ('<rect x="100" y="420" width="420" height="440" rx="16" fill="#fff"/>' + text(310, 480, "Option A  vs  B", 34, "#3a0ca3", 800) + '<line x1="310" y1="500" x2="310" y2="830" stroke="#dee2e6" stroke-width="4"/>')
    lines = [L(f"ln{i}", f'<rect x="{130+(i%2)*200}" y="{530+(i//2)*70}" width="{140-(i*17)%50}" height="14" rx="7" fill="{["#2a9d8f", "#e76f51"][i%2]}"/>', wipe=(.2 + i * .25, .4)) for i in range(8)]
    d = desk(1250, "#5e548e", "#9f86c0")
    books = '<rect x="120" y="1180" width="260" height="34" rx="6" fill="#e76f51"/><rect x="140" y="1146" width="230" height="34" rx="6" fill="#2a9d8f"/><rect x="110" y="1214" width="280" height="36" rx="6" fill="#264653"/>'
    lamp = '<path d="M900 1250 L940 1250 L920 1000 L790 920" stroke="#495057" stroke-width="14" fill="none"/><path d="M720 900 L860 880 L830 960 L740 970 Z" fill="#ffb703"/>' + glow(780, 1080, 300, "#fff3b0", .5, "slg")
    F = person(560, 1250, 1.0, pose="sit", expr="focused", shirt="#3a0ca3", sex="f", arm_r=-55, arm_l=-30)
    hx, hy = hand_pos(F, "arm_r", -55)
    openbook = '<path d="M400 1240 L540 1210 L680 1240 L680 1260 L400 1260 Z" fill="#fff" stroke="#adb5bd" stroke-width="3"/>'
    bulb = ('<circle cx="440" cy="560" r="0" fill="none"/>' + glow(450, 700 - 60, 160, "#ffd166", .6, "slb") + '<circle cx="450" cy="640" r="56" fill="#ffd166"/><rect x="428" y="690" width="44" height="34" rx="6" fill="#adb5bd"/>'
            + "".join(f'<line x1="{450+80*math.cos(math.radians(a)):.0f}" y1="{640+80*math.sin(math.radians(a)):.0f}" x2="{450+110*math.cos(math.radians(a)):.0f}" y2="{640+110*math.sin(math.radians(a)):.0f}" stroke="#ffd166" stroke-width="8" stroke-linecap="round"/>' for a in range(180, 361, 45)))
    bulb = f'<g transform="translate(170 {F.piv["head_c"][1]-860})">' + bulb + '</g>'
    return [L("bg", bg), L("shelf", shelf), L("note", note), *lines, L("lamp", lamp), *person_layers(F, "idle"), L("d", d), L("books", books), L("openbook", openbook),
            L("bulb", bulb, pivot=(620, F.piv["head_c"][1] - 220), pop=2.4, pulse=(.04, 1.5, 0))]


def dive_board():
    sky = bg_rect("db", [(0, "#48cae4"), (1, "#caf0f8")])
    clouds = cloud(260, 300, .9) + cloud(860, 420, .7)
    pool = '<rect y="1300" width="1080" height="620" fill="#00b4d8"/><path d="M0 1300 Q270 1280 540 1300 T1080 1300 L1080 1340 L0 1340 Z" fill="#90e0ef"/>' + "".join(f'<path d="M{x} {y} q30 -10 60 0" stroke="#caf0f8" stroke-width="5" fill="none" opacity=".7"/>' for x, y in [(200, 1500), (600, 1620), (850, 1460), (380, 1760)])
    tower = '<rect x="0" y="1000" width="90" height="320" fill="#adb5bd"/><rect x="0" y="980" width="560" height="34" rx="8" fill="#f8f9fa"/><rect x="0" y="1014" width="560" height="10" fill="#ced4da"/>'
    F = person(450, 982, .9, pose="stand", expr="focused", shirt="#ef476f", sex="f", arm_r=-150, arm_l=150)
    count = [L(f"c{i}", text(640 + i * 150, 760, s, 120, "#fff", 900), pivot=(640 + i * 150, 720), pop=.4 + i * .9) for i, s in enumerate(["3", "2", "1"])]
    go = '<rect x="620" y="880" width="380" height="110" rx="55" fill="#ffd166"/>' + text(810, 954, "first step", 48, "#5a3e00", 900)
    return [L("sky", sky), L("clouds", clouds, drift=(-12, 0)), L("pool", pool), PROC("ripples", type="ripples", center=(700, 1440)), L("tower", tower),
            *person_layers(F, "idle", extra={"arm_r": {"pivot": F.piv["arm_r"], "sway": (6, 2, 0)}, "arm_l": {"pivot": F.piv["arm_l"], "sway": (6, 2, 0)}}), *count,
            L("go", go, pivot=(810, 935), pop=3.2, pulse=(.04, 1.2, 0))]


def sunrise_tea():
    sky = bg_rect("st", [(0, "#ff9e80"), (.5, "#ffccbc"), (1, "#fff3e0")])
    sun = sun_disc(700, 900, 120, "#fff4cc", "#ffe0b2", "sts")
    city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1150-y}" fill="{c}"/>' for x, y, w, c in [(0, 760, 180, "#b56576"), (190, 680, 130, "#915f6d"), (330, 820, 200, "#b56576"), (540, 720, 150, "#915f6d"), (700, 800, 190, "#b56576"), (900, 700, 180, "#915f6d")])
    win_lights = "".join(f'<rect x="{x}" y="{y}" width="16" height="22" fill="#ffe8a3" opacity=".7"/>' for x, y in [(40, 820), (90, 900), (230, 760), (380, 880), (580, 800), (760, 860), (950, 780), (1000, 880)])
    rail = '<rect y="1150" width="1080" height="20" fill="#5c4033"/>' + "".join(f'<rect x="{x}" y="1150" width="12" height="260" fill="#5c4033"/>' for x in range(20, 1080, 80)) + '<rect y="1400" width="1080" height="520" fill="#c9a27e"/>'
    pots = plant(130, 1420, 1.2, "#e07a5f", "#52b788") + plant(960, 1420, 1.0, "#9c6644", "#40916c")
    F = person(540, 1760, 1.1, pose="stand", expr="calm", shirt="#ffafcc", arm_r=-45, arm_l=10)
    hx, hy = hand_pos(F, "arm_r", -45)
    m = mug(hx + 10, hy + 20, "#457b9d")
    birds = "".join(bird(x, y, 1.0, "#6d597a") for x, y in [(300, 420), (360, 380), (430, 440)])
    return [L("sky", sky), L("sun", sun, pivot=(700, 900), pulse=(.03, 3.5, 0), drift=(0, -6)), L("city", city), L("lights", win_lights, alpha=(.4, 2)), L("birds", birds, drift=(20, -6), bob=(6, 1.2, 0)),
            L("rail", rail), L("pots", pots, pivot=(540, 1420), sway=(.8, 3, 0)), *person_layers(F, "idle"), L("mug", m, pivot=F.piv["arm_r"], sway=(2, 3, 0))]


# ================================================================== reel D: BG 2.48, evenness
def exam_door():
    bg = room("#e9ecef", "#dee2e6", "#adb5bd", 1500)
    door = ('<rect x="560" y="420" width="420" height="1090" fill="#8d6e63"/><rect x="590" y="450" width="360" height="1060" fill="#a1887f"/>'
            '<rect x="660" y="520" width="220" height="200" fill="#cfe8ff"/><circle cx="910" cy="1000" r="18" fill="#ffd166"/>'
            '<rect x="620" y="300" width="300" height="90" rx="10" fill="#264653"/>' + text(770, 360, "EXAM HALL 3", 38, "#fff", 900))
    sign = '<rect x="640" y="780" width="260" height="120" rx="8" fill="#fff"/>' + text(770, 830, "Silence", 32, "#e63946", 800) + text(770, 872, "9:00 sharp", 28, "#495057", 700)
    clk = clock_face(240, 400, 100, 270, 330)
    F = person(320, 1720, 1.15, pose="stand", expr="worried", shirt="#2a9d8f", arm_r=-40, arm_l=20)
    hx, hy = hand_pos(F, "arm_r", -40)
    board = f'<rect x="{hx-20}" y="{hy-100}" width="150" height="200" rx="10" fill="#bc6c25"/><rect x="{hx-6}" y="{hy-84}" width="122" height="170" fill="#fff"/><rect x="{hx+30}" y="{hy-110}" width="50" height="24" rx="6" fill="#adb5bd"/>'
    sweat = "".join(f'<path d="M{F.piv["head_c"][0]+dx} {F.piv["head_c"][1]-20} q8 14 0 22 q-8 -8 0 -22 Z" fill="#90e0ef"/>' for dx in (-60, 62))
    others = "".join(f'<g opacity=".35"><circle cx="{x}" cy="1180" r="40" fill="#495057"/><rect x="{x-50}" y="1220" width="100" height="280" rx="40" fill="#495057"/></g>' for x in (90, 480))
    return [L("bg", bg), L("door", door), L("sign", sign), L("clk", clk), L("others", others), *person_layers(F, "nervous"),
            L("board", board, pivot=F.piv["arm_r"], sway=(3, .4, 0)), L("sweat", sweat, drift=(0, 10), alpha=(.2, 1.4))]


def penalty_kick():
    sky = bg_rect("pk", [(0, "#03045e"), (1, "#0077b6")])
    stands = '<rect y="300" width="1080" height="420" fill="#1d3557"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{c}"/>' for x in range(20, 1080, 40) for y, c in [(360, "#e63946"), (420, "#f1faee"), (480, "#a8dadc"), (540, "#e63946"), (600, "#f1faee"), (660, "#a8dadc")])
    lights = "".join(glow(x, 200, 160, "#fff", .6, f"pkl{i}") + f'<rect x="{x-60}" y="180" width="120" height="40" rx="8" fill="#fff"/>' for i, x in enumerate((180, 900)))
    pitch = '<rect y="720" width="1080" height="1200" fill="#2d6a4f"/>' + "".join(f'<rect y="{720+i*160}" width="1080" height="80" fill="#40916c" opacity=".5"/>' for i in range(8))
    goal = ('<rect x="200" y="760" width="680" height="300" fill="none" stroke="#fff" stroke-width="16"/>'
            + "".join(f'<line x1="{x}" y1="760" x2="{x}" y2="1060" stroke="#fff" stroke-width="2" opacity=".5"/>' for x in range(230, 880, 40))
            + "".join(f'<line x1="200" y1="{y}" x2="880" y2="{y}" stroke="#fff" stroke-width="2" opacity=".5"/>' for y in range(790, 1060, 40))
            + '<path d="M100 1100 L980 1100" stroke="#fff" stroke-width="8"/>')
    K = person(540, 1070, .55, pose="stand", expr="focused", shirt="#ffd166", arm_r=-120, arm_l=120)
    spot = '<ellipse cx="540" cy="1500" rx="20" ry="8" fill="#fff"/>'
    b = ball(540, 1460, 40)
    P = person(760, 1880, 1.15, pose="stand", expr="worried", shirt="#e63946", arm_r=-20, arm_l=20)
    score = '<rect x="380" y="60" width="320" height="100" rx="14" fill="#000" opacity=".75"/>' + text(540, 128, "1 – 1  90’", 52, "#fff", 900, "middle", "Courier New, monospace")
    return [L("sky", sky), L("lights", lights, alpha=(.7, 1.5)), L("stands", stands, bob=(3, .5, 0)), PROC("flash", type="twinkle", n=40, color=(255, 255, 255), region=(0, 320, 1080, 700)),
            L("pitch", pitch), L("goal", goal), *person_layers(K, "nervous", prefix="k"), L("spot", spot), L("ball", b, pivot=(540, 1460), pulse=(.03, 1, 0)),
            *person_layers(P, "nervous", prefix="f"), L("score", score)]


def results_refresh():
    bg = bg_rect("rf", [(0, "#1a1423"), (1, "#3d314a")])
    d = desk(1240, "#3d314a", "#684756")
    lap = laptop(540, 1240, "#f8f9fa", 1.6)
    page = text(540, 1050, "RESULTS 2026", 40, "#3d314a", 900)
    spin = "".join(f'<circle cx="{540+50*math.cos(math.radians(a)):.0f}" cy="{1120+50*math.sin(math.radians(a)):.0f}" r="{6+i*1.4:.0f}" fill="#7b2cbf" opacity="{.2+i*.08:.2f}"/>' for i, a in enumerate(range(0, 360, 36)))
    loading = text(540, 1210, "Loading…", 30, "#6c757d", 700)
    F = person(540, 1240, 1.0, pose="sit", expr="worried", shirt="#9d4edd", sex="f", arm_r=-45, arm_l=-20)
    refresh = ('<g transform="translate(850 560)"><circle cx="0" cy="0" r="90" fill="#7b2cbf"/><path d="M-44 -10 A46 46 0 1 1 -10 40" stroke="#fff" stroke-width="14" fill="none"/>'
               '<path d="M-64 -28 L-44 4 L-20 -26 Z" fill="#fff"/></g>')
    cnt = '<rect x="740" y="680" width="220" height="70" rx="35" fill="#fff"/>' + text(850, 728, "×23", 40, "#7b2cbf", 900)
    note = sticky(220, 560, "Roll 4521", "#ffd166", -6, 1.2)
    return [L("bg", bg), L("note", note, pivot=(220, 560), sway=(2, 3, 0)), L("refresh", refresh, pivot=(850, 560), rotate=-200), L("cnt", cnt, pivot=(850, 715), pop=1.0),
            *person_layers(F, "nervous"), L("d", d), L("lap", lap), L("page", page), L("spin", spin, pivot=(540, 1120), rotate=240), L("loading", loading, alpha=(.3, 1))]


def moon_lotus_pond():
    sky = bg_rect("ml", [(0, "#03071e"), (.6, "#1b1f3b"), (1, "#3a3f6b")])
    moon = glow(540, 420, 320, "#fefae0", .4, "mlm") + '<circle cx="540" cy="420" r="110" fill="#fefae0"/><circle cx="500" cy="390" r="18" fill="#e9e5c9"/><circle cx="580" cy="460" r="12" fill="#e9e5c9"/>'
    temple = ('<rect x="760" y="900" width="220" height="200" fill="#4a4e69"/><path d="M740 900 L870 700 L1000 900 Z" fill="#22223b"/><path d="M800 760 L870 620 L940 760 Z" fill="#22223b"/>'
              '<rect x="840" y="980" width="60" height="120" fill="#ffb347" opacity=".8"/>' + glow(870, 1040, 160, "#ffb347", .4, "mlt"))
    trees = tree(120, 1100, 360, "#1b263b", "#0d1321") + tree(300, 1100, 260, "#14213d", "#0d1321")
    bank = '<rect y="1090" width="1080" height="40" fill="#1b263b"/>'
    water = f'<defs>{lin("mlw", [(0, "#22305a"), (1, "#0b1229")])}</defs><rect y="1120" width="1080" height="800" fill="url(#mlw)"/>'
    refl = '<ellipse cx="540" cy="1400" rx="90" ry="30" fill="#fefae0" opacity=".5"/><ellipse cx="540" cy="1460" rx="60" ry="14" fill="#fefae0" opacity=".35"/><ellipse cx="540" cy="1510" rx="40" ry="8" fill="#fefae0" opacity=".25"/>'
    pads = "".join(f'<ellipse cx="{x}" cy="{y}" rx="70" ry="20" fill="#2d6a4f"/>' for x, y in [(200, 1600), (820, 1700), (420, 1800), (950, 1500)])
    lotuses = lotus(260, 1560, 1.3) + lotus(800, 1660, 1.1, "#ffffff") + lotus(460, 1760, 1.2)
    return [L("sky", sky), PROC("stars", type="twinkle", n=36, color=(255, 255, 255), region=(0, 0, 1080, 900)), L("moon", moon, pivot=(540, 420), pulse=(.02, 4, 0)),
            L("trees", trees, pivot=(200, 1100), sway=(.6, 4, 0)), L("temple", temple), L("bank", bank), L("water", water), L("refl", refl, bobx=(10, 3, 0), alpha=(.6, 2.5)),
            PROC("ripples", type="ripples", center=(540, 1440)), L("pads", pads, bob=(3, 3, 0)), L("lotuses", lotuses, bob=(4, 3, .5)),
            PROC("fireflies", type="fireflies", n=20, color=(220, 255, 180), region=(0, 900, 1080, 1800))]


def krishna_scale():
    sky = bg_rect("ksc", [(0, "#ffe5b4"), (.5, "#ffcf99"), (1, "#f4a259")])
    sun = sun_disc(540, 1060, 140, "#fff7e0", "#ffe8b0", "kscs")
    hills = '<path d="M-100 1200 Q300 1080 600 1160 Q850 1100 1200 1180 L1200 1300 L-100 1300 Z" fill="#c97c5d"/>'
    ground = '<rect y="1280" width="1080" height="640" fill="#8c5e3c"/><path d="M0 1280 Q540 1240 1080 1280 L1080 1340 L0 1340 Z" fill="#a47148"/>'
    post = '<g transform="translate(-130 0)"><rect x="826" y="560" width="20" height="560" fill="#b8860b"/><path d="M766 1120 L906 1120 L880 1080 L792 1080 Z" fill="#8a6100"/><circle cx="836" cy="560" r="18" fill="#ffd166"/></g>'
    beam = ('<g transform="translate(-130 0)"><rect x="616" y="552" width="440" height="16" rx="8" fill="#b8860b"/>'
            '<line x1="636" y1="560" x2="596" y2="800" stroke="#8a6100" stroke-width="4"/><line x1="636" y1="560" x2="676" y2="800" stroke="#8a6100" stroke-width="4"/>'
            '<line x1="1036" y1="560" x2="996" y2="800" stroke="#8a6100" stroke-width="4"/><line x1="1036" y1="560" x2="1076" y2="800" stroke="#8a6100" stroke-width="4"/>'
            '<path d="M566 800 Q636 860 706 800 Z" fill="#ffd166"/><path d="M966 800 Q1036 860 1106 800 Z" fill="#ffd166"/>'
            + text(636, 900, "joy", 36, "#5a3e00", 900) + text(1006, 900, "sorrow", 36, "#5a3e00", 900) + '</g>')
    K = krishna(380, 1680, 1.0, pose="bless")
    A = arjuna(800, 1700, .82, flip=True)
    even = '<rect x="490" y="420" width="440" height="90" rx="45" fill="#fff" fill-opacity=".85"/>' + text(710, 480, "as your own", 46, "#8a6100", 900)
    return [L("sky", sky), L("sun", sun, pivot=(540, 1060), pulse=(.03, 3, 0)), L("hills", hills), L("ground", ground), L("post", post),
            L("beam", beam, pivot=(706, 560), sway=(2.5, 3.2, 0)), L("even", even, pivot=(710, 465), pop=1.8),
            *a_layers(A), *k_layers(K, (380, 1680)), PROC("sparks", type="sparks", n=30, color=(255, 230, 170), region=(100, 700, 1000, 1700))]


def court_practice():
    sky = bg_rect("cp", [(0, "#ff7b54"), (.6, "#ffb26b"), (1, "#ffd56b")])
    fence = "".join(f'<line x1="{x}" y1="700" x2="{x}" y2="1100" stroke="#6c757d" stroke-width="3"/>' for x in range(0, 1081, 60)) + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#6c757d" stroke-width="3"/>' for y in range(700, 1101, 60))
    court = '<rect y="1100" width="1080" height="820" fill="#c1440e"/><path d="M0 1400 Q540 1300 1080 1400" stroke="#fff" stroke-width="10" fill="none"/><rect y="1100" width="1080" height="14" fill="#fff"/>'
    hoop = ('<rect x="880" y="340" width="20" height="780" fill="#495057"/><rect x="700" y="340" width="240" height="160" fill="#fff" stroke="#212529" stroke-width="6"/>'
            '<rect x="770" y="410" width="100" height="70" fill="none" stroke="#e63946" stroke-width="6"/><ellipse cx="760" cy="520" rx="70" ry="14" fill="none" stroke="#e85d04" stroke-width="10"/>'
            + "".join(f'<line x1="{700+i*20}" y1="524" x2="{714+i*14}" y2="610" stroke="#fff" stroke-width="3"/>' for i in range(7)))
    F = person(380, 1700, 1.15, pose="stand", expr="focused", shirt="#3a86ff", arm_r=-160, arm_l=150)
    hx, hy = hand_pos(F, "arm_r", -160)
    bb = (f'<circle cx="{hx}" cy="{hy-50}" r="50" fill="#e85d04"/><path d="M{hx-50} {hy-50} L{hx+50} {hy-50} M{hx} {hy-100} L{hx} {hy}" stroke="#7f2704" stroke-width="4"/>'
          f'<path d="M{hx-34} {hy-86} Q{hx} {hy-50} {hx-34} {hy-14} M{hx+34} {hy-86} Q{hx} {hy-50} {hx+34} {hy-14}" stroke="#7f2704" stroke-width="4" fill="none"/>')
    cones = "".join(f'<path d="M{x-24} 1600 L{x} 1530 L{x+24} 1600 Z" fill="#ff9f1c"/><rect x="{x-30}" y="1596" width="60" height="10" fill="#ff9f1c"/>' for x in (640, 780, 920))
    lbl = '<rect x="80" y="200" width="420" height="90" rx="45" fill="#fff" fill-opacity=".9"/>' + text(290, 260, "Practice · day 120", 38, "#c1440e", 900)
    return [L("sky", sky), L("fence", fence), L("hoop", hoop), L("court", court), L("cones", cones), L("lbl", lbl, pivot=(290, 245), pop=.6),
            *person_layers(F, "idle", extra={"arm_r": {"pivot": F.piv["arm_r"], "sway": (6, 1, 0)}}), L("bb", bb, pivot=F.piv["arm_r"], sway=(6, 1, 0), bob=(10, 1, 0))]


def result_letter():
    bg = room("#f0efeb", "#e3e2dd", "#a5a58d", 1300) + window(640, 200, 360, 460, "#cce3de", "#fff", sun_disc(820, 330, 60, "#fff3b0", "#fff3c4", "rlw"))
    beam = '<path d="M640 660 L1000 660 L700 1300 L200 1300 Z" fill="#fff3c4" opacity=".25"/>'
    plantl = plant(140, 1300, 1.5, "#6b705c", "#52b788")
    t = table(1300, "#cb997e", "#a5a58d")
    F = person(600, 1640, 1.05, pose="sit", expr="calm", shirt="#6b705c", arm_r=-60, arm_l=-30)
    hx, hy = hand_pos(F, "arm_r", -60)
    ch = chair(600, 1640, "#6b705c")
    letter = (f'<g transform="translate({hx-20} {hy-230}) rotate(-6) scale(.75)"><rect x="0" y="0" width="300" height="380" rx="8" fill="#fff" stroke="#dee2e6" stroke-width="3"/>'
              + text(150, 60, "RESULT", 36, "#264653", 900) + "".join(f'<rect x="30" y="{100+i*44}" width="{240-(i*37)%90}" height="12" rx="6" fill="#adb5bd"/>' for i in range(6)) + '</g>')
    env = '<path d="M300 1250 L520 1250 L520 1300 L300 1300 Z" fill="#e9c46a"/><path d="M300 1250 L410 1210 L520 1250 Z" fill="#f4d58d"/>'
    m = mug(800, 1300, "#2a9d8f")
    calm = text(300, 574, "breathe", 40, "#6b705c", 800)
    return [L("bg", bg), L("beam", beam, alpha=(.6, 4)), L("plant", plantl, pivot=(140, 1300), sway=(1, 3, 0)), L("ch", ch), *person_layers(F, "idle"), L("letter", letter, pivot=F.piv["arm_r"], sway=(1.5, 3, 0), pop=.5),
            L("t", t), L("env", env), L("mug", m), PROC("breath", type="breath", center=(300, 560)), L("calm", calm, alpha=(.4, 4))]


def handshake_match():
    sky = bg_rect("hm", [(0, "#8ecae6"), (1, "#e0f2f7")])
    stands = '<rect y="420" width="1080" height="400" fill="#264653"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{c}"/>' for x in range(20, 1080, 38) for y, c in [(480, "#f4a261"), (540, "#e9c46a"), (600, "#e76f51"), (660, "#2a9d8f"), (720, "#f4a261")])
    court = '<rect y="820" width="1080" height="1100" fill="#2a9d8f"/><path d="M0 1500 L1080 1500" stroke="#fff" stroke-width="8"/><path d="M100 900 L980 900" stroke="#fff" stroke-width="6"/>'
    net = '<rect x="0" y="1240" width="1080" height="16" fill="#fff"/>' + "".join(f'<line x1="{x}" y1="1256" x2="{x}" y2="1500" stroke="#fff" stroke-width="2" opacity=".6"/>' for x in range(0, 1080, 30)) + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#fff" stroke-width="2" opacity=".6"/>' for y in range(1280, 1500, 30))
    P1 = person(340, 1900, 1.0, pose="stand", expr="happy", shirt="#e76f51", arm_r=-80, arm_l=20)
    P2 = person(740, 1900, 1.0, pose="stand", expr="calm", shirt="#ffffff", sex="f", style="bun", arm_r=-80, arm_l=20, flip=True)
    score = '<rect x="330" y="140" width="420" height="120" rx="16" fill="#1d3557"/>' + text(540, 220, "6–4  4–6  7–5", 52, "#fff", 900, "middle", "Courier New, monospace")
    clap = "".join(heart(x, y, .6, "#ff8fab") for x, y in [(240, 400), (840, 380), (540, 330)])
    return [L("sky", sky), L("stands", stands, bob=(3, .6, 0)), L("court", court), L("net", net), L("score", score),
            *person_layers(P1, "happy", prefix="a", extra={"arm_r": {"pivot": P1.piv["arm_r"], "sway": (5, .7, 0)}}),
            *person_layers(P2, "idle", prefix="b", extra={"arm_r": {"pivot": P2.piv["arm_r"], "sway": (5, .7, 0)}}),
            L("clap", clap, drift=(0, -16), alpha=(.3, 2)), PROC("flash", type="twinkle", n=30, color=(255, 255, 255), region=(0, 440, 1080, 800))]



# ================================================================== reel A': BG 2.3, arise
def tab_browser(x, y, w, h, title, body=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff"/><rect x="{x}" y="{y}" width="{w}" height="56" rx="14" fill="#e9ecef"/>'
            f'<rect x="{x+20}" y="{y+10}" width="{w*.55}" height="46" rx="10" fill="#fff"/>' + text(x + 40, y + 42, title, 24, "#495057", 700, "start") + body)


def job_tab_close():
    bg = bg_rect("jt", [(0, "#14213d"), (1, "#22335a")]) + window(80, 200, 300, 380, "#0b1324", "#2c3e57", star_dots([(140, 260, 3), (300, 320, 2), (210, 480, 3)]))
    d = desk(1300, "#2b2d42", "#4a4e69")
    scr = ('<rect x="170" y="560" width="740" height="560" rx="20" fill="#111"/>'
           + tab_browser(190, 580, 700, 520, "Careers · Apply",
                         text(540, 740, "Product Designer", 46, "#14213d", 900) + text(540, 800, "Your dream role", 30, "#6c757d", 600)
                         + '<rect x="380" y="860" width="320" height="100" rx="50" fill="#2a9d8f"/>' + text(540, 924, "Apply now", 40, "#fff", 900)
                         + text(540, 1040, "Closes tonight 11:59 PM", 30, "#e63946", 800))
           + '<rect x="510" y="1120" width="60" height="120" fill="#333"/><rect x="420" y="1240" width="240" height="20" rx="8" fill="#333"/>')
    xbtn = '<circle cx="610" cy="613" r="22" fill="#e63946"/><path d="M600 603 l20 20 M620 603 l-20 20" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
    cursor = '<path d="M640 650 l0 60 l16 -14 l12 28 l14 -6 l-12 -28 l22 0 Z" fill="#fff" stroke="#111" stroke-width="3"/>'
    F = person(880, 1760, 1.05, pose="stand", expr="worried", shirt="#457b9d", arm_r=-20, arm_l=30, flip=True)
    m = mug(250, 1300, "#e76f51")
    return [L("bg", bg), L("d", d), L("scr", scr), L("xbtn", xbtn, pivot=(610, 613), pulse=(.12, .8, 0)), L("cursor", cursor, pivot=(650, 680), bobx=(10, 2.4, 0), bob=(8, 2.4, .6)),
            L("mug", m), *person_layers(F, "nervous", prefix="f")]


def meeting_room_bg(id_):
    return (room("#eef2f6", "#dde4ec", "#8d99ae", 1250) + '<rect x="560" y="200" width="460" height="320" rx="12" fill="#fff" stroke="#adb5bd" stroke-width="8"/>'
            + "".join(f'<rect x="{620+i*80}" y="{460-h}" width="50" height="{h}" fill="{c}"/>' for i, (h, c) in enumerate([(80, "#90be6d"), (140, "#f9c74f"), (110, "#f8961e"), (200, "#43aa8b"), (170, "#577590")])))


def meet_table(y=1360):
    return f'<path d="M20 {y} L1060 {y} L1000 {y+80} L80 {y+80} Z" fill="#6d4c41"/><rect x="80" y="{y+80}" width="920" height="24" fill="#5d4037"/>'


def meeting_hand():
    bg = meeting_room_bg("mh")
    P1 = person(330, 1640, .95, pose="sit", expr="neutral", shirt="#577590", arm_r=-30, arm_l=-20)
    P2 = person(1010, 1640, .95, pose="sit", expr="neutral", shirt="#f8961e", sex="f", style="bun", arm_r=-30, arm_l=-20)
    F = person(700, 1640, 1.0, pose="sit", expr="worried", shirt="#e63946", sex="f", arm_r=-160, arm_l=-20)
    t = meet_table()
    papers = '<rect x="200" y="1370" width="140" height="40" fill="#fff" transform="rotate(-4 270 1390)"/><rect x="760" y="1372" width="140" height="40" fill="#fff" transform="rotate(5 830 1392)"/>' + mug(980, 1400, "#2a9d8f")
    thought = bubble(400, 640, 300, 100, ["…never mind"], "#6c757d", "#adb5bd", 34)
    return [L("bg", bg), *person_layers(P1, "idle", prefix="a"), *person_layers(P2, "idle", prefix="b"),
            *person_layers(F, "nervous", prefix="f", extra={"arm_r": {"pivot": F.piv["arm_r"], "sway": (28, 3.4, 0)}}),
            L("t", t), L("papers", papers), L("thought", thought, pivot=(400, 640), pop=1.6, bob=(5, 2, 0))]


def krishna_arise():
    sky = bg_rect("kar", [(0, "#3d348b"), (.45, "#e76f51"), (.75, "#f4a261"), (1, "#ffd6a5")])
    sun = sun_disc(540, 1180, 150, "#fff4cc", "#ffd6a5", "kars")
    rays = "".join(f'<path d="M540 1180 L{540+1500*math.cos(math.radians(a-1.5)):.0f} {1180+1500*math.sin(math.radians(a-1.5)):.0f} L{540+1500*math.cos(math.radians(a+1.5)):.0f} {1180+1500*math.sin(math.radians(a+1.5)):.0f} Z" fill="#fff" opacity=".13"/>' for a in range(185, 356, 10))
    banners = "".join(f'<line x1="{x}" y1="{1260-h}" x2="{x}" y2="1270" stroke="#3d2c2e" stroke-width="6"/><path d="M{x} {1260-h} l{60*d} 16 l-{60*d} 18 Z" fill="{c}"/>'
                      for x, h, c, d in [(80, 260, "#f77f00", 1), (200, 200, "#d62828", 1), (880, 240, "#f77f00", -1), (1000, 300, "#fcbf49", -1)])
    ground = '<path d="M-100 1260 Q540 1200 1180 1260 L1180 1920 L-100 1920 Z" fill="#7f5539"/><path d="M-100 1440 Q540 1380 1180 1450 L1180 1920 L-100 1920 Z" fill="#6b4226"/>'
    K = krishna(380, 1680, 1.0, pose="bless")
    A = arjuna(800, 1700, .85, flip=True)
    tag = '<rect x="390" y="380" width="300" height="100" rx="50" fill="#fff" fill-opacity=".9"/>' + text(540, 448, "arise", 56, "#d62828", 900)
    return [L("sky", sky), L("rays", rays, pivot=(540, 1180), rotate=2), L("sun", sun, pivot=(540, 1180), drift=(0, -10), pulse=(.03, 3, 0)), L("banners", banners, pivot=(540, 1260), sway=(1, 1.6, 0)),
            L("ground", ground), *a_layers(A), *k_layers(K, (380, 1680)), L("tag", tag, pivot=(540, 430), pop=1.4),
            PROC("dust", type="dust", n=30, color=(255, 230, 200), region=(0, 900, 1080, 1700))]


def apply_sent():
    bg = room("#fff8e7", "#ffeccf", "#c8a27a", 1300) + window(660, 180, 360, 440, "#a8dadc", "#fff", sun_disc(840, 320, 60, "#fff3b0", "#fff3c4", "asw"))
    d = desk(1300, "#9c6644", "#bc8a5f")
    scr = ('<rect x="160" y="620" width="640" height="500" rx="20" fill="#111"/>'
           + tab_browser(180, 640, 600, 460, "Careers · Apply",
                         '<circle cx="480" cy="820" r="80" fill="#2a9d8f"/>' + tick(480, 830, 1.5, "#fff", 14) + text(480, 970, "Application sent", 44, "#2a9d8f", 900)
                         + text(480, 1030, "Good luck!", 30, "#6c757d", 700))
           + '<rect x="450" y="1120" width="60" height="180" fill="#333"/>')
    F = person(860, 1800, 1.1, pose="stand", expr="happy", shirt="#ffb703", sex="f", arm_r=-165, arm_l=20, flip=True)
    conf = "".join(f'<rect x="{x}" y="{y}" width="18" height="30" rx="4" fill="{c}" transform="rotate({(x*3)%90} {x} {y})"/>' for x, y, c in [(240, 300, "#e63946"), (420, 240, "#2a9d8f"), (560, 360, "#ffb703"), (330, 440, "#8338ec"), (640, 520, "#3a86ff"), (200, 520, "#ff006e")])
    return [L("bg", bg), L("conf", conf, drift=(0, 22), pivot=(400, 400), sway=(4, 1.4, 0)), L("d", d), L("scr", scr, pivot=(480, 870), pop=.15),
            *person_layers(F, "happy", prefix="f", extra={"arm_r": {"pivot": F.piv["arm_r"], "sway": (10, .8, 0)}})]


def meeting_speak():
    bg = meeting_room_bg("ms")
    P1 = person(260, 1640, .95, pose="sit", expr="happy", shirt="#577590", arm_r=-30, arm_l=-20)
    P2 = person(1010, 1640, .95, pose="sit", expr="happy", shirt="#f8961e", sex="f", style="bun", arm_r=-30, arm_l=-20)
    F = person(600, 1600, 1.08, pose="stand", expr="happy", shirt="#e63946", sex="f", arm_r=-110, arm_l=20)
    t = meet_table(1420)
    bub = bubble(470, 700, 420, 220, ["I have an idea."], "#e63946", "#e63946", 44)
    bulb = glow(700, 640, 120, "#ffd166", .6, "msb") + '<circle cx="700" cy="640" r="40" fill="#ffd166"/><rect x="684" y="676" width="32" height="24" rx="5" fill="#adb5bd"/>'
    nods = [L(f"nd{i}", heart(x, 1000, .6, "#ff8fab"), pivot=(x, 1010), pop=1.2 + i * .5, drift=(0, -12)) for i, x in enumerate((180, 930))]
    return [L("bg", bg), *person_layers(P1, "happy", prefix="a"), *person_layers(P2, "happy", prefix="b"),
            *person_layers(F, "happy", prefix="f", extra={"arm_r": {"pivot": F.piv["arm_r"], "sway": (8, 1.6, 0)}}), L("t", t),
            L("bub", bub, pivot=(470, 700), pop=.4), L("bulb", bulb, pivot=(700, 640), pop=1.0, pulse=(.05, 1.4, 0)), *nods]


# ================================================================== BG 16.21 extra
def controller_throw():
    bg = room("#2b2d42", "#3d405b", "#5c677d", 1400)
    tv = ('<rect x="160" y="300" width="760" height="460" rx="20" fill="#111"/><rect x="186" y="326" width="708" height="408" rx="8" fill="#370617"/>'
          + text(540, 540, "GAME OVER", 90, "#ff4d6d", 900) + text(540, 620, "you lost · rank −120", 34, "#ffb3c1", 700)
          + '<rect x="500" y="760" width="80" height="60" fill="#111"/><rect x="380" y="820" width="320" height="20" rx="8" fill="#111"/>')
    tvg = glow(540, 530, 520, "#ff4d6d", .25, "ctg")
    sofa = '<rect x="60" y="1300" width="960" height="240" rx="70" fill="#6d597a"/><rect x="20" y="1460" width="1040" height="220" rx="60" fill="#5a4a66"/>'
    F = person(420, 1780, 1.1, pose="stand", expr="angry", shirt="#00b4d8", arm_r=-150, arm_l=20)
    pad = ('<g transform="translate(820 980)"><path d="M-90 -30 Q-110 50 -70 60 Q-40 64 -20 30 L20 30 Q40 64 70 60 Q110 50 90 -30 Q80 -50 50 -50 L-50 -50 Q-80 -50 -90 -30 Z" fill="#212529"/>'
           '<circle cx="-50" cy="-10" r="12" fill="#adb5bd"/><circle cx="50" cy="-18" r="9" fill="#e63946"/><circle cx="66" cy="-2" r="9" fill="#2a9d8f"/></g>')
    lines = '<path d="M700 1050 l-80 40 M690 1000 l-100 10 M710 950 l-80 -30" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/>'
    hcx, hcy = F.piv["head_c"]
    steam = "".join(f'<path d="M{hcx+dx} {hcy-80} q14 -24 0 -48 q-14 -24 0 -48" stroke="#ced4da" stroke-width="8" fill="none" stroke-linecap="round"/>' for dx in (-40, 0, 40))
    return [L("bg", bg), L("tvg", tvg, alpha=(.4, .7)), L("tv", tv), L("sofa", sofa), *person_layers(F, "angry", prefix="f"), L("steam", steam, drift=(0, -18), alpha=(.2, .9)),
            L("lines", lines, alpha=(.3, .5)), L("pad", pad, pivot=(820, 980), rotate=160, drift=(14, -8))]


# ================================================================== reel D': BG 6.32, feel it as your own
def big_phone_hand(bgcol):
    return ('<g transform="translate(540 1600)"><rect x="-230" y="-120" width="460" height="600" rx="150" fill="#c68a5e"/></g>'
            f'<rect x="230" y="240" width="620" height="1300" rx="70" fill="#111"/><rect x="256" y="276" width="568" height="1228" rx="48" fill="{bgcol}"/>')


def laugh_fail():
    bg = bg_rect("lf", [(0, "#ffd6a5"), (1, "#ffadad")])
    ph = big_phone_hand("#000")
    vid = ('<rect x="256" y="420" width="568" height="760" fill="#cfe8ff"/><rect x="256" y="1000" width="568" height="180" fill="#adb5bd"/>'
           '<path d="M440 1000 L470 940 L500 1000 Z" fill="#ffd166"/>' + text(470, 990, "!", 30, "#212529", 900)
           + '<ellipse cx="640" cy="1004" rx="70" ry="12" fill="#90e0ef" opacity=".8"/>')
    faller = ('<g transform="rotate(-50 640 960)"><circle cx="640" cy="760" r="34" fill="#c68a5e"/><rect x="614" y="796" width="52" height="120" rx="20" fill="#3a86ff"/>'
              '<path d="M620 910 l-30 70 M660 910 l40 60" stroke="#2b2d42" stroke-width="22" stroke-linecap="round"/><path d="M616 820 l-60 -30 M664 820 l60 -40" stroke="#c68a5e" stroke-width="16" stroke-linecap="round"/></g>')
    ui = text(540, 360, "Fail of the day", 34, "#fff", 800) + text(300, 1260, "1.2M views", 32, "#fff", 800, "start") + '<rect x="300" y="1300" width="480" height="10" rx="5" fill="#555"/><rect x="300" y="1300" width="300" height="10" rx="5" fill="#ff006e"/>'
    laughs = [L(f"lg{i}", f'<circle cx="{x}" cy="{y}" r="42" fill="#ffd60a"/><path d="M{x-22} {y-8} q8 -10 16 0 M{x+6} {y-8} q8 -10 16 0" stroke="#5a3e00" stroke-width="5" fill="none"/>'
                           f'<path d="M{x-24} {y+6} Q{x} {y+40} {x+24} {y+6} Z" fill="#7a2e22"/><ellipse cx="{x-30}" cy="{y}" rx="6" ry="10" fill="#4cc9f0"/><ellipse cx="{x+30}" cy="{y}" rx="6" ry="10" fill="#4cc9f0"/>',
                  pivot=(x, y), pop=.3 + i * .35, drift=(0, -30)) for i, (x, y) in enumerate([(900, 1200), (960, 1000), (880, 820), (150, 1100), (190, 880), (130, 700)])]
    return [L("bg", bg), L("ph", ph), L("vid", vid), L("faller", faller, pivot=(640, 960), sway=(6, .8, 0)), L("ui", ui), *laughs]


def thumbs_up_reply():
    bg = bg_rect("tu", [(0, "#cdb4db"), (1, "#a2d2ff")])
    ph = big_phone_hand("#f8f9fa")
    head = ('<rect x="256" y="276" width="568" height="130" rx="48" fill="#6d597a"/><circle cx="340" cy="340" r="36" fill="#ffd6a5"/>'
            + text(400, 352, "Kabir", 36, "#fff", 800, "start"))
    m1 = ('<rect x="290" y="480" width="380" height="96" rx="36" fill="#e9ecef"/>' + text(310, 540, "rough day…", 36, "#212529", 700, "start")
          + '<circle cx="620" cy="528" r="24" fill="#ffd166"/><circle cx="612" cy="522" r="3" fill="#5a3e00"/><circle cx="628" cy="522" r="3" fill="#5a3e00"/><path d="M610 540 q10 -8 20 0" stroke="#5a3e00" stroke-width="3" fill="none"/>')
    m2 = ('<rect x="290" y="600" width="460" height="96" rx="36" fill="#e9ecef"/>' + text(310, 660, "can we talk later?", 36, "#212529", 700, "start"))
    thumb = ('<g transform="translate(700 800)"><rect x="-80" y="-60" width="150" height="150" rx="40" fill="#4361ee"/>'
             '<path d="M-36 50 L-36 -6 L-8 -46 Q4 -64 14 -48 L6 -10 L40 -10 Q56 -8 50 10 L40 46 Q36 56 24 56 L-36 56 Z" fill="#ffd166"/><rect x="-56" y="-6" width="18" height="62" rx="4" fill="#ffd166"/></g>')
    seen = text(780, 920, "Seen", 26, "#adb5bd", 700, "end")
    sad = '<rect x="290" y="1000" width="200" height="80" rx="30" fill="#e9ecef"/>' + text(390, 1052, "oh. ok.", 32, "#6c757d", 700)
    return [L("bg", bg), L("ph", ph), L("head", head), L("m1", m1, pivot=(480, 528), pop=.2), L("m2", m2, pivot=(520, 648), pop=.7),
            L("thumb", thumb, pivot=(700, 800), pop=1.4), L("seen", seen, pivot=(760, 912), pop=1.9), L("sad", sad, pivot=(390, 1040), pop=2.6)]


def seat(x, y, col="#1d3557"):
    return f'<rect x="{x-90}" y="{y-260}" width="180" height="300" rx="40" fill="{col}"/><rect x="{x-80}" y="{y-250}" width="160" height="60" rx="20" fill="#e9ecef" opacity=".9"/>'


def baby_flight():
    bg = bg_rect("bf", [(0, "#e9ecef"), (1, "#ced4da")])
    cabin = '<path d="M0 0 L1080 0 L1080 260 Q540 340 0 260 Z" fill="#dee2e6"/>' + "".join(f'<rect x="{x}" y="100" width="150" height="60" rx="14" fill="#adb5bd"/>' for x in (120, 465, 810))
    wins = "".join(f'<ellipse cx="{x}" cy="560" rx="60" ry="84" fill="#90e0ef" stroke="#adb5bd" stroke-width="10"/>' + cloud(x, 590, .25, "#fff", .9) for x in (60, 1020))
    floor = '<rect y="1500" width="1080" height="420" fill="#6c757d"/><rect x="420" y="1500" width="240" height="420" fill="#8d99ae"/>'
    seats_back = seat(250, 1540, "#264653") + seat(830, 1540, "#264653")
    A = person(230, 1660, .9, pose="sit", expr="angry", shirt="#adb5bd", arm_r=-20, arm_l=-10)
    B = person(960, 1660, .9, pose="sit", expr="angry", shirt="#e9c46a", sex="f", arm_r=-20, arm_l=-10)
    Pm = person(620, 1500, 1.0, pose="stand", expr="worried", shirt="#e76f51", sex="f", style="bun", arm_r=-70, arm_l=70)
    hx, hy = Pm.piv["neck"][0], Pm.piv["neck"][1] + 120
    baby = (f'<g transform="translate({hx} {hy})"><ellipse cx="0" cy="40" rx="90" ry="60" fill="#f1faee"/><circle cx="-40" cy="-10" r="46" fill="#e0ac86"/>'
            f'<ellipse cx="-40" cy="10" rx="14" ry="12" fill="#7a2e22"/><path d="M-60 -20 l12 6 M-20 -20 l-12 6" stroke="#5a3a26" stroke-width="4"/>'
            f'<path d="M-64 -10 q-6 20 -2 36 M-16 -10 q6 20 2 36" stroke="#4cc9f0" stroke-width="5" fill="none"/></g>')
    waah = bubble(560, 560, 300, 120, ["WAAAH!"], "#e63946", "#e63946", 52)
    rolls = [L(f"ro{i}", bubble(x, y, 160, 84, ["ugh."], "#6c757d", "#adb5bd", 34), pivot=(x, y), pop=1 + i * .5, bob=(4, 1.6, i)) for i, (x, y) in enumerate([(150, 1060), (880, 1060)])]
    return [L("bg", bg), L("cabin", cabin), L("wins", wins), L("floor", floor), *person_layers(Pm, "nervous", prefix="m"), L("baby", baby, pivot=(hx, hy), sway=(5, .7, 0)),
            L("waah", waah, pivot=(560, 560), pop=.3, bobx=(5, .3, 0)), L("seats", seats_back), *person_layers(A, "angry", prefix="a"), *person_layers(B, "angry", prefix="b"), *rolls]


def call_friend():
    bg = (f'<defs>{lin("cfl", [(0, "#ffe5d9"), (1, "#fec5bb")])}{lin("cfr", [(0, "#d8e2dc"), (1, "#a8dadc")])}</defs>'
          '<rect x="0" y="0" width="540" height="1920" fill="url(#cfl)"/><rect x="540" y="0" width="540" height="1920" fill="url(#cfr)"/><rect x="532" y="0" width="16" height="1920" fill="#fff"/>')
    F = person(300, 1890, 1.0, pose="stand", expr="calm", shirt="#e76f51", arm_r=-160, arm_l=10)
    G = person(780, 1890, 1.0, pose="stand", expr="happy", shirt="#457b9d", arm_r=-160, arm_l=10, flip=True)
    def ph_at(P):
        x, y = P.piv["head_c"]
        return phone(x + (54 if not P.flip else -54), y + 10, 40, 80, "#9ad1ff")
    waves = "".join(f'<path d="M{480+i*30} {700-i*10} q30 30 0 60" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity="{.9-i*.2:.1f}"/>' for i in range(3))
    waves = f'<g transform="translate(0 260)">{waves}</g>'
    b1 = bubble(300, 820, 380, 110, ["How are you, really?"], "#e76f51", "#e76f51", 32)
    b2 = bubble(780, 1000, 320, 110, ["…thanks for asking"], "#457b9d", "#457b9d", 30)
    hearts = "".join(heart(x, y, .7, "#ff4d6d") for x, y in [(720, 620), (860, 560)])
    return [L("bg", bg), *person_layers(F, "idle", prefix="f"), L("p1", ph_at(F)), *person_layers(G, "happy", prefix="g"), L("p2", ph_at(G)),
            L("waves", waves, alpha=(.2, 1.2)), L("b1", b1, pivot=(300, 820), pop=.3), L("b2", b2, pivot=(780, 1000), pop=1.6), L("hearts", hearts, drift=(0, -18), alpha=(.3, 2), pivot=(790, 600), pop=2.4)]


def help_stairs():
    bg = bg_rect("hs8", [(0, "#cfd8dc"), (1, "#b0bec5")])
    sign = '<rect x="640" y="220" width="360" height="120" rx="16" fill="#1565c0"/>' + text(820, 300, "METRO  ↑", 54, "#fff", 900)
    steps = "".join(f'<rect x="{-40+i*90}" y="{1700-i*70}" width="{1200}" height="70" fill="{["#90a4ae", "#78909c"][i%2]}"/>' for i in range(9))
    rail = '<path d="M0 1450 L1080 820" stroke="#455a64" stroke-width="14"/>' + "".join(f'<line x1="{x}" y1="{1450-x*.583:.0f}" x2="{x}" y2="{1560-x*.583:.0f}" stroke="#455a64" stroke-width="8"/>' for x in range(60, 1080, 160))
    M = person(260, 1890, 1.0, pose="stand", expr="happy", shirt="#8e7dbe", sex="f", style="bun", arm_r=-60, arm_l=20)
    H = person(700, 1500, 1.0, pose="stand", expr="happy", shirt="#ef476f", arm_r=-55, arm_l=-35, flip=True)
    stroller = ('<g transform="translate(470 1600) rotate(-28)"><path d="M-110 -120 Q-110 -200 -20 -200 L60 -200 L60 -60 L-110 -60 Z" fill="#2a9d8f"/><rect x="-120" y="-70" width="200" height="40" rx="12" fill="#264653"/>'
                '<circle cx="-90" cy="10" r="28" fill="#212529"/><circle cx="50" cy="10" r="28" fill="#212529"/><path d="M80 -60 L150 -150" stroke="#264653" stroke-width="10"/><circle cx="-40" cy="-120" r="26" fill="#e0ac86"/></g>')
    bag = '<rect x="120" y="1760" width="90" height="110" rx="14" fill="#f4a261"/><path d="M140 1760 q25 -40 50 0" stroke="#bc6c25" stroke-width="8" fill="none"/>'
    thanks = bubble(250, 1100, 240, 100, ["Thank you!"], "#8e7dbe", "#8e7dbe", 36)
    return [L("bg", bg), L("sign", sign), L("steps", steps), L("rail", rail), *person_layers(M, "happy", prefix="m"), L("bag", bag),
            L("stroller", stroller, pivot=(470, 1600), bob=(6, 1.6, 0)), *person_layers(H, "idle", prefix="h"), L("thanks", thanks, pivot=(250, 1100), pop=1.4, bob=(5, 2, 0))]


NEW = {
    "shloka_coral": {"vb": FULL, "layers": panel("#7a2e2a", "#250b09", "#ffc4a8"), "cam": PANEL_CAM},
    "takeaway_coral": {"vb": FULL, "layers": panel("#6a2522", "#1e0806", "#ffe0a3"), "cam": PANEL_CAM},
    "shloka_crimson": {"vb": FULL, "layers": panel("#5c0a17", "#1c0206", "#ffcf8a"), "cam": PANEL_CAM},
    "takeaway_crimson": {"vb": FULL, "layers": panel("#4e0813", "#160104", "#ffe8b0"), "cam": PANEL_CAM},
    "shloka_indigo": {"vb": FULL, "layers": panel("#25226b", "#0a0926", "#c9ccff"), "cam": PANEL_CAM},
    "takeaway_indigo": {"vb": FULL, "layers": panel("#1f1c5c", "#07061d", "#ffd98a"), "cam": PANEL_CAM},
    "shloka_cocoa": {"vb": FULL, "layers": panel("#4a2f22", "#160c07", "#f3d9b1"), "cam": PANEL_CAM},
    "takeaway_cocoa": {"vb": FULL, "layers": panel("#3f271c", "#120905", "#ffd27a"), "cam": PANEL_CAM},
}
_SCENES = [("chips_midnight", (1.03, 1.10), ((0, -10), (0, 20))), ("energy_cans", (1.04, 1.12), ((-20, 0), (20, -10))),
           ("sunday_snooze", (1.03, 1.10), ((0, 20), (0, -10))), ("forest_ashram", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_daynight", (1.03, 1.10), ((0, 10), (0, -20))), ("home_meal", (1.04, 1.12), ((0, 20), (0, -10))),
           ("lights_out", (1.04, 1.10), ((20, 0), (-10, -10))), ("morning_stretch", (1.02, 1.10), ((0, 0), (0, -20))),
           ("road_rage", (1.04, 1.12), ((-20, 10), (20, -10))), ("trade_chart", (1.03, 1.12), ((0, -20), (0, 10))),
           ("phone_upgrade", (1.04, 1.12), ((20, 20), (-20, -10))), ("three_gates", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_three_flames", (1.03, 1.10), ((10, 10), (-10, -20))), ("count_breath", (1.02, 1.10), ((0, 0), (0, -20))),
           ("close_app", (1.02, 1.10), ((0, 0), (0, -20))), ("gratitude_list", (1.04, 1.10), ((0, 20), (0, -20))),
           ("draft_delete", (1.02, 1.10), ((0, 0), (0, -20))), ("menu_freeze", (1.04, 1.12), ((-20, 20), (20, -10))),
           ("whatif_ceiling", (1.03, 1.10), ((0, -10), (0, 20))), ("banyan_shrine", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_sword_light", (1.03, 1.10), ((0, 10), (0, -20))), ("study_lamp", (1.04, 1.12), ((20, 20), (-20, -10))),
           ("dive_board", (1.04, 1.10), ((0, 20), (0, -20))), ("sunrise_tea", (1.06, 1.12), ((0, 20), (0, -30))),
           ("exam_door", (1.04, 1.12), ((0, 20), (0, -10))), ("penalty_kick", (1.03, 1.12), ((0, -20), (0, 10))),
           ("results_refresh", (1.04, 1.12), ((20, 20), (-20, -10))), ("moon_lotus_pond", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_scale", (1.03, 1.10), ((-10, 10), (10, -20))), ("court_practice", (1.04, 1.12), ((20, 20), (-20, -10))),
           ("result_letter", (1.04, 1.12), ((-20, 20), (-30, 0))), ("handshake_match", (1.04, 1.10), ((0, 20), (0, -20))),
           ("job_tab_close", (1.03, 1.12), ((0, 10), (20, -10))), ("meeting_hand", (1.04, 1.12), ((0, 20), (0, -10))),
           ("krishna_arise", (1.03, 1.10), ((0, 10), (0, -20))), ("apply_sent", (1.04, 1.10), ((-20, 10), (10, -10))),
           ("meeting_speak", (1.04, 1.12), ((20, 20), (-10, -10))), ("controller_throw", (1.04, 1.12), ((-20, 20), (20, -10))),
           ("laugh_fail", (1.02, 1.10), ((0, 0), (0, -20))), ("thumbs_up_reply", (1.02, 1.10), ((0, 10), (0, -20))),
           ("baby_flight", (1.04, 1.12), ((0, 20), (0, -10))), ("call_friend", (1.03, 1.10), ((0, 10), (0, -20))),
           ("help_stairs", (1.04, 1.12), ((-20, 20), (20, -10)))]
for _n, _z, _p in _SCENES:
    assert _n not in V7, f"scene name {_n} already used"
    NEW[_n] = {"vb": FULL, "layers": globals()[_n](), "cam": cam(_z, _p)}
# render only what is new unless ART_ALL=1 (older shots live in build/shots7 / shots6 / shots5)
import os as _os
SHOTS = {**V7, **NEW} if _os.environ.get("ART_ALL") else dict(NEW)
ALL = {**V7, **NEW}
