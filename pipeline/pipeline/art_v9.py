"""v9 scene library: everything in art_v8 plus 32 new scenes (6 everyday + 1 sacred + 1 Krishna per reel) and 4 new
panel colour themes (olive, mulberry, copper, petrol), for BG 6.26 (bring the wandering mind back), 6.6 (be your own
friend), 12.15 (don't disturb, don't be disturbed) and 5.22 (pleasures that begin and end)."""
import math
from kit import person, krishna, arjuna, shade
from art_flat import W, H, lin
from art_layers import L, PROC
from art_v4 import FULL, bg_rect, person_layers, hand_pos, glow, text, room, panel, chair
from art_v6 import phone, bubble, sticky, heart, tick, flame, tree, sun_disc, diya
from art_v7 import k_layers, a_layers, cloud, bird, mug, plant, bed, desk, laptop, cam, PANEL_CAM
from art_v8 import ALL as V8, window, table, clock_face, star_dots, lotus, big_phone_hand


# ================================================================== helpers
def monitor(x, y, w, h, screen="#f8f9fa", inner=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#1b1b22"/><rect x="{x+18}" y="{y+18}" width="{w-36}" height="{h-36}" rx="8" fill="{screen}"/>'
            + inner + f'<rect x="{x+w/2-30}" y="{y+h}" width="60" height="90" fill="#2b2d42"/><rect x="{x+w/2-130}" y="{y+h+84}" width="260" height="18" rx="8" fill="#2b2d42"/>')


def cushion(x, y, col="#e76f51"):
    return f'<ellipse cx="{x}" cy="{y}" rx="230" ry="46" fill="{shade(col, .8)}"/><ellipse cx="{x}" cy="{y-14}" rx="210" ry="36" fill="{col}"/>'


def book_open(x, y, s=1.0, cover="#e63946"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -70 L0 -50 L110 -70 L110 50 L0 70 L-110 50 Z" fill="{cover}"/>'
            '<path d="M-100 -60 L0 -42 L0 62 L-100 42 Z" fill="#fff"/><path d="M100 -60 L0 -42 L0 62 L100 42 Z" fill="#fdfdfd"/>'
            + "".join(f'<line x1="-86" y1="{-36+i*16}" x2="-14" y2="{-24+i*16}" stroke="#ced4da" stroke-width="4"/><line x1="14" y1="{-24+i*16}" x2="86" y2="{-36+i*16}" stroke="#ced4da" stroke-width="4"/>' for i in range(5))
            + '</g>')


def leaf_boat(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 Q0 40 70 0 Q0 18 -70 0 Z" fill="#2d6a4f"/>'
            '<path d="M-56 2 Q0 30 56 2" stroke="#52b788" stroke-width="3" fill="none"/>'
            '<path d="M-24 -6 Q0 14 24 -6 L18 -18 L-18 -18 Z" fill="#b5651d"/>'
            '<path d="M0 -70 Q16 -44 10 -24 Q0 -16 -10 -24 Q-16 -44 0 -70 Z" fill="#f77f00"/><ellipse cx="0" cy="-30" rx="5" ry="10" fill="#ffd166"/></g>')


def parcel(x, y, w, h, col="#c8a27a", tape="#a47148", label=None):
    out = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}"/><rect x="{x}" y="{y}" width="{w}" height="{h*.16:.0f}" fill="{shade(col, .88)}"/>'
           f'<rect x="{x+w/2-10}" y="{y}" width="20" height="{h}" fill="{tape}" opacity=".7"/>')
    if label:
        out += f'<rect x="{x+w*.12:.0f}" y="{y+h*.45:.0f}" width="{w*.34:.0f}" height="{h*.24:.0f}" fill="#fff"/>'
    return out


def noise(x, y, s, col, size=60):
    return text(x, y, s, size, col, 900)


# ================================================================== reel A: BG 6.26, bring the mind back
def tabs_overload():
    bg = room("#1f2a44", "#263354", "#3a4a6b", 1320) + window(720, 160, 300, 380, "#0b1324", "#3a4a6b", star_dots([(780, 230, 3), (960, 280, 2), (850, 460, 3)]))
    mon = monitor(120, 380, 840, 560, "#f1f3f5",
                  '<rect x="138" y="398" width="804" height="54" fill="#dee2e6"/>'
                  + text(540, 640, "Quarterly report", 44, "#adb5bd", 800) + '<rect x="300" y="680" width="480" height="14" rx="7" fill="#e9ecef"/><rect x="300" y="720" width="380" height="14" rx="7" fill="#e9ecef"/>')
    cols = ["#ff6b6b", "#4dabf7", "#69db7c", "#ffd43b", "#b197fc", "#ffa94d", "#63e6be", "#f783ac"]
    tabs = []
    for i in range(20):
        x = 146 + (i % 20) * 39.5
        tabs.append(L(f"tab{i}", f'<rect x="{x:.0f}" y="406" width="36" height="40" rx="6" fill="#fff" stroke="#ced4da" stroke-width="2"/><circle cx="{x+18:.0f}" cy="426" r="9" fill="{cols[i%8]}"/>',
                      pivot=(x + 18, 426), pop=.15 + i * .16))
    badge = '<rect x="700" y="240" width="250" height="100" rx="50" fill="#ff6b6b"/>' + text(825, 306, "20 tabs", 46, "#fff", 900)
    d = desk(1320, "#2b2d42", "#4a4e69")
    F = person(400, 1560, 1.0, pose="sit", expr="worried", shirt="#4dabf7", arm_r=-55, arm_l=-35)
    m = mug(900, 1320, "#ffa94d")
    clockt = '<rect x="90" y="180" width="230" height="84" rx="14" fill="#0b0f19"/>' + text(205, 240, "9:10", 50, "#69db7c", 700, "middle", "Courier New, monospace")
    return [L("bg", bg), L("clockt", clockt), L("mon", mon), *tabs, L("badge", badge, pivot=(825, 290), pop=3.4, pulse=(.05, .9, 0)),
            *person_layers(F, "nervous"), L("d", d), L("mug", m)]


def phone_forget():
    bg = room("#fff4e6", "#ffe8cc", "#d9a066", 1450)
    cab = ('<rect x="80" y="200" width="920" height="300" rx="10" fill="#e9c46a"/>' + "".join(f'<rect x="{100+i*226}" y="220" width="206" height="260" rx="8" fill="#f4d58d"/><circle cx="{280+i*226}" cy="350" r="8" fill="#8a5a00"/>' for i in range(4))
           + '<rect x="0" y="1000" width="1080" height="40" fill="#bc6c25"/><rect x="0" y="1040" width="1080" height="410" fill="#dda15e"/>')
    kettle = '<path d="M760 1000 L780 900 L900 900 L920 1000 Z" fill="#6c757d"/><path d="M900 920 q40 10 30 60" stroke="#6c757d" stroke-width="10" fill="none"/><rect x="820" y="880" width="40" height="22" rx="6" fill="#343a40"/>'
    F = person(420, 1760, 1.12, pose="stand", expr="surprised", shirt="#e76f51", sex="f", arm_r=-70, arm_l=10)
    hx, hy = hand_pos(F, "arm_r", -70)
    ph = phone(hx + 6, hy - 40, 60, 110, "#bde0fe")
    hcx, hcy = F.piv["head_c"]
    icons = ""
    for i, c in enumerate(["#ff006e", "#3a86ff", "#ffbe0b", "#8338ec", "#06d6a0", "#fb5607"]):
        a = math.radians(i * 60)
        x, y = hcx + 220 * math.cos(a), hcy - 40 + 120 * math.sin(a)
        icons += f'<rect x="{x-34:.0f}" y="{y-34:.0f}" width="68" height="68" rx="18" fill="{c}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="14" fill="#fff" opacity=".85"/>'
    q = bubble(760, 640, 380, 130, ["wait… why did I", "open this?"], "#e76f51", "#e76f51", 36)
    return [L("bg", bg), L("cab", cab), L("kettle", kettle), *person_layers(F, "nervous"), L("ph", ph, pivot=F.piv["arm_r"], sway=(3, 2.8, 1.4)),
            L("icons", icons, pivot=(hcx, hcy - 40), rotate=22), L("q", q, pivot=(760, 640), pop=1.2, bob=(5, 2, 0))]


def page_daydream():
    bg = room("#e3f2fd", "#cfe8fc", "#90a4ae", 1450)
    shelf = "".join(f'<rect x="{620+i*48}" y="{300+(i%3)*12}" width="40" height="{120-(i%3)*12}" rx="4" fill="{c}"/>' for i, c in enumerate(["#e63946", "#457b9d", "#2a9d8f", "#e9c46a", "#6d597a", "#f4a261", "#264653", "#ef476f"])) + '<rect x="600" y="420" width="420" height="16" fill="#78909c"/>'
    arm = ('<rect x="120" y="1180" width="700" height="300" rx="80" fill="#5c677d"/><rect x="80" y="1300" width="160" height="300" rx="60" fill="#4a5568"/><rect x="700" y="1300" width="160" height="300" rx="60" fill="#4a5568"/>'
           '<rect x="160" y="1420" width="660" height="180" rx="40" fill="#6b7a99"/>')
    F = person(620, 1600, 1.05, pose="sit", expr="calm", shirt="#ffb703", arm_r=-80, arm_l=-60)
    hx, hy = hand_pos(F, "arm_r", -80)
    bk = book_open(hx - 30, hy - 20, .85, "#2a9d8f")
    pg = sticky(880, 900, "page 12 · again", "#ffd166", 6, 1.2)
    th = ('<g opacity=".95">' + cloud(360, 560, 1.5, "#fff", .95) + '<circle cx="470" cy="760" r="26" fill="#fff"/><circle cx="500" cy="820" r="16" fill="#fff"/></g>')
    beach = ('<rect x="230" y="500" width="120" height="60" rx="10" fill="#90e0ef"/><circle cx="330" cy="510" r="16" fill="#ffd166"/><rect x="230" y="545" width="120" height="15" fill="#f4d58d"/>')
    pizza = '<path d="M420 470 L520 500 L440 580 Z" fill="#f4a261"/><circle cx="455" cy="510" r="9" fill="#e63946"/><circle cx="470" cy="545" r="8" fill="#e63946"/>'
    msg = '<rect x="250" y="590" width="80" height="40" rx="14" fill="#3a86ff"/>' + text(290, 618, "…", 30, "#fff", 900)
    return [L("bg", bg), L("shelf", shelf), L("arm", arm), *person_layers(F, "idle", extra={"head": {"pivot": F.piv["neck"], "sway": (4, 5, 0)}}),
            L("bk", bk, pivot=F.piv["arm_r"], sway=(1.5, 4, 0)), L("th", th, pivot=(380, 560), pop=.6, bob=(6, 3, 0)),
            L("beach", beach, pivot=(290, 530), pop=1.2, bob=(6, 3, 0)), L("pizza", pizza, pivot=(460, 520), pop=1.8, bob=(6, 3, .3)), L("msg", msg, pivot=(290, 610), pop=2.4, bob=(6, 3, .6)),
            L("pg", pg, pivot=(880, 900), sway=(2, 3, 0))]


def windless_lamp():
    sky = bg_rect("wl", [(0, "#0b132b"), (.7, "#1c2541"), (1, "#3a506b")])
    trees = "".join(tree(x, 1300, h, c, "#1b1b1b") for x, h, c in [(60, 520, "#14213d"), (200, 420, "#1b263b"), (900, 480, "#14213d"), (1040, 560, "#1b263b")])
    rock = ('<path d="M180 1920 L180 760 Q180 520 540 480 Q900 520 900 760 L900 1920 Z" fill="#5c5470"/>'
            '<path d="M200 1920 L200 780 Q210 560 540 520 Q870 560 880 780 L880 1920 Z" fill="#6d6587"/>'
            + "".join(f'<path d="M{x} {y} l{dx} 30" stroke="#4b4463" stroke-width="5"/>' for x, y, dx in [(260, 900, 30), (820, 1000, -40), (300, 1500, 40), (780, 1600, -30)]))
    niche = '<path d="M360 1500 L360 1000 Q360 820 540 800 Q720 820 720 1000 L720 1500 Z" fill="#2a2438"/><rect x="340" y="1500" width="400" height="40" rx="10" fill="#8a7fa8"/>'
    gl = glow(540, 1300, 300, "#ffd166", .55, "wlg")
    lamp = diya(540, 1490, 2.4) if True else ""
    still = flame(540, 1440, 4.2)
    lbl = '<rect x="330" y="300" width="420" height="90" rx="45" fill="#fff" fill-opacity=".12" stroke="#ffd166" stroke-width="3"/>' + text(540, 360, "a lamp where no wind blows", 30, "#ffe8a3", 700)
    return [L("sky", sky), PROC("stars", type="twinkle", n=30, color=(255, 255, 255), region=(0, 0, 1080, 500)),
            L("trees", trees, pivot=(540, 1300), sway=(3, 1.6, 0)), PROC("leaves", type="dust", n=30, color=(120, 160, 120), region=(0, 300, 1080, 1300)),
            L("rock", rock), L("niche", niche), L("gl", gl, pivot=(540, 1300), pulse=(.02, 4, 0)), L("lamp", lamp), L("still", still, pivot=(540, 1440), pulse=(.015, 3, 0)),
            L("lbl", lbl, pivot=(540, 345), pop=1.0)]


def krishna_still_lake():
    sky = bg_rect("ksl9", [(0, "#ffcdb2"), (.45, "#ffb4a2"), (.62, "#e5989b")])
    sun = sun_disc(780, 900, 110, "#fff4e0", "#ffe0c2", "ksls")
    hills = '<path d="M-50 1060 Q200 900 420 1000 Q640 880 860 980 Q980 920 1130 1000 L1130 1080 L-50 1080 Z" fill="#b5838d"/>'
    lake = f'<defs>{lin("kslw", [(0, "#e5989b"), (1, "#6d6875")])}</defs><rect y="1070" width="1080" height="850" fill="url(#kslw)"/>'
    refl = '<ellipse cx="780" cy="1180" rx="110" ry="22" fill="#fff4e0" opacity=".55"/><ellipse cx="780" cy="1240" rx="70" ry="10" fill="#fff4e0" opacity=".4"/>'
    bank = '<path d="M-50 1500 Q300 1440 700 1480 Q900 1500 1130 1470 L1130 1920 L-50 1920 Z" fill="#6a994e"/><path d="M-50 1620 Q540 1570 1130 1620 L1130 1920 L-50 1920 Z" fill="#588157"/>'
    reeds = "".join(f'<path d="M{x} 1520 q{6*(1 if i%2 else -1)} -80 {12*(1 if i%2 else -1)} -150" stroke="#2d6a4f" stroke-width="7" fill="none"/>' for i, x in enumerate(range(940, 1080, 22)))
    K = krishna(360, 1720, 1.0, pose="bless")
    A = arjuna(760, 1740, .82, flip=True)
    tag = '<rect x="320" y="340" width="440" height="96" rx="48" fill="#fff" fill-opacity=".88"/>' + text(540, 404, "again, and again", 44, "#6d6875", 900)
    return [L("sky", sky), L("sun", sun, pivot=(780, 900), pulse=(.03, 4, 0)), L("hills", hills), L("lake", lake), L("refl", refl, bobx=(8, 4, 0), alpha=(.6, 3)),
            PROC("ripples", type="ripples", center=(540, 1300)), L("bank", bank), L("reeds", reeds, pivot=(1000, 1520), sway=(2, 3, 0)),
            *a_layers(A), *k_layers(K, (360, 1720)), L("tag", tag, pivot=(540, 390), pop=1.6), PROC("dust", type="dust", n=20, color=(255, 240, 220), region=(0, 600, 1080, 1500))]


def timer_focus():
    bg = room("#f1faee", "#e3f1e6", "#a8dadc", 1300) + window(80, 200, 320, 400, "#caf0f8", "#fff", sun_disc(250, 320, 50, "#fff3b0", "#fff3c4", "tfw"))
    d = desk(1300, "#457b9d", "#a8dadc")
    tomato = ('<circle cx="790" cy="640" r="190" fill="#e63946"/><circle cx="740" cy="580" r="50" fill="#ff6b6b" opacity=".6"/>'
              '<path d="M790 450 l-40 -40 l40 14 l40 -14 Z" fill="#2d6a4f"/><rect x="780" y="420" width="20" height="40" rx="6" fill="#2d6a4f"/>'
              + "".join(f'<line x1="{790+150*math.cos(math.radians(a)):.0f}" y1="{640+150*math.sin(math.radians(a)):.0f}" x2="{790+170*math.cos(math.radians(a)):.0f}" y2="{640+170*math.sin(math.radians(a)):.0f}" stroke="#fff" stroke-width="6"/>' for a in range(0, 360, 30)))
    hand = '<rect x="784" y="500" width="12" height="150" rx="6" fill="#fff"/>'
    label = text(790, 900, "25:00", 70, "#e63946", 900, "middle", "Courier New, monospace")
    F = person(560, 1540, 1.0, pose="sit", expr="focused", shirt="#2a9d8f", sex="f", style="bun", arm_r=-60, arm_l=-30)
    paper = '<rect x="300" y="1270" width="300" height="30" rx="4" fill="#fff"/><rect x="320" y="1280" width="200" height="8" rx="4" fill="#adb5bd"/>'
    ph = '<rect x="860" y="1278" width="150" height="24" rx="10" fill="#1b1b22"/>' + text(935, 1250, "face down", 26, "#457b9d", 700)
    one = sticky(250, 760, "ONE task", "#ffd166", -5, 1.3)
    return [L("bg", bg), L("tomato", tomato, pivot=(790, 640), pulse=(.015, 2, 0)), L("hand", hand, pivot=(790, 640), rotate=-18), L("label", label),
            L("one", one, pivot=(250, 760), pop=.8), *person_layers(F, "typing"), L("d", d), L("paper", paper), L("ph", ph)]


def single_tab():
    bg = bg_rect("st9", [(0, "#e7f5ff"), (1, "#d0ebff")])
    win = ('<rect x="110" y="380" width="860" height="900" rx="26" fill="#fff" stroke="#adb5bd" stroke-width="6"/><rect x="110" y="380" width="860" height="90" rx="26" fill="#e9ecef"/>'
           '<rect x="140" y="400" width="300" height="70" rx="16" fill="#fff"/><circle cx="180" cy="435" r="14" fill="#4dabf7"/>' + text(206, 446, "Report", 30, "#212529", 800, "start")
           + text(540, 640, "Quarterly report", 50, "#212529", 900) + "".join(f'<rect x="210" y="{720+i*60}" width="{660-(i*83)%220}" height="18" rx="9" fill="#dee2e6"/>' for i in range(8)))
    fly = []
    cols = ["#ff6b6b", "#ffd43b", "#69db7c", "#b197fc", "#ffa94d", "#f783ac"]
    for i, (x, y, dx, dy) in enumerate([(520, 420, 60, -60), (640, 420, 80, -40), (760, 420, 90, -70), (860, 420, 50, -90), (580, 330, -40, -80), (820, 320, 70, -30)]):
        fly.append(L(f"ft{i}", f'<rect x="{x}" y="{y}" width="110" height="60" rx="12" fill="#fff" stroke="#ced4da" stroke-width="3"/><circle cx="{x+26}" cy="{y+30}" r="11" fill="{cols[i]}"/>'
                     + f'<path d="M{x+82} {y+22} l16 16 M{x+98} {y+22} l-16 16" stroke="#868e96" stroke-width="4"/>', drift=(dx, dy), alpha=(.0, 3 + i * .4)))
    F = person(860, 1900, 1.0, pose="stand", expr="calm", shirt="#4dabf7", arm_r=-30, arm_l=20, flip=True)
    tag = '<rect x="120" y="1360" width="420" height="96" rx="48" fill="#4dabf7"/>' + text(330, 1424, "just this one", 42, "#fff", 900)
    return [L("bg", bg), *fly, L("win", win), L("tag", tag, pivot=(330, 1408), pop=1.4), *person_layers(F, "idle", prefix="f")]


def return_counter():
    bg = room("#fdf6ec", "#f6e7d3", "#c8a27a", 1500) + window(560, 180, 440, 560, "#ffd6a5", "#fff", sun_disc(780, 520, 90, "#fff4cc", "#ffe3a3", "rcw"))
    beam = '<path d="M560 740 L1000 740 L1000 1920 L300 1920 Z" fill="#fff3c4" opacity=".22"/>'
    pl = plant(150, 1500, 1.4, "#bc6c25", "#52b788")
    cu = cushion(540, 1640, "#e76f51")
    F = person(650, 1640, 1.12, pose="sit", expr="calm", shirt="#f4a261", sex="f", style="bun", arm_r=-20, arm_l=-15)
    thoughts = [L(f"t{i}", bubble(x, y, len(s) * 20 + 60, 84, [s], "#6c757d", "#adb5bd", 32), pivot=(x, y), pop=.3 + i * .9, drift=(dx, -22), alpha=(.0, 3.0))
                for i, (s, x, y, dx) in enumerate([("emails?", 260, 760, -30), ("dinner?", 300, 560, -20), ("that meeting…", 440, 380, 10)])]
    cnt = '<rect x="640" y="900" width="320" height="100" rx="50" fill="#2a9d8f"/>' + text(800, 966, "back ×12", 46, "#fff", 900)
    return [L("bg", bg), L("beam", beam, alpha=(.6, 4)), L("pl", pl, pivot=(150, 1500), sway=(1, 3, 0)), L("cu", cu),
            *person_layers(F, "idle", extra={"torso": {"pivot": F.piv["hip"], "breathe": (.035, 4)}, "head": {"pivot": F.piv["neck"], "sway": (1, 4, 0)}}),
            PROC("breath", type="breath", center=(540, 1000)), *thoughts, L("cnt", cnt, pivot=(800, 950), pop=2.6, pulse=(.04, 1.3, 0))]


# ================================================================== reel B: BG 6.6, be your own friend
def mirror_frame(x, y, w, h, inner, col="#c9a227", cid="mf"):
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w/2}"/></clipPath></defs>'
            f'<rect x="{x-24}" y="{y-24}" width="{w+48}" height="{h+48}" rx="{w/2+24}" fill="{col}"/>'
            f'<g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#dbe9f1"/>{inner}'
            f'<path d="M{x+40} {y+h*.2} L{x+140} {y+40} M{x+40} {y+h*.32} L{x+220} {y+50}" stroke="#fff" stroke-width="16" opacity=".5"/></g>')


def mirror_critic():
    bg = room("#d8e2dc", "#cbd8d1", "#9aa5a0", 1500) + "".join(f'<rect x="0" y="{y}" width="1080" height="4" fill="#bccbc3"/>' for y in range(160, 1500, 120))
    R = person(540, 1500, .95, pose="stand", expr="angry", shirt="#7b2cbf", arm_r=-10, arm_l=10)
    refl = "".join(R.parts[k] for k in ("leg_l", "leg_r", "arm_l", "torso", "head", "arm_r") if k in R.parts)
    mir = mirror_frame(300, 360, 480, 860, refl, "#b08968", "mfc")
    sink = '<rect x="240" y="1300" width="600" height="60" rx="20" fill="#f8f9fa"/><path d="M300 1360 L780 1360 L720 1500 L360 1500 Z" fill="#e9ecef"/><rect x="520" y="1250" width="40" height="60" rx="8" fill="#adb5bd"/>'
    F = person(540, 1960, 1.2, pose="stand", expr="worried", shirt="#7b2cbf", arm_r=-10, arm_l=10)
    back = [l for l in person_layers(F, "nervous", prefix="f") if not l["id"].endswith("head")]
    hc = F.piv["head_c"]
    backhead = f'<circle cx="{hc[0]}" cy="{hc[1]}" r="{48*1.2*1.05:.0f}" fill="#21160f"/>'
    words = [L(f"w{i}", bubble(x, y, len(s) * 20 + 70, 96, [s], "#d00000", "#d00000", 34), pivot=(x, y), pop=.4 + i * .8, bob=(5, 2, i * .5))
             for i, (s, x, y) in enumerate([("not good enough", 230, 300), ("why are you like this?", 760, 460), ("ugh. look at you.", 260, 640)])]
    return [L("bg", bg), L("mir", mir), L("sink", sink), *back, L("backhead", backhead, pivot=F.piv["neck"], sway=(2, 3, 0)), *words]


def score_nine():
    bg = room("#fff1f2", "#ffe4e6", "#c9a9a6", 1300)
    d = desk(1300, "#9d8189", "#d8b4a0")
    paper = ('<g transform="rotate(-4 540 760)"><rect x="250" y="340" width="580" height="820" rx="14" fill="#fff" stroke="#e5e5e5" stroke-width="4"/>'
             + text(380, 440, "Test", 44, "#495057", 800, "start")
             + "".join(f'<rect x="320" y="{520+i*62}" width="{340-(i*41)%120}" height="16" rx="8" fill="#dee2e6"/>' for i in range(10))
             + "".join(tick(720, 530 + i * 62, .5, "#2a9d8f", 8) for i in range(10) if i != 6)
             + '<path d="M705 890 l30 30 M735 890 l-30 30" stroke="#d00000" stroke-width="8" stroke-linecap="round"/></g>')
    score = '<g transform="rotate(-4 540 760)"><circle cx="720" cy="420" r="70" fill="none" stroke="#2a9d8f" stroke-width="8"/>' + text(720, 442, "9/10", 50, "#2a9d8f", 900) + '</g>'
    ring = '<g transform="rotate(-4 540 760)"><circle cx="720" cy="905" r="56" fill="none" stroke="#d00000" stroke-width="10"/></g>'
    spot = glow(735, 880, 220, "#ff4d6d", .35, "s9g")
    F = person(900, 1600, .95, pose="sit", expr="worried", shirt="#9d4edd", sex="f", arm_r=-30, arm_l=-20)
    th = bubble(260, 1100, 300, 100, ["…only 9?"], "#9d4edd", "#9d4edd", 40)
    return [L("bg", bg), L("spot", spot, pivot=(735, 880), pulse=(.12, 1.2, 0)), L("paper", paper), *person_layers(F, "nervous"), L("d", d), L("score", score),
            L("ring", ring, pivot=(720, 905), pop=1.0, pulse=(.06, .9, 0)), L("th", th, pivot=(260, 1100), pop=2.0, bob=(5, 2, 0))]


def cinema_replay():
    bg = bg_rect("cr", [(0, "#0b0b12"), (1, "#16161f")])
    beam = '<path d="M540 1920 L120 300 L960 300 Z" fill="#cfe8ff" opacity=".07"/>'
    scr = ('<rect x="90" y="200" width="900" height="560" rx="10" fill="#cfe8ff"/><rect x="110" y="220" width="860" height="520" fill="#264653"/>'
           + text(540, 330, "NOW REPLAYING", 40, "#ffd166", 900) + text(540, 420, "That awkward thing", 56, "#fff", 900) + text(540, 480, "you said in 2014", 40, "#f1faee", 700)
           + text(540, 680, "+ 37 more mistakes", 32, "#ff8fab", 700))
    reel = ('<g><circle cx="940" cy="880" r="70" fill="#343a40"/>' + "".join(f'<circle cx="{940+38*math.cos(math.radians(a)):.0f}" cy="{880+38*math.sin(math.radians(a)):.0f}" r="16" fill="#16161f"/>' for a in range(0, 360, 60)) + '<circle cx="940" cy="880" r="10" fill="#adb5bd"/></g>')
    seats = ""
    for r, y in enumerate((1200, 1460, 1720)):
        for x in range(-20, 1100, 170):
            seats += f'<rect x="{x}" y="{y}" width="150" height="220" rx="40" fill="{["#6a040f", "#7a0a17", "#8a1220"][r]}"/>'
    F = person(620, 1640, 1.0, pose="sit", expr="worried", shirt="#495057", arm_r=-40, arm_l=-20)
    face_glow = glow(F.piv["head_c"][0], F.piv["head_c"][1], 200, "#cfe8ff", .25, "crg")
    pop = '<path d="M770 1380 L860 1380 L845 1480 L785 1480 Z" fill="#e63946"/><path d="M790 1380 L800 1480 M820 1380 L820 1480 M850 1380 L840 1480" stroke="#fff" stroke-width="8"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#fff8e1"/>' for x, y in [(785, 1370), (810, 1355), (840, 1368), (825, 1340)])
    return [L("bg", bg), L("beam", beam, alpha=(.5, 2.2)), L("scr", scr, alpha=(.85, 1.6)), L("reel", reel, pivot=(940, 880), rotate=60),
            L("seats", seats), L("face_glow", face_glow, alpha=(.5, 1.6)), *person_layers(F, "nervous"), L("pop", pop)]


def temple_steps_dawn():
    sky = bg_rect("tsd", [(0, "#4361ee"), (.4, "#f72585"), (.7, "#ff9e00"), (1, "#ffd6a5")])
    sun = sun_disc(780, 520, 110, "#fff4cc", "#ffd6a5", "tsds")
    hill = '<path d="M-50 1920 L-50 900 Q300 560 560 520 Q820 560 1130 900 L1130 1920 Z" fill="#6a4c93"/><path d="M-50 1920 L-50 1100 Q300 820 560 780 Q820 820 1130 1100 L1130 1920 Z" fill="#7b5ea7"/>'
    steps = ""
    for i in range(16):
        y = 1920 - i * 72
        w = 420 - i * 18
        steps += f'<rect x="{540-w/2:.0f}" y="{y-72}" width="{w}" height="72" fill="{["#e9d8a6", "#d6c08f"][i%2]}"/><rect x="{540-w/2:.0f}" y="{y-72}" width="{w}" height="10" fill="#fff4d6"/>'
    shrine = ('<rect x="470" y="640" width="140" height="130" fill="#f2e8cf"/><path d="M450 640 L540 540 L630 640 Z" fill="#d62828"/><path d="M500 560 L540 480 L580 560 Z" fill="#d62828"/>'
              '<rect x="520" y="690" width="40" height="80" fill="#6a040f"/><line x1="540" y1="480" x2="540" y2="420" stroke="#5c4033" stroke-width="5"/><path d="M540 420 l50 14 l-50 14 Z" fill="#ff9e00"/>')
    lamps = "".join(f'<rect x="{x-10}" y="{y-30}" width="20" height="30" fill="#5c4033"/>' + flame(x, y - 30, 1.0) for x, y in [(300, 1600), (780, 1600), (380, 1250), (700, 1250)])
    mist = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="40" fill="#fff" opacity=".22"/>' for x, y, rx in [(200, 1000, 320), (880, 1150, 300), (300, 1400, 360)])
    birds = "".join(bird(x, y, 1.1, "#3c1642") for x, y in [(220, 380), (280, 340), (340, 400)])
    return [L("sky", sky), L("sun", sun, pivot=(780, 520), pulse=(.03, 3.5, 0), drift=(0, -6)), L("birds", birds, drift=(20, -8), bob=(6, 1.2, 0)), L("hill", hill),
            L("steps", steps, wipe_up=(.1, 2.0)), L("shrine", shrine), L("lamps", lamps, alpha=(.75, 1.2)), L("mist", mist, bobx=(40, 7, 0), alpha=(.5, 5)),
            PROC("dust", type="dust", n=24, color=(255, 236, 200), region=(0, 400, 1080, 1800))]


def krishna_rising_steps():
    sky = bg_rect("krs", [(0, "#3a0ca3"), (.5, "#b5179e"), (1, "#ffb4a2")])
    rays = "".join(f'<path d="M380 1100 L{380+1500*math.cos(math.radians(a-1.5)):.0f} {1100+1500*math.sin(math.radians(a-1.5)):.0f} L{380+1500*math.cos(math.radians(a+1.5)):.0f} {1100+1500*math.sin(math.radians(a+1.5)):.0f} Z" fill="#fff" opacity=".12"/>' for a in range(190, 351, 12))
    steps = ""
    for i in range(6):
        x0 = -40 + i * 0
        y = 1920 - i * 50
        steps += f'<rect x="{-40}" y="{y-50}" width="{1160 - i*120}" height="50" fill="{["#f6bd60", "#e9a84c"][i%2]}"/>'
    steps = steps.replace('x="-40"', 'x="-40"')
    # Krishna on the higher left platform, Arjuna one step below on the right
    plat = '<path d="M-40 1720 L560 1720 L560 1920 L-40 1920 Z" fill="#e9a84c"/><rect x="-40" y="1710" width="600" height="14" fill="#fff4d6"/>'
    low = '<path d="M560 1820 L1120 1820 L1120 1920 L560 1920 Z" fill="#d4913c"/><rect x="560" y="1810" width="560" height="14" fill="#fff4d6"/>'
    glowk = glow(320, 1300, 380, "#fff3b0", .45, "krsg")
    K = krishna(320, 1720, 1.0, pose="bless")
    A = arjuna(800, 1820, .82, flip=True)
    tag = '<rect x="340" y="320" width="400" height="100" rx="50" fill="#fff" fill-opacity=".9"/>' + text(540, 388, "lift yourself", 52, "#b5179e", 900)
    return [L("sky", sky), L("rays", rays, pivot=(380, 1100), rotate=2), L("glowk", glowk, pivot=(320, 1300), pulse=(.06, 3, 0)), L("plat", plat), L("low", low),
            *a_layers(A), *k_layers(K, (320, 1720)), L("tag", tag, pivot=(540, 370), pop=1.4),
            PROC("sparks", type="sparks", n=34, color=(255, 230, 170), region=(100, 700, 1000, 1800))]


def mirror_kind():
    bg = room("#fff0f3", "#ffe5ec", "#e8a0b4", 1500) + "".join(f'<rect x="0" y="{y}" width="1080" height="4" fill="#ffd1dc"/>' for y in range(160, 1500, 120))
    R = person(540, 1500, .95, pose="stand", expr="happy", shirt="#ff8fab", arm_r=-140, arm_l=10)
    refl = "".join(R.parts[k] for k in ("leg_l", "leg_r", "arm_l", "torso", "head", "arm_r") if k in R.parts)
    mir = mirror_frame(300, 360, 480, 860, refl, "#e9c46a", "mfk")
    sun = glow(540, 700, 500, "#fff3b0", .35, "mkg")
    note = sticky(820, 520, "be kind to you", "#caffbf", 8, 1.2)
    sink = '<rect x="240" y="1300" width="600" height="60" rx="20" fill="#f8f9fa"/><path d="M300 1360 L780 1360 L720 1500 L360 1500 Z" fill="#e9ecef"/><rect x="520" y="1250" width="40" height="60" rx="8" fill="#adb5bd"/>'
    pl = plant(180, 1300, 1.2, "#ffafcc", "#52b788")
    bub = bubble(300, 300, 380, 110, ["You've got this."], "#e5383b", "#ff8fab", 40)
    hearts = "".join(heart(x, y, .7, "#ff4d6d") for x, y in [(820, 760), (880, 700)])
    return [L("bg", bg), L("sun", sun, pivot=(540, 700), pulse=(.05, 3, 0)), L("mir", mir), L("sink", sink), L("pl", pl, pivot=(180, 1300), sway=(1, 3, 0)),
            L("note", note, pivot=(820, 520), sway=(2, 3, 0)), L("bub", bub, pivot=(300, 300), pop=.6, bob=(5, 2, 0)), L("hearts", hearts, drift=(0, -16), alpha=(.3, 2), pivot=(850, 730), pop=1.6)]


def promise_list():
    bg = room("#edf6f9", "#dbeff4", "#83c5be", 1500)
    fridge = '<rect x="120" y="260" width="520" height="1260" rx="30" fill="#f8f9fa" stroke="#ced4da" stroke-width="6"/><line x1="120" y1="700" x2="640" y2="700" stroke="#ced4da" stroke-width="6"/><rect x="580" y="420" width="18" height="160" rx="9" fill="#adb5bd"/><rect x="580" y="760" width="18" height="220" rx="9" fill="#adb5bd"/>'
    magnets = '<circle cx="250" cy="760" r="18" fill="#e63946"/><circle cx="500" cy="760" r="18" fill="#2a9d8f"/>'
    paper = '<rect x="200" y="760" width="340" height="460" rx="10" fill="#fffdf2"/>' + text(370, 830, "Promises to me", 32, "#264653", 900)
    items = ["10 min walk", "drink water", "read 5 pages", "sleep by 11"]
    rows = [L(f"r{i}", f'<rect x="226" y="{880+i*80}" width="34" height="34" rx="6" fill="none" stroke="#264653" stroke-width="4"/>' + text(276, 908 + i * 80, s, 28, "#264653", 700, "start"), pivot=(370, 895 + i * 80), wipe=(.1 + i * .2, .4)) for i, s in enumerate(items)]
    ticks = [L(f"tk{i}", tick(243, 900 + i * 80, .6, "#2a9d8f", 9), pivot=(243, 897 + i * 80), pop=1.2 + i * .7) for i in range(3)]
    F = person(830, 1760, 1.1, pose="stand", expr="happy", shirt="#006d77", arm_r=-60, arm_l=20, flip=True)
    hx, hy = hand_pos(F, "arm_r", -60)
    glass = f'<path d="M{hx-30} {hy-90} L{hx+30} {hy-90} L{hx+22} {hy+10} L{hx-22} {hy+10} Z" fill="#caf0f8" opacity=".85"/><path d="M{hx-26} {hy-50} L{hx+26} {hy-50} L{hx+22} {hy+10} L{hx-22} {hy+10} Z" fill="#90e0ef"/>'
    return [L("bg", bg), L("fridge", fridge), L("paper", paper), L("magnets", magnets), *rows, *ticks, *person_layers(F, "happy", prefix="f"),
            L("glass", glass, pivot=F.piv["arm_r"], sway=(3, 2.8, 1.4))]


def self_hug():
    bg = room("#e2eafc", "#d7e3fc", "#abc4ff", 1450)
    win = '<rect x="160" y="200" width="760" height="900" rx="14" fill="#7c8db5"/>'
    sky_in = '<rect x="180" y="220" width="720" height="860" fill="#9aa9cc"/>' + cloud(400, 360, 1.2, "#6c7a99", .9) + cloud(720, 300, 1.0, "#6c7a99", .9)
    sunpeek = sun_disc(820, 300, 60, "#fff3b0", "#fff3c4", "shs")
    frame = '<rect x="160" y="200" width="760" height="900" rx="14" fill="none" stroke="#fff" stroke-width="22"/><line x1="540" y1="200" x2="540" y2="1100" stroke="#fff" stroke-width="14"/><rect x="120" y="1100" width="840" height="40" rx="10" fill="#fff"/>'
    seat = '<rect x="140" y="1300" width="800" height="160" rx="40" fill="#b8c0ff"/><rect x="160" y="1260" width="760" height="70" rx="30" fill="#c8cfff"/>'
    F = person(620, 1460, 1.1, pose="sit", expr="calm", shirt="#ffc8dd", sex="f", arm_r=55, arm_l=-55)
    t = '<rect x="610" y="1560" width="420" height="120" rx="20" fill="#fff" fill-opacity=".9"/>' + text(820, 1612, "it's okay.", 40, "#5a4fcf", 900) + text(820, 1658, "try again.", 36, "#5a4fcf", 800)
    hearts = heart(F.piv["head_c"][0] + 120, F.piv["head_c"][1] - 60, .6, "#ff8fab")
    return [L("bg", bg), L("win", win), L("sky_in", sky_in, bobx=(14, 6, 0)), L("sunpeek", sunpeek, pivot=(820, 300), pop=2.0, pulse=(.04, 3, 0)),
            PROC("rain", type="rain", n=60, color=(230, 240, 255), region=(180, 220, 900, 1080)), L("frame", frame), L("seat", seat),
            *person_layers(F, "idle", extra={"torso": {"pivot": F.piv["hip"], "breathe": (.03, 4)}}), L("hearts", hearts, pivot=(F.piv["head_c"][0] + 120, F.piv["head_c"][1] - 60), pop=1.2, drift=(0, -10)),
            L("t", t, pivot=(820, 1620), pop=2.6)]


# ================================================================== reel C: BG 12.15, don't disturb, don't be disturbed
def drill_wall():
    bg = room("#fde4cf", "#f9d6b8", "#c9a27e", 1500)
    crack = '<path d="M760 520 l-40 60 l30 40 l-50 70 M760 520 l60 30 l20 70 M760 520 l40 -60 l70 -10" stroke="#8d6e63" stroke-width="6" fill="none"/>'
    bit = '<path d="M760 520 L700 506 L700 534 Z" fill="#6c757d"/><circle cx="760" cy="520" r="16" fill="#495057"/>'
    dust = "".join(f'<circle cx="{700+(i*37)%120}" cy="{540+(i*53)%160}" r="{4+i%4}" fill="#bcaaa4"/>' for i in range(14))
    brr = [L(f"br{i}", noise(x, y, s, "#d00000", sz), pivot=(x, y - 20), pop=.2 + i * .35, bobx=(6, .12, i * .05)) for i, (s, x, y, sz) in enumerate([("BRRRR", 820, 380, 70), ("RRR!", 880, 780, 56), ("BZZZ", 600, 300, 54)])]
    clk = clock_face(220, 380, 100, 210, 0)
    am = text(220, 540, "7:00 AM", 40, "#6c584c", 800)
    b = bed(40, 1500, 1000, "#e76f51", "#fefae0")
    F = person(420, 1690, 1.0, pose="sit", expr="angry", shirt="#264653", arm_r=-150, arm_l=150)
    hc = F.piv["head_c"]
    pillow = f'<rect x="{hc[0]-120}" y="{hc[1]-120}" width="240" height="90" rx="40" fill="#fefae0" stroke="#e9c46a" stroke-width="4"/>'
    blanket = '<path d="M40 1500 Q500 1440 1040 1490 L1040 1620 L40 1620 Z" fill="#f4a261"/>'
    return [L("bg", bg), L("crack", crack), L("bit", bit, pivot=(760, 520), bobx=(5, .1, 0)), L("dust", dust, drift=(-6, 20), alpha=(.2, .8)), L("clk", clk), L("am", am),
            L("b", b), *person_layers(F, "angry"), L("pillow", pillow, pivot=F.piv["neck"], bob=(4, .4, 0)), L("blanket", blanket), *brr]


def group_chat_storm():
    bg = bg_rect("gcs", [(0, "#2b2d42"), (1, "#1d1e2c")])
    ph = big_phone_hand("#f1f3f5")
    head = '<rect x="256" y="276" width="568" height="130" rx="48" fill="#ef233c"/><circle cx="330" cy="340" r="34" fill="#ffd6a5"/>' + text(384, 336, "Family Group", 34, "#fff", 800, "start") + text(384, 374, "14 members", 24, "#ffe5e5", 600, "start")
    msgs = [("WHO ate my food?!", "#ffccd5", 300, 480, 400), ("not me!!", "#e9ecef", 520, 600, 260), ("always blaming ME", "#ffccd5", 300, 720, 420),
            ("CAN EVERYONE STOP", "#ffccd5", 380, 840, 420), ("😡😡😡", "#e9ecef", 300, 960, 200), ("I'm leaving this group", "#ffccd5", 330, 1080, 470)]
    ms = [L(f"m{i}", f'<rect x="{x}" y="{y}" width="{w}" height="90" rx="34" fill="{c}"/>' + text(x + 24, y + 58, s, 32, "#212529", 700, "start"), pivot=(x + w / 2, y + 45), pop=.2 + i * .45)
          for i, (s, c, x, y, w) in enumerate(msgs)]
    badge = '<circle cx="800" cy="290" r="54" fill="#ffd60a"/>' + text(800, 306, "99+", 34, "#212529", 900)
    bolts = "".join(f'<path d="M{x} {y} l-30 70 l30 0 l-20 70 l60 -90 l-30 0 l20 -50 Z" fill="#ffd60a"/>' for x, y in [(150, 500), (930, 760), (140, 1100)])
    return [L("bg", bg), L("bolts", bolts, alpha=(.1, .5)), L("ph", ph), L("head", head), *ms, L("badge", badge, pivot=(800, 290), pop=2.6, pulse=(.08, .5, 0))]


def loud_call_train():
    bg = bg_rect("lct", [(0, "#e0e1dd"), (1, "#c9cbd0")])
    wins = "".join(f'<rect x="{x}" y="300" width="300" height="360" rx="30" fill="#8ecae6"/>' for x in (40, 390, 740))
    land = "".join(f'<path d="M{x} 660 L{x+80} 520 L{x+160} 660 Z" fill="#52b788"/>' for x in range(-200, 2200, 200)) + "".join(tree(x, 660, 160, "#2d6a4f") for x in range(-100, 2200, 260))
    mask = "".join(f'<rect x="{x}" y="300" width="{w}" height="360" fill="#d6d6d0"/>' for x, w in [(-300, 340), (340, 50), (690, 50), (1040, 340)]) + '<rect x="-300" y="660" width="1700" height="40" fill="#d6d6d0"/><rect x="-300" y="200" width="1700" height="100" fill="#d6d6d0"/>'
    poles = '<rect x="0" y="700" width="1080" height="16" fill="#adb5bd"/>' + "".join(f'<rect x="{x}" y="200" width="16" height="1720" fill="#adb5bd"/>' for x in (200, 880))
    seats = '<rect x="0" y="1500" width="1080" height="420" fill="#495057"/>' + "".join(f'<rect x="{x}" y="1280" width="200" height="240" rx="30" fill="#e63946"/>' for x in (0, 860))
    A = person(130, 1700, .9, pose="sit", expr="angry", shirt="#adb5bd", arm_r=-20, arm_l=-10)
    B = person(1060, 1700, .9, pose="sit", expr="angry", shirt="#e9c46a", sex="f", arm_r=-20, arm_l=-10)
    F = person(560, 1900, 1.1, pose="stand", expr="happy", shirt="#ff6b35", arm_r=-160, arm_l=10)
    hc = F.piv["head_c"]
    ph = phone(hc[0] + 60, hc[1] + 10, 40, 80, "#9ad1ff")
    waves = "".join(f'<path d="M{hc[0]-90-i*36} {hc[1]-40} q-30 40 0 80" stroke="#ff6b35" stroke-width="8" fill="none" stroke-linecap="round" opacity="{.9-i*.25:.2f}"/>' for i in range(3))
    yell = bubble(560, 860, 520, 130, ["HELLO?! YES! I SAID…"], "#ff6b35", "#ff6b35", 40)
    return [L("bg", bg), L("wins", wins), L("land", land, drift=(-70, 0)), L("mask", mask), L("poles", poles), L("seats", seats),
            *person_layers(A, "angry", prefix="a"), *person_layers(B, "angry", prefix="b"), *person_layers(F, "happy", prefix="f"), L("ph", ph),
            L("waves", waves, alpha=(.2, .6)), L("yell", yell, pivot=(560, 860), pop=.3, bobx=(4, .3, 0))]


def lotus_leaf_rain():
    sky = bg_rect("llr", [(0, "#5c677d"), (.5, "#7d8597"), (1, "#3d5a80")])
    water = f'<defs>{lin("llrw", [(0, "#4a6fa5"), (1, "#22385e")])}</defs><rect y="900" width="1080" height="1020" fill="url(#llrw)"/>'
    far = "".join(f'<ellipse cx="{x}" cy="{y}" rx="70" ry="16" fill="#2d6a4f"/>' for x, y in [(140, 980), (420, 960), (860, 990), (1000, 1050)])
    leaf = ('<ellipse cx="540" cy="1340" rx="400" ry="150" fill="#40916c"/><ellipse cx="540" cy="1330" rx="370" ry="128" fill="#52b788"/>'
            + "".join(f'<line x1="540" y1="1330" x2="{540+360*math.cos(math.radians(a)):.0f}" y2="{1330+124*math.sin(math.radians(a)):.0f}" stroke="#40916c" stroke-width="4"/>' for a in range(0, 360, 30))
            + '<circle cx="540" cy="1330" r="16" fill="#2d6a4f"/>')
    drops = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.8:.0f}" fill="#e0fbfc" opacity=".9"/><circle cx="{x-r*.3:.0f}" cy="{y-r*.3:.0f}" r="{r*.25:.0f}" fill="#fff"/>' for x, y, r in [(420, 1300, 22), (660, 1350, 18), (560, 1270, 14), (700, 1290, 12), (360, 1360, 10)])
    roll = '<ellipse cx="0" cy="0" rx="20" ry="16" fill="#e0fbfc"/><circle cx="-6" cy="-6" r="5" fill="#fff"/>'
    flower = lotus(820, 1180, 1.6, "#ffafcc") + '<path d="M820 1190 Q840 1300 800 1400" stroke="#2d6a4f" stroke-width="10" fill="none"/>'
    return [L("sky", sky), L("water", water), L("far", far, bob=(3, 3, 0)), PROC("ripples", type="ripples", center=(300, 1600)), PROC("ripples2", type="ripples", center=(860, 1700)),
            L("leaf", leaf, pivot=(540, 1340), sway=(1.2, 4, 0)), L("drops", drops, pivot=(540, 1340), sway=(1.2, 4, 0)),
            L("roll", f'<g transform="translate(520 1320)">{roll}</g>', slide=(0.5, 260, 50)), L("flower", flower, pivot=(820, 1300), sway=(2, 3.5, 0)),
            PROC("rain", type="rain", n=90, color=(220, 235, 255), region=(0, 0, 1080, 1920))]


def krishna_calm_storm():
    sky = bg_rect("kcs", [(0, "#1b1f3b"), (.6, "#2e3459"), (1, "#3d405b")])
    clouds = cloud(160, 260, 1.8, "#14172e", .95) + cloud(900, 220, 2.0, "#14172e", .95) + cloud(540, 120, 2.2, "#101326", .95)
    bolt = '<path d="M900 300 l-50 160 l50 0 l-70 200 l130 -250 l-60 0 l40 -110 Z" fill="#fff3b0"/>'
    ground = '<path d="M-100 1420 Q540 1360 1180 1420 L1180 1920 L-100 1920 Z" fill="#2d3142"/>'
    calm = glow(560, 1260, 520, "#ffd6a5", .55, "kcsc")
    ring = '<circle cx="560" cy="1260" r="470" fill="none" stroke="#ffd166" stroke-width="4" opacity=".5"/>'
    K = krishna(420, 1700, 1.0, pose="bless")
    A = arjuna(800, 1720, .82, flip=True)
    tag = '<rect x="340" y="640" width="440" height="90" rx="45" fill="#fff" fill-opacity=".9"/>' + text(560, 700, "a calm within", 44, "#3d405b", 900)
    return [L("sky", sky), L("clouds", clouds, bobx=(20, 6, 0)), L("bolt", bolt, alpha=(0, .9)),
            PROC("rain", type="rain", n=50, color=(190, 200, 230), region=(0, 200, 200, 1920)), PROC("rain2", type="rain", n=50, color=(190, 200, 230), region=(900, 200, 1080, 1920)),
            L("ground", ground), L("calm", calm, pivot=(560, 1260), pulse=(.04, 4, 0)), L("ring", ring, pivot=(560, 1260), pulse=(.02, 4, 0)),
            *a_layers(A), *k_layers(K, (420, 1700)), L("tag", tag, pivot=(560, 685), pop=1.6), PROC("sparks", type="sparks", n=30, color=(255, 225, 170), region=(250, 900, 870, 1700))]


def water_plants():
    bg = room("#f0fff1", "#e3f9e5", "#a3b18a", 1450) + window(120, 180, 840, 640, "#bde0fe", "#fff", sun_disc(780, 340, 70, "#fff3b0", "#fff3c4", "wpw") + cloud(360, 380, .8))
    sill = '<rect x="80" y="820" width="920" height="40" rx="8" fill="#fff"/>'
    pots = plant(220, 820, 1.3, "#e07a5f", "#52b788") + plant(420, 820, 1.0, "#3d405b", "#40916c") + plant(860, 820, 1.2, "#f2cc8f", "#52b788")
    F = person(720, 1780, 1.12, pose="stand", expr="calm", shirt="#81b29a", sex="f", style="bun", arm_r=-110, arm_l=10)
    hx, hy = hand_pos(F, "arm_r", -110)
    can = (f'<g transform="translate({hx} {hy}) rotate(-20)"><rect x="-80" y="-50" width="120" height="100" rx="20" fill="#e9c46a"/>'
           '<path d="M-80 -30 L-170 -80" stroke="#e9c46a" stroke-width="18" stroke-linecap="round"/><path d="M40 -30 q50 0 30 60" stroke="#d4a373" stroke-width="12" fill="none"/></g>')
    drops = "".join(f'<path d="M{hx-180+i*12} {hy-20+i*30} q6 12 0 18 q-6 -6 0 -18 Z" fill="#4cc9f0"/>' for i in range(4))
    tbl = '<rect x="60" y="1300" width="420" height="30" rx="10" fill="#a47148"/><rect x="100" y="1330" width="20" height="300" fill="#7f5539"/><rect x="420" y="1330" width="20" height="300" fill="#7f5539"/>'
    ph = '<rect x="180" y="1278" width="150" height="24" rx="10" fill="#1b1b22"/><circle cx="330" cy="1262" r="26" fill="#adb5bd"/>' + text(330, 1272, "23", 24, "#fff", 900)
    zz = text(255, 1220, "muted", 28, "#6c757d", 700)
    return [L("bg", bg), L("sill", sill), L("pots", pots, pivot=(540, 820), sway=(1, 3, 0)), L("tbl", tbl), L("ph", ph), L("zz", zz, alpha=(.4, 2)),
            *person_layers(F, "idle", extra={"arm_r": {"pivot": F.piv["arm_r"], "sway": (4, 2, 0)}}), L("can", can, pivot=F.piv["arm_r"], sway=(4, 2, 0)),
            L("drops", drops, drift=(0, 30), alpha=(.1, .7)), PROC("dust", type="dust", n=18, color=(255, 245, 200), region=(120, 200, 960, 1200))]


def quiet_talk():
    bg = room("#fbf3e4", "#f4e3c6", "#b08968", 1350)
    lamp = '<line x1="540" y1="0" x2="540" y2="380" stroke="#6c584c" stroke-width="5"/><path d="M420 480 Q540 330 660 480 Z" fill="#e9c46a"/>' + glow(540, 600, 520, "#ffe8a3", .45, "qtl")
    t = table(1350, "#a47148", "#7f5539")
    A = person(330, 1720, 1.0, pose="sit", expr="calm", shirt="#6d597a", arm_r=-70, arm_l=-30)
    B = person(750, 1720, 1.0, pose="sit", expr="calm", shirt="#e56b6f", sex="f", arm_r=-70, arm_l=-30, flip=True)
    ca = chair(330, 1720, "#7f5539")
    mugs = mug(440, 1350, "#2a9d8f") + mug(640, 1350, "#e76f51")
    b1 = bubble(300, 760, 340, 100, ["I hear you."], "#6d597a", "#b8a9c9", 34)
    b2 = bubble(780, 900, 380, 100, ["let's talk softly"], "#e56b6f", "#f4b6b8", 32)
    return [L("bg", bg), L("lamp", lamp, alpha=(.85, 4)), L("ca", ca), *person_layers(A, "idle", prefix="a"), *person_layers(B, "idle", prefix="b"),
            L("t", t), L("mugs", mugs), L("b1", b1, pivot=(300, 760), pop=.5, bob=(4, 2.5, 0)), L("b2", b2, pivot=(780, 900), pop=1.8, bob=(4, 2.5, .6))]


def cafe_bubble():
    bg = room("#3d2c2e", "#4a3638", "#6f4e37", 1400)
    counter = '<rect x="0" y="900" width="1080" height="40" fill="#b08968"/><rect x="0" y="940" width="1080" height="460" fill="#7f5539"/>'
    machine = '<rect x="700" y="640" width="260" height="260" rx="20" fill="#adb5bd"/><rect x="740" y="700" width="180" height="90" rx="10" fill="#343a40"/><rect x="800" y="790" width="20" height="60" fill="#495057"/>'
    lights = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="200" stroke="#212529" stroke-width="3"/><circle cx="{x}" cy="220" r="26" fill="#ffd166"/>' + glow(x, 220, 90, "#ffd166", .5, f"cbl{i}") for i, x in enumerate((180, 540, 900)))
    others = "".join(f'<g opacity=".55"><circle cx="{x}" cy="1100" r="44" fill="#212529"/><rect x="{x-56}" y="1146" width="112" height="250" rx="44" fill="#212529"/></g>' for x in (120, 960))
    t = '<rect x="260" y="1520" width="560" height="30" rx="12" fill="#ddb892"/><rect x="520" y="1550" width="40" height="370" fill="#b08968"/>'
    F = person(620, 1820, 1.05, pose="sit", expr="calm", shirt="#ffb4a2", sex="f", arm_r=-75, arm_l=-55)
    hc = F.piv["head_c"]
    hp = f'<path d="M{hc[0]-56} {hc[1]} Q{hc[0]} {hc[1]-90} {hc[0]+56} {hc[1]}" stroke="#212529" stroke-width="12" fill="none"/><rect x="{hc[0]-70}" y="{hc[1]-14}" width="26" height="46" rx="10" fill="#ef476f"/><rect x="{hc[0]+44}" y="{hc[1]-14}" width="26" height="46" rx="10" fill="#ef476f"/>'
    hx, hy = hand_pos(F, "arm_r", -75)
    bk = book_open(hx - 20, hy - 20, .7, "#118ab2")
    m = mug(700, 1520, "#06d6a0")
    bub = f'<circle cx="{hc[0]+40}" cy="{hc[1]+190}" r="340" fill="#caf0f8" fill-opacity=".14" stroke="#caf0f8" stroke-width="5" stroke-opacity=".6"/>'
    ns = [L(f"n{i}", noise(x, y, s, c, 54), pivot=(x, y - 20), bob=(10, .8 + i * .1, i * .3), alpha=(.4, 1.2)) for i, (s, x, y, c) in enumerate([("CLANG!", 180, 560, "#ffd166"), ("HAHA", 900, 1040, "#ff8fab"), ("♪♪", 120, 820, "#caffbf"), ("PSSHH", 860, 560, "#e9ecef")])]
    return [L("bg", bg), L("lights", lights, alpha=(.8, 2)), L("counter", counter), L("machine", machine), L("others", others), *ns, L("t", t), L("m", m),
            *person_layers(F, "idle"), L("hp", hp, pivot=F.piv["neck"], sway=(2.5, 3, 0)), L("bk", bk, pivot=F.piv["arm_r"], sway=(1, 4, 0)),
            L("bub", bub, pivot=(hc[0] + 40, hc[1] + 190), pulse=(.02, 3, 0))]


# ================================================================== reel D: BG 5.22, pleasures that begin and end
def binge_tv():
    bg = room("#11131f", "#171a2b", "#272b45", 1400)
    tv = ('<rect x="140" y="260" width="800" height="480" rx="18" fill="#000"/><rect x="160" y="280" width="760" height="440" rx="6" fill="#1d3557"/>'
          + text(540, 430, "Episode 7 ended", 40, "#a8dadc", 700) + text(540, 520, "Next episode in", 46, "#fff", 900)
          + '<rect x="500" y="740" width="80" height="60" fill="#000"/><rect x="380" y="800" width="320" height="18" rx="8" fill="#000"/>')
    ring = '<circle cx="540" cy="620" r="60" fill="none" stroke="#e63946" stroke-width="12" stroke-dasharray="280 100"/>'
    five = text(540, 642, "5", 60, "#fff", 900)
    tvg = glow(540, 500, 560, "#4cc9f0", .2, "btg")
    clk = '<rect x="800" y="900" width="220" height="80" rx="12" fill="#0b0f19"/>' + text(910, 956, "2:07", 46, "#ff6b6b", 700, "middle", "Courier New, monospace")
    sofa = '<rect x="60" y="1280" width="960" height="260" rx="70" fill="#3d348b"/><rect x="20" y="1460" width="1040" height="240" rx="60" fill="#2f2770"/>'
    F = person(560, 1720, 1.1, pose="sit", expr="neutral", shirt="#7678ed", arm_r=-50, arm_l=-20)
    hx, hy = hand_pos(F, "arm_r", -50)
    remote = f'<rect x="{hx-14}" y="{hy-70}" width="28" height="90" rx="10" fill="#212529"/><circle cx="{hx}" cy="{hy-50}" r="6" fill="#e63946"/>'
    bowls = '<ellipse cx="900" cy="1700" rx="90" ry="26" fill="#f8f9fa"/><path d="M810 1700 Q900 1780 990 1700 Z" fill="#e9ecef"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#fff8e1"/>' for x, y in [(870, 1712), (920, 1720)])
    return [L("bg", bg), L("tvg", tvg, alpha=(.5, 1.4)), L("tv", tv), L("ring", ring, pivot=(540, 620), rotate=-120), L("five", five), L("clk", clk, alpha=(.6, 1.2)),
            L("sofa", sofa), *person_layers(F, "idle", extra={"head": {"pivot": F.piv["neck"], "sway": (3, 5, 0)}}), L("remote", remote, pivot=F.piv["arm_r"], sway=(3, 2.8, 1.4)), L("bowls", bowls)]


def sugar_crash():
    bg = room("#fff0f6", "#ffdeeb", "#e599b5", 1300)
    d = desk(1300, "#a5668b", "#f3c4d6")
    box = '<path d="M140 1230 L460 1230 L440 1300 L160 1300 Z" fill="#ff8fab"/><rect x="140" y="1200" width="320" height="40" rx="6" fill="#ffc2d1"/>' + "".join(f'<circle cx="{x}" cy="1210" r="34" fill="#c68a5e"/><circle cx="{x}" cy="1210" r="12" fill="#ffc2d1"/>' for x in (220, 300, 380))
    wrap = '<path d="M520 1290 l40 -10 l-10 20 Z" fill="#ffd166"/><path d="M600 1295 l30 -16 l6 18 Z" fill="#06d6a0"/>'
    meter = '<rect x="640" y="300" width="300" height="560" rx="30" fill="#fff" stroke="#495057" stroke-width="10"/><rect x="745" y="270" width="90" height="40" rx="10" fill="#495057"/>'
    high = '<rect x="664" y="324" width="252" height="512" rx="16" fill="#06d6a0"/>'
    low = '<rect x="664" y="736" width="252" height="100" rx="16" fill="#ef476f"/>' + text(790, 960, "an hour later", 36, "#a5668b", 800)
    arrow = '<path d="M590 380 L590 760" stroke="#ef476f" stroke-width="14"/><path d="M560 740 L590 800 L620 740 Z" fill="#ef476f"/>'
    F = person(560, 1560, 1.0, pose="sit", expr="calm", shirt="#c77dff", arm_r=-150, arm_l=-20, head_tilt=14)
    zz = [L(f"z{i}", text(300 + i * 50, 700 - i * 60, "z", 40 + i * 14, "#a5668b", 900), drift=(10, -16), alpha=(.2, 2 + i * .3)) for i in range(3)]
    return [L("bg", bg), L("meter", meter), L("high", high, alpha=(0, 3)), L("low", low, pop=1.6), L("arrow", arrow, wipe=(.6, 1.0)),
            *person_layers(F, "idle", extra={"head": {"pivot": F.piv["neck"], "sway": (3, 4, 0)}}), L("d", d), L("box", box), L("wrap", wrap), *zz]


def parcel_pile():
    bg = room("#edede9", "#e3e3de", "#b7b7a4", 1500)
    door = '<rect x="640" y="380" width="380" height="1120" fill="#6b705c"/><rect x="670" y="410" width="320" height="1090" fill="#7f8471"/><circle cx="950" cy="980" r="16" fill="#ffd166"/>'
    mat = '<rect x="600" y="1490" width="440" height="40" rx="10" fill="#a5a58d"/>' + text(820, 1520, "WELCOME", 28, "#6b705c", 900)
    pile = (parcel(600, 1300, 220, 190, label=True) + parcel(830, 1340, 180, 150) + parcel(650, 1130, 180, 170, "#d4a373")
            + parcel(850, 1200, 150, 140, "#b08968", label=True) + parcel(700, 980, 140, 150, "#c8a27a"))
    F = person(380, 1800, 1.05, pose="sit", expr="neutral", shirt="#e76f51", arm_r=-40, arm_l=-20)
    opened = '<path d="M80 1580 L320 1580 L300 1700 L100 1700 Z" fill="#c8a27a"/><path d="M80 1580 L40 1520 L170 1540 Z M320 1580 L360 1520 L230 1540 Z" fill="#d4a373"/>'
    ph = phone(160, 1440, 80, 140, "#ff006e") + text(160, 1430, "70%", 30, "#fff", 900)
    meh = bubble(330, 820, 220, 100, ["meh."], "#6c757d", "#adb5bd", 44)
    sale = '<rect x="80" y="260" width="460" height="140" rx="20" fill="#ff006e"/>' + text(310, 352, "FLASH SALE", 60, "#fff", 900)
    return [L("bg", bg), L("sale", sale, pivot=(310, 330), pulse=(.04, .8, 0)), L("door", door), L("mat", mat), L("pile", pile, pivot=(800, 1490), pop=.2),
            L("opened", opened), *person_layers(F, "idle"), L("ph", ph, pivot=(160, 1440), bob=(4, 2, 0)), L("meh", meh, pivot=(330, 820), pop=1.6)]


def floating_diyas():
    sky = bg_rect("fd", [(0, "#14213d"), (.4, "#5c3c6e"), (.62, "#e76f51")])
    sun = sun_disc(540, 1020, 90, "#ffd6a5", "#ffb385", "fds")
    ghats = ('<path d="M-50 1060 L-50 820 L120 820 L120 760 L260 760 L260 880 L420 880 L420 1060 Z" fill="#2b2d42"/>'
             '<path d="M180 760 L190 620 L250 620 L260 760 Z M200 620 L220 520 L240 620 Z" fill="#2b2d42"/>'
             '<path d="M700 1060 L700 900 L860 900 L860 800 L960 800 L960 700 L1130 700 L1130 1060 Z" fill="#2b2d42"/><path d="M980 700 L1040 540 L1100 700 Z" fill="#2b2d42"/>'
             + "".join(f'<rect x="{x}" y="{y}" width="12" height="16" fill="#ffd166" opacity=".8"/>' for x, y in [(60, 900), (330, 960), (780, 960), (1020, 760), (900, 860)]))
    river = f'<defs>{lin("fdr", [(0, "#e76f51"), (.3, "#5c3c6e"), (1, "#14213d")])}</defs><rect y="1060" width="1080" height="860" fill="url(#fdr)"/>'
    refl = '<ellipse cx="540" cy="1100" rx="140" ry="20" fill="#ffd6a5" opacity=".5"/><ellipse cx="540" cy="1160" rx="90" ry="10" fill="#ffd6a5" opacity=".35"/>'
    boats = []
    for i, (x, y, s, dx, ph) in enumerate([(140, 1700, 1.4, 120, 0), (400, 1520, 1.1, 140, .5), (680, 1380, .85, 160, 1), (880, 1250, .6, 120, 1.5), (300, 1300, .7, 150, .7)]):
        boats.append(L(f"bt{i}", leaf_boat(x, y, s) + glow(x, y - 40 * s, 110 * s, "#ffb347", .5, f"fdg{i}"), pivot=(x, y), bob=(4, 2.4, ph), drift=(dx * .4, -dx * .15),
                       alpha=(.35, 4 + i)))
    return [L("sky", sky), PROC("stars", type="twinkle", n=26, color=(255, 255, 255), region=(0, 0, 1080, 600)), L("sun", sun, pivot=(540, 1020), drift=(0, 8)),
            L("river", river), L("refl", refl, bobx=(10, 3, 0), alpha=(.6, 2.5)), L("ghats", ghats), PROC("ripples", type="ripples", center=(540, 1500)), *boats,
            PROC("fireflies", type="fireflies", n=14, color=(255, 210, 140), region=(0, 1100, 1080, 1800))]


def krishna_inner_light():
    sky = bg_rect("kil", [(0, "#03045e"), (.6, "#023e8a"), (1, "#0077b6")])
    moon = '<circle cx="860" cy="300" r="70" fill="#fefae0"/>' + glow(860, 300, 220, "#fefae0", .3, "kilm")
    ground = '<path d="M-100 1380 Q540 1300 1180 1380 L1180 1920 L-100 1920 Z" fill="#1b4332"/><path d="M-100 1540 Q540 1480 1180 1550 L1180 1920 L-100 1920 Z" fill="#2d6a4f"/>'
    trees = tree(90, 1400, 420, "#081c15", "#081c15") + tree(1000, 1400, 380, "#081c15", "#081c15")
    bubs = [L(f"bb{i}", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#caf0f8" fill-opacity=".15" stroke="#caf0f8" stroke-width="4" stroke-opacity=".7"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.35:.0f}" r="{r*.18:.0f}" fill="#fff" opacity=".7"/>',
              drift=(0, -40), alpha=(0, 1.6 + i * .3), pivot=(x, y), pop=.2 + i * .4) for i, (x, y, r) in enumerate([(170, 900, 50), (290, 700, 36), (860, 820, 46), (960, 620, 30), (760, 560, 26), (220, 520, 28)])]
    K = krishna(440, 1700, 1.05, pose="flute")
    inner = glow(440, 1340, 300, "#ffd166", .6, "kili")
    A = arjuna(820, 1720, .82, flip=True)
    tag = '<rect x="300" y="300" width="420" height="96" rx="48" fill="#fff" fill-opacity=".9"/>' + text(510, 364, "joy from within", 46, "#023e8a", 900)
    return [L("sky", sky), PROC("stars", type="twinkle", n=36, color=(255, 255, 255), region=(0, 0, 1080, 900)), L("moon", moon), L("ground", ground), L("trees", trees, pivot=(540, 1400), sway=(.6, 4, 0)),
            *bubs, L("inner", inner, pivot=(440, 1340), pulse=(.07, 3, 0)), *a_layers(A), *k_layers(K, (440, 1700)), L("tag", tag, pivot=(510, 350), pop=1.4),
            PROC("fireflies", type="fireflies", n=20, color=(255, 230, 150), region=(100, 1200, 1000, 1800))]


def spike_chart():
    bg = room("#f8f9fa", "#eef1f4", "#adb5bd", 1500)
    board = '<rect x="80" y="220" width="920" height="760" rx="16" fill="#fff" stroke="#adb5bd" stroke-width="10"/><rect x="420" y="980" width="240" height="20" fill="#adb5bd"/>'
    axes = '<path d="M160 300 L160 900 L940 900" stroke="#495057" stroke-width="6" fill="none"/><path d="M160 700 L940 700" stroke="#ced4da" stroke-width="4" stroke-dasharray="16 12"/>'
    line = '<path d="M180 700 L320 700 L380 340 L440 820 L520 860 L600 700 L660 360 L720 840 L800 870 L920 760" stroke="#ef476f" stroke-width="10" fill="none" stroke-linejoin="round"/>'
    l1 = '<rect x="330" y="250" width="200" height="60" rx="30" fill="#06d6a0"/>' + text(430, 292, "quick high", 30, "#fff", 900)
    l2 = '<rect x="430" y="880" width="160" height="60" rx="30" fill="#ef476f"/>' + text(510, 922, "the low", 30, "#fff", 900)
    F = person(840, 1860, 1.08, pose="stand", expr="focused", shirt="#118ab2", arm_r=-140, arm_l=10, flip=True)
    hx, hy = hand_pos(F, "arm_r", -140)
    marker = f'<rect x="{hx-8}" y="{hy-70}" width="16" height="70" rx="5" fill="#ef476f"/>'
    return [L("bg", bg), L("board", board), L("axes", axes), L("line", line, wipe=(.2, 2.6)), L("l1", l1, pivot=(430, 280), pop=1.0), L("l2", l2, pivot=(510, 910), pop=1.9),
            *person_layers(F, "idle", prefix="f", extra={"arm_r": {"pivot": F.piv["arm_r"], "sway": (5, 2, 0)}}), L("marker", marker, pivot=F.piv["arm_r"], sway=(5, 2, 0))]


def park_bench_book():
    sky = bg_rect("pbb", [(0, "#a2d2ff"), (1, "#ffe5d9")])
    trees = tree(140, 1300, 700, "#e76f51", "#6b4226") + tree(880, 1300, 640, "#f4a261", "#6b4226") + tree(520, 1240, 420, "#e9c46a", "#6b4226")
    grass = '<rect y="1240" width="1080" height="680" fill="#90be6d"/><path d="M0 1500 Q540 1440 1080 1500 L1080 1920 L0 1920 Z" fill="#76a65a"/>'
    path_ = '<path d="M380 1920 Q480 1500 760 1260 L860 1260 Q640 1520 640 1920 Z" fill="#e9d8a6"/>'
    bench = ('<rect x="120" y="1440" width="640" height="34" rx="10" fill="#9c6644"/><rect x="120" y="1330" width="640" height="30" rx="10" fill="#9c6644"/><rect x="120" y="1380" width="640" height="30" rx="10" fill="#9c6644"/>'
             '<rect x="150" y="1474" width="24" height="160" fill="#495057"/><rect x="706" y="1474" width="24" height="160" fill="#495057"/>')
    F = person(560, 1660, 1.05, pose="sit", expr="happy", shirt="#2a9d8f", sex="f", arm_r=-80, arm_l=-60)
    hx, hy = hand_pos(F, "arm_r", -80)
    bk = book_open(hx - 30, hy - 20, .8, "#bc4749")
    leaves_pile = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="8" fill="{c}" transform="rotate({x%60} {x} {y})"/>' for x, y, c in [(120, 1700, "#e76f51"), (300, 1760, "#f4a261"), (840, 1720, "#e9c46a"), (960, 1800, "#e76f51"), (700, 1860, "#f4a261")])
    tag = '<rect x="660" y="1000" width="340" height="86" rx="43" fill="#fff" fill-opacity=".9"/>' + text(830, 1056, "slow joy", 42, "#2a9d8f", 900)
    return [L("sky", sky), L("trees", trees, pivot=(540, 1300), sway=(.7, 4, 0)), L("grass", grass), L("path_", path_), L("leaves_pile", leaves_pile), L("bench", bench),
            *person_layers(F, "happy"), L("bk", bk, pivot=F.piv["arm_r"], sway=(1.5, 4, 0)), L("tag", tag, pivot=(830, 1043), pop=1.6),
            PROC("leaves", type="dust", n=26, color=(231, 111, 81), region=(0, 300, 1080, 1700))]


def cook_together():
    bg = room("#fff8e1", "#ffefc2", "#d4a373", 1400) + "".join(f'<rect x="{x}" y="{y}" width="58" height="58" fill="#fff" stroke="#f1e3c0" stroke-width="3"/>' for x in range(0, 1080, 60) for y in range(700, 940, 60))
    shelf = '<rect x="80" y="420" width="420" height="18" fill="#a47148"/>' + "".join(f'<rect x="{110+i*80}" y="{340}" width="56" height="80" rx="10" fill="{c}"/>' for i, c in enumerate(["#e63946", "#f4a261", "#2a9d8f", "#e9c46a", "#6d597a"]))
    counter = '<rect x="0" y="1180" width="1080" height="40" fill="#6d4c41"/><rect x="0" y="1220" width="1080" height="700" fill="#8d6e63"/>' + "".join(f'<rect x="{x}" y="1280" width="240" height="300" rx="12" fill="#a1887f"/>' for x in (60, 420, 780))
    pot = '<path d="M440 1080 L640 1080 L620 1180 L460 1180 Z" fill="#495057"/><rect x="420" y="1064" width="240" height="24" rx="10" fill="#343a40"/>'
    steam = "".join(f'<path d="M{x} 1040 q14 -30 0 -60 q-14 -30 0 -60" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>' for x in (490, 540, 590))
    A = person(220, 1430, 1.0, pose="stand", expr="happy", shirt="#e76f51", sex="f", style="bun", arm_r=-70, arm_l=10)
    B = person(840, 1430, 1.0, pose="stand", expr="happy", shirt="#118ab2", arm_r=-80, arm_l=10, flip=True)
    C = person(560, 1360, .8, pose="stand", expr="happy", shirt="#06d6a0", sex="f", arm_r=-20, arm_l=20)
    veg = '<rect x="180" y="1150" width="200" height="30" rx="8" fill="#ddb892"/><circle cx="230" cy="1140" r="16" fill="#e63946"/><circle cx="270" cy="1144" r="14" fill="#90be6d"/><rect x="300" y="1132" width="50" height="16" rx="6" fill="#f77f00"/>'
    hearts = "".join(heart(x, y, .6, "#ff4d6d") for x, y in [(340, 760), (720, 720), (540, 640)])
    return [L("bg", bg), L("shelf", shelf), *person_layers(A, "happy", prefix="a"), *person_layers(B, "happy", prefix="b"),
            L("counter", counter), L("pot", pot), L("steam", steam, drift=(0, -14), alpha=(.3, 2)), L("veg", veg), L("hearts", hearts, drift=(0, -16), alpha=(.3, 2.2))]


NEW = {
    "shloka_olive": {"vb": FULL, "layers": panel("#4a4d1a", "#151604", "#e9edb0"), "cam": PANEL_CAM},
    "takeaway_olive": {"vb": FULL, "layers": panel("#3f4216", "#111203", "#ffe39a"), "cam": PANEL_CAM},
    "shloka_mulberry": {"vb": FULL, "layers": panel("#5c1a4a", "#1a0515", "#ffc8ec"), "cam": PANEL_CAM},
    "takeaway_mulberry": {"vb": FULL, "layers": panel("#4e1540", "#150411", "#ffe3a3"), "cam": PANEL_CAM},
    "shloka_copper": {"vb": FULL, "layers": panel("#7a3b14", "#220d03", "#ffcf9e"), "cam": PANEL_CAM},
    "takeaway_copper": {"vb": FULL, "layers": panel("#6a3211", "#1c0a02", "#ffe7b0"), "cam": PANEL_CAM},
    "shloka_petrol": {"vb": FULL, "layers": panel("#0d4a55", "#021418", "#b8f1f5"), "cam": PANEL_CAM},
    "takeaway_petrol": {"vb": FULL, "layers": panel("#0a3f49", "#011014", "#ffe08a"), "cam": PANEL_CAM},
}
_SCENES = [("tabs_overload", (1.03, 1.10), ((0, -10), (0, 20))), ("phone_forget", (1.04, 1.12), ((-20, 10), (20, -10))),
           ("page_daydream", (1.03, 1.10), ((0, 20), (0, -10))), ("windless_lamp", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_still_lake", (1.03, 1.10), ((0, 10), (0, -20))), ("timer_focus", (1.04, 1.12), ((20, 20), (-20, -10))),
           ("single_tab", (1.02, 1.10), ((0, 0), (0, -20))), ("return_counter", (1.03, 1.10), ((0, 20), (0, -20))),
           ("mirror_critic", (1.04, 1.12), ((0, 10), (0, -10))), ("score_nine", (1.03, 1.12), ((10, -10), (-10, 10))),
           ("cinema_replay", (1.04, 1.10), ((0, -20), (0, 10))), ("temple_steps_dawn", (1.12, 1.03), ((0, -30), (0, 0))),
           ("krishna_rising_steps", (1.03, 1.10), ((-10, 10), (10, -20))), ("mirror_kind", (1.04, 1.12), ((0, -10), (0, 10))),
           ("promise_list", (1.04, 1.12), ((-20, 20), (20, -10))), ("self_hug", (1.03, 1.10), ((0, 20), (0, -20))),
           ("drill_wall", (1.04, 1.12), ((20, 10), (-20, -10))), ("group_chat_storm", (1.02, 1.10), ((0, 0), (0, -20))),
           ("loud_call_train", (1.04, 1.12), ((0, 20), (0, -10))), ("lotus_leaf_rain", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_calm_storm", (1.03, 1.10), ((0, 10), (0, -20))), ("water_plants", (1.04, 1.10), ((20, 20), (-10, -10))),
           ("quiet_talk", (1.03, 1.10), ((0, 20), (0, -20))), ("cafe_bubble", (1.04, 1.12), ((-20, 20), (20, -10))),
           ("binge_tv", (1.03, 1.10), ((0, -10), (0, 20))), ("sugar_crash", (1.04, 1.12), ((20, 20), (-20, -10))),
           ("parcel_pile", (1.04, 1.12), ((-20, 10), (20, -10))), ("floating_diyas", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_inner_light", (1.03, 1.10), ((0, 10), (0, -20))), ("spike_chart", (1.03, 1.10), ((0, 0), (0, -20))),
           ("park_bench_book", (1.04, 1.12), ((0, 20), (0, -10))), ("cook_together", (1.04, 1.10), ((0, 20), (0, -20)))]
for _n, _z, _p in _SCENES:
    assert _n not in V8, f"scene name {_n} already used"
    NEW[_n] = {"vb": FULL, "layers": globals()[_n](), "cam": cam(_z, _p)}
# render only what is new unless ART_ALL=1 (older shots live in build/shots8 / shots7 / ...)
import os as _os
SHOTS = {**V8, **NEW} if _os.environ.get("ART_ALL") else dict(NEW)
ALL = {**V8, **NEW}
