"""v6 scene library: everything in art_v5 plus 32 new scenes (8 per reel) and 4 new panel colour themes,
for BG 3.8 (just start), 17.15 (kind speech), 2.56 (steady mind) and 5.18 (equal vision)."""
import math, random
from kit import person, krishna, arjuna, shade
from art_flat import W, H, lin, mandala
from art_layers import L, PROC, chariot_parts
from art_v4 import FULL, bg_rect, person_layers, hand_pos, glow, text, room, panel
from art_v5 import SHOTS as V5, note


# ================================================================== small props
def phone(x, y, w=56, h=98, screen="#9ad1ff", rot=0):
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="{w*.18}" fill="#1b1b22"/>'
            f'<rect x="{x-w/2+5}" y="{y-h/2+6}" width="{w-10}" height="{h-12}" rx="{w*.1}" fill="{screen}"/></g>')


def bubble(x, y, w, h, lines, col="#2b2d42", border="#2b2d42", size=40, tail=(0, 1), fill="#fff"):
    tx, ty = x + tail[0] * w * .3, y + h / 2
    tail_svg = f'<path d="M{tx-22} {ty-4} L{tx+tail[0]*30} {ty+50} L{tx+22} {ty-4} Z" fill="{fill}" stroke="{border}" stroke-width="5"/>'
    body = f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="{min(40, h/2)}" fill="{fill}" stroke="{border}" stroke-width="5"/>'
    cover = f'<rect x="{tx-20}" y="{ty-9}" width="40" height="12" fill="{fill}"/>'
    n = len(lines)
    txt = "".join(text(x, y + (i - (n - 1) / 2) * size * 1.15 + size * .35, s, size, col, 800) for i, s in enumerate(lines))
    return tail_svg + body + cover + txt


def sticky(x, y, label, col="#ffd166", rot=0, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-80" y="-70" width="160" height="140" fill="{col}"/>'
            f'<rect x="-80" y="-70" width="160" height="18" fill="{shade(col, .85)}"/>'
            + text(0, 18, label, 30, "#3d405b", 700) + '</g>')


def heart(x, y, s=1.0, col="#ff4d6d"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 0 c-20 -30 -60 -10 -40 20 l40 40 l40 -40 c20 -30 -20 -50 -40 -20Z" fill="{col}"/>'


def tick(x, y, s=1.0, col="#2a9d8f", w=12):
    return f'<path transform="translate({x} {y}) scale({s})" d="M-30 0 l22 22 l44 -50" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


def helmet(F, col="#e63946"):
    cx, cy = F.piv["head_c"]
    s = F.s
    return (f'<path d="M{cx-58*s} {cy+4*s} Q{cx-60*s} {cy-70*s} {cx} {cy-70*s} Q{cx+60*s} {cy-70*s} {cx+58*s} {cy+4*s} Z" fill="{col}"/>'
            f'<path d="M{cx-50*s} {cy-6*s} L{cx+50*s} {cy-6*s}" stroke="{shade(col, .7)}" stroke-width="{8*s}"/>')


def cap(F, col="#1d3557"):
    cx, cy = F.piv["head_c"]
    s = F.s
    return (f'<path d="M{cx-50*s} {cy-28*s} Q{cx} {cy-80*s} {cx+50*s} {cy-28*s} Z" fill="{col}"/>'
            f'<rect x="{cx-10*s}" y="{cy-36*s}" width="{80*s}" height="{12*s}" rx="{5*s}" fill="{shade(col, .7)}"/>'
            f'<circle cx="{cx}" cy="{cy-52*s}" r="{8*s}" fill="#ffd166"/>')


def diya(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 Q0 26 30 0 Z" fill="#c8553d"/><path d="M-30 0 Q0 8 30 0" stroke="#8a3324" stroke-width="3" fill="none"/></g>')


def flame(x, y, s=1.0):
    return f'<ellipse cx="{x}" cy="{y-14*s}" rx="{7*s}" ry="{15*s}" fill="#ffd166"/><ellipse cx="{x}" cy="{y-10*s}" rx="{3.5*s}" ry="{8*s}" fill="#fff3c4"/>'


def tree(x, base, h, col, trunk="#6b4226"):
    return (f'<rect x="{x-12}" y="{base-h}" width="24" height="{h}" fill="{trunk}"/>'
            f'<circle cx="{x}" cy="{base-h}" r="{h*.42:.0f}" fill="{col}"/><circle cx="{x+30}" cy="{base-h+30}" r="{h*.3:.0f}" fill="{shade(col, 1.1)}"/>')


def cow(x, y, s=1.0, flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x} {y}) scale({sx} {s})"><ellipse cx="0" cy="-70" rx="110" ry="58" fill="#f4efe6"/><circle cx="-40" cy="-80" r="20" fill="#8d6e63"/>'
            '<rect x="-80" y="-30" width="18" height="70" fill="#f4efe6"/><rect x="60" y="-30" width="18" height="70" fill="#f4efe6"/><rect x="-40" y="-30" width="16" height="66" fill="#e6dccf"/>'
            '<path d="M-110 -95 L-160 -110 L-170 -70 L-130 -50 Z" fill="#f4efe6"/><path d="M-150 -112 l-12 -20 M-140 -110 l4 -22" stroke="#c9b28a" stroke-width="6"/>'
            '<circle cx="-150" cy="-92" r="4" fill="#2b2d42"/><path d="M110 -80 q30 20 20 60" stroke="#e6dccf" stroke-width="8" fill="none"/></g>')


def elephant(x, y, s=1.0, flip=False):
    sx = -s if flip else s
    c, d = "#9a9ca8", "#7d7f8c"
    return (f'<g transform="translate({x} {y}) scale({sx} {s})">'
            f'<ellipse cx="0" cy="-150" rx="150" ry="100" fill="{c}"/>'
            f'<rect x="-120" y="-90" width="46" height="90" rx="14" fill="{d}"/><rect x="-50" y="-90" width="46" height="90" rx="14" fill="{c}"/>'
            f'<rect x="50" y="-90" width="46" height="90" rx="14" fill="{d}"/><rect x="100" y="-90" width="40" height="90" rx="14" fill="{c}"/>'
            f'<circle cx="-150" cy="-190" r="70" fill="{c}"/><path d="M-130 -230 Q-80 -260 -70 -170 Q-90 -120 -130 -150 Z" fill="{d}"/>'
            f'<path d="M-200 -170 Q-240 -90 -205 -20" stroke="{c}" stroke-width="34" fill="none" stroke-linecap="round"/>'
            f'<path d="M-185 -150 q-20 20 -40 10" stroke="#fffaf0" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-170" cy="-205" r="7" fill="#2b2d42"/><path d="M150 -170 q30 30 20 80" stroke="{d}" stroke-width="8" fill="none"/>'
            f'<path d="M-210 -250 q40 -30 70 0" stroke="#e63946" stroke-width="10" fill="none"/></g>')


def dog(x, y, s=1.0, col="#c08552", flip=False):
    sx = -s if flip else s
    d = shade(col, .8)
    return (f'<g transform="translate({x} {y}) scale({sx} {s})"><ellipse cx="0" cy="-60" rx="70" ry="34" fill="{col}"/>'
            f'<rect x="-56" y="-40" width="16" height="40" rx="6" fill="{d}"/><rect x="40" y="-40" width="16" height="40" rx="6" fill="{d}"/>'
            f'<rect x="-30" y="-40" width="16" height="40" rx="6" fill="{col}"/><rect x="18" y="-40" width="16" height="40" rx="6" fill="{col}"/>'
            f'<circle cx="-70" cy="-96" r="32" fill="{col}"/><ellipse cx="-100" cy="-88" rx="18" ry="12" fill="{d}"/><circle cx="-114" cy="-90" r="6" fill="#2b2d42"/>'
            f'<path d="M-60 -122 q14 -6 14 30 q-16 -4 -14 -30" fill="{d}"/><circle cx="-78" cy="-102" r="5" fill="#2b2d42"/>'
            f'<path d="M66 -70 q30 -20 24 -50" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round"/></g>')


def bike(x, y, s=1.0, col="#e63946"):
    """bicycle frame (no wheels) centred between wheel hubs at (x-150s, y) and (x+150s, y)."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke-linecap="round" fill="none">'
            f'<path d="M-150 0 L-40 -150 L100 -150 L150 0 M-40 -150 L0 0 L100 -150 M-150 0 L0 0" stroke="{col}" stroke-width="14"/>'
            f'<path d="M-40 -150 L-55 -185 M-80 -188 L-30 -188" stroke="#2b2d42" stroke-width="14"/>'
            f'<path d="M100 -150 L110 -200 L80 -215" stroke="#2b2d42" stroke-width="12"/><circle cx="0" cy="0" r="18" fill="#2b2d42"/></g>')


def wheel(x, y, r=110):
    spokes = "".join(f'<line x1="{x}" y1="{y}" x2="{x+r*math.cos(math.radians(a)):.0f}" y2="{y+r*math.sin(math.radians(a)):.0f}" stroke="#adb5bd" stroke-width="3"/>' for a in range(0, 360, 30))
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#2b2d42" stroke-width="16"/>{spokes}<circle cx="{x}" cy="{y}" r="10" fill="#495057"/>'


def string_lights(y0, n=12, col_list=("#ffd166", "#ff8fab", "#8ecae6", "#b9fbc0")):
    pts = [(i * 1080 / (n - 1), y0 + 40 * math.sin(math.pi * (i % 4) / 3)) for i in range(n)]
    wire = "M" + " L".join(f"{x:.0f} {yy:.0f}" for x, yy in pts)
    bulbs = "".join(f'<circle cx="{x:.0f}" cy="{yy+16:.0f}" r="12" fill="{col_list[i % len(col_list)]}"/>' for i, (x, yy) in enumerate(pts))
    return f'<path d="{wire}" stroke="#333" stroke-width="3" fill="none"/>', bulbs


def sun_disc(cx, cy, r, col="#fff1c1", g="#fff3c4", id_="sd"):
    return glow(cx, cy, r * 3.2, g, .9, id_) + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'


# ================================================================== reel A: BG 3.8, just start
def todo_pile():
    bg = room("#e9ecef", "#dee2e6", "#adb5bd", 1300)
    labels = [("Taxes", "#ffd166", -6), ("Email boss", "#ff8fab", 4), ("Gym", "#8ecae6", -3), ("Call bank", "#b9fbc0", 5),
              ("Study", "#ffd166", 3), ("Fix bike", "#ffadad", -5), ("Clean room", "#caffbf", 2), ("Reply HR", "#a0c4ff", -4),
              ("Dentist", "#fdffb6", 6), ("Laundry", "#ffc6ff", -2), ("Budget", "#9bf6ff", 4), ("Resume", "#ffd6a5", -6)]
    notes = []
    for i, (lab, col, r) in enumerate(labels):
        x, y = 170 + (i % 4) * 245, 300 + (i // 4) * 200
        notes.append(L(f"n{i}", sticky(x, y, lab, col, r), pivot=(x, y), pop=0.15 + i * 0.28, sway=(1.5, 3 + i % 3, i)))
    sofa = '<rect x="160" y="1080" width="820" height="260" rx="70" fill="#6d597a"/><rect x="120" y="1240" width="900" height="220" rx="60" fill="#56445d"/>'
    F = person(640, 1460, 1.1, pose="sit", expr="neutral", shirt="#b56576", arm_r=-140, arm_l=-40)
    hx, hy = hand_pos(F, "arm_r", -140)
    ph = phone(hx, hy - 30) + glow(hx, hy - 40, 160, "#7fc8ff", .45, "tpg")
    return [L("bg", bg), *notes, L("sofa", sofa), *person_layers(F, "idle", extra={"head": {"sway": (1.5, 4, 0)}}),
            L("ph", ph, pivot=F.piv["arm_r"], sway=(2, 3, 1)), PROC("dust", type="dust", n=18, color=(255, 255, 255), region=(100, 200, 1000, 1100))]


def monday_calendar():
    bg = room("#fff8f0", "#ffe8d6", "#cb997e", 1420)
    cal = ('<rect x="140" y="220" width="800" height="880" rx="20" fill="#fff" stroke="#ddbea9" stroke-width="8"/>'
           '<rect x="140" y="220" width="800" height="130" rx="20" fill="#e76f51"/>' + text(540, 308, "THIS MONTH", 60, "#fff", 800)
           + "".join(text(210 + i * 111, 400, d, 28, "#6c757d", 800) for i, d in enumerate(["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]))
           + "".join(f'<rect x="{160+(i%7)*111}" y="{425+(i//7)*130}" width="100" height="116" rx="10" fill="#fdf0e6"/>' + text(180 + (i % 7) * 111, 455 + (i // 7) * 130, str(i + 1), 24, "#a5a58d", 700, "start") for i in range(31)))
    circles, crosses = [], []
    for k in range(5):
        cx, cy = 210, 483 + k * 130
        circles.append(L(f"c{k}", f'<ellipse cx="{cx}" cy="{cy}" rx="52" ry="58" fill="none" stroke="#e63946" stroke-width="8"/>' + text(cx, cy + 12, "Start!", 22, "#e63946", 800), pivot=(cx, cy), pop=0.3 + k * 0.85))
        crosses.append(L(f"x{k}", f'<path d="M{cx-44} {cy-44} L{cx+44} {cy+44} M{cx+44} {cy-44} L{cx-44} {cy+44}" stroke="#6c757d" stroke-width="10" stroke-linecap="round"/>', pivot=(cx, cy), pop=0.75 + k * 0.85))
    F = person(820, 1620, 1.05, pose="stand", expr="worried", shirt="#457b9d", arm_l=10, arm_r=-150)
    thought = bubble(680, 1180, 400, 120, ["Next Monday..."], "#2b2d42", "#2b2d42", 42)
    return [L("bg", bg), L("cal", cal), *circles, *crosses, *person_layers(F, "nervous", extra={"arm_r": {"sway": (6, 1.2, 0)}}),
            L("thought", thought, pivot=(680, 1180), pop=1.0, bob=(6, 2, 0))]


def gym_bag():
    bg = room("#d8e2dc", "#c5d3cb", "#9c6644", 1340)
    door = ('<rect x="560" y="300" width="380" height="1040" rx="8" fill="#7f5539"/><rect x="590" y="340" width="320" height="440" rx="6" fill="#9c6644"/>'
            '<rect x="590" y="820" width="320" height="480" rx="6" fill="#9c6644"/><circle cx="880" cy="860" r="18" fill="#e9c46a"/>')
    hooks = '<rect x="120" y="520" width="340" height="20" rx="8" fill="#6b4226"/>' + "".join(f'<circle cx="{x}" cy="560" r="10" fill="#495057"/>' for x in (170, 290, 410))
    jacket = '<path d="M250 560 L200 600 L180 860 L400 860 L380 600 L330 560 Z" fill="#457b9d"/><path d="M290 560 L290 860" stroke="#1d3557" stroke-width="4"/>'
    mat = '<rect x="140" y="1050" width="60" height="290" rx="30" fill="#9d4edd"/><ellipse cx="170" cy="1050" rx="30" ry="12" fill="#c77dff"/>'
    bag = ('<rect x="260" y="1180" width="420" height="190" rx="60" fill="#264653"/><rect x="260" y="1250" width="420" height="16" fill="#2a9d8f"/>'
           '<path d="M340 1180 Q470 1080 600 1180" stroke="#1b3a44" stroke-width="22" fill="none"/>' + text(470, 1330, "GYM", 50, "#e9c46a", 800))
    dust = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#bfa98a" opacity=".55"/>' for x, y, r in [(300, 1200, 6), (360, 1192, 4), (520, 1196, 5), (600, 1210, 4), (450, 1188, 3), (640, 1236, 5)])
    web = '<path d="M680 1180 L760 1080 M680 1180 L780 1170 M680 1180 L740 1130" stroke="#fff" stroke-width="2" opacity=".8"/><path d="M700 1155 Q718 1150 726 1128 M712 1170 Q740 1160 752 1120" stroke="#fff" stroke-width="2" fill="none" opacity=".8"/>'
    spider = '<line x1="760" y1="1080" x2="760" y2="1140" stroke="#fff" stroke-width="2"/><circle cx="760" cy="1150" r="10" fill="#2b2d42"/>' + "".join(f'<path d="M760 1150 l{dx} {dy}" stroke="#2b2d42" stroke-width="3"/>' for dx, dy in [(-16, -8), (16, -8), (-16, 6), (16, 6)])
    cat = '<g transform="translate(470 1190)"><ellipse cx="0" cy="-34" rx="90" ry="38" fill="#f4a261"/><circle cx="-76" cy="-50" r="34" fill="#f4a261"/><path d="M-100 -74 l8 -30 l16 24 Z M-66 -80 l10 -28 l12 26 Z" fill="#f4a261"/><path d="M-90 -50 q8 6 16 0 M-70 -50 q8 6 16 0" stroke="#6b4226" stroke-width="3" fill="none"/><path d="M88 -30 q40 -10 30 -50" stroke="#f4a261" stroke-width="16" fill="none" stroke-linecap="round"/></g>'
    zz = text(330, 1060, "z z z", 44, "#6c757d", 800)
    shoes = '<ellipse cx="780" cy="1380" rx="60" ry="20" fill="#e63946"/><ellipse cx="880" cy="1384" rx="60" ry="20" fill="#e63946"/>'
    return [L("bg", bg), L("door", door), L("hooks", hooks), L("jacket", jacket, pivot=(290, 560), sway=(1, 4, 0)), L("mat", mat), L("bag", bag), L("dust", dust),
            L("web", web), L("spider", spider, pivot=(760, 1080), sway=(6, 2.4, 0)), L("cat", cat, pivot=(470, 1190), breathe=(.05, 2.6)),
            L("zz", zz, drift=(10, -30), alpha=(.2, 2)), L("shoes", shoes), PROC("dust2", type="dust", n=30, color=(255, 250, 230), region=(150, 700, 900, 1350))]


def temple_lamps():
    bg = bg_rect("tl", [(0, "#2b0f0e"), (.6, "#5c1f12"), (1, "#8a3b12")])
    arch = ('<path d="M140 1920 L140 640 Q140 300 540 260 Q940 300 940 640 L940 1920 Z" fill="#3a1410"/>'
            '<path d="M200 1920 L200 660 Q200 360 540 330 Q880 360 880 660 L880 1920 Z" fill="#1e0907"/>')
    pillars = "".join(f'<rect x="{x}" y="380" width="90" height="1540" fill="#6d2e1a"/><rect x="{x-14}" y="380" width="118" height="40" fill="#8a4a24"/>' + "".join(f'<rect x="{x+10}" y="{460+k*180}" width="70" height="10" fill="#4a1d10"/>' for k in range(8)) for x in (20, 970))
    alt_glow = glow(540, 900, 520, "#ffb347", .55, "tlg")
    altar = ('<rect x="330" y="1020" width="420" height="40" rx="8" fill="#b5651d"/><rect x="360" y="1060" width="360" height="300" fill="#7a3b12"/>'
             '<path d="M540 700 Q470 820 540 960 Q610 820 540 700 Z" fill="#2a9d8f"/><ellipse cx="540" cy="840" rx="34" ry="60" fill="#1d3557"/><ellipse cx="540" cy="846" rx="16" ry="28" fill="#e9c46a"/>'
             '<path d="M380 990 L700 940" stroke="#7a4a1d" stroke-width="16" stroke-linecap="round"/><path d="M400 986 l10 -2 M680 944 l10 -2" stroke="#f0c24b" stroke-width="18"/>'
             + "".join(f'<circle cx="{x}" cy="1012" r="16" fill="{c}"/>' for x, c in zip(range(350, 740, 32), ["#f4a261", "#e76f51", "#ffd166"] * 5)))
    lamps = "".join(diya(x, y, 1.0) for x, y in [(260, 1500), (380, 1540), (540, 1560), (700, 1540), (820, 1500), (300, 1680), (460, 1710), (620, 1710), (780, 1680)])
    flames = "".join(flame(x, y, 1.1) for x, y in [(260, 1500), (380, 1540), (540, 1560), (700, 1540), (820, 1500), (300, 1680), (460, 1710), (620, 1710), (780, 1680)])
    fglow = "".join(glow(x, y - 16, 90, "#ffb347", .45, f"fg{i}") for i, (x, y) in enumerate([(260, 1500), (540, 1560), (820, 1500), (460, 1710), (620, 1710)]))
    bell = '<line x1="540" y1="330" x2="540" y2="470" stroke="#b8861f" stroke-width="6"/><path d="M500 540 Q500 470 540 466 Q580 470 580 540 L592 556 L488 556 Z" fill="#f0c24b"/><circle cx="540" cy="566" r="12" fill="#b8861f"/>'
    smoke = "".join(f'<path d="M{x} 1000 q20 -40 0 -80 q-20 -40 0 -80" stroke="#fff" stroke-width="5" fill="none" opacity=".25"/>' for x in (420, 660))
    return [L("bg", bg), L("arch", arch), L("pillars", pillars), L("alt_glow", alt_glow, pivot=(540, 900), pulse=(.05, 2.6, 0)), L("altar", altar),
            L("bell", bell, pivot=(540, 330), sway=(5, 2.2, 0)), L("smoke", smoke, drift=(4, -40), alpha=(.2, 2.4)), L("fglow", fglow, alpha=(.6, .9)), L("lamps", lamps),
            L("flames", flames, alpha=(.8, .5)), PROC("sparks", type="sparks", n=40, color=(255, 200, 120), region=(150, 600, 930, 1800))]


def arjuna_bow_down():
    sky = bg_rect("abd", [(0, "#3d1e3c"), (.55, "#b5446e"), (.8, "#f28f3b"), (1, "#ffd59e")])
    sun = sun_disc(300, 1020, 120, "#ffe8b0", "#ffcf8b", "abs")
    rnd = random.Random(8)
    army = "".join(f'<rect x="{i*46-30}" y="{1080-rnd.uniform(60, 140):.0f}" width="5" height="140" fill="#4a1e33"/>' for i in range(26)) + '<rect x="-40" y="1060" width="1160" height="60" fill="#4a1e33"/>'
    ground = '<rect y="1100" width="1080" height="820" fill="#7a4b3a"/><path d="M0 1100 Q540 1060 1080 1100 L1080 1180 L0 1180 Z" fill="#8f5b45"/>'
    wheel_ = '<g opacity=".95">' + wheel(880, 1200, 190).replace("#2b2d42", "#5c3a21").replace("#adb5bd", "#8a5a33") + '</g>'
    flag = '<rect x="960" y="560" width="10" height="560" fill="#5c3a21"/><path d="M970 570 Q1040 560 1080 610 Q1030 640 970 650 Z" fill="#f4a261"/>'
    K = krishna(640, 1560, .95, pose="bless", flip=True)
    A = arjuna(330, 1560, 1.0)
    bow = '<path d="M120 1560 Q300 1500 470 1570" stroke="#7a4a1d" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M120 1560 L470 1570" stroke="#f1e3c6" stroke-width="3"/>'
    arrows = "".join(f'<line x1="{x}" y1="1590" x2="{x+150}" y2="1570" stroke="#5c3a21" stroke-width="6"/><path d="M{x+150} 1570 l-14 -8 l2 18 Z" fill="#adb5bd"/>' for x in (160, 200))
    return [L("sky", sky), L("sun", sun, pivot=(300, 1020), pulse=(.03, 3, 0)), L("army", army, bobx=(4, 6, 0)), L("ground", ground),
            L("flag", flag, pivot=(965, 1120), sway=(1.5, 2, 0)), L("wheel", wheel_),
            L("bow", bow), L("arrows", arrows),
            L("a_body", A.parts["body"], pivot=A.piv["hip"], breathe=(.015, 3)), L("a_arms", A.parts["arms"], pivot=A.piv["arms"], sway=(1, 3, 0)),
            L("a_head", A.parts["head"], pivot=A.piv["neck"], sway=(2, 3.4, 0)),
            L("k_hair", K.parts["hair"], pivot=K.piv["neck"], sway=(1.5, 3.4, 0)), L("k_body", K.parts["body"], pivot=(640, 1560), breathe=(.01, 4)),
            L("k_arm_rest", K.parts["arm_rest"], pivot=K.piv["arm_rest"], sway=(1.5, 4, 1)),
            L("k_head", K.parts["head"], pivot=K.piv["neck"], sway=(2.5, 3.4, 0)), L("k_feather", K.parts["feather"], pivot=K.piv["feather"], sway=(6, 2.2, 0)),
            L("k_arm", K.parts["arm_bless"], pivot=K.piv["arm_bless"], sway=(4, 2.6, 0)),
            PROC("dust", type="dust", n=40, color=(255, 220, 180), region=(0, 900, 1080, 1700))]


def shoes_on():
    bg = room("#fefae0", "#f2e8cf", "#bc6c25", 1380)
    door = ('<rect x="560" y="260" width="420" height="1120" fill="#fff7d6"/>' + sun_disc(780, 520, 80, "#fff1c1", "#fff3c4", "sos")
            + '<path d="M560 1000 Q770 940 980 1010 L980 1380 L560 1380 Z" fill="#a7c957"/><rect x="540" y="240" width="460" height="1150" fill="none" stroke="#6b4226" stroke-width="26"/>')
    step = '<rect x="80" y="1260" width="520" height="120" rx="10" fill="#8d5524"/><rect x="80" y="1260" width="520" height="20" fill="#a0673a"/>'
    F = person(470, 1520, 1.1, pose="sit", expr="focused", shirt="#2a9d8f", arm_r=-20, arm_l=10)
    F.parts["head"] = F.parts["head"]
    shoe = '<path d="M500 1490 Q520 1450 580 1460 L640 1478 Q660 1500 640 1514 L500 1514 Z" fill="#e63946"/><path d="M520 1470 l20 22 M540 1466 l20 22 M560 1464 l16 22" stroke="#fff" stroke-width="5"/>'
    laces = '<path d="M548 1458 q-30 -40 -10 -60 M560 1458 q30 -40 10 -60" stroke="#fff" stroke-width="5" fill="none"/>'
    watch = ('<circle cx="270" cy="640" r="150" fill="#fff" stroke="#2b2d42" stroke-width="14"/><rect x="250" y="460" width="40" height="40" rx="6" fill="#2b2d42"/>'
             + "".join(f'<line x1="{270+120*math.cos(math.radians(a)):.0f}" y1="{640+120*math.sin(math.radians(a)):.0f}" x2="{270+136*math.cos(math.radians(a)):.0f}" y2="{640+136*math.sin(math.radians(a)):.0f}" stroke="#2b2d42" stroke-width="6"/>' for a in range(0, 360, 30))
             + text(270, 860, "2 MIN", 56, "#e76f51", 800))
    hand = '<line x1="270" y1="640" x2="270" y2="530" stroke="#e63946" stroke-width="8" stroke-linecap="round"/><circle cx="270" cy="640" r="12" fill="#e63946"/>'
    return [L("bg", bg), L("door", door), L("step", step), L("watch", watch), L("hand", hand, pivot=(270, 640), rotate=60),
            *person_layers(F, "idle", extra={"arm_r": {"sway": (8, .6, 0)}, "arm_l": {"sway": (8, .6, .3)}, "head": {"sway": (2, 2, 0)}}),
            L("shoe", shoe), L("laces", laces, pivot=(554, 1458), sway=(10, .6, 0)), PROC("sparks", type="sparks", n=20, color=(255, 240, 170), region=(560, 300, 980, 1000))]


def one_task():
    bg = room("#f1faee", "#e3efe6", "#457b9d", 1400)
    board = '<rect x="120" y="230" width="840" height="760" rx="18" fill="#c9ada7"/><rect x="140" y="250" width="800" height="720" rx="12" fill="#e5d3cf"/>'
    faded = "".join(sticky(x, y, lab, col, r).replace('fill="#3d405b"', 'fill="#8d8d99"') for x, y, lab, col, r in
                    [(270, 380, "Budget", "#e9ecef", -4), (810, 380, "Laundry", "#e9ecef", 5), (270, 820, "Email", "#e9ecef", 3), (810, 820, "Reading", "#e9ecef", -5)])
    main = sticky(540, 600, "Finish report", "#ffd166", -2, 1.6)
    tk = tick(560, 640, 2.4, "#2a9d8f", 14)
    F = person(760, 1720, 1.15, pose="stand", expr="happy", shirt="#e76f51", sex="f", arm_r=-160, arm_l=12, flip=True)
    stars = "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0 -30 L8 -8 L30 0 L8 8 L0 30 L-8 8 L-30 0 L-8 -8 Z" fill="#ffd166"/>' for x, y, s in [(360, 470, 1), (720, 450, .8), (380, 760, .7), (740, 760, 1)])
    return [L("bg", bg), L("board", board), L("faded", faded), L("main", main, pivot=(540, 600), pulse=(.02, 2, 0)),
            L("tick", tk, wipe=(1.0, .6)), L("stars", stars, pivot=(540, 600), pop=1.6, pulse=(.08, 1, 0)),
            *person_layers(F, "happy", extra={"arm_r": {"sway": (6, 1, 0)}}), PROC("sparks", type="sparks", n=30, color=(255, 214, 102), region=(200, 300, 900, 900))]


def bike_ride():
    sky = bg_rect("br", [(0, "#90e0ef"), (1, "#e0fbfc")])
    sun = sun_disc(860, 340, 80, "#fff1c1", "#fff3c4", "brs")
    hills = '<path d="M-300 1000 Q0 820 400 940 Q700 800 1000 930 Q1300 820 1500 940 L1500 1300 L-300 1300 Z" fill="#95d5b2"/>'
    hills2 = '<path d="M-300 1150 Q100 1020 500 1120 Q900 1000 1500 1130 L1500 1400 L-300 1400 Z" fill="#74c69d"/>'
    trees = "".join(tree(x, 1180, h, c) for x, h, c in [(-100, 240, "#40916c"), (200, 280, "#52b788"), (520, 220, "#40916c"), (820, 260, "#2d6a4f"), (1120, 240, "#52b788"), (1420, 280, "#40916c")])
    road = '<rect y="1300" width="1080" height="620" fill="#6c757d"/><rect y="1300" width="1080" height="24" fill="#adb5bd"/>'
    dashes = "".join(f'<rect x="{x}" y="1560" width="140" height="18" rx="8" fill="#f8f9fa"/>' for x in range(-200, 2400, 300))
    bx, by = 540, 1430
    frame = bike(bx, by, 1.0)
    F = person(bx + 55, by + 20, 1.0, pose="sit", expr="happy", shirt="#ffb703", arm_r=-50, arm_l=-45)
    return [L("sky", sky), L("sun", sun, pivot=(860, 340), pulse=(.04, 3, 0)), L("clouds", "".join(f'<g fill="#fff" opacity=".9"><ellipse cx="{x}" cy="{y}" rx="120" ry="38"/><circle cx="{x-30}" cy="{y-20}" r="40"/><circle cx="{x+30}" cy="{y-28}" r="48"/></g>' for x, y in [(200, 300), (600, 220), (1200, 360)]), drift=(-25, 0)),
            L("hills", hills, drift=(-20, 0)), L("hills2", hills2, drift=(-45, 0)), L("trees", trees, drift=(-140, 0)), L("road", road), L("dashes", dashes, drift=(-500, 0)),
            L("w1", wheel(bx - 150, by), pivot=(bx - 150, by), rotate=420), L("w2", wheel(bx + 150, by), pivot=(bx + 150, by), rotate=420),
            *person_layers(F, "idle", extra={"legs": {"pivot": F.piv["legs"], "sway": (10, .86, 0)}, "head": {"sway": (2, 2, 0), "bob": (3, .43, 0)}, "torso": {"pivot": F.piv["hip"], "bob": (3, .43, 0)}}),
            L("frame", frame), PROC("dust", type="dust", n=20, color=(255, 255, 255), region=(0, 1250, 600, 1500))]


# ================================================================== reel B: BG 17.15, kind speech
def comment_troll():
    bg = bg_rect("ct", [(0, "#1a1a2e"), (1, "#16213e")])
    glow_ = glow(540, 900, 700, "#4361ee", .25, "ctg")
    ph = ('<rect x="200" y="160" width="680" height="1300" rx="70" fill="#0b0b12"/><rect x="226" y="200" width="628" height="1220" rx="48" fill="#f8f9fa"/>'
          '<rect x="226" y="200" width="628" height="110" rx="48" fill="#fff"/>' + text(540, 272, "Comments", 40, "#212529", 800)
          + '<rect x="262" y="340" width="556" height="420" rx="20" fill="#bde0fe"/><circle cx="420" cy="480" r="70" fill="#ffb703"/><path d="M262 700 L420 560 L560 680 L680 590 L818 700 L818 760 L262 760 Z" fill="#52b788"/>'
          + text(540, 810, "My first painting!", 36, "#212529", 700))
    def comment(y, name, msg, col, av):
        return (f'<circle cx="300" cy="{y}" r="30" fill="{av}"/>' + text(350, y - 6, name, 28, "#212529", 800, "start") + text(350, y + 32, msg, 30, col, 600, "start"))
    c1 = comment(900, "anu_draws", "Love the colours!", "#495057", "#f4a261")
    c2 = comment(1010, "ravi.k", "So proud of you", "#495057", "#2a9d8f")
    bad = ('<rect x="246" y="1080" width="588" height="130" rx="18" fill="#ffe5e5"/>' + comment(1140, "user_8841", "Honestly? Just quit.", "#d00000", "#6c757d"))
    thumb = '<g transform="translate(700 1500)"><rect x="-60" y="-40" width="120" height="380" rx="60" fill="#c68a5e"/><ellipse cx="0" cy="-30" rx="52" ry="40" fill="#e0a77a"/></g>'
    sad = '<circle cx="760" cy="860" r="34" fill="#ffd166"/><circle cx="748" cy="852" r="4" fill="#212529"/><circle cx="772" cy="852" r="4" fill="#212529"/><path d="M746 878 q14 -12 28 0" stroke="#212529" stroke-width="4" fill="none"/><path d="M748 860 q-4 14 0 18" stroke="#48cae4" stroke-width="5" fill="none"/>'
    return [L("bg", bg), L("glow", glow_, pivot=(540, 900), pulse=(.04, 3, 0)), L("ph", ph), L("c1", c1), L("c2", c2),
            L("bad", bad, wipe=(0.5, 1.0)), L("sad", sad, pivot=(760, 860), pop=1.8, bob=(4, 1.5, 0)), L("thumb", thumb, pivot=(700, 1500), bob=(14, .3, 0))]


def gossip_pantry():
    bg = room("#f0efeb", "#e2e0d8", "#8d99ae", 1400)
    counter = '<rect x="0" y="900" width="1080" height="40" fill="#495057"/><rect x="0" y="940" width="1080" height="200" fill="#adb5bd"/>'
    cabinets = "".join(f'<rect x="{x}" y="240" width="230" height="300" rx="8" fill="#ced4da" stroke="#adb5bd" stroke-width="6"/><rect x="{x+190}" y="370" width="12" height="60" rx="5" fill="#6c757d"/>' for x in (40, 290, 540, 790))
    coffee = '<rect x="770" y="680" width="200" height="220" rx="16" fill="#343a40"/><rect x="800" y="710" width="140" height="70" rx="8" fill="#0b090a"/><circle cx="870" cy="745" r="14" fill="#2ec4b6"/><rect x="840" y="830" width="60" height="60" rx="8" fill="#fff"/>'
    steam = '<path d="M860 820 q14 -20 0 -40 q-14 -20 0 -40 M880 820 q14 -20 0 -40 q-14 -20 0 -40" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>'
    A = person(300, 1560, 1.05, pose="stand", expr="happy", shirt="#9d4edd", sex="f", arm_r=-40, arm_l=10)
    B = person(560, 1580, 1.05, pose="stand", expr="surprised", shirt="#06d6a0", arm_l=40, arm_r=-8, flip=True)
    C = person(920, 1640, .95, pose="stand", expr="sad", shirt="#ef476f", sex="f", style="bun", arm_l=6, arm_r=-6)
    whisper = bubble(380, 640, 470, 150, ["Did you hear", "about Priya...?"], "#7b2cbf", "#7b2cbf", 38)
    door = '<rect x="800" y="1000" width="260" height="400" fill="#dee2e6"/>'
    return [L("bg", bg), L("cabinets", cabinets), L("counter", counter), L("coffee", coffee), L("steam", steam, drift=(0, -20), alpha=(.2, 1.6)),
            L("door", door), *person_layers(C, "idle", prefix="c", t0=1, extra={"head": {"sway": (2, 4, 0)}}),
            *person_layers(A, "idle", prefix="a", extra={"head": {"sway": (6, 1.4, 0)}}), *person_layers(B, "idle", prefix="b", t0=.4, extra={"head": {"sway": (5, 1.4, .5)}}),
            L("whisper", whisper, pivot=(380, 640), pop=.4, bob=(5, 2, 0))]


def snap_call():
    left = '<rect width="1080" height="1920" fill="#22223b"/><rect x="0" y="0" width="1080" height="1100" fill="#3a3a5c"/>'
    win = '<rect x="80" y="200" width="380" height="460" rx="10" fill="#14213d" stroke="#4a4e69" stroke-width="14"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff"/>' for x, y in [(150, 280), (300, 320), (400, 260), (200, 460), (360, 520)])
    desk = '<rect x="0" y="1360" width="1080" height="40" fill="#5c4d7d"/><rect x="0" y="1400" width="1080" height="520" fill="#3d3461"/>'
    laptop = '<path d="M80 1180 L420 1180 L400 1350 L100 1350 Z" fill="#2b2d42"/><path d="M96 1194 L404 1194 L388 1336 L112 1336 Z" fill="#e63946" opacity=".75"/><rect x="40" y="1346" width="420" height="16" rx="6" fill="#4a4e69"/>'
    warn = text(250, 1280, "DEADLINE", 44, "#fff", 800)
    F = person(640, 1620, 1.1, pose="stand", expr="angry", shirt="#4361ee", arm_r=-165, arm_l=-30)
    hx, hy = hand_pos(F, "arm_r", -165)
    ph = phone(hx - 10, hy - 30, 50, 90, "#9ad1ff", -20)
    shout = bubble(340, 560, 440, 140, ["Mom, NOT now!"], "#d00000", "#d00000", 46)
    mom_bg = '<circle cx="800" cy="560" r="200" fill="#ffe8d6" stroke="#fff" stroke-width="12"/>'
    M = person(800, 980, .8, pose="stand", expr="sad", shirt="#e76f51", sex="f", style="bun", hair="#6c757d", arm_r=-160, arm_l=6)
    mx, my = hand_pos(M, "arm_r", -160)
    mph = phone(mx, my - 20, 40, 72)
    clip = '<defs><clipPath id="momclip"><circle cx="800" cy="560" r="190"/></clipPath></defs>'
    mom = clip + '<g clip-path="url(#momclip)"><rect x="620" y="350" width="420" height="420" fill="#ffe8d6"/><rect x="620" y="660" width="420" height="120" fill="#d4a373"/>' + "".join(M.parts[k] for k in ("hair_back", "arm_l", "torso", "head", "arm_r") if k in M.parts) + mph + '</g>'
    jag = '<path d="M150 380 l30 -40 l10 50 l40 -30 l-10 50 l50 0 l-40 30" stroke="#ffd166" stroke-width="8" fill="none" stroke-linejoin="round"/>'
    return [L("left", left), L("win", win), L("desk", desk), L("laptop", laptop), L("warn", warn, alpha=(.3, .8)), *person_layers(F, "angry"),
            L("ph", ph, pivot=F.piv["arm_r"], sway=(14, .5, 0)), L("mom_bg", mom_bg, pivot=(800, 560), pop=.3), L("mom", mom, pivot=(800, 560), pop=.35, bob=(3, 3, 0)),
            L("shout", shout, pivot=(340, 560), pop=.8, bobx=(5, .25, 0))]


def river_ghat():
    sky = bg_rect("rg", [(0, "#1d2d50"), (.45, "#5e548e"), (.7, "#e07a5f"), (1, "#f2cc8f")])
    temple = ('<path d="M620 900 L620 640 L660 640 L700 500 L740 640 L780 640 L780 900 Z" fill="#2e1f3a"/><path d="M800 900 L800 720 L830 720 L860 620 L890 720 L920 720 L920 900 Z" fill="#2e1f3a"/>'
              '<path d="M690 520 L700 470 L710 520" fill="#ffd166"/><rect x="560" y="880" width="420" height="40" fill="#2e1f3a"/><path d="M700 470 L700 430 L740 444 L700 456" fill="#f4a261"/>')
    steps = "".join(f'<rect x="{-20+i*10}" y="{900+i*36}" width="1120" height="36" fill="{c}"/>' for i, c in enumerate(["#6d5770", "#5f4b66", "#53415a", "#47374f"]))
    water = f'<defs>{lin("rgw", [(0, "#4f6d9a"), (1, "#1b2a4a")])}</defs><rect y="1044" width="1080" height="880" fill="url(#rgw)"/>'
    refl = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="5" rx="2" fill="#ffd8a8" opacity=".5"/>' for x, y, w in [(500, 1100, 200), (560, 1170, 140), (480, 1240, 220), (600, 1320, 100)])
    rnd = random.Random(5)
    lamps = []
    for i in range(9):
        x, y = rnd.uniform(60, 1000), rnd.uniform(1250, 1850)
        s = 0.7 + (y - 1250) / 900
        lamps.append(L(f"lp{i}", glow(x, y - 16 * s, 90 * s, "#ffb347", .5, f"rgl{i}") + f'<path d="M{x-30*s} {y} L{x+30*s} {y} L{x+20*s} {y+16*s} L{x-20*s} {y+16*s} Z" fill="#a7c957"/>'
                       + f'<circle cx="{x}" cy="{y-2}" r="{12*s}" fill="#f4a261"/>' + flame(x, y - 8 * s, s), bobx=(30, 9 + i, i), bob=(5, 2.4, i * .3), alpha=(.75, 1.1 + i * .1)))
    priest = person(200, 1000, .55, pose="stand", expr="calm", shirt="#f4a261", arm_r=-150, arm_l=6)
    aarti = f'<circle cx="{hand_pos(priest, "arm_r", -150)[0]}" cy="{hand_pos(priest, "arm_r", -150)[1]-14}" r="14" fill="#ffd166"/>' + glow(hand_pos(priest, "arm_r", -150)[0], hand_pos(priest, "arm_r", -150)[1] - 14, 70, "#ffd166", .7, "aar")
    return [L("sky", sky), PROC("stars", type="twinkle", n=25, color=(255, 255, 255), region=(0, 0, 1080, 500)), L("temple", temple), L("steps", steps), L("water", water),
            L("refl", refl, bobx=(14, 2.6, 0), alpha=(.4, 1.6)), *person_layers(priest, "idle", prefix="pr"),
            L("aarti", aarti, pivot=priest.piv["arm_r"], sway=(25, 3, 0)), *lamps, PROC("ripples", type="ripples", center=(540, 1500))]


def krishna_garden():
    sky = bg_rect("kg", [(0, "#a2d2ff"), (.6, "#cdb4db"), (1, "#ffc8dd")])
    sun = sun_disc(820, 360, 90, "#fff1c1", "#fff3c4", "kgs")
    hills = '<path d="M-100 1100 Q300 940 640 1060 Q900 960 1200 1080 L1200 1300 L-100 1300 Z" fill="#b5e48c"/>'
    meadow = '<rect y="1200" width="1080" height="720" fill="#99d98c"/>'
    trunk = '<path d="M150 1300 Q180 950 120 760 L210 760 Q240 960 240 1300 Z" fill="#5c3d2e"/>'
    canopy = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [(170, 660, 200, "#52b788"), (340, 620, 150, "#40916c"), (40, 740, 130, "#2d6a4f"), (260, 500, 140, "#74c69d")])
    blossoms = "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#ffd166"/><circle cx="{x}" cy="{y}" r="7" fill="#f77f00"/>' for x, y in [(120, 560), (240, 640), (330, 540), (60, 700), (200, 760), (380, 680), (290, 450)])
    K = krishna(600, 1460, 1.05, pose="bless")
    deer = ('<g transform="translate(900 1520) scale(.9)"><ellipse cx="0" cy="-90" rx="90" ry="44" fill="#c97c5d"/><rect x="-70" y="-60" width="14" height="70" fill="#a65e41"/><rect x="56" y="-60" width="14" height="70" fill="#a65e41"/>'
            '<rect x="-40" y="-60" width="14" height="70" fill="#c97c5d"/><path d="M-80 -110 L-110 -190 L-80 -186 L-60 -120 Z" fill="#c97c5d"/><ellipse cx="-104" cy="-196" rx="26" ry="18" fill="#c97c5d"/>'
            '<path d="M-100 -210 l-10 -40 m4 18 l-20 -10 M-92 -210 l10 -40 m-4 18 l20 -10" stroke="#7f5539" stroke-width="5"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#f1e3c6"/>' for x, y in [(-20, -100), (10, -90), (30, -108), (-40, -84)]) + '</g>')
    tail = "".join(f'<ellipse cx="{240+150*math.cos(math.radians(a)):.0f}" cy="{1500+150*math.sin(math.radians(a)):.0f}" rx="22" ry="50" fill="#2a9d8f" transform="rotate({a+90} {240+150*math.cos(math.radians(a)):.0f} {1500+150*math.sin(math.radians(a)):.0f})"/>'
                   f'<circle cx="{240+170*math.cos(math.radians(a)):.0f}" cy="{1500+170*math.sin(math.radians(a)):.0f}" r="12" fill="#1d3557"/><circle cx="{240+170*math.cos(math.radians(a)):.0f}" cy="{1500+170*math.sin(math.radians(a)):.0f}" r="6" fill="#e9c46a"/>' for a in range(200, 341, 14))
    peacock = '<ellipse cx="240" cy="1540" rx="40" ry="60" fill="#1d4e89"/><path d="M230 1490 Q220 1420 250 1400" stroke="#1d4e89" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="255" cy="1396" r="18" fill="#1d4e89"/><path d="M270 1396 l20 6 l-20 4 Z" fill="#e9c46a"/><path d="M250 1378 l-6 -20 M256 1378 l4 -20" stroke="#1d4e89" stroke-width="3"/><rect x="226" y="1590" width="6" height="40" fill="#e9c46a"/><rect x="250" y="1590" width="6" height="40" fill="#e9c46a"/>'
    flowers = "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{c}"/>' for x, y, c in [(80, 1700, "#ff8fab"), (180, 1780, "#ffd166"), (420, 1720, "#fff"), (760, 1760, "#ff8fab"), (980, 1700, "#ffd166"), (880, 1840, "#fff")])
    return [L("sky", sky), L("sun", sun, pivot=(820, 360), pulse=(.04, 3, 0)), L("hills", hills), L("meadow", meadow), L("trunk", trunk),
            L("canopy", canopy, pivot=(200, 1300), sway=(1, 4, 0)), L("blossoms", blossoms, pivot=(200, 1300), sway=(1, 4, 0)),
            L("tail", tail, pivot=(240, 1500), pulse=(.03, 2.4, 0)), L("peacock", peacock, pivot=(240, 1600), sway=(1.5, 2.4, 0)),
            L("k_hair", K.parts["hair"], pivot=K.piv["neck"], sway=(1.5, 3.4, 0)), L("k_body", K.parts["body"], pivot=(600, 1460), breathe=(.01, 4)),
            L("k_arm_rest", K.parts["arm_rest"], pivot=K.piv["arm_rest"], sway=(1.5, 4, 1)),
            L("k_head", K.parts["head"], pivot=K.piv["neck"], sway=(2.5, 3.4, 0)), L("k_feather", K.parts["feather"], pivot=K.piv["feather"], sway=(6, 2.2, 0)),
            L("k_arm", K.parts["arm_bless"], pivot=K.piv["arm_bless"], sway=(4, 2.6, 0)),
            L("deer", deer, pivot=(900, 1520), breathe=(.02, 3)), L("flowers", flowers, sway=(2, 3, 0), pivot=(540, 1800)),
            PROC("fireflies", type="fireflies", n=18, color=(255, 214, 165), region=(0, 400, 1080, 1700))]


def three_filter():
    bg = bg_rect("tf", [(0, "#fdf0d5"), (1, "#f6d6ad")])
    ph = ('<rect x="160" y="200" width="760" height="1240" rx="70" fill="#1b1b22"/><rect x="186" y="240" width="708" height="1160" rx="48" fill="#fff"/>'
          '<rect x="226" y="300" width="420" height="110" rx="40" fill="#e9ecef"/>' + text(436, 368, "How was the trip?", 32, "#495057", 600)
          + '<rect x="226" y="1240" width="500" height="100" rx="50" fill="#f1f3f5"/>' + text(250, 1302, "Typing a reply...", 32, "#868e96", 600, "start")
          + '<circle cx="800" cy="1290" r="56" fill="#4361ee"/><path d="M776 1290 L826 1270 L806 1316 L800 1296 Z" fill="#fff"/>')
    items = []
    for i, lab in enumerate(["True?", "Kind?", "Helpful?"]):
        y = 560 + i * 200
        items.append(L(f"it{i}", f'<rect x="250" y="{y-70}" width="580" height="140" rx="30" fill="#fff8e7" stroke="#f4a261" stroke-width="6"/>'
                       f'<rect x="290" y="{y-36}" width="72" height="72" rx="14" fill="#fff" stroke="#2a9d8f" stroke-width="6"/>' + text(420, y + 18, lab, 56, "#264653", 800, "start"),
                       pivot=(540, y), pop=0.3 + i * .7))
        items.append(L(f"tk{i}", tick(326, y + 4, 1.0, "#2a9d8f", 12), pivot=(326, y), pop=0.7 + i * .7))
    finger = '<g transform="translate(830 1520)"><rect x="-44" y="-30" width="88" height="420" rx="44" fill="#d39a6e"/><ellipse cx="0" cy="-20" rx="38" ry="30" fill="#e8b48a"/></g>'
    return [L("bg", bg), L("ph", ph), *items, L("finger", finger, pivot=(830, 1520), bob=(16, 1.4, 0)), PROC("sparks", type="sparks", n=20, color=(244, 162, 97), region=(200, 400, 900, 1200))]


def thank_note():
    bg = room("#e9f5db", "#dce9c8", "#a68a64", 1300)
    menu = '<rect x="100" y="200" width="420" height="300" rx="14" fill="#2f3e46"/>' + text(310, 280, "MENU", 48, "#f1faee", 800) + "".join(text(150, 330 + i * 50, s, 30, "#cad2c5", 600, "start") for i, s in enumerate(["Chai ........ 40", "Coffee ...... 60", "Samosa ...... 30"]))
    plants = '<rect x="760" y="380" width="120" height="110" rx="12" fill="#bc6c25"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="60" fill="#52b788" transform="rotate({r} {x} {y})"/>' for x, y, r in [(790, 330, -20), (820, 310, 0), (850, 330, 20)])
    counter = '<rect x="0" y="1060" width="1080" height="40" fill="#7f5539"/><rect x="0" y="1100" width="1080" height="820" fill="#9c6644"/>'
    machine = '<rect x="620" y="760" width="200" height="300" rx="14" fill="#495057"/><rect x="650" y="800" width="140" height="80" rx="8" fill="#212529"/><rect x="690" y="960" width="60" height="70" rx="6" fill="#fff"/>'
    B = person(330, 1300, 1.05, pose="stand", expr="happy", shirt="#2a9d8f", sex="f", style="bun", arm_r=-40, arm_l=10)
    apron = f'<rect x="{330-46*1.05}" y="{1300-420*1.05}" width="{92*1.05}" height="{170*1.05}" rx="10" fill="#f4a261" opacity=".95"/>'
    C = person(800, 1720, 1.1, pose="stand", expr="happy", shirt="#5e60ce", arm_r=-12, arm_l=-120, flip=True)
    hx, hy = hand_pos(C, "arm_l", -120)
    card = f'<g transform="rotate(-8 {hx} {hy})"><rect x="{hx-150}" y="{hy-120}" width="170" height="110" rx="10" fill="#fff" stroke="#ff8fab" stroke-width="5"/>' + text(hx - 65, hy - 70, "Thank", 30, "#e63946", 800) + text(hx - 65, hy - 34, "you!", 30, "#e63946", 800) + '</g>'
    hearts = [L(f"h{i}", heart(x, y, .8), pivot=(x, y), pop=0.6 + i * .5, drift=(0, -60)) for i, (x, y) in enumerate([(420, 760), (560, 700), (340, 640)])]
    cup = '<rect x="460" y="980" width="80" height="80" rx="10" fill="#fff"/><path d="M540 1000 q30 0 30 25 q0 25 -30 25" stroke="#fff" stroke-width="10" fill="none"/>'
    return [L("bg", bg), L("menu", menu), L("plants", plants, pivot=(820, 490), sway=(2, 3, 0)), L("machine", machine), *person_layers(B, "happy", prefix="b"), L("apron", apron),
            L("counter", counter), L("cup", cup), L("steam", '<path d="M490 970 q12 -20 0 -40 q-12 -20 0 -40 M512 970 q12 -20 0 -40 q-12 -20 0 -40" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>', drift=(0, -20), alpha=(.2, 1.6)),
            *person_layers(C, "happy", prefix="c"), L("card", card, pivot=C.piv["arm_l"], sway=(2, 2.4, 0)), *hearts]


def video_call():
    bg = room("#fff1e6", "#fde2e4", "#cdb4db", 1400)
    lamp = '<rect x="900" y="560" width="14" height="840" fill="#6b4226"/><path d="M850 560 L964 560 L940 470 L874 470 Z" fill="#ffd6a5"/>' + glow(907, 600, 320, "#fff3c4", .7, "vcl")
    frames = '<rect x="140" y="260" width="200" height="240" rx="8" fill="#fff" stroke="#b5838d" stroke-width="10"/><circle cx="240" cy="360" r="50" fill="#ffb4a2"/><rect x="380" y="300" width="160" height="160" rx="8" fill="#fff" stroke="#b5838d" stroke-width="10"/><path d="M400 440 L460 360 L520 440 Z" fill="#a7c957"/>'
    sofa = '<rect x="100" y="1060" width="760" height="280" rx="70" fill="#b5838d"/><rect x="60" y="1240" width="840" height="220" rx="60" fill="#9d6b78"/>'
    F = person(560, 1480, 1.1, pose="sit", expr="happy", shirt="#6d6875", arm_r=-170, arm_l=-60)
    tab = ('<rect x="560" y="560" width="400" height="560" rx="36" fill="#1b1b22"/><rect x="580" y="584" width="360" height="512" rx="22" fill="#ffe8d6"/>'
           '<rect x="580" y="980" width="360" height="116" fill="#d4a373"/>')
    M = person(760, 1180, .8, pose="stand", expr="happy", shirt="#e76f51", sex="f", style="bun", hair="#6c757d", arm_r=-150, arm_l=6)
    clip = '<defs><clipPath id="vcc"><rect x="580" y="584" width="360" height="512" rx="22"/></clipPath></defs>'
    mom = clip + '<g clip-path="url(#vcc)">' + "".join(M.parts[k] for k in ("hair_back", "arm_l", "torso", "head") if k in M.parts) + '</g>'
    mom_arm = clip + f'<g clip-path="url(#vcc)">{M.parts["arm_r"]}</g>'
    hearts = [L(f"h{i}", heart(x, y, .7), pivot=(x, y), pop=0.8 + i * .6, drift=(0, -50)) for i, (x, y) in enumerate([(640, 700), (880, 660), (760, 560)])]
    return [L("bg", bg), L("frames", frames), L("lamp", lamp, pivot=(907, 600), pulse=(.03, 3, 0)), L("sofa", sofa),
            *person_layers(F, "happy", extra={"arm_r": {"sway": (14, .8, 0)}}), L("tab", tab), L("mom", mom, pivot=(760, 900), bob=(3, 3, 0)),
            L("mom_arm", mom_arm, pivot=M.piv["arm_r"], sway=(14, .8, .4)), *hearts]


# ================================================================== reel C: BG 2.56, steady mind
def presentation():
    bg = bg_rect("pr", [(0, "#0b132b"), (1, "#1c2541")])
    screen = ('<rect x="120" y="200" width="840" height="520" rx="14" fill="#f8f9fa"/>' + text(540, 290, "Q3 RESULTS", 56, "#1c2541", 800)
              + "".join(f'<rect x="{240+i*150}" y="{660-h}" width="90" height="{h}" fill="{c}"/>' for i, (h, c) in enumerate([(180, "#5bc0be"), (260, "#3a506b"), (140, "#5bc0be"), (320, "#e63946")])))
    spot = '<path d="M440 0 L640 0 L840 1400 L240 1400 Z" fill="#fff3c4" opacity=".14"/>'
    stage = '<rect y="1320" width="1080" height="80" fill="#3a506b"/><rect y="1400" width="1080" height="520" fill="#0b132b"/>'
    podium = '<path d="M620 1000 L860 1000 L830 1330 L650 1330 Z" fill="#5c4033"/><rect x="600" y="980" width="280" height="30" rx="8" fill="#7f5539"/><path d="M740 980 L700 900" stroke="#adb5bd" stroke-width="6"/><circle cx="700" cy="895" r="12" fill="#212529"/>'
    F = person(500, 1330, 1.05, pose="stand", expr="worried", shirt="#3a506b", arm_l=10, arm_r=-30)
    sweat = "".join(f'<path d="M{x} {y} q-10 18 0 26 q10 -8 0 -26" fill="#48cae4"/>' for x, y in [(440, 680), (560, 660), (460, 760)])
    heartbeat = '<path d="M120 860 L220 860 L250 800 L290 940 L330 840 L360 860 L460 860" stroke="#e63946" stroke-width="10" fill="none" stroke-linejoin="round"/>'
    heads = "".join(f'<circle cx="{x}" cy="{y}" r="46" fill="#1c2541"/><rect x="{x-56}" y="{y+32}" width="112" height="140" rx="40" fill="#1c2541"/>' for x, y in [(80, 1620), (260, 1660), (440, 1610), (620, 1660), (800, 1620), (990, 1660)])
    eyes = "".join(f'<circle cx="{x-14}" cy="{y}" r="6" fill="#fff"/><circle cx="{x+14}" cy="{y}" r="6" fill="#fff"/>' for x, y in [(80, 1610), (260, 1650), (440, 1600), (620, 1650), (800, 1610), (990, 1650)])
    return [L("bg", bg), L("screen", screen), L("spot", spot, pivot=(540, 0), sway=(1.5, 3, 0)), L("stage", stage), *person_layers(F, "nervous"), L("podium", podium),
            L("sweat", sweat, drift=(0, 30), alpha=(.3, 1)), L("heartbeat", heartbeat, wipe=(.2, .8), pivot=(290, 860), pulse=(.06, .5, 0)),
            L("heads", heads, bob=(4, 2, 0)), L("eyes", eyes, bob=(4, 2, 0), alpha=(.4, 3))]


def likes_high():
    bg = bg_rect("lh", [(0, "#ff006e"), (.5, "#8338ec"), (1, "#3a86ff")])
    rays = "".join(f'<path d="M540 760 L{540+1400*math.cos(math.radians(a-3)):.0f} {760+1400*math.sin(math.radians(a-3)):.0f} L{540+1400*math.cos(math.radians(a+3)):.0f} {760+1400*math.sin(math.radians(a+3)):.0f} Z" fill="#fff" opacity=".07"/>' for a in range(0, 360, 15))
    F = person(540, 1700, 1.15, pose="stand", expr="surprised", shirt="#ffbe0b", arm_r=-150, arm_l=-150)
    hx, hy = hand_pos(F, "arm_r", -150)
    ph = phone(hx - 20, hy - 70, 90, 160, "#fff", -10)
    counts = []
    for i, lab in enumerate(["120", "1.4K", "8.9K", "25K"]):
        counts.append(L(f"ct{i}", f'<rect x="300" y="300" width="480" height="170" rx="85" fill="#fff"/>' + heart(400, 360, 1.2) + text(610, 420, lab, 90, "#ff006e", 800),
                        pivot=(540, 385), pop=0.2 + i * .8))
    hearts = [L(f"h{i}", heart(x, y, s, c), pivot=(x, y), pop=.3 + i * .25, drift=(0, -90), sway=(10, 2, i)) for i, (x, y, s, c) in enumerate(
        [(150, 900, .8, "#fff"), (900, 820, 1, "#ffd6e0"), (250, 640, .6, "#fff"), (820, 1100, .7, "#fff"), (120, 1200, .9, "#ffd6e0"), (960, 560, .6, "#fff")])]
    return [L("bg", bg), L("rays", rays, pivot=(540, 760), rotate=6), *person_layers(F, "happy"), L("ph", ph, pivot=F.piv["arm_r"], sway=(4, .8, 0)), *counts, *hearts,
            PROC("sparks", type="sparks", n=40, color=(255, 255, 255), region=(80, 200, 1000, 1700))]


def bad_review():
    bg = room("#adb5bd", "#9aa1a8", "#495057", 1260)
    win = '<rect x="580" y="220" width="400" height="500" rx="10" fill="#6c757d" stroke="#ced4da" stroke-width="16"/><line x1="780" y1="220" x2="780" y2="720" stroke="#ced4da" stroke-width="10"/>'
    cloud = '<g fill="#495057"><ellipse cx="760" cy="320" rx="140" ry="50"/><circle cx="700" cy="290" r="50"/><circle cx="800" cy="280" r="60"/></g>'
    desk = '<rect x="40" y="1100" width="1000" height="40" rx="10" fill="#6b4226"/><rect x="80" y="1140" width="920" height="780" fill="#5c3a21"/>'
    chair_ = '<rect x="200" y="760" width="40" height="300" rx="14" fill="#343a40"/><rect x="210" y="1040" width="220" height="34" rx="12" fill="#343a40"/>'
    F = person(430, 1260, 1.05, pose="sit", expr="sad", shirt="#6c757d", arm_r=-50, arm_l=-45)
    paper = ('<g transform="rotate(-6 640 960)"><rect x="520" y="800" width="300" height="300" rx="8" fill="#fff"/>' + text(670, 860, "REVIEW", 34, "#212529", 800)
             + "".join(f'<rect x="550" y="{890+i*34}" width="{220 - (i % 2) * 60}" height="10" rx="4" fill="#ced4da"/>' for i, _ in enumerate(range(5)))
             + '<path d="M560 940 L760 940 M570 1010 L720 1010" stroke="#e63946" stroke-width="6"/>' + text(680, 1080, "Needs work", 34, "#e63946", 800, "middle", "Georgia, serif") + '</g>')
    cloud_small = '<g fill="#6c757d"><ellipse cx="340" cy="560" rx="120" ry="44"/><circle cx="290" cy="530" r="44"/><circle cx="380" cy="520" r="54"/></g>'
    return [L("bg", bg), L("win", win), L("cloud", cloud, drift=(-10, 0)), PROC("rain", type="rain", n=40, color=(220, 230, 240), region=(590, 230, 970, 710)), L("chair", chair_),
            *person_layers(F, "idle", extra={"head": {"sway": (2, 4, 0), "bob": (4, 4, 0)}}), L("desk", desk), L("paper", paper, slide=(.2, 300, 0)),
            L("cloud_small", cloud_small, pivot=(340, 560), pop=1.0, bob=(6, 2.4, 0)), PROC("rain2", type="rain", n=16, color=(160, 200, 230), region=(240, 580, 440, 760))]


def gita_manuscript():
    bg = bg_rect("gm", [(0, "#1b1007"), (1, "#3d2410")])
    g = glow(540, 900, 700, "#ffb347", .45, "gmg")
    stand = ('<g transform="translate(0 -70)"><path d="M220 1300 L540 1120 L860 1300 L820 1330 L540 1180 L260 1330 Z" fill="#7a4a1d"/><path d="M340 1300 L300 1600 M740 1300 L780 1600" stroke="#5c3a21" stroke-width="30" stroke-linecap="round"/>'
             '<path d="M300 1240 L540 1110 L780 1240" stroke="#a0673a" stroke-width="12" fill="none"/></g>')
    leaves = "".join(f'<g transform="rotate({r} 540 1050)"><rect x="200" y="{1000+i*8}" width="680" height="58" rx="28" fill="{c}"/>'
                     + "".join(f'<path d="M{240+k*40} {1018+i*8} q8 -6 16 0 q8 6 16 0" stroke="#5c3a21" stroke-width="3" fill="none" opacity=".7"/>' for k in range(15)) + '</g>'
                     for i, (r, c) in enumerate([(-4, "#d4a373"), (-1, "#e6c18c"), (2, "#f0d19e")]))
    hole = '<circle cx="540" cy="1080" r="10" fill="#3d2410"/><path d="M540 1080 Q600 1180 560 1300" stroke="#e63946" stroke-width="5" fill="none"/>'
    om = text(540, 800, "ॐ", 220, "#ffd166", 700, "middle", "'Noto Sans Devanagari', serif")
    lampd = diya(830, 1500, 1.4)
    fl = flame(830, 1488, 1.6) + glow(830, 1460, 160, "#ffb347", .6, "gml")
    garland = "".join(f'<circle cx="{120+i*44}" cy="{340+70*math.sin(math.pi*i/19):.0f}" r="20" fill="{c}"/>' for i, c in enumerate(["#f77f00", "#fcbf49"] * 10))
    incense = '<line x1="240" y1="1500" x2="270" y2="1250" stroke="#6b4226" stroke-width="5"/><circle cx="270" cy="1250" r="5" fill="#e63946"/>'
    smoke = '<path d="M270 1240 q30 -60 0 -120 q-30 -60 0 -120 q30 -60 0 -120" stroke="#fff" stroke-width="6" fill="none" opacity=".3"/>'
    return [L("bg", bg), L("g", g, pivot=(540, 900), pulse=(.05, 3, 0)), L("garland", garland, pivot=(540, 300), sway=(1, 3.5, 0)), L("om", om, pivot=(540, 740), pulse=(.04, 3, 0), alpha=(.6, 3)),
            L("stand", stand), L("leaves", leaves), L("hole", hole), L("incense", incense), L("smoke", smoke, drift=(6, -40), sway=(4, 3, 0), pivot=(270, 1240), alpha=(.3, 2)),
            L("lamp", lampd), L("flame", fl, pivot=(830, 1480), pulse=(.06, .4, 0)), PROC("sparks", type="sparks", n=40, color=(255, 200, 120), region=(150, 300, 930, 1700))]


def krishna_tortoise():
    sky = bg_rect("kt", [(0, "#caf0f8"), (.5, "#ffe5b4"), (1, "#ffcf99")])
    sun = sun_disc(220, 700, 90, "#fff6d8", "#fff1c1", "kts")
    hills = '<path d="M-100 1000 Q250 880 600 960 Q850 900 1200 980 L1200 1100 L-100 1100 Z" fill="#a3b18a"/>'
    water = f'<defs>{lin("ktw", [(0, "#90e0ef"), (1, "#0077b6")])}</defs><path d="M0 1060 L1080 1060 L1080 1920 L0 1920 Z" fill="url(#ktw)"/>'
    bank = '<path d="M0 1420 Q300 1360 700 1400 Q900 1420 1080 1380 L1080 1920 L0 1920 Z" fill="#dda15e"/>'
    reeds = "".join(f'<path d="M{x} 1420 Q{x-10} 1300 {x+6} 1220" stroke="#606c38" stroke-width="7" fill="none"/><ellipse cx="{x+6}" cy="1230" rx="8" ry="26" fill="#7f5539"/>' for x in (40, 70, 100, 990, 1020, 1050))
    K = krishna(380, 1500, .95, pose="bless")
    A = arjuna(800, 1520, .85, flip=True)
    shell = '<g transform="translate(640 1730)"><ellipse cx="0" cy="-50" rx="130" ry="70" fill="#606c38"/><path d="M-80 -80 L-30 -110 L30 -110 L80 -80 L60 -30 L-60 -30 Z" fill="#283618" opacity=".5"/><path d="M-30 -110 L-20 -60 L20 -60 L30 -110 M-60 -30 L-20 -60 M60 -30 L20 -60" stroke="#283618" stroke-width="4" fill="none"/><rect x="-140" y="-30" width="280" height="24" rx="12" fill="#a3b18a"/></g>'
    head = '<g><ellipse cx="490" cy="1706" rx="40" ry="28" fill="#a3b18a"/><circle cx="470" cy="1698" r="5" fill="#283618"/></g>'
    legs = '<ellipse cx="560" cy="1730" rx="26" ry="16" fill="#a3b18a"/><ellipse cx="730" cy="1730" rx="26" ry="16" fill="#a3b18a"/>'
    return [L("sky", sky), L("sun", sun, pivot=(220, 700), pulse=(.04, 3, 0)), L("hills", hills), L("water", water),
            L("shimmer", "".join(f'<rect x="{x}" y="{y}" width="{w}" height="5" rx="2" fill="#fff" opacity=".6"/>' for x, y, w in [(150, 1120, 120), (600, 1160, 160), (300, 1240, 90), (820, 1220, 120)]), bobx=(14, 2.6, 0), alpha=(.4, 1.8)),
            L("bank", bank), L("reeds", reeds, pivot=(540, 1420), sway=(2, 2.6, 0)),
            L("a_body", A.parts["body"], pivot=A.piv["hip"], breathe=(.015, 3)), L("a_bow", A.parts["bow"]), L("a_arms", A.parts["arms"], pivot=A.piv["arms"], sway=(1, 3, 0)),
            L("a_head", A.parts["head"], pivot=A.piv["neck"], sway=(2, 3.4, 0)),
            L("k_hair", K.parts["hair"], pivot=K.piv["neck"], sway=(1.5, 3.4, 0)), L("k_body", K.parts["body"], pivot=(380, 1500), breathe=(.01, 4)),
            L("k_arm_rest", K.parts["arm_rest"], pivot=K.piv["arm_rest"], sway=(1.5, 4, 1)),
            L("k_head", K.parts["head"], pivot=K.piv["neck"], sway=(2.5, 3.4, 0)), L("k_feather", K.parts["feather"], pivot=K.piv["feather"], sway=(6, 2.2, 0)),
            L("k_arm", K.parts["arm_bless"], pivot=K.piv["arm_bless"], sway=(4, 2.6, 0)),
            L("t_head", head, bobx=(40, 3.2, 0)), L("t_legs", legs), L("t_shell", shell)]


def box_breath():
    bg = bg_rect("bb", [(0, "#14213d"), (1, "#0d1b2a")])
    curtain = '<path d="M0 0 L260 0 Q200 700 260 1920 L0 1920 Z" fill="#6a040f"/><path d="M1080 0 L820 0 Q880 700 820 1920 L1080 1920 Z" fill="#6a040f"/>' + "".join(f'<path d="M{x} 0 Q{x-20} 900 {x} 1920" stroke="#370617" stroke-width="8" fill="none"/>' for x in (60, 140, 940, 1020))
    light = glow(540, 900, 520, "#90e0ef", .25, "bbl")
    F = person(540, 1560, 1.15, pose="stand", expr="calm", shirt="#2a9d8f", arm_l=14, arm_r=-14)
    sq = '<rect x="300" y="220" width="480" height="480" rx="24" fill="none" stroke="#90e0ef" stroke-width="8" stroke-dasharray="20 14" opacity=".8"/>'
    lab_in = text(540, 420, "IN 4", 96, "#caf0f8", 800)
    lab_out = text(540, 580, "OUT 4", 96, "#ffd6a5", 800)
    dots = [L(f"d{i}", f'<circle cx="{x}" cy="{y}" r="22" fill="#caf0f8"/>', pivot=(x, y), pop=0.3 + i * 1.0, pulse=(.15, 1, 0)) for i, (x, y) in enumerate([(300, 220), (780, 220), (780, 700), (300, 700)])]
    floor_ = '<rect y="1560" width="1080" height="360" fill="#3d2b1f"/>'
    return [L("bg", bg), L("light", light, pivot=(540, 900), pulse=(.06, 4, 0)), L("floor", floor_), L("sq", sq), *dots,
            L("lab_in", lab_in, pivot=(540, 390), pop=.3, pulse=(.04, 4, 0)), L("lab_out", lab_out, pivot=(540, 550), pop=2.2, pulse=(.04, 4, 2)),
            *person_layers(F, "idle", extra={"torso": {"pivot": F.piv["hip"], "breathe": (.04, 8)}}), L("curtain", curtain),
            PROC("breath", type="breath", center=(540, 1000))]


def phone_down():
    bg = room("#f8edeb", "#fae1dd", "#d8a48f", 1300)
    win = ('<rect x="560" y="220" width="440" height="560" rx="12" fill="#ffb4a2"/>' + sun_disc(780, 600, 90, "#ffe5d9", "#fec89a", "pds")
           + '<path d="M560 680 Q780 620 1000 690 L1000 780 L560 780 Z" fill="#6d597a"/><rect x="560" y="220" width="440" height="560" rx="12" fill="none" stroke="#fff" stroke-width="18"/>')
    chair = '<rect x="120" y="980" width="360" height="300" rx="60" fill="#84a59d"/><rect x="80" y="1180" width="440" height="160" rx="40" fill="#52796f"/>'
    F = person(420, 1340, 1.05, pose="sit", expr="calm", shirt="#f28482", sex="f", arm_r=-80, arm_l=-70)
    hx, hy = hand_pos(F, "arm_r", -80)
    book = f'<g transform="translate({hx-30} {hy-30})"><path d="M0 0 L80 -12 L80 64 L0 76 Z" fill="#457b9d"/><path d="M80 -12 L160 0 L160 76 L80 64 Z" fill="#1d3557"/><path d="M8 6 L76 -4 L76 58 L8 68 Z M84 -4 L152 6 L152 68 L84 58 Z" fill="#fffdf7"/></g>'
    table = '<rect x="600" y="1240" width="420" height="30" rx="10" fill="#bc6c25"/><rect x="640" y="1270" width="20" height="300" fill="#99582a"/><rect x="960" y="1270" width="20" height="300" fill="#99582a"/>'
    phone_fd = '<rect x="660" y="1206" width="150" height="34" rx="10" fill="#1b1b22"/><circle cx="690" cy="1222" r="8" fill="#495057"/>'
    zzz = text(735, 1170, "silent", 30, "#6d597a", 700, "middle", "Georgia, serif")
    cup = '<rect x="870" y="1150" width="90" height="90" rx="12" fill="#fff"/><path d="M960 1170 q34 0 34 28 q0 28 -34 28" stroke="#fff" stroke-width="10" fill="none"/>'
    steam = '<path d="M900 1140 q14 -24 0 -48 q-14 -24 0 -48 M930 1140 q14 -24 0 -48 q-14 -24 0 -48" stroke="#fff" stroke-width="5" fill="none" opacity=".8"/>'
    return [L("bg", bg), L("win", win), L("chair", chair), *person_layers(F, "idle"), L("book", book, pivot=F.piv["arm_r"], sway=(1.5, 3, 0)),
            L("table", table), L("phone", phone_fd), L("zzz", zzz, alpha=(.3, 3)), L("cup", cup), L("steam", steam, drift=(0, -25), alpha=(.2, 1.8)),
            PROC("dust", type="dust", n=18, color=(255, 240, 220), region=(560, 220, 1000, 800))]


def rock_seasons():
    sky_l = bg_rect("rsl", [(0, "#8ecae6"), (1, "#fefae0")])
    sky_r = '<rect x="540" width="540" height="1920" fill="#6c757d" opacity=".85"/>'
    sun = sun_disc(270, 380, 90, "#fff1c1", "#fff3c4", "rss")
    cloud = '<g fill="#495057"><ellipse cx="820" cy="380" rx="200" ry="70"/><circle cx="740" cy="330" r="80"/><circle cx="880" cy="320" r="90"/></g>'
    bolt = '<path d="M840 450 L800 560 L840 560 L800 680" stroke="#ffd166" stroke-width="12" fill="none" stroke-linejoin="round"/>'
    hills = '<path d="M-100 1100 Q300 960 600 1060 Q850 980 1200 1080 L1200 1300 L-100 1300 Z" fill="#588157"/>'
    ground = '<rect y="1200" width="1080" height="720" fill="#a3b18a"/>'
    rock = '<path d="M260 1500 Q240 1300 400 1260 L700 1260 Q860 1290 840 1500 Z" fill="#6c757d"/><path d="M300 1330 Q420 1290 560 1300" stroke="#adb5bd" stroke-width="10" fill="none"/>'
    F = person(640, 1490, 1.0, pose="sit", expr="calm", shirt="#bc4749", arm_r=-30, arm_l=-25)
    divider = '<line x1="540" y1="0" x2="540" y2="1150" stroke="#fff" stroke-width="4" stroke-dasharray="16 16" opacity=".6"/>'
    flowers = "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{c}"/>' for x, y, c in [(80, 1650, "#ffd166"), (180, 1760, "#ff8fab"), (900, 1700, "#ffd166"), (1000, 1800, "#fff")])
    return [L("sky_l", sky_l), L("sky_r", sky_r), L("sun", sun, pivot=(270, 380), pulse=(.05, 3, 0)), L("cloud", cloud, bobx=(10, 4, 0)),
            L("bolt", bolt, alpha=(0, 1.3)), PROC("rain", type="rain", n=50, color=(220, 230, 240), region=(560, 420, 1080, 1250)), L("divider", divider),
            L("hills", hills), L("ground", ground), L("rock", rock), *person_layers(F, "idle", extra={"head": {"sway": (1.5, 5, 0)}, "torso": {"pivot": F.piv["hip"], "breathe": (.03, 5)}}),
            L("flowers", flowers, pivot=(540, 1800), sway=(2, 3, 0))]


# ================================================================== reel D: BG 5.18, equal vision
def delivery_rude():
    bg = room("#e5e5e5", "#d6d6d6", "#7d6b5d", 1500)
    door = '<rect x="80" y="300" width="460" height="1200" fill="#fff"/><rect x="100" y="320" width="420" height="1160" fill="#2b2d42"/><rect x="100" y="320" width="420" height="1160" fill="#e9c46a" opacity=".25"/>'
    frame_ = '<rect x="70" y="290" width="480" height="1220" fill="none" stroke="#6b4226" stroke-width="22"/>'
    H_ = person(300, 1540, 1.1, pose="stand", expr="angry", shirt="#8d99ae", arm_r=-100, arm_l=10)
    R = person(780, 1580, 1.1, pose="stand", expr="sad", shirt="#ff6b00", arm_l=-40, arm_r=-6, flip=True)
    box = '<rect x="800" y="1080" width="200" height="190" rx="16" fill="#ff6b00"/><rect x="800" y="1080" width="200" height="40" rx="12" fill="#cc5500"/>' + text(900, 1210, "FOOD", 40, "#fff", 800)
    bag = f'<rect x="{hand_pos(R, "arm_l", -40)[0]-50}" y="{hand_pos(R, "arm_l", -40)[1]-10}" width="100" height="110" rx="10" fill="#f8f9fa" stroke="#adb5bd" stroke-width="4"/>'
    yell = bubble(300, 620, 440, 150, ["You're LATE!"], "#d00000", "#d00000", 52)
    bike_ = '<g transform="translate(900 1820) scale(.6)"><circle cx="-180" cy="0" r="80" fill="none" stroke="#2b2d42" stroke-width="22"/><circle cx="180" cy="0" r="80" fill="none" stroke="#2b2d42" stroke-width="22"/><path d="M-180 0 L-60 -120 L120 -120 L180 0" stroke="#ff6b00" stroke-width="30" fill="none"/></g>'
    rain = '<rect x="560" y="0" width="520" height="1500" fill="#6c757d" opacity=".25"/>'
    return [L("bg", bg), L("rain_tint", rain), PROC("rain", type="rain", n=40, color=(230, 235, 240), region=(560, 0, 1080, 1500)), L("door", door), L("frame", frame_),
            L("bike", bike_), L("box", box), *person_layers(H_, "angry", prefix="h"), *person_layers(R, "idle", prefix="r", extra={"head": {"sway": (2, 3, 0)}}),
            L("r_helmet", helmet(R, "#ff6b00"), pivot=R.piv["neck"], sway=(2, 3, 0)), L("bag", bag, pivot=R.piv["arm_l"], sway=(3, 2.8, 0)),
            L("yell", yell, pivot=(300, 620), pop=.4, bobx=(5, .25, 0))]


def cleaner_ignored():
    bg = room("#edf6f9", "#dbe9ee", "#83c5be", 1380)
    glass = "".join(f'<rect x="{x}" y="220" width="240" height="760" fill="#caf0f8" opacity=".7" stroke="#90e0ef" stroke-width="8"/>' for x in (60, 320, 580, 840))
    plant = '<rect x="460" y="1140" width="140" height="240" rx="16" fill="#006d77"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="90" fill="#52b788" transform="rotate({r} {x} {y})"/>' for x, y, r in [(500, 1060, -20), (530, 1040, 0), (560, 1060, 20)])
    E = person(300, 1600, 1.1, pose="stand", expr="happy", shirt="#118ab2", arm_r=-150, arm_l=10)
    B = person(820, 1580, 1.1, pose="stand", expr="happy", shirt="#073b4c", arm_r=-20, arm_l=10, flip=True)
    tie = '<path d="M820 1140 L808 1200 L820 1250 L832 1200 Z" fill="#e63946"/>'
    C = person(560, 1900, .95, pose="stand", expr="sad", shirt="#8d99ae", sex="f", style="bun", arm_l=-30, arm_r=-30, head_scale=1.0)
    mop = '<line x1="660" y1="1500" x2="520" y2="1880" stroke="#bc6c25" stroke-width="12"/><path d="M470 1880 L580 1880 L600 1910 L450 1910 Z" fill="#adb5bd"/>'
    bucket = '<path d="M700 1800 L800 1800 L790 1910 L710 1910 Z" fill="#ffb703"/><ellipse cx="750" cy="1800" rx="50" ry="10" fill="#fb8500"/>'
    hello = bubble(330, 680, 400, 130, ["Good morning, sir!"], "#118ab2", "#118ab2", 36)
    q = text(640, 1250, "...", 70, "#6c757d", 800)
    return [L("bg", bg), L("glass", glass), L("plant", plant, pivot=(530, 1140), sway=(1, 4, 0)), *person_layers(E, "happy", prefix="e", extra={"arm_r": {"sway": (12, .7, 0)}}),
            *person_layers(B, "idle", prefix="b"), L("tie", tie), L("hello", hello, pivot=(330, 680), pop=.4, bob=(5, 2, 0)), L("bucket", bucket),
            *person_layers(C, "idle", prefix="c", extra={"head": {"sway": (2, 4, 0)}}), L("mop", mop, pivot=(600, 1700), sway=(6, 1.6, 0)), L("q", q, alpha=(.2, 2))]


def party_judge():
    bg = bg_rect("pj", [(0, "#240046"), (1, "#3c096c")])
    wire, bulbs = string_lights(200)
    wire2, bulbs2 = string_lights(380, 10)
    A = person(250, 1640, 1.05, pose="stand", expr="angry", shirt="#c9184a", sex="f", arm_r=-55, arm_l=10)
    B = person(470, 1620, 1.05, pose="stand", expr="focused", shirt="#ff9f1c", arm_l=10, arm_r=-30)
    hx, hy = hand_pos(A, "arm_r", -55)
    glass_ = f'<path d="M{hx-18} {hy-60} L{hx+18} {hy-60} L{hx+8} {hy-10} L{hx-8} {hy-10} Z" fill="#ffd6e0" opacity=".9"/><rect x="{hx-3}" y="{hy-10}" width="6" height="40" fill="#ffd6e0"/>'
    G = person(820, 1680, 1.05, pose="stand", expr="neutral", shirt="#adb5bd", arm_l=6, arm_r=-6, flip=True)
    patch = '<rect x="790" y="1340" width="40" height="40" rx="6" fill="#8d99ae"/>'
    thought = ('<ellipse cx="360" cy="760" rx="260" ry="150" fill="#fff"/><circle cx="330" cy="950" r="20" fill="#fff"/><circle cx="300" cy="1000" r="12" fill="#fff"/>'
               + '<g transform="translate(250 760)"><rect x="-70" y="-30" width="140" height="50" rx="20" fill="#e63946"/><circle cx="-40" cy="24" r="18" fill="#2b2d42"/><circle cx="40" cy="24" r="18" fill="#2b2d42"/><path d="M-50 -30 L-30 -60 L30 -60 L50 -30" fill="#e63946"/></g>'
               + '<g transform="translate(460 760)"><rect x="-50" y="-50" width="100" height="90" rx="10" fill="#ffd166"/><path d="M-26 -50 Q0 -90 26 -50" stroke="#2b2d42" stroke-width="8" fill="none"/></g>'
               + text(360, 870, "Who's HE?", 40, "#3c096c", 800))
    eye = '<g transform="translate(620 1050)"><ellipse cx="0" cy="0" rx="60" ry="30" fill="#fff"/><circle cx="20" cy="0" r="18" fill="#3c096c"/></g>'
    return [L("bg", bg), L("wire", wire + wire2), L("bulbs", bulbs + bulbs2, alpha=(.6, .9)), *person_layers(G, "idle", prefix="g", extra={"head": {"sway": (2, 4, 0)}}), L("patch", patch),
            *person_layers(A, "idle", prefix="a", extra={"head": {"sway": (5, 1.4, 0)}}), L("glass", glass_, pivot=A.piv["arm_r"], sway=(3, 2.8, 1.4)),
            *person_layers(B, "idle", prefix="b", t0=.4, extra={"head": {"sway": (5, 1.4, .4)}}),
            L("thought", thought, pivot=(360, 760), pop=.5, bob=(6, 2, 0)), L("eye", eye, pivot=(620, 1050), pop=1.2, bobx=(6, 1.2, 0)),
            PROC("sparks", type="sparks", n=30, color=(255, 214, 102), region=(0, 150, 1080, 700))]


def gopuram_dusk():
    sky = bg_rect("gd", [(0, "#22223b"), (.4, "#9a4c95"), (.75, "#f08a4b"), (1, "#ffcf99")])
    sun = sun_disc(540, 1180, 160, "#ffe8b0", "#ffcf8b", "gds")
    tiers = []
    for i in range(7):
        w = 560 - i * 70
        y = 1240 - i * 110
        tiers.append(f'<rect x="{540-w/2}" y="{y-110}" width="{w}" height="110" fill="#4a1942"/><rect x="{540-w/2-14}" y="{y-24}" width="{w+28}" height="24" fill="#5c2350"/>'
                     + "".join(f'<rect x="{540-w/2+20+k*60}" y="{y-90}" width="30" height="56" rx="12" fill="#2e0f2a"/>' for k in range(int((w - 40) / 60))))
    top = '<path d="M400 470 Q540 320 680 470 Z" fill="#4a1942"/>' + "".join(f'<path d="M{x} 400 l-10 -50 l20 0 Z" fill="#ffd166"/>' for x in (480, 540, 600))
    gopuram = "".join(tiers) + top
    gate = '<path d="M440 1240 L440 1080 Q540 980 640 1080 L640 1240 Z" fill="#1a0a18"/>' + glow(540, 1160, 140, "#ffb347", .7, "gdg")
    ground = '<rect y="1240" width="1080" height="680" fill="#3a1632"/>'
    walls = '<rect x="0" y="1120" width="260" height="120" fill="#4a1942"/><rect x="820" y="1120" width="260" height="120" fill="#4a1942"/>'
    lamps = "".join(diya(x, 1420, 1.0) + flame(x, 1420, 1.1) for x in range(100, 1080, 110))
    birds = "".join(f'<path d="M{x} {y} q12 -10 24 0 q12 -10 24 0" stroke="#2e0f2a" stroke-width="5" fill="none"/>' for x, y in [(150, 520), (220, 480), (300, 540), (800, 420), (880, 460)])
    flag = '<line x1="540" y1="350" x2="540" y2="240" stroke="#2e0f2a" stroke-width="6"/><path d="M540 240 L620 262 L540 284 Z" fill="#f77f00"/>'
    return [L("sky", sky), L("sun", sun, pivot=(540, 1180), pulse=(.03, 3, 0)), L("birds", birds, drift=(30, -8), bob=(6, 1.3, 0)), L("flag", flag, pivot=(540, 262), sway=(5, 1.4, 0)),
            L("gopuram", gopuram), L("walls", walls), L("gate", gate, pivot=(540, 1160), pulse=(.04, 2, 0)), L("ground", ground), L("lamps", lamps, alpha=(.75, .6)),
            PROC("sparks", type="sparks", n=40, color=(255, 200, 120), region=(0, 900, 1080, 1700))]


def krishna_all_beings():
    sky = bg_rect("kab", [(0, "#ffecd1"), (.6, "#ffd6a5"), (1, "#fdffb6")])
    rays = "".join(f'<path d="M540 900 L{540+1500*math.cos(math.radians(a-2.5)):.0f} {900+1500*math.sin(math.radians(a-2.5)):.0f} L{540+1500*math.cos(math.radians(a+2.5)):.0f} {900+1500*math.sin(math.radians(a+2.5)):.0f} Z" fill="#fff" opacity=".22"/>' for a in range(0, 360, 12))
    halo = glow(540, 900, 520, "#ffd166", .6, "kabh")
    meadow = '<path d="M-100 1300 Q540 1180 1180 1300 L1180 1920 L-100 1920 Z" fill="#b5e48c"/><path d="M-100 1500 Q540 1400 1180 1500 L1180 1920 L-100 1920 Z" fill="#99d98c"/>'
    K = krishna(540, 1380, .9, pose="bless")
    ele = elephant(860, 1480, .72)
    cw = cow(230, 1470, .8)
    dg = dog(560, 1830, .9)
    S = person(190, 1930, .72, pose="stand", expr="calm", shirt="#f4f1de", arm_r=-90, arm_l=6)
    sx, sy = hand_pos(S, "arm_r", -90)
    scroll = f'<rect x="{sx-10}" y="{sy-20}" width="70" height="40" rx="6" fill="#f2cc8f"/><circle cx="{sx-10}" cy="{sy}" r="22" fill="#e0b46c"/><circle cx="{sx+60}" cy="{sy}" r="22" fill="#e0b46c"/>'
    P = person(900, 1930, .72, pose="stand", expr="calm", shirt="#8d6e63", arm_l=6, arm_r=-6, sex="m", flip=True)
    links = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#ffd166" stroke-width="5" opacity=".7"/>' for x, y, r in [(230, 1400, 130), (860, 1360, 170), (540, 1770, 90), (190, 1620, 80), (900, 1620, 80)])
    return [L("sky", sky), L("rays", rays, pivot=(540, 900), rotate=3), L("halo", halo, pivot=(540, 900), pulse=(.05, 3, 0)), L("meadow", meadow),
            L("links", links, alpha=(.2, 3)),
            L("ele", ele, pivot=(860, 1480), breathe=(.02, 3)), L("cow", cw, pivot=(230, 1470), breathe=(.02, 3.4)),
            L("k_hair", K.parts["hair"], pivot=K.piv["neck"], sway=(1.5, 3.4, 0)), L("k_body", K.parts["body"], pivot=(540, 1380), breathe=(.01, 4)),
            L("k_arm_rest", K.parts["arm_rest"], pivot=K.piv["arm_rest"], sway=(1.5, 4, 1)),
            L("k_head", K.parts["head"], pivot=K.piv["neck"], sway=(2.5, 3.4, 0)), L("k_feather", K.parts["feather"], pivot=K.piv["feather"], sway=(6, 2.2, 0)),
            L("k_arm", K.parts["arm_bless"], pivot=K.piv["arm_bless"], sway=(4, 2.6, 0)),
            L("dog", dg, pivot=(560, 1830), bob=(4, .8, 0)), *person_layers(S, "idle", prefix="s"), L("scroll", scroll, pivot=S.piv["arm_r"], sway=(3, 2.8, 1.4)),
            *person_layers(P, "idle", prefix="pp", t0=.6),
            PROC("sparks", type="sparks", n=60, color=(255, 214, 102), region=(60, 300, 1020, 1800))]


def guard_greet():
    bg = room("#f1faee", "#e1ece4", "#a8dadc", 1420)
    entrance = ('<rect x="140" y="220" width="800" height="900" fill="#a8dadc"/><rect x="160" y="240" width="370" height="880" fill="#caf0f8" opacity=".8"/><rect x="550" y="240" width="370" height="880" fill="#caf0f8" opacity=".8"/>'
                '<rect x="140" y="180" width="800" height="70" fill="#1d3557"/>' + text(540, 232, "ACME TOWER", 44, "#f1faee", 800))
    sun = glow(540, 500, 400, "#fff3c4", .6, "ggs")
    G = person(300, 1660, 1.12, pose="stand", expr="happy", shirt="#1d3557", arm_r=-150, arm_l=10)
    badge = f'<rect x="{300+16}" y="{1660-420*1.12}" width="30" height="36" rx="4" fill="#ffd166"/>'
    E = person(790, 1660, 1.12, pose="stand", expr="happy", shirt="#e76f51", sex="f", arm_r=-150, arm_l=10, flip=True)
    bag = '<rect x="860" y="1300" width="120" height="150" rx="16" fill="#6d597a"/>'
    hi = bubble(700, 640, 480, 140, ["Morning, Ramesh!"], "#e76f51", "#e76f51", 42)
    hi2 = bubble(300, 860, 340, 120, ["Morning!"], "#1d3557", "#1d3557", 42)
    return [L("bg", bg), L("sun", sun, pivot=(540, 500), pulse=(.04, 3, 0)), L("entrance", entrance), *person_layers(G, "happy", prefix="g", extra={"arm_r": {"sway": (12, .8, 0)}}),
            L("g_cap", cap(G), pivot=G.piv["neck"], sway=(4, 1.6, 0), bob=(3, .8, 0)), L("badge", badge),
            *person_layers(E, "happy", prefix="e", extra={"arm_r": {"sway": (12, .8, .4)}}), L("bag", bag),
            L("hi", hi, pivot=(700, 640), pop=.3, bob=(5, 2, 0)), L("hi2", hi2, pivot=(300, 860), pop=1.1, bob=(5, 2, .5))]


def water_rider():
    bg = room("#fff3b0", "#ffe08a", "#9e7b5b", 1500)
    door = '<rect x="560" y="300" width="460" height="1200" fill="#fff"/><rect x="580" y="320" width="420" height="1160" fill="#ffd6a5"/>'
    frame_ = '<rect x="550" y="290" width="480" height="1220" fill="none" stroke="#6b4226" stroke-width="22"/>'
    plants = '<rect x="80" y="1340" width="120" height="160" rx="10" fill="#e76f51"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="70" fill="#52b788" transform="rotate({r} {x} {y})"/>' for x, y, r in [(110, 1280, -20), (140, 1260, 0), (170, 1280, 20)])
    sun = sun_disc(300, 420, 80, "#fff1c1", "#fff3c4", "wrs")
    R = person(320, 1600, 1.1, pose="stand", expr="happy", shirt="#ff6b00", arm_r=-90, arm_l=6)
    Hh = person(800, 1580, 1.1, pose="stand", expr="happy", shirt="#2a9d8f", sex="f", arm_r=-90, arm_l=10, flip=True)
    gx, gy = hand_pos(Hh, "arm_r", -90)
    glass_ = f'<path d="M{gx-60} {gy-80} L{gx-10} {gy-80} L{gx-16} {gy+4} L{gx-54} {gy+4} Z" fill="#caf0f8" stroke="#90e0ef" stroke-width="4"/><rect x="{gx-56}" y="{gy-40}" width="42" height="40" fill="#48cae4" opacity=".7"/>'
    thanks = bubble(560, 700, 400, 130, ["Thank you, bhaiya!"], "#2a9d8f", "#2a9d8f", 38)
    smile = bubble(300, 920, 300, 110, ["Welcome!"], "#ff6b00", "#ff6b00", 40)
    return [L("bg", bg), L("sun", sun, pivot=(300, 420), pulse=(.04, 3, 0)), L("door", door), L("frame", frame_), L("plants", plants, pivot=(140, 1340), sway=(2, 3, 0)),
            *person_layers(R, "happy", prefix="r"), L("r_helmet", helmet(R, "#ff6b00"), pivot=R.piv["neck"], sway=(4, 1.6, 0), bob=(3, .8, 0)),
            *person_layers(Hh, "happy", prefix="h"), L("glass", glass_, pivot=Hh.piv["arm_r"], sway=(3, 2.8, 0)),
            L("thanks", thanks, pivot=(560, 700), pop=.3, bob=(5, 2, 0)), L("smile", smile, pivot=(300, 920), pop=1.2, bob=(5, 2, .5)),
            PROC("sparks", type="sparks", n=20, color=(255, 240, 170), region=(100, 300, 1000, 1200))]


def shared_lunch():
    bg = room("#fdf6ec", "#f6e7d3", "#c9a37a", 1400)
    win = "".join(f'<rect x="{x}" y="240" width="280" height="420" rx="10" fill="#bde0fe" stroke="#fff" stroke-width="14"/>' for x in (80, 400, 720))
    bunting = "".join(f'<path d="M{60+i*96} 180 l48 56 l48 -56 Z" fill="{c}"/>' for i, c in enumerate(["#e63946", "#f4a261", "#e9c46a", "#2a9d8f", "#457b9d", "#8e7dbe", "#e63946", "#f4a261", "#e9c46a", "#2a9d8f"]))
    people = []
    specs = [(170, "#1d3557", "m", "short", "guard"), (400, "#8d99ae", "f", "bun", None), (640, "#073b4c", "m", "short", "tie"), (880, "#ff6b00", "m", "short", None)]
    for i, (x, sh, sx, st, extra) in enumerate(specs):
        F = person(x, 1520, 1.0, pose="stand", expr="happy", shirt=sh, sex=sx, style=st, arm_r=-30, arm_l=30)
        people += person_layers(F, "happy", prefix=f"p{i}", t0=i * .5)
        if extra == "guard":
            people.append(L(f"cap{i}", cap(F), pivot=F.piv["neck"], sway=(4, 1.6, i * .5), bob=(3, .8, 0)))
        if extra == "tie":
            people.append(L(f"tie{i}", f'<path d="M{x} 1080 L{x-12} 1140 L{x} 1190 L{x+12} 1140 Z" fill="#e63946"/>'))
    table = '<rect x="40" y="1200" width="1000" height="40" rx="10" fill="#bc6c25"/><rect x="40" y="1240" width="1000" height="680" fill="#a0522d"/>'
    food = "".join(f'<ellipse cx="{x}" cy="1192" rx="80" ry="18" fill="#fff"/><ellipse cx="{x}" cy="1184" rx="46" ry="11" fill="{c}"/>' for x, c in [(170, "#e9c46a"), (400, "#f4a261"), (640, "#90be6d"), (880, "#e76f51")])
    pot = '<path d="M470 1190 Q540 1080 610 1190 Z" fill="#b08968"/><rect x="460" y="1170" width="160" height="30" rx="10" fill="#7f5539"/>'
    steam = "".join(f'<path d="M{x} 1150 q12 -20 0 -40 q-12 -20 0 -40" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>' for x in (170, 400, 520, 560, 640, 880))
    hearts = [L(f"h{i}", heart(x, y, .6, "#ff8fab"), pivot=(x, y), pop=.6 + i * .6, drift=(0, -50)) for i, (x, y) in enumerate([(290, 820), (760, 780), (520, 720)])]
    return [L("bg", bg), L("win", win), L("bunting", bunting, pivot=(540, 180), sway=(1, 3, 0)), *people, L("table", table), L("food", food), L("pot", pot),
            L("steam", steam, drift=(0, -25), alpha=(.2, 1.6)), *hearts]


def cam(z=(1.04, 1.12), p=((0, 20), (0, -20))):
    return {"zoom": z, "pan": p}


PANEL_CAM = cam((1.0, 1.04), ((0, 0), (0, 0)))
NEW = {
    "shloka_ember": {"vb": FULL, "layers": panel("#5c1a0b", "#1f0703", "#ffb366"), "cam": PANEL_CAM},
    "takeaway_ember": {"vb": FULL, "layers": panel("#3d1206", "#150502", "#ffd166"), "cam": PANEL_CAM},
    "shloka_jade": {"vb": FULL, "layers": panel("#0f4c3a", "#03201a", "#b7e4c7"), "cam": PANEL_CAM},
    "takeaway_jade": {"vb": FULL, "layers": panel("#0b3b2e", "#021511", "#f4d58d"), "cam": PANEL_CAM},
    "shloka_ocean": {"vb": FULL, "layers": panel("#0a2463", "#03091f", "#9ad1ff"), "cam": PANEL_CAM},
    "takeaway_ocean": {"vb": FULL, "layers": panel("#0b1d51", "#020617", "#ffe0a3"), "cam": PANEL_CAM},
    "shloka_saffron": {"vb": FULL, "layers": panel("#6b2d0b", "#2a0f02", "#ffd6a5"), "cam": PANEL_CAM},
    "takeaway_saffron": {"vb": FULL, "layers": panel("#5a2408", "#1f0b02", "#ffe8a3"), "cam": PANEL_CAM},
    "todo_pile": {"vb": FULL, "layers": todo_pile(), "cam": cam((1.04, 1.12), ((0, -20), (0, 20)))},
    "monday_calendar": {"vb": FULL, "layers": monday_calendar(), "cam": cam((1.04, 1.12), ((-20, 0), (20, -10)))},
    "gym_bag": {"vb": FULL, "layers": gym_bag(), "cam": cam((1.04, 1.14), ((0, 30), (0, -10)))},
    "temple_lamps": {"vb": FULL, "layers": temple_lamps(), "cam": cam((1.12, 1.03), ((0, -30), (0, 0)))},
    "arjuna_bow_down": {"vb": FULL, "layers": arjuna_bow_down(), "cam": cam((1.04, 1.12), ((-20, 20), (20, -10)))},
    "shoes_on": {"vb": FULL, "layers": shoes_on(), "cam": cam((1.04, 1.12), ((20, 20), (-20, -10)))},
    "one_task": {"vb": FULL, "layers": one_task(), "cam": cam((1.04, 1.10), ((0, 20), (0, -20)))},
    "bike_ride": {"vb": FULL, "layers": bike_ride(), "cam": cam((1.06, 1.10), ((-20, 0), (20, 0)))},
    "comment_troll": {"vb": FULL, "layers": comment_troll(), "cam": cam((1.02, 1.10), ((0, 0), (0, -30)))},
    "gossip_pantry": {"vb": FULL, "layers": gossip_pantry(), "cam": cam((1.04, 1.12), ((-20, 20), (20, -10)))},
    "snap_call": {"vb": FULL, "layers": snap_call(), "cam": cam((1.04, 1.12), ((20, 20), (-20, -10)))},
    "river_ghat": {"vb": FULL, "layers": river_ghat(), "cam": cam((1.10, 1.03), ((0, -20), (0, 10)))},
    "krishna_garden": {"vb": FULL, "layers": krishna_garden(), "cam": cam((1.03, 1.10), ((0, 20), (0, -20)))},
    "three_filter": {"vb": FULL, "layers": three_filter(), "cam": cam((1.04, 1.10), ((0, 20), (0, -20)))},
    "thank_note": {"vb": FULL, "layers": thank_note(), "cam": cam((1.04, 1.12), ((20, 0), (-20, -10)))},
    "video_call": {"vb": FULL, "layers": video_call(), "cam": cam((1.04, 1.12), ((-20, 20), (20, -10)))},
    "presentation": {"vb": FULL, "layers": presentation(), "cam": cam((1.12, 1.03), ((0, -20), (0, 0)))},
    "likes_high": {"vb": FULL, "layers": likes_high(), "cam": cam((1.03, 1.12), ((0, 20), (0, -20)))},
    "bad_review": {"vb": FULL, "layers": bad_review(), "cam": cam((1.04, 1.14), ((20, 20), (40, 0)))},
    "gita_manuscript": {"vb": FULL, "layers": gita_manuscript(), "cam": cam((1.10, 1.02), ((0, -20), (0, 0)))},
    "krishna_tortoise": {"vb": FULL, "layers": krishna_tortoise(), "cam": cam((1.04, 1.10), ((-20, 10), (20, -10)))},
    "box_breath": {"vb": FULL, "layers": box_breath(), "cam": cam((1.08, 1.02), ((0, -20), (0, 0)))},
    "phone_down": {"vb": FULL, "layers": phone_down(), "cam": cam((1.04, 1.12), ((20, 20), (-20, -10)))},
    "rock_seasons": {"vb": FULL, "layers": rock_seasons(), "cam": cam((1.04, 1.10), ((0, 20), (0, -20)))},
    "delivery_rude": {"vb": FULL, "layers": delivery_rude(), "cam": cam((1.04, 1.12), ((-20, 20), (20, -10)))},
    "cleaner_ignored": {"vb": FULL, "layers": cleaner_ignored(), "cam": cam((1.04, 1.12), ((0, 20), (0, -10)))},
    "party_judge": {"vb": FULL, "layers": party_judge(), "cam": cam((1.04, 1.12), ((20, 20), (-20, -10)))},
    "gopuram_dusk": {"vb": FULL, "layers": gopuram_dusk(), "cam": cam((1.12, 1.03), ((0, -30), (0, 0)))},
    "krishna_all_beings": {"vb": FULL, "layers": krishna_all_beings(), "cam": cam((1.03, 1.10), ((0, 10), (0, -20)))},
    "guard_greet": {"vb": FULL, "layers": guard_greet(), "cam": cam((1.04, 1.12), ((-20, 20), (20, -10)))},
    "water_rider": {"vb": FULL, "layers": water_rider(), "cam": cam((1.04, 1.12), ((20, 20), (-20, -10)))},
    "shared_lunch": {"vb": FULL, "layers": shared_lunch(), "cam": cam((1.04, 1.10), ((0, 20), (0, -20)))},
}
# render only what is new unless ART_ALL=1 (older shots live in build/shots5)
import os as _os
SHOTS = {**V5, **NEW} if _os.environ.get("ART_ALL") else dict(NEW)
ALL = {**V5, **NEW}
