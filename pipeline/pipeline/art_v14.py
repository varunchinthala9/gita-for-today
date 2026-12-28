"""v14 scene library: everything in art_v13 plus 32 new scenes (6 everyday + 1 sacred + 1 Krishna per reel) and 4 new
panel colour themes (sapphire, terracotta, amethyst, twilight), for BG 2.58 (the tortoise: drawing the senses in),
9.22 (I bring what they lack and preserve what they have), 2.41 (the resolute mind is single-pointed) and
2.20 (the self is never born and never dies)."""
import math
import random
from kit import person, krishna, arjuna, shade
from art_flat import W, H, chariot
from art_layers import L, PROC
from art_v4 import FULL, bg_rect, person_layers, glow, text, room, panel
from art_v6 import phone, bubble, sticky, heart, tick, flame, tree, sun_disc, diya, bike
from art_v7 import k_layers, a_layers, cloud, bird, mug, plant, desk, laptop, cam, PANEL_CAM, mountain_range, bed
from art_v8 import window, table, clock_face, star_dots, lotus
from art_v9 import monitor, book_open
from art_v10 import stars_field, stone, guitar, banyan
from art_v11 import lamp_steady, flame_tall, marigold_string
from art_v12 import waves, plate, photo, sofa, flower_pot
from art_v13 import ALL as V13, city_skyline, notebook, kolam, spotlight


# ================================================================== helpers
def pendant_lamp(x, y_top, y, col="#ffd166", gid="pl"):
    return (f'<line x1="{x}" y1="{y_top}" x2="{x}" y2="{y-60}" stroke="#343a40" stroke-width="5"/>'
            f'<path d="M{x-90} {y} L{x-40} {y-70} L{x+40} {y-70} L{x+90} {y} Z" fill="#343a40"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="90" ry="14" fill="{col}"/>' + glow(x, y + 160, 360, col, .28, gid))


def chair_back(x, y, col="#7f5539", h=300):
    """Chair back seen behind a table (top at y, legs hidden by the table)."""
    return (f'<rect x="{x-80}" y="{y}" width="160" height="{h}" rx="18" fill="{col}"/>'
            f'<rect x="{x-60}" y="{y+30}" width="120" height="16" rx="8" fill="{shade(col, 1.2)}"/>'
            f'<rect x="{x-60}" y="{y+80}" width="120" height="16" rx="8" fill="{shade(col, 1.2)}"/>')


def buzz(x, y, col="#ffd166"):
    return "".join(f'<path d="M{x+s*d} {y-30} q{s*14} 30 0 60" stroke="{col}" stroke-width="6" fill="none" stroke-linecap="round"/>'
                   for s in (-1, 1) for d in (46, 70))


def tortoise(x, y, s=1.0, legs=True):
    shell = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 Q-110 -120 0 -126 Q110 -120 120 0 Z" fill="#6a994e"/>'
             '<path d="M-60 -10 L-40 -80 L40 -80 L60 -10 Z M-40 -80 L0 -118 L40 -80" fill="none" stroke="#386641" stroke-width="7"/>'
             '<path d="M-120 0 L-80 -50 M120 0 L80 -50" stroke="#386641" stroke-width="7"/>'
             '<rect x="-130" y="-6" width="260" height="18" rx="9" fill="#a7c957"/></g>')
    limbs = (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-150" cy="-20" rx="44" ry="30" fill="#a3b18a"/><circle cx="-168" cy="-28" r="6" fill="#212529"/>'
             '<ellipse cx="-90" cy="16" rx="26" ry="18" fill="#a3b18a"/><ellipse cx="90" cy="16" rx="26" ry="18" fill="#a3b18a"/>'
             '<path d="M124 0 L160 10 L124 12 Z" fill="#a3b18a"/></g>')
    return shell, limbs


def toggle(x, y, label, on=True):
    trk = "#52b788" if on else "#adb5bd"
    kx = x + 70 if on else x - 70
    return (f'<rect x="{x-120}" y="{y-50}" width="240" height="100" rx="50" fill="{trk}"/><circle cx="{kx}" cy="{y}" r="40" fill="#fff"/>'
            + text(x - 170, y + 14, label, 40, "#343a40", 800, "end"))


def calculator(x, y, s=1.0):
    keys = "".join(f'<rect x="{-70+c*48}" y="{-40+r*44}" width="38" height="34" rx="6" fill="{"#f4a261" if c == 3 else "#dee2e6"}"/>' for r in range(4) for c in range(4))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-150" width="200" height="300" rx="20" fill="#343a40"/>'
            '<rect x="-70" y="-130" width="160" height="70" rx="8" fill="#b7e4c7"/>' + text(80, -78, "-4,280", 34, "#1b4332", 900, "end") + keys + '</g>')


def bill(x, y, rot, label, col="#fff"):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-90" y="-60" width="180" height="120" fill="{col}"/>'
            f'<rect x="-90" y="-60" width="180" height="26" fill="#e63946" opacity=".8"/>' + text(0, -40, label, 22, "#fff", 900)
            + "".join(f'<rect x="-70" y="{-14+i*22}" width="{140-i*30}" height="10" rx="5" fill="#ced4da"/>' for i in range(3)) + '</g>')


def refresh_icon(x, y, r, col="#fff"):
    return (f'<path d="M{x+r} {y} A{r} {r} 0 1 1 {x+r*.3:.0f} {y-r*.95:.0f}" fill="none" stroke="{col}" stroke-width="{r*.22:.0f}" stroke-linecap="round"/>'
            f'<path d="M{x+r*.1:.0f} {y-r*1.25:.0f} L{x+r*.62:.0f} {y-r*.9:.0f} L{x+r*.02:.0f} {y-r*.6:.0f} Z" fill="{col}"/>')


def cal_page(x, y, rot, label, s=1.0, col="#fff"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-70" y="-80" width="140" height="160" rx="8" fill="{col}"/>'
            '<rect x="-70" y="-80" width="140" height="44" rx="8" fill="#e63946"/><rect x="-70" y="-50" width="140" height="14" fill="#e63946"/>'
            + text(0, 30, label, 40, "#343a40", 900)
            + "".join(f'<circle cx="{-40+i*40}" cy="-80" r="8" fill="#495057"/>' for i in range(3)) + '</g>')


def wind_lines(seed, n, region, col="#ffffff"):
    r = random.Random(seed)
    x0, y0, x1, y1 = region
    return "".join(f'<path d="M{(x:=r.uniform(x0, x1)):.0f} {(y:=r.uniform(y0, y1)):.0f} q60 -20 120 0 t120 0" stroke="{col}" stroke-width="5" fill="none" opacity=".6" stroke-linecap="round"/>' for _ in range(n))


def pillars(xs, y0, y1, col, cap):
    return "".join(f'<rect x="{x-34}" y="{y0}" width="68" height="{y1-y0}" fill="{col}"/><rect x="{x-50}" y="{y0-30}" width="100" height="34" fill="{cap}"/>'
                   f'<rect x="{x-50}" y="{y1-10}" width="100" height="30" fill="{cap}"/>' for x in xs)


def temple_bell(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><line x1="0" y1="-260" x2="0" y2="-120" stroke="#6b4226" stroke-width="8"/>'
            '<path d="M-70 0 Q-74 -110 0 -124 Q74 -110 70 0 Z" fill="#d4a017"/><rect x="-82" y="-8" width="164" height="18" rx="9" fill="#b8861f"/>'
            '<circle cx="0" cy="30" r="18" fill="#b8861f"/><path d="M-40 -90 Q-46 -50 -42 -16" stroke="#fff3b0" stroke-width="7" fill="none" opacity=".6"/></g>')


def hut(x, y, w, h, wall="#e9c46a", roof="#9c6644", lit=True):
    win = f'<rect x="{x-18}" y="{y-h*.6:.0f}" width="36" height="40" fill="{"#ffd166" if lit else "#495057"}"/>'
    return (f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" fill="{wall}"/><path d="M{x-w/2-20} {y-h} L{x} {y-h-h*.7:.0f} L{x+w/2+20} {y-h} Z" fill="{roof}"/>' + win)


def coin(x, y, r=26):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd166" stroke="#e9a800" stroke-width="5"/><circle cx="{x}" cy="{y}" r="{r*.55:.0f}" fill="none" stroke="#e9a800" stroke-width="3"/>'


def jar(x, y, label, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-260" width="220" height="40" rx="10" fill="#bc6c25"/>'
            '<path d="M-120 -220 Q-130 -120 -120 -10 Q-100 10 0 10 Q100 10 120 -10 Q130 -120 120 -220 Z" fill="#caf0f8" opacity=".55" stroke="#90e0ef" stroke-width="6"/>'
            f'<rect x="-80" y="-170" width="160" height="60" rx="8" fill="#fff"/>' + text(0, -128, label, 32, "#3a5a40", 900) + '</g>')


def bow_rack(x, y):
    return (f'<rect x="{x-110}" y="{y-260}" width="14" height="260" fill="#6b4226"/><rect x="{x+96}" y="{y-260}" width="14" height="260" fill="#6b4226"/>'
            f'<rect x="{x-120}" y="{y-250}" width="240" height="14" fill="#7f5539"/>'
            + "".join(f'<path d="M{x-70+i*60} {y-240} Q{x-40+i*60} {y-130} {x-70+i*60} {y-20}" stroke="#7a4a1d" stroke-width="9" fill="none"/>' for i in range(3)))


def target(x, y, r):
    return (f'<rect x="{x-10}" y="{y}" width="20" height="{r*1.8:.0f}" fill="#7f5539" transform="rotate(12 {x} {y})"/>'
            f'<rect x="{x-10}" y="{y}" width="20" height="{r*1.8:.0f}" fill="#7f5539" transform="rotate(-12 {x} {y})"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r*k:.0f}" fill="{c}"/>' for k, c in [(1, "#e9c46a"), (.78, "#e63946"), (.56, "#fefae0"), (.34, "#264653"), (.14, "#ffd166")]))


def arrow_stuck(x, y, ang, ln=150):
    dx, dy = math.cos(math.radians(ang)) * ln, math.sin(math.radians(ang)) * ln
    return (f'<line x1="{x}" y1="{y}" x2="{x+dx:.0f}" y2="{y+dy:.0f}" stroke="#6b4226" stroke-width="7"/>'
            f'<path d="M{x+dx:.0f} {y+dy:.0f} l{-16+dx*.05:.0f} -16 l20 6 Z M{x+dx:.0f} {y+dy:.0f} l-16 16 l20 -6 Z" fill="#f8f9fa"/>')


def rope(x0, y0, x1, y1, sag=30):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0} {y0} Q{mx:.0f} {my:.0f} {x1} {y1}" stroke="#b08968" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x0} {y0} Q{mx:.0f} {my:.0f} {x1} {y1}" stroke="#7f5539" stroke-width="4" stroke-dasharray="10 14" fill="none"/>')


def hourglass(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" opacity=".85"><rect x="-130" y="-300" width="260" height="30" rx="10" fill="#9c6644"/>'
            '<rect x="-130" y="270" width="260" height="30" rx="10" fill="#9c6644"/>'
            '<path d="M-110 -270 Q-110 -60 -10 0 Q-110 60 -110 270 L110 270 Q110 60 10 0 Q110 -60 110 -270 Z" fill="#e0fbfc" opacity=".55" stroke="#caf0f8" stroke-width="5"/>'
            '<path d="M-80 -150 Q0 -120 80 -150 Q60 -60 0 -10 Q-60 -60 -80 -150 Z" fill="#e9c46a"/>'
            '<path d="M-100 260 Q0 120 100 260 Z" fill="#e9c46a"/><line x1="0" y1="-10" x2="0" y2="200" stroke="#e9c46a" stroke-width="5"/></g>')


def swing_seat(x, y, w=420):
    return (f'<line x1="{x-w/2+20}" y1="{y-520}" x2="{x-w/2+20}" y2="{y}" stroke="#6b4226" stroke-width="7"/>'
            f'<line x1="{x+w/2-20}" y1="{y-520}" x2="{x+w/2-20}" y2="{y}" stroke="#6b4226" stroke-width="7"/>'
            f'<rect x="{x-w/2}" y="{y}" width="{w}" height="30" rx="10" fill="#9c6644"/><rect x="{x-w/2}" y="{y-140}" width="{w}" height="20" rx="8" fill="#9c6644"/>')


def waveform(x, y, n, col, seed=4):
    r = random.Random(seed)
    return "".join(f'<rect x="{x+i*22}" y="{y-(h:=r.randint(10, 70))}" width="12" height="{h*2}" rx="6" fill="{col}"/>' for i in range(n))


def recipe_card(x, y, rot, title):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-150" y="-110" width="300" height="220" rx="10" fill="#fff8e7"/>'
            + text(0, -60, title, 30, "#9c6644", 900, family="Georgia, serif")
            + "".join(f'<path d="M-120 {-20+i*34} q40 -10 80 0 t80 0 t60 0" stroke="#6c584c" stroke-width="3" fill="none"/>' for i in range(4)) + '</g>')


def lens(x, y, r, ang=-35):
    return (f'<g transform="rotate({ang} {x} {y})"><rect x="{x-16}" y="{y+r}" width="32" height="{r*1.5:.0f}" rx="14" fill="#6b4226"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#caf0f8" opacity=".55"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#495057" stroke-width="18"/>'
            f'<path d="M{x-r*.6:.0f} {y-r*.3:.0f} Q{x-r*.4:.0f} {y-r*.7:.0f} {x:.0f} {y-r*.72:.0f}" stroke="#fff" stroke-width="10" fill="none" opacity=".7"/></g>')


def bonsai(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 0 L-110 -60 L110 -60 L130 0 Z" fill="#457b9d"/><rect x="-140" y="-74" width="280" height="22" rx="8" fill="#1d3557"/>'
            '<path d="M-10 -70 Q-30 -160 20 -220 Q60 -270 40 -340" stroke="#6b4226" stroke-width="30" fill="none" stroke-linecap="round"/>'
            '<path d="M20 -220 Q120 -250 190 -230" stroke="#6b4226" stroke-width="18" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="40" cy="-380" rx="130" ry="70" fill="#40916c"/><ellipse cx="190" cy="-250" rx="90" ry="48" fill="#52b788"/>'
            '<ellipse cx="-10" cy="-400" rx="70" ry="40" fill="#52b788"/></g>')


# ================================================================== reel A: BG 2.58, the tortoise
def ping_family_dinner():
    bg = room("#f6bd60", "#f7a072", "#84a59d", 1350)
    pic = photo(120, 260, 220, 170, '<circle cx="230" cy="350" r="50" fill="#f5cac3"/><rect x="120" y="390" width="220" height="40" fill="#84a59d"/>', rot=-4)
    lamp = pendant_lamp(540, 0, 420, "#fff3b0", "pfdl")
    chairs = chair_back(270, 880) + chair_back(540, 900) + chair_back(830, 880)
    mom = person(380, 1600, .9, pose="sit", expr="happy", shirt="#e63946", sex="f", arm_l=-60, arm_r=-60)
    kid = person(650, 1600, .66, pose="sit", expr="happy", shirt="#4cc9f0", arm_l=-40, arm_r=-150, head_scale=1.25)
    me = person(940, 1600, .9, pose="sit", expr="neutral", shirt="#2a9d8f", arm_l=-80, arm_r=-80, head_tilt=22)
    t = table(1330, "#bc6c25", "#8a5a44")
    plates = plate(300, 1320, 70, "#fff", "") + plate(560, 1320, 60, "#fff", "") + plate(820, 1320, 70, "#fff", "")
    ph = phone(860, 1270, 70, 120, "#9ad1ff", -12)
    glw = glow(860, 1180, 200, "#9ad1ff", .5, "pfdg")
    bz = buzz(860, 1270)
    ding = bubble(760, 1010, 200, 90, ["ding!"], "#e63946", "#e63946", 40)
    return [L("bg", bg), L("pic", pic), L("lamp", lamp, pivot=(540, 0), sway=(1.2, 4, 0)), L("chairs", chairs),
            *person_layers(mom, "happy", "m"), *person_layers(kid, "happy", "k", .5), *person_layers(me, "idle", "p"),
            L("t", t), L("plates", plates), L("glw", glw, pivot=(860, 1180), pulse=(.12, .6, 0)), L("ph", ph, pivot=(860, 1270), sway=(4, .18, 0)),
            L("bz", bz, alpha=(.1, .5)), L("ding", ding, pop=.5, bob=(6, 1.2, 0))]


def reel_rabbit_hole():
    bg = bg_rect("rrh", [(0, "#10002b"), (1, "#240046")])
    win = window(640, 200, 340, 420, "#0b0a2a", "#3c096c", star_dots([(700, 280, 3), (900, 330, 2)]) + '<circle cx="880" cy="290" r="36" fill="#fff8e1"/>')
    clk = clock_face(220, 380, 100, 30, 60) + text(220, 530, "1:10 am", 34, "#e0aaff", 800)
    floor = '<rect y="1500" width="1080" height="420" fill="#1a0f2e"/>'
    so = sofa(540, 1560, "#5a189a", 1.3)
    F = person(560, 1600, 1.0, pose="sit", expr="neutral", shirt="#7b2cbf", arm_l=-75, arm_r=-65, head_tilt=14)
    ph = phone(690, 1240, 64, 110, "#ff9e00", 10)
    glw = glow(690, 1150, 300, "#ff9e00", .45, "rrhg")
    cards = []
    for i in range(5):
        y = 1100 - i * 210
        col = ["#ff6d00", "#ff9e00", "#e0aaff", "#4cc9f0", "#f72585"][i]
        body = (f'<rect x="{300+(i%2)*110}" y="{y}" width="230" height="170" rx="18" fill="{col}" opacity=".85"/>'
                f'<path d="M{395+(i%2)*110} {y+55} l50 30 l-50 30 Z" fill="#fff"/>')
        cards.append(L(f"c{i}", body, drift=(0, -60), alpha=(.35, 2.4 + i * .3), pop=.15 * i))
    count = text(780, 1000, "video 40", 52, "#ffd166", 900)
    return [L("bg", bg), L("win", win), L("clk", clk), L("floor", floor), L("so", so), *cards, L("glw", glw, pivot=(690, 1150), pulse=(.08, 1.4, 0)),
            *person_layers(F, "idle"), L("ph", ph), L("count", count, pop=1.6, pulse=(.04, .8, 0))]


def neon_pull_street():
    bg = bg_rect("nps", [(0, "#03071e"), (1, "#370617")])
    city = city_skyline(1300, "#1b1b3a", 44)
    signs = [("BUY NOW", 230, 460, "#f72585"), ("SALE 70%", 820, 560, "#4cc9f0"), ("NEW!", 300, 820, "#ffd60a"), ("Swipe ▸", 800, 920, "#80ffdb")]
    sl = [L(f"s{i}", f'<rect x="{x-170}" y="{y-60}" width="340" height="110" rx="20" fill="#03071e" stroke="{c}" stroke-width="8"/>' + text(x, y + 16, t, 48, c, 900)
            + glow(x, y, 220, c, .25, f"npsg{i}"), alpha=(.55, .9 + i * .35), pop=.2 + i * .25) for i, (t, x, y, c) in enumerate(signs)]
    street = '<rect y="1300" width="1080" height="620" fill="#22223b"/><rect y="1290" width="1080" height="16" fill="#4a4e69"/>' + "".join(f'<rect x="{x}" y="1660" width="120" height="16" fill="#9a8c98"/>' for x in range(20, 1080, 220))
    F = person(540, 1760, 1.0, pose="walk", expr="worried", shirt="#9d4edd", arm_l=30, arm_r=-30)
    pulls = "".join(f'<path d="M540 1300 Q{(540+x)/2:.0f} {(1300+y)/2-60:.0f} {x} {y+40}" stroke="{c}" stroke-width="5" fill="none" stroke-dasharray="14 12" opacity=".8"/>' for t, x, y, c in signs)
    return [L("bg", bg), L("city", city), L("street", street), *sl, L("pulls", pulls, alpha=(.2, .7)), *person_layers(F, "walk", extra={"head": {"sway": (12, .9, 0)}}),
            PROC("dust", type="dust", n=24, color=(255, 120, 200), region=(0, 300, 1080, 1300))]


def ghat_tortoise_dawn():
    sky = bg_rect("gtd", [(0, "#ffcad4"), (.4, "#ffe5b4"), (.5, "#a2d2ff"), (1, "#3a86ff")])
    sun = sun_disc(800, 560, 120, "#fff8e1", "#ffe8a3", "gtds")
    temple = ('<g fill="#9c6644"><rect x="80" y="560" width="300" height="300"/><path d="M110 560 Q230 220 350 560 Z"/>'
              '<rect x="226" y="200" width="8" height="70"/></g><path d="M234 200 l50 16 l-50 16 Z" fill="#f77f00"/>'
              '<rect x="190" y="700" width="80" height="160" rx="40" fill="#6b4226"/>')
    steps = "".join(f'<rect x="{-20+i*30}" y="{860+i*70}" width="{700-i*60}" height="72" fill="{shade("#d6ccc2", 1-i*.06)}"/>' for i in range(5))
    water = '<rect y="900" width="1080" height="1020" fill="#3a86ff" opacity=".0"/>'
    lotus_ = lotus(820, 1500, 1.2) + lotus(950, 1700, .9)
    shell, limbs = tortoise(330, 1142, .95)
    lab = text(540, 1840, "drawn in, at peace", 44, "#fff", 900)
    return [L("sky", sky), L("sun", sun, pivot=(800, 560), pulse=(.03, 4, 0)), L("birds", bird(500, 300) + bird(580, 340, .8), drift=(16, -2)),
            L("temple", temple), L("water", water), L("waves", waves(1000, "#a2d2ff", 14, 8), bobx=(30, 4, 0)), PROC("rp", type="ripples", center=(820, 1500)),
            L("steps", steps), L("limbs", limbs, alpha=(0.0, 4.0)), L("shell", shell, pivot=(330, 1142), breathe=(.015, 4)),
            L("lotus", lotus_, pivot=(880, 1600), bob=(6, 3, 0)), L("lab", lab, pop=2.4)]


def krishna_sthita_dusk():
    sky = bg_rect("ksd", [(0, "#3c096c"), (.45, "#9d4edd"), (.75, "#ff9e00"), (1, "#ffcf70")])
    moon = '<circle cx="820" cy="420" r="110" fill="#fff8e1"/>' + glow(820, 420, 300, "#fff8e1", .4, "ksdm")
    stars = stars_field(30, 41, (0, 0, 1080, 700))
    hills = mountain_range(1260, "#5a189a", [(120, 1050), (380, 1130), (640, 1000), (900, 1120)])
    lake = '<rect y="1260" width="1080" height="660" fill="#7b2cbf"/>' + '<ellipse cx="820" cy="1420" rx="90" ry="20" fill="#fff8e1" opacity=".45"/>'
    ch = chariot(880, 1480, .55, silhouette="#240046")
    K = krishna(380, 1720, 1.0, pose="bless")
    A = arjuna(660, 1740, .8, flip=True)
    return [L("sky", sky), L("stars", stars), PROC("tw", type="twinkle", n=30, color=(255, 255, 230), region=(0, 0, 1080, 700)),
            L("moon", moon, pivot=(820, 420), pulse=(.03, 4, 0)), L("hills", hills), L("lake", lake), L("wv", waves(1300, "#c77dff", 10, 9), bobx=(30, 4, 0), alpha=(.4, 3)),
            L("ch", ch), *a_layers(A), *k_layers(K, (380, 1720)), PROC("sparks", type="sparks", n=26, color=(255, 230, 180), region=(150, 700, 700, 1600))]


def phone_basket_dinner():
    bg = room("#ffe8d6", "#ffd7ba", "#cb997e", 1350)
    lamp = pendant_lamp(540, 0, 400, "#ffd166", "pbdl")
    fam = person(250, 1600, .9, pose="sit", expr="happy", shirt="#6d597a", arm_l=-60, arm_r=-60)
    kid = person(720, 1600, .66, pose="sit", expr="happy", shirt="#ffb703", sex="f", arm_l=-60, arm_r=-160, head_scale=1.25)
    me = person(970, 1600, .9, pose="sit", expr="happy", shirt="#2a9d8f", arm_l=-60, arm_r=-60)
    t = table(1330, "#9c6644", "#7f5539")
    food = plate(160, 1320, 60, "#fff") + plate(640, 1320, 60, "#fff") + plate(880, 1320, 70, "#fff") + '<ellipse cx="640" cy="1300" rx="40" ry="16" fill="#f4a261"/>'
    basket = ('<g transform="translate(400 1250) scale(.8)"><path d="M-170 -60 L170 -60 L140 60 L-140 60 Z" fill="#d4a373"/>'
              + "".join(f'<line x1="{-150+i*40}" y1="-60" x2="{-130+i*36}" y2="60" stroke="#a98467" stroke-width="5"/>' for i in range(8))
              + phone(-80, -90, 60, 100, "#343a40", -10) + phone(0, -96, 60, 100, "#343a40", 4) + phone(80, -90, 60, 100, "#343a40", 12)
              + '<path d="M-170 -60 L170 -60 L140 60 L-140 60 Z" fill="#d4a373" opacity=".0"/></g>')
    front = '<g transform="translate(400 1250) scale(.8)"><path d="M-170 -40 L170 -40 L140 60 L-140 60 Z" fill="#d4a373"/><rect x="-170" y="-50" width="340" height="18" rx="8" fill="#bc8a5f"/></g>'
    lab = '<rect x="250" y="1380" width="300" height="60" rx="12" fill="#fff"/>' + text(400, 1422, "dinner time", 34, "#7f5539", 900)
    laughs = [L(f"h{i}", heart(x, y, .8, "#ff4d6d"), pop=1 + i * .5, drift=(0, -30)) for i, (x, y) in enumerate([(300, 760), (580, 860), (860, 740)])]
    return [L("bg", bg), L("lamp", lamp, pivot=(540, 0), sway=(1.2, 4, 0)), *person_layers(fam, "happy", "f"), *person_layers(kid, "happy", "k", .4),
            *person_layers(me, "happy", "p", .8), L("t", t), L("food", food), L("basket", basket), L("front", front), L("lab", lab, pop=.6), *laughs]


def alerts_off_switches():
    bg = bg_rect("aos", [(0, "#e0fbfc"), (1, "#c2dfe3")])
    card = '<rect x="120" y="220" width="840" height="1060" rx="40" fill="#fff"/>' + text(540, 330, "Notifications", 52, "#253237", 900)
    items = ["Sales", "Likes", "News", "Games", "Family"]
    on_l = [L(f"on{i}", toggle(760, 460 + i * 170, t, True)) for i, t in enumerate(items)]
    off_l = [L(f"off{i}", toggle(760, 460 + i * 170, t, False), pop=.25 + i * .25) for i, t in enumerate(items[:4])]
    bell = ('<g transform="translate(220 1460)"><path d="M-60 40 Q-60 -70 0 -80 Q60 -70 60 40 Z" fill="#ffd166"/><rect x="-74" y="34" width="148" height="18" rx="9" fill="#e9a800"/>'
            '<circle cx="0" cy="64" r="14" fill="#e9a800"/></g>')
    strike = '<line x1="130" y1="1370" x2="310" y2="1560" stroke="#e63946" stroke-width="18" stroke-linecap="round"/>'
    F = person(760, 1880, .85, pose="stand", expr="calm", shirt="#5c6b73", sex="f", arm_l=10, arm_r=-10)
    lab = text(540, 1360, "only what needs you", 44, "#2a9d8f", 900)
    return [L("bg", bg), L("card", card), *on_l, *off_l, L("lab", lab, wipe=(1.3, .6)), L("bell", bell, pivot=(220, 1380), sway=(10, .8, 0)), L("strike", strike, pop=1.1),
            *person_layers(F, "idle")]


def sketch_window_sky():
    bg = room("#cde7f0", "#a8dadc", "#6d8b74", 1420)
    win = window(120, 160, 840, 900, "#bde0fe", "#fff", sun_disc(760, 360, 80, "#fff8e1", "#ffe8a3", "swss") + '<path d="M120 900 Q400 820 960 900 L960 1060 L120 1060 Z" fill="#90be6d"/>')
    clouds = [L(f"cl{i}", cloud(x, y, s), drift=(18 + i * 6, 0)) for i, (x, y, s) in enumerate([(260, 380, 1.0), (520, 560, .8), (300, 720, .6)])]
    sill = '<rect x="90" y="1060" width="900" height="40" rx="10" fill="#fff"/>'
    ph = '<rect x="800" y="1036" width="130" height="26" rx="8" fill="#212529"/>'
    F = person(560, 1720, 1.0, pose="sit", expr="calm", shirt="#e76f51", sex="f", arm_l=-65, arm_r=-80)
    pad = '<g transform="rotate(-14 690 1380)"><rect x="570" y="1290" width="240" height="180" rx="8" fill="#fffdf7"/><path d="M600 1410 q40 -60 80 -10 t90 -30" stroke="#457b9d" stroke-width="6" fill="none"/><circle cx="740" cy="1340" r="20" fill="none" stroke="#f4a261" stroke-width="5"/></g>'
    pl = plant(140, 1060, .8)
    return [L("bg", bg), L("win", win), *clouds, L("birds", bird(500, 300) + bird(560, 330, .8), drift=(20, -3)), L("sill", sill), L("ph", ph), L("pl", pl, pivot=(140, 1060), sway=(2, 3, 0)),
            *person_layers(F, "idle"), L("pad", pad, pivot=(690, 1380), sway=(1.5, 3, 0))]


# ================================================================== reel B: BG 9.22, I carry what they lack
def kitchen_calc_worry():
    bg = room("#264653", "#1d3540", "#3d405b", 1350)
    fridge = '<rect x="800" y="420" width="240" height="930" rx="20" fill="#adb5bd"/><rect x="800" y="760" width="240" height="10" fill="#868e96"/><rect x="820" y="520" width="14" height="140" rx="7" fill="#6c757d"/>'
    lamp = pendant_lamp(420, 0, 380, "#ffe8a3", "kcwl")
    clk = clock_face(160, 340, 90, 90, 0) + text(160, 470, "3 am", 32, "#e9f5db", 800)
    F = person(520, 1600, 1.0, pose="sit", expr="worried", shirt="#e9c46a", arm_l=-80, arm_r=-80, head_tilt=-10)
    t = table(1330, "#6b4226", "#4a2c17")
    calc = calculator(540, 1250, .7)
    bills = bill(250, 1300, -12, "RENT") + bill(760, 1300, 10, "FEES") + bill(680, 1340, -4, "EMI")
    m = mug(160, 1330, "#e76f51")
    th = [L(f"q{i}", bubble(x, y, 220, 90, [t], "#264653", "#264653", 36), pop=.4 + i * .5, bob=(6, 1.6, i)) for i, (x, y, t) in enumerate([(150, 640, "job?"), (420, 520, "money?"), (690, 640, "future?")])]
    return [L("bg", bg), L("fridge", fridge), L("clk", clk), L("lamp", lamp, pivot=(420, 0), sway=(1, 4, 0)), *person_layers(F, "nervous"), L("t", t),
            L("bills", bills), L("calc", calc), L("m", m), *th]


def app_refresh_loop():
    bg = bg_rect("arl", [(0, "#d8e2dc"), (1, "#9d8189")])
    body = '<rect x="250" y="160" width="580" height="1160" rx="70" fill="#1b1b22"/><rect x="276" y="200" width="528" height="1080" rx="50" fill="#f8f9fa"/>'
    bank = ('<rect x="310" y="250" width="460" height="280" rx="24" fill="#e9f5db"/>' + text(340, 300, "Balance", 30, "#3a5a40", 800, "start")
            + '<path d="M330 480 L420 430 L500 460 L580 380 L660 450 L750 420" stroke="#e63946" stroke-width="8" fill="none"/>')
    news = '<rect x="310" y="560" width="460" height="300" rx="24" fill="#ffe5ec"/>' + text(340, 640, "MARKETS FALL", 38, "#9d0208", 900, "start") + "".join(f'<rect x="340" y="{680+i*40}" width="{380-i*60}" height="16" rx="8" fill="#ffb3c1"/>' for i in range(4))
    wx = '<rect x="310" y="890" width="460" height="330" rx="24" fill="#caf0f8"/>' + cloud(540, 1040, 1.2, "#8d99ae", 1) + "".join(f'<line x1="{480+i*40}" y1="1100" x2="{470+i*40}" y2="1160" stroke="#4361ee" stroke-width="6"/>' for i in range(4))
    refs = [L(f"r{i}", refresh_icon(740, y, 30, "#495057"), pivot=(740, y), rotate=-200, pop=.2 + i * .3) for i, y in enumerate([300, 610, 940])]
    F = person(860, 1880, .8, pose="stand", expr="worried", shirt="#6d6875", arm_l=10, arm_r=-30)
    lab = text(380, 1500, "again. and again.", 48, "#3d405b", 900)
    return [L("bg", bg), L("body", body), L("bank", bank), L("news", news, pop=.8), L("wx", wx, pop=1.4), *refs, L("lab", lab, wipe=(1.8, 1)), *person_layers(F, "nervous")]


def calendar_pages_wind():
    sky = bg_rect("cpw", [(0, "#8ecae6"), (1, "#d9ed92")])
    hill = '<path d="M-50 1400 Q540 1250 1130 1400 L1130 1920 L-50 1920 Z" fill="#76c893"/><path d="M-50 1550 Q540 1450 1130 1600 L1130 1920 L-50 1920 Z" fill="#52b69a"/>'
    tr = tree(900, 1360, 380, "#34a0a4")
    wl = wind_lines(5, 14, (0, 300, 1080, 1300))
    pages = [("2027", 180, 520, -20), ("fees", 420, 380, 14), ("retire", 720, 560, -8), ("rent", 300, 860, 24), ("loan", 860, 860, -18), ("2035", 600, 980, 10)]
    pl = [L(f"pg{i}", cal_page(x, y, r, t, .9), pivot=(x, y), sway=(14, 1.2 + i * .2, i * .3), drift=(40 + i * 8, -20 - i * 4)) for i, (t, x, y, r) in enumerate(pages)]
    F = person(460, 1700, 1.0, pose="stand", expr="worried", shirt="#ee6c4d", sex="f", arm_l=-60, arm_r=60, head_tilt=-8)
    stack = cal_page(420, 1340, 0, "", 1.0) + cal_page(430, 1330, 6, "", 1.0) + cal_page(410, 1320, -6, "today", 1.0)
    return [L("sky", sky), L("wl", wl, bobx=(80, 2, 0), alpha=(.2, 1.5)), L("hill", hill), L("tr", tr, pivot=(900, 1360), sway=(4, 1.4, 0)),
            *person_layers(F, "nervous"), L("stack", stack, pivot=(420, 1340), sway=(4, 1, 0)), *pl]


def temple_bell_rain():
    bg = bg_rect("tbr", [(0, "#2b2d42"), (1, "#3d405b")])
    rainout = '<rect x="0" y="0" width="1080" height="1920" fill="#4a4e69" opacity=".4"/>'
    roof = '<path d="M-40 280 L540 80 L1120 280 L1120 340 L-40 340 Z" fill="#6b4226"/><rect x="-40" y="330" width="1160" height="40" fill="#9c6644"/>'
    pil = pillars([110, 970], 370, 1500, "#d4a373", "#bc8a5f")
    floor = '<rect y="1500" width="1080" height="420" fill="#a98467"/>' + kolam(540, 1700, 220, "#fefae0")
    shrine = '<rect x="380" y="900" width="320" height="600" fill="#5e3c21"/><path d="M360 900 L540 720 L720 900 Z" fill="#9c6644"/>' + glow(540, 1200, 300, "#ffd166", .5, "tbrg")
    lamp = lamp_steady(540, 1400, .9)
    fl = flame_tall(540, 1310, .8)
    bell = temple_bell(540, 640, 1.0)
    mg = marigold_string(150, 930, 420, 70, 16)
    return [L("bg", bg), PROC("rain", type="rain", n=120, color=(200, 210, 230), region=(0, 0, 1080, 1920)), L("rainout", rainout), L("shrine", shrine),
            L("lamp", lamp), L("fl", fl, pivot=(540, 1300), pulse=(.04, 1.6, 0)), L("floor", floor), PROC("rp", type="ripples", center=(820, 1760)),
            L("pil", pil), L("roof", roof), L("mg", mg, pivot=(540, 420), sway=(1.5, 3, 0)), L("bell", bell, pivot=(540, 380), sway=(7, 2.2, 0))]


def krishna_star_canopy():
    sky = bg_rect("ksc", [(0, "#03045e"), (.6, "#0077b6"), (1, "#00b4d8")])
    stars = stars_field(90, 77, (0, 0, 1080, 1100))
    arc = '<path d="M-40 1500 Q540 400 1120 1500" fill="none" stroke="#ffd166" stroke-width="10" opacity=".5"/>' + glow(540, 1100, 560, "#ffe8a3", .25, "ksca")
    land = '<path d="M-50 1480 Q540 1400 1130 1480 L1130 1920 L-50 1920 Z" fill="#023e8a"/>'
    village = hut(130, 1560, 130, 110) + hut(300, 1520, 110, 90, "#f4a261") + hut(820, 1530, 120, 100, "#e9c46a") + hut(970, 1580, 120, 110, "#f4a261")
    K = krishna(560, 1760, 1.08, pose="bless")
    return [L("sky", sky), L("stars", stars), PROC("tw", type="twinkle", n=60, color=(255, 255, 230), region=(0, 0, 1080, 1100)),
            L("arc", arc, alpha=(.5, 4)), L("land", land), L("village", village), *k_layers(K, (560, 1760)),
            PROC("sparks", type="sparks", n=36, color=(255, 230, 160), region=(200, 600, 900, 1600))]


def plan_save_jar():
    bg = room("#fefae0", "#faedcd", "#d4a373", 1330)
    board = '<rect x="140" y="240" width="460" height="560" rx="20" fill="#fff"/>' + text(370, 320, "THE PLAN", 44, "#3a5a40", 900)
    steps = ["save a little", "learn a skill", "work honestly"]
    sl = [L(f"st{i}", '<rect x="180" y="{0}" width="44" height="44" rx="8" fill="none" stroke="#3a5a40" stroke-width="5"/>'.format(390 + i * 120)
            + text(250, 424 + i * 120, t, 36, "#3a5a40", 700, "start"), pop=.2 + i * .3) for i, t in enumerate(steps)]
    tks = [L(f"tk{i}", tick(202, 414 + i * 120, .8, "#2a9d8f", 12), pop=1.2 + i * .4) for i in range(3)]
    d = desk(1330, "#a98467", "#bc8a5f")
    F = person(450, 1600, 1.0, pose="sit", expr="focused", shirt="#588157", arm_l=-60, arm_r=-70)
    nb = notebook(360, 1210, 220, 130, -6)
    j = jar(820, 1320, "savings", .9)
    coins = [L(f"co{i}", coin(820 + (i % 2) * 30 - 15, 1240 - i * 24), pop=.6 + i * .5) for i in range(4)]
    return [L("bg", bg), L("board", board), *sl, *tks, *person_layers(F, "typing"), L("d", d), L("nb", nb), *coins, L("j", j)]


def hand_over_lamp_night():
    bg = room("#22223b", "#1b1b30", "#4a4e69", 1450)
    win = window(660, 220, 300, 400, "#0b132b", "#4a4e69", '<circle cx="860" cy="320" r="40" fill="#fff8e1"/>' + star_dots([(720, 300, 2), (760, 460, 3)]))
    shelf = '<rect x="120" y="1000" width="420" height="30" rx="8" fill="#9c6644"/><rect x="150" y="760" width="360" height="240" rx="20" fill="#5e3c21"/>'
    halo = glow(330, 900, 300, "#ffd166", .5, "holg")
    dy = diya(330, 990, 1.4)
    fl = flame(330, 976, 1.6)
    flowers = "".join(f'<circle cx="{x}" cy="990" r="16" fill="{c}"/>' for x, c in [(200, "#ff9f1c"), (240, "#ffbf69"), (420, "#ff9f1c"), (460, "#ffbf69")])
    F = person(700, 1700, 1.0, pose="sit", expr="calm", shirt="#f4a261", arm_l=-25, arm_r=-35, eyes_closed=True)
    mat = '<ellipse cx="590" cy="1700" rx="320" ry="44" fill="#6d597a"/>'
    note = text(540, 1860, "let it go for tonight", 40, "#ffd166", 900)
    return [L("bg", bg), L("win", win), L("halo", halo, pivot=(330, 900), pulse=(.06, 2.4, 0)), L("shelf", shelf), L("dy", dy), L("flowers", flowers),
            L("fl", fl, pivot=(330, 970), pulse=(.08, 1.2, 0)), L("mat", mat), *person_layers(F, "idle"), PROC("breath", type="breath", center=(590, 1150)),
            L("note", note, wipe=(1.6, 1))]


def morning_window_trust():
    bg = room("#fff1e6", "#fde2e4", "#e2ece9", 1380)
    win = window(160, 200, 760, 700, "#ffe5b4", "#fff", sun_disc(540, 560, 120, "#fff8e1", "#ffd166", "mwts"))
    rays = "".join(f'<path d="M{300+i*120} 900 L{120+i*160} 1500 L{200+i*160} 1500 Z" fill="#fff8e1" opacity=".35"/>' for i in range(5))
    sill = '<rect x="130" y="900" width="820" height="36" rx="10" fill="#fff"/>'
    pl = plant(260, 900, .8) + flower_pot(820, 900, .8)
    F = person(560, 1760, 1.0, pose="stand", expr="happy", shirt="#ffafcc", sex="f", arm_l=10, arm_r=-40)
    cup = '<g transform="translate(736 1490)"><path d="M-40 -50 L40 -50 L32 0 L-32 0 Z" fill="#fefae0"/></g>'
    notes = [L(f"n{i}", sticky(x, y, t, c, r, .9), pop=.4 + i * .5) for i, (x, y, t, c, r) in enumerate([(160, 1120, "fed ✓", "#caffbf", -6), (900, 1100, "safe ✓", "#a0c4ff", 8), (880, 1320, "loved ✓", "#ffd6a5", -4)])]
    return [L("bg", bg), L("win", win), L("rays", rays, alpha=(.5, 4)), L("birds", bird(320, 360) + bird(390, 400, .8), drift=(16, -2)), L("sill", sill),
            L("pl", pl, pivot=(540, 900), sway=(1, 3, 0)), *person_layers(F, "happy"), L("cup", cup), *notes]


# ================================================================== reel C: BG 2.41, the resolute mind is one-pointed
def goal_wall_scatter():
    bg = room("#e5e5e5", "#d6d6d6", "#a5a58d", 1500)
    cal = '<rect x="700" y="180" width="280" height="300" rx="14" fill="#fff"/><rect x="700" y="180" width="280" height="80" rx="14" fill="#e63946"/>' + text(840, 238, "MARCH", 46, "#fff", 900) + text(840, 400, "1", 110, "#343a40", 900)
    goals = [("gym", 180, 300, "#ffd166"), ("Spanish", 420, 260, "#ffadad"), ("code", 260, 560, "#caffbf"), ("read 50", 520, 520, "#a0c4ff"),
             ("run 10k", 170, 820, "#bdb2ff"), ("guitar", 430, 800, "#fdffb6"), ("podcast", 700, 640, "#ffc6ff"), ("save", 860, 860, "#9bf6ff")]
    gl = [L(f"g{i}", sticky(x, y, t, c, (i % 3 - 1) * 8, 1.0), pivot=(x, y - 70), sway=(10, 1.6 + i * .2, i * .3), drift=(0, 20 + i * 8) if i % 2 else (0, 0), pop=.08 * i)
          for i, (t, x, y, c) in enumerate(goals)]
    fallen = sticky(780, 1580, "yoga", "#ffd6a5", 70, .9) + sticky(260, 1640, "blog", "#caffbf", -60, .9)
    F = person(560, 1840, 1.0, pose="stand", expr="worried", shirt="#6a4c93", arm_l=40, arm_r=-40, head_tilt=10)
    return [L("bg", bg), L("cal", cal), *gl, L("fallen", fallen), *person_layers(F, "nervous")]


def half_done_garage():
    bg = room("#6c757d", "#495057", "#343a40", 1500)
    door = '<rect x="80" y="160" width="920" height="40" fill="#adb5bd"/>' + "".join(f'<rect x="80" y="{200+i*90}" width="920" height="80" fill="#868e96"/>' for i in range(3))
    shelf = '<rect x="80" y="600" width="440" height="24" fill="#9c6644"/>' + '<rect x="110" y="520" width="80" height="80" fill="#e9c46a"/><rect x="200" y="540" width="60" height="60" fill="#2a9d8f"/>'
    canvas = '<rect x="640" y="560" width="300" height="380" fill="#fff"/><path d="M640 820 Q720 720 800 800 L800 940 L640 940 Z" fill="#90be6d"/><circle cx="700" cy="660" r="40" fill="#ffd166"/>' + '<path d="M630 940 L650 1200 M950 940 L930 1200" stroke="#7f5539" stroke-width="12"/>'
    bk = '<g transform="translate(300 1380)">' + '<circle cx="-120" cy="0" r="110" fill="none" stroke="#212529" stroke-width="14"/>' + '<path d="M-120 0 L0 -120 L120 0 M0 -120 L-40 -170 M0 -120 L60 -160" stroke="#e63946" stroke-width="16" fill="none" stroke-linecap="round"/></g>'
    gt = guitar(880, 1300, 1.0, -20)
    lp = laptop(390, 600, "#ffd6a5", .55) + text(390, 560, "2/40", 26, "#343a40", 900)
    web = '<path d="M80 200 L230 200 M80 200 L80 350 M80 200 L200 320 M110 200 Q120 240 80 250 M150 200 Q160 290 80 300" stroke="#dee2e6" stroke-width="3" fill="none"/>'
    F = person(560, 1860, .9, pose="stand", expr="worried", shirt="#f4a261", arm_l=50, arm_r=-50)
    tags = [L(f"t{i}", '<rect x="{0}" y="{1}" width="130" height="50" rx="10" fill="#ffd166"/>'.format(x - 65, y - 35) + text(x, y, "50%", 30, "#343a40", 900), pop=.5 + i * .4, bob=(5, 1.6, i))
            for i, (x, y) in enumerate([(300, 1180), (790, 520), (880, 1060)])]
    return [L("bg", bg), L("door", door), L("web", web), L("shelf", shelf), L("canvas", canvas), L("bk", bk), L("gt", gt), L("lp", lp), *tags, *person_layers(F, "nervous")]


def tug_of_ropes():
    bg = bg_rect("tor", [(0, "#f1faee"), (1, "#a8dadc")])
    floor = '<rect y="1600" width="1080" height="320" fill="#457b9d"/>'
    cx, cy = 540, 1260
    pulls = [("work", 90, 700, "#e63946"), ("phone", 990, 700, "#4361ee"), ("plans", 90, 1560, "#2a9d8f"), ("fun", 990, 1560, "#f4a261")]
    ropes = "".join(rope(cx, cy - 60, x, y, 40) for t, x, y, c in pulls)
    ends = [L(f"e{i}", f'<circle cx="{x}" cy="{y}" r="80" fill="{c}"/>' + text(x, y + 14, t, 36, "#fff", 900), pivot=(x, y), bobx=(14 * (1 if x < 540 else -1), .7 + i * .1, i * .2))
            for i, (t, x, y, c) in enumerate(pulls)]
    F = person(cx, 1640, 1.0, pose="stand", expr="worried", shirt="#6d6875", arm_l=-70, arm_r=70)
    lab = text(540, 300, "pulled every way", 56, "#1d3557", 900)
    return [L("bg", bg), L("floor", floor), L("lab", lab, wipe=(.4, .8)), L("ropes", ropes, pivot=(cx, cy), sway=(1.5, .7, 0)), *ends,
            *person_layers(F, "nervous", extra={"torso": {"sway": (3, .7, 0)}})]


def archery_range_dawn():
    sky = bg_rect("ard", [(0, "#ffafcc"), (.5, "#ffd6a5"), (1, "#fdffb6")])
    sun = sun_disc(300, 640, 130, "#fff8e1", "#ffe8a3", "ards")
    hills = mountain_range(1150, "#bc6c25", [(150, 920), (450, 1000), (760, 880), (1000, 980)])
    field = '<rect y="1140" width="1080" height="780" fill="#a7c957"/><path d="M-50 1400 Q540 1320 1130 1400 L1130 1920 L-50 1920 Z" fill="#6a994e"/>'
    hutx = hut(140, 1220, 180, 130, "#e9c46a", "#7f5539", False)
    bn = banyan(140, 1160, .6)
    tg = target(760, 1160, 170)
    arrows = arrow_stuck(760, 1160, 160) + arrow_stuck(740, 1180, 170, 140)
    rack = bow_rack(340, 1680)
    path = '<path d="M180 1300 L740 1170" stroke="#fff" stroke-width="6" stroke-dasharray="20 18" opacity=".7"/>'
    return [L("sky", sky), L("sun", sun, pivot=(300, 640), pulse=(.03, 4, 0)), L("birds", bird(600, 400) + bird(680, 440, .8), drift=(14, -2)), L("hills", hills),
            L("field", field), L("bn", bn, pivot=(140, 1160), sway=(1, 4, 0)), L("tg", tg), L("arrows", arrows), L("path", path, wipe=(1, 1.2)), L("rack", rack),
            PROC("dust", type="dust", n=24, color=(255, 240, 200), region=(0, 900, 1080, 1700))]


def krishna_single_star():
    sky = bg_rect("kss", [(0, "#0b090a"), (.5, "#3c096c"), (1, "#7b2cbf")])
    star = glow(820, 380, 220, "#fff8e1", .7, "kssg") + '<path d="M820 320 L836 366 L884 380 L836 394 L820 440 L804 394 L756 380 L804 366 Z" fill="#fff8e1"/>'
    branches = "".join(f'<path d="M560 1100 Q{560+dx*.4:.0f} {900+dy*.4:.0f} {560+dx} {800+dy}" stroke="#c77dff" stroke-width="4" fill="none" opacity=".35"/>'
                       for dx, dy in [(-460, -300), (-360, -500), (-200, -620), (420, -160), (360, 40), (-480, 0), (200, -660)])
    line = '<path d="M560 1060 L800 420" stroke="#ffd166" stroke-width="8" stroke-dasharray="26 18"/>'
    ground = '<path d="M-50 1500 Q540 1430 1130 1500 L1130 1920 L-50 1920 Z" fill="#240046"/>'
    K = krishna(400, 1760, 1.05, pose="bless")
    A = arjuna(720, 1790, .82, flip=True)
    return [L("sky", sky), PROC("tw", type="twinkle", n=40, color=(230, 200, 255), region=(0, 0, 1080, 1000)), L("branches", branches, alpha=(.2, 3)),
            L("star", star, pivot=(820, 380), pulse=(.08, 2, 0)), L("line", line, wipe=(.8, 1.4)), L("ground", ground), *a_layers(A), *k_layers(K, (400, 1760)),
            PROC("sparks", type="sparks", n=24, color=(255, 230, 170), region=(200, 600, 900, 1600))]


def lens_sun_spark():
    bg = bg_rect("lss", [(0, "#fff3b0"), (1, "#e09f3e")])
    sun = sun_disc(220, 260, 120, "#fff8e1", "#ffe8a3", "lsss")
    rays = '<path d="M140 340 L460 820 L560 700 Z" fill="#fff8e1" opacity=".5"/><path d="M460 760 L640 1300 L700 1300 L620 720 Z" fill="#fff3b0" opacity=".8"/>'
    ln = lens(540, 760, 170, -30)
    ground = '<rect y="1300" width="1080" height="620" fill="#9e2a2b"/><rect y="1300" width="1080" height="30" fill="#540b0e"/>'
    leaf = '<ellipse cx="670" cy="1320" rx="160" ry="40" fill="#fefae0"/>'
    spark = glow(670, 1310, 120, "#ffffff", .9, "lssk") + '<circle cx="670" cy="1310" r="18" fill="#fff"/>'
    lab = text(540, 1700, "all light, one point", 52, "#fff3b0", 900)
    F = person(220, 1880, .8, pose="stand", expr="focused", shirt="#335c67", arm_l=10, arm_r=-30)
    return [L("bg", bg), L("sun", sun, pivot=(220, 260), pulse=(.03, 3, 0)), L("rays", rays, alpha=(.6, 2)), L("ln", ln), L("ground", ground), L("leaf", leaf),
            L("spark", spark, pivot=(670, 1310), pulse=(.2, .5, 0), pop=1.2), PROC("sparks", type="sparks", n=24, color=(255, 255, 220), region=(600, 1200, 760, 1340)),
            L("lab", lab, wipe=(2, .8)), *person_layers(F, "idle")]


def dawn_desk_hour():
    bg = room("#ffcdb2", "#ffb4a2", "#6d6875", 1330)
    win = window(560, 200, 420, 520, "#ffe5d9", "#fff", sun_disc(770, 640, 90, "#fff8e1", "#ffd166", "ddhs") + mountain_range(720, "#e5989b", [(620, 600), (800, 560), (960, 620)]))
    clk = clock_face(240, 380, 110, 180, 0) + text(240, 540, "6:00", 40, "#6d6875", 900)
    d = desk(1330, "#6d6875", "#b5838d")
    F = person(460, 1600, 1.0, pose="sit", expr="focused", shirt="#e5989b", sex="f", arm_l=-70, arm_r=-70)
    bk = book_open(500, 1300, .9)
    timer = '<circle cx="840" cy="1200" r="110" fill="#fff"/><circle cx="840" cy="1200" r="110" fill="none" stroke="#6d6875" stroke-width="12"/>' + text(840, 1222, "60:00", 50, "#6d6875", 900)
    arc = '<path d="M840 1090 A110 110 0 0 1 950 1200" stroke="#e5989b" stroke-width="16" fill="none"/>'
    m = mug(160, 1330, "#b5838d")
    lab = text(540, 1820, "same hour, every day", 44, "#fff", 900)
    return [L("bg", bg), L("win", win), L("clk", clk), *person_layers(F, "typing"), L("d", d), L("bk", bk), L("m", m), L("timer", timer), L("arc", arc, pivot=(840, 1200), rotate=40),
            L("lab", lab, wipe=(1.6, .8))]


def bonsai_trim():
    bg = bg_rect("bst", [(0, "#e9f5db"), (1, "#b5c99a")])
    shoji = "".join(f'<rect x="{80+i*240}" y="160" width="220" height="1100" fill="#fefae0" stroke="#a98467" stroke-width="10"/>' for i in range(4)) + "".join(f'<line x1="80" y1="{160+j*220}" x2="1040" y2="{160+j*220}" stroke="#a98467" stroke-width="6"/>' for j in range(1, 5))
    t = '<rect x="140" y="1300" width="800" height="40" rx="10" fill="#6b4226"/><rect x="180" y="1340" width="30" height="580" fill="#4a2c17"/><rect x="870" y="1340" width="30" height="580" fill="#4a2c17"/>'
    bs = bonsai(480, 1300, 1.2)
    twigs = [L(f"tw{i}", f'<path d="M{x} {y} l30 -14" stroke="#6b4226" stroke-width="6"/><ellipse cx="{x+34}" cy="{y-18}" rx="22" ry="12" fill="#52b788"/>', drift=(6, 90), pop=.6 + i * .5)
             for i, (x, y) in enumerate([(250, 820), (700, 880), (330, 700)])]
    F = person(880, 1900, 1.0, pose="stand", expr="calm", shirt="#bc6c25", arm_l=110, arm_r=-10)
    sc = '<g transform="translate(630 1395) rotate(200)"><path d="M0 0 L80 -16 M0 0 L80 16" stroke="#adb5bd" stroke-width="10" stroke-linecap="round"/><circle cx="-16" cy="-12" r="14" fill="none" stroke="#e63946" stroke-width="7"/><circle cx="-16" cy="12" r="14" fill="none" stroke="#e63946" stroke-width="7"/></g>'
    return [L("bg", bg), L("shoji", shoji), L("t", t), L("bs", bs, pivot=(480, 1300), sway=(.8, 4, 0)), *twigs, *person_layers(F, "idle"), L("sc", sc, pivot=(630, 1395), sway=(6, .8, 0))]


# ================================================================== reel D: BG 2.20, never born, never dies
def empty_chair_dinner():
    bg = room("#cbc0d3", "#b8a9c9", "#8e9aaf", 1350)
    lamp = pendant_lamp(330, 0, 520, "#ffe8a3", "ecdl")
    pic = photo(430, 220, 220, 170, '<circle cx="540" cy="300" r="44" fill="#d6ccc2"/><path d="M470 300 Q540 240 610 300" stroke="#f8f9fa" stroke-width="16" fill="none"/><rect x="430" y="350" width="220" height="40" fill="#9a8c98"/>')
    garl = '<path d="M420 210 Q540 260 660 210" stroke="#ff9f1c" stroke-width="12" stroke-dasharray="4 10" stroke-linecap="round" fill="none"/>'
    ch = chair_back(800, 880, "#6d597a", 450)
    shawl = '<path d="M730 900 Q800 870 870 900 L860 1120 Q800 1080 740 1120 Z" fill="#e5989b"/><path d="M740 1110 l0 30 M770 1100 l0 30 M800 1090 l0 30 M830 1100 l0 30 M860 1110 l0 30" stroke="#e5989b" stroke-width="5"/>'
    a = person(250, 1600, .9, pose="sit", expr="sad", shirt="#4a4e69", arm_l=-60, arm_r=-60)
    b = person(520, 1600, .7, pose="sit", expr="sad", shirt="#9a8c98", sex="f", arm_l=-60, arm_r=-60, head_scale=1.2)
    t = table(1330, "#7f5539", "#5e3c21")
    plates = plate(220, 1320, 70, "#fff") + plate(470, 1320, 60, "#fff") + plate(790, 1320, 70, "#dee2e6")
    halo = glow(800, 1000, 240, "#fff8e1", .25, "ecdh")
    return [L("bg", bg), L("pic", pic), L("garl", garl), L("lamp", lamp, pivot=(330, 0), sway=(1, 4, 0)), L("halo", halo, pivot=(800, 1000), pulse=(.05, 4, 0)), L("ch", ch), L("shawl", shawl),
            *person_layers(a, "idle", "a"), *person_layers(b, "idle", "b", .7), L("t", t), L("plates", plates), PROC("dust", type="dust", n=20, color=(255, 240, 220), region=(100, 400, 1000, 1300))]


def voice_note_night():
    bg = room("#1d2d44", "#0d1321", "#3e5c76", 1500)
    win = window(140, 220, 420, 520, "#0b132b", "#3e5c76", '<circle cx="440" cy="340" r="50" fill="#fff8e1"/>' + star_dots([(220, 300, 3), (300, 500, 2), (480, 600, 2)]))
    moonbeam = '<path d="M140 740 L560 740 L900 1500 L300 1500 Z" fill="#f0ebd8" opacity=".08"/>'
    b = bed(60, 1520, 960, "#3e5c76", "#748cab")
    F = person(640, 1560, 1.0, pose="sit", expr="sad", shirt="#748cab", sex="f", arm_l=-70, arm_r=-62, head_tilt=12)
    ph = phone(765, 1215, 70, 120, "#f0ebd8", 10)
    card = '<rect x="250" y="820" width="600" height="160" rx="80" fill="#f0ebd8"/><circle cx="340" cy="900" r="50" fill="#3e5c76"/><path d="M325 875 L365 900 L325 925 Z" fill="#f0ebd8"/>'
    wf = waveform(420, 900, 18, "#3e5c76", 11)
    nm = text(550, 790, "Dad · 0:42", 36, "#f0ebd8", 800)
    return [L("bg", bg), L("win", win), L("moonbeam", moonbeam, alpha=(.5, 4)), L("b", b), *person_layers(F, "idle"), L("ph", ph),
            L("card", card, pop=.3), L("wf", wf, pivot=(620, 900), pulse=(.12, .5, 0), pop=.5), L("nm", nm, pop=.6)]


def parents_porch_hourglass():
    sky = bg_rect("pph", [(0, "#ffb4a2"), (.6, "#e5989b"), (1, "#b5838d")])
    sun = sun_disc(860, 900, 120, "#fff1e6", "#ffcdb2", "pphs")
    porch = '<rect y="1260" width="1080" height="660" fill="#9c6644"/><rect y="1250" width="1080" height="20" fill="#7f5539"/>' + "".join(f'<rect x="{x}" y="1260" width="10" height="660" fill="#7f5539" opacity=".3"/>' for x in range(0, 1080, 90))
    roof = '<rect y="0" width="1080" height="120" fill="#6b4226"/><rect x="40" y="120" width="40" height="1140" fill="#7f5539"/>'
    sw = swing_seat(560, 1480, 460)
    dad = person(530, 1560, .85, pose="sit", expr="happy", shirt="#a3b18a", hair="#d9d9d9", arm_l=-40, arm_r=-40)
    mom = person(760, 1560, .85, pose="sit", expr="happy", shirt="#e07a5f", sex="f", hair="#cfcfcf", arm_l=-40, arm_r=-40)
    door = '<rect x="80" y="700" width="200" height="560" fill="#3d2817"/><rect x="100" y="720" width="160" height="540" fill="#ffd166" opacity=".7"/>'
    me = person(180, 1500, .8, pose="stand", expr="worried", shirt="#457b9d", arm_l=10, arm_r=-10)
    hg = hourglass(860, 560, .8)
    return [L("sky", sky), L("sun", sun, pivot=(860, 900), pulse=(.03, 4, 0)), L("porch", porch), L("roof", roof), L("door", door), *person_layers(me, "idle", "m"),
            L("sw", sw, pivot=(560, 960), sway=(1.5, 3, 0)), *person_layers(dad, "happy", "d"), *person_layers(mom, "happy", "w", .6),
            L("hg", hg, pivot=(860, 560), bob=(8, 3, 0), alpha=(.6, 4)), PROC("sparks", type="sparks", n=14, color=(255, 220, 160), region=(790, 520, 930, 760))]


def chariot_dusk_grief():
    sky = bg_rect("cdg", [(0, "#2b2d42"), (.5, "#6d2e46"), (.85, "#d66853"), (1, "#f4a259")])
    sun = '<circle cx="540" cy="1180" r="180" fill="#f4a259" opacity=".8"/>'
    armies = ("".join(f'<rect x="{x}" y="{1120-(h:=random.Random(x).randint(60, 130))}" width="6" height="{h}" fill="#3d1f2b"/>' for x in range(0, 1080, 34))
              + '<path d="M-20 1120 L1100 1120 L1100 1200 L-20 1200 Z" fill="#3d1f2b"/>')
    ground = '<rect y="1190" width="1080" height="730" fill="#5e3023"/>'
    ch = chariot(540, 1640, 1.0, silhouette="#1b0f14")
    bowd = '<path d="M760 1700 Q900 1640 1000 1720" stroke="#7a4a1d" stroke-width="12" fill="none" stroke-linecap="round"/>'
    crows = bird(260, 500, 1.2, "#1b0f14") + bird(340, 540, 1.0, "#1b0f14") + bird(780, 420, 1.0, "#1b0f14")
    return [L("sky", sky), L("sun", sun, pivot=(540, 1180), pulse=(.03, 4, 0)), L("crows", crows, drift=(12, -1)), L("armies", armies), L("ground", ground),
            L("ch", ch), L("bowd", bowd), PROC("dust", type="dust", n=40, color=(255, 190, 150), region=(0, 1000, 1080, 1800))]


def krishna_eternal_river():
    sky = bg_rect("ker", [(0, "#03071e"), (.55, "#1b263b"), (.56, "#0d1b2a"), (1, "#1b263b")])
    stars = stars_field(80, 91, (0, 0, 1080, 1000))
    orb = glow(560, 520, 260, "#fff3c4", .7, "kero") + '<circle cx="560" cy="520" r="40" fill="#fffbe6"/>'
    far = '<path d="M-50 1060 Q540 1000 1130 1060 L1130 1080 L-50 1080 Z" fill="#14213d"/>'
    lamps = [L(f"lp{i}", diya(x, y, .8) + flame(x, y - 2, .9) + glow(x, y - 20, 50, "#ffd166", .5, f"kerl{i}"), drift=(14, 0), bob=(4, 2, i * .4))
             for i, (x, y) in enumerate([(160, 1200), (420, 1290), (760, 1230), (940, 1340)])]
    bank = '<path d="M-50 1920 L-50 1520 Q540 1460 1130 1520 L1130 1920 Z" fill="#283618"/>'
    K = krishna(380, 1780, 1.0, pose="bless")
    A = arjuna(700, 1800, .8, flip=True)
    return [L("sky", sky), L("stars", stars), PROC("tw", type="twinkle", n=50, color=(255, 255, 230), region=(0, 0, 1080, 1000)),
            L("orb", orb, pivot=(560, 520), pulse=(.08, 3, 0), drift=(0, -8)), L("far", far), L("wv", waves(1150, "#415a77", 10, 9), bobx=(30, 4, 0), alpha=(.4, 3)),
            *lamps, L("bank", bank), *a_layers(A), *k_layers(K, (380, 1780)), PROC("sparks", type="sparks", n=26, color=(255, 240, 200), region=(150, 600, 800, 1600))]


def stars_over_rooftop():
    sky = bg_rect("sor", [(0, "#000814"), (.7, "#001d3d"), (1, "#003566")])
    stars = stars_field(100, 101, (0, 0, 1080, 1200))
    big = glow(780, 380, 180, "#fff8e1", .6, "sorb") + '<circle cx="780" cy="380" r="14" fill="#fff"/>'
    city = city_skyline(1600, "#001d3d", 61)
    roof = '<rect y="1500" width="1080" height="420" fill="#2b2d42"/><rect y="1490" width="1080" height="20" fill="#4a4e69"/><rect x="820" y="1300" width="160" height="200" fill="#4a4e69"/>'
    F = person(440, 1720, 1.0, pose="sit", expr="calm", shirt="#ffc300", arm_l=-30, arm_r=-30, head_tilt=-18)
    return [L("sky", sky), L("stars", stars), PROC("tw", type="twinkle", n=70, color=(255, 255, 240), region=(0, 0, 1080, 1200)),
            L("big", big, pivot=(780, 380), pulse=(.12, 2.4, 0)), L("city", city), L("roof", roof), *person_layers(F, "idle")]


def grandma_recipe_kitchen():
    bg = room("#fff3b0", "#ffe8a3", "#bc6c25", 1330)
    tiles = "".join(f'<rect x="{x}" y="{y}" width="58" height="58" fill="none" stroke="#e9c46a" stroke-width="3"/>' for x in range(40, 1040, 60) for y in range(860, 1330, 60))
    pic = photo(160, 240, 220, 180, '<circle cx="270" cy="320" r="46" fill="#c68a5e"/><path d="M220 300 Q270 240 320 300" stroke="#e0e0e0" stroke-width="20" fill="none"/><path d="M250 340 Q270 356 290 340" stroke="#212529" stroke-width="4" fill="none"/>')
    garl = '<path d="M150 230 Q270 280 390 230" stroke="#ff9f1c" stroke-width="12" stroke-dasharray="4 10" stroke-linecap="round" fill="none"/>'
    counter = '<rect x="0" y="1330" width="1080" height="40" fill="#6b4226"/><rect x="0" y="1370" width="1080" height="550" fill="#9c6644"/>'
    pot = '<g transform="translate(640 1330)"><path d="M-140 -110 L-120 0 L120 0 L140 -110 Z" fill="#6c757d"/><ellipse cx="0" cy="-110" rx="140" ry="22" fill="#495057"/><ellipse cx="0" cy="-112" rx="120" ry="14" fill="#e9c46a"/></g>'
    steam = [L(f"st{i}", f'<path d="M{600+i*40} 1190 q16 -30 0 -60 q-16 -30 0 -60" stroke="#fff" stroke-width="7" fill="none" opacity=".8"/>', drift=(0, -50), alpha=(.3, 1.1 + i * .3)) for i in range(3)]
    card = recipe_card(830, 700, 6, "Ammamma's dal")
    me = person(400, 1590, 1.0, pose="stand", expr="happy", shirt="#e76f51", sex="f", arm_l=-40, arm_r=-80)
    kid = person(170, 1470, .62, pose="stand", expr="happy", shirt="#4cc9f0", arm_l=10, arm_r=-140, head_scale=1.25)
    return [L("bg", bg), L("tiles", tiles), L("pic", pic), L("garl", garl), L("card", card, pivot=(830, 600), sway=(2, 3, 0)), *person_layers(me, "happy", "p"),
            *person_layers(kid, "happy", "k", .5), L("counter", counter), L("pot", pot), *steam]


def evening_walk_parent():
    sky = bg_rect("ewp", [(0, "#ffb703"), (.5, "#fb8500"), (1, "#e76f51")])
    sun = sun_disc(780, 900, 160, "#fff1c1", "#ffd166", "ewps")
    trees = tree(120, 1380, 520, "#bc6c25") + tree(980, 1400, 460, "#dda15e")
    path = '<rect y="1380" width="1080" height="540" fill="#606c38"/><path d="M380 1920 Q520 1600 560 1380 L640 1380 Q700 1600 900 1920 Z" fill="#dda15e"/>'
    bench = '<rect x="760" y="1500" width="240" height="20" rx="6" fill="#7f5539"/><rect x="760" y="1450" width="240" height="16" rx="6" fill="#7f5539"/><rect x="780" y="1520" width="12" height="60" fill="#3d2817"/><rect x="970" y="1520" width="12" height="60" fill="#3d2817"/>'
    dad = person(470, 1800, .95, pose="walk", expr="happy", shirt="#606c38", hair="#d9d9d9", arm_l=10, arm_r=-20)
    me = person(640, 1820, .95, pose="walk", expr="happy", shirt="#283618", sex="f", arm_l=20, arm_r=-10)
    leaves = [L(f"lf{i}", f'<ellipse cx="{x}" cy="{y}" rx="16" ry="9" fill="{c}" transform="rotate(30 {x} {y})"/>', drift=(20, 80), pivot=(x, y), sway=(30, 1.4, i)) for i, (x, y, c) in
              enumerate([(200, 700, "#bc6c25"), (900, 760, "#dda15e"), (320, 900, "#e76f51"), (1000, 600, "#bc6c25"), (600, 640, "#dda15e")])]
    return [L("sky", sky), L("sun", sun, pivot=(780, 900), pulse=(.03, 4, 0)), L("birds", bird(300, 400) + bird(370, 440, .8), drift=(16, -2)),
            L("trees", trees, pivot=(540, 1380), sway=(.6, 4, 0)), L("path", path), L("bench", bench), *person_layers(me, "walk", "m", .3), *person_layers(dad, "walk", "d"), *leaves]


NEW = {
    "shloka_sapphire": {"vb": FULL, "layers": panel("#1f3c88", "#0a1433", "#a8d8ff"), "cam": PANEL_CAM},
    "takeaway_sapphire": {"vb": FULL, "layers": panel("#1a3275", "#08102b", "#d6ecff"), "cam": PANEL_CAM},
    "shloka_terracotta": {"vb": FULL, "layers": panel("#a0452a", "#2e0f06", "#ffd3b0"), "cam": PANEL_CAM},
    "takeaway_terracotta": {"vb": FULL, "layers": panel("#8f3c24", "#260c05", "#ffe6d2"), "cam": PANEL_CAM},
    "shloka_amethyst": {"vb": FULL, "layers": panel("#5b2a86", "#1a0b2e", "#e0c3fc"), "cam": PANEL_CAM},
    "takeaway_amethyst": {"vb": FULL, "layers": panel("#4f2475", "#150826", "#f0e0ff"), "cam": PANEL_CAM},
    "shloka_twilight": {"vb": FULL, "layers": panel("#3d3a6b", "#0f0d24", "#ffe3a3"), "cam": PANEL_CAM},
    "takeaway_twilight": {"vb": FULL, "layers": panel("#35325e", "#0c0a1e", "#fff0c9"), "cam": PANEL_CAM},
}
_SCENES = [("ping_family_dinner", (1.03, 1.10), ((0, 20), (0, -10))), ("reel_rabbit_hole", (1.04, 1.12), ((0, -10), (0, 10))),
           ("neon_pull_street", (1.03, 1.10), ((-20, 0), (20, 0))), ("ghat_tortoise_dawn", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_sthita_dusk", (1.03, 1.10), ((0, 10), (0, -20))), ("phone_basket_dinner", (1.04, 1.10), ((0, 20), (0, -20))),
           ("alerts_off_switches", (1.03, 1.08), ((0, 0), (0, -20))), ("sketch_window_sky", (1.04, 1.12), ((0, 20), (0, -10))),
           ("kitchen_calc_worry", (1.03, 1.10), ((0, -10), (0, 10))), ("app_refresh_loop", (1.04, 1.12), ((0, 0), (0, -20))),
           ("calendar_pages_wind", (1.03, 1.10), ((0, 10), (0, -10))), ("temple_bell_rain", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_star_canopy", (1.03, 1.10), ((0, 10), (0, -20))), ("plan_save_jar", (1.04, 1.10), ((0, 20), (0, -20))),
           ("hand_over_lamp_night", (1.03, 1.08), ((0, 0), (0, -20))), ("morning_window_trust", (1.04, 1.12), ((0, 20), (0, -10))),
           ("goal_wall_scatter", (1.03, 1.10), ((0, -10), (0, 10))), ("half_done_garage", (1.04, 1.12), ((0, 0), (0, -20))),
           ("tug_of_ropes", (1.03, 1.10), ((0, 10), (0, -10))), ("archery_range_dawn", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_single_star", (1.03, 1.10), ((0, 10), (0, -20))), ("lens_sun_spark", (1.04, 1.10), ((20, 0), (-20, 0))),
           ("dawn_desk_hour", (1.03, 1.10), ((0, 10), (0, -10))), ("bonsai_trim", (1.03, 1.08), ((0, 0), (0, -20))),
           ("empty_chair_dinner", (1.04, 1.12), ((0, 20), (0, -10))), ("voice_note_night", (1.03, 1.10), ((0, -10), (0, 10))),
           ("parents_porch_hourglass", (1.03, 1.10), ((-20, 0), (20, 0))), ("chariot_dusk_grief", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_eternal_river", (1.03, 1.10), ((0, 10), (0, -20))), ("stars_over_rooftop", (1.04, 1.12), ((0, 20), (0, -10))),
           ("grandma_recipe_kitchen", (1.03, 1.10), ((0, 10), (0, -10))), ("evening_walk_parent", (1.04, 1.10), ((0, 20), (0, -20)))]
for _n, _z, _p in _SCENES:
    assert _n not in V13, f"scene name {_n} already used"
    NEW[_n] = {"vb": FULL, "layers": globals()[_n](), "cam": cam(_z, _p)}
import os as _os
SHOTS = {**V13, **NEW} if _os.environ.get("ART_ALL") else dict(NEW)
ALL = {**V13, **NEW}
