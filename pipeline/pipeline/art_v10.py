"""v10 scene library: everything in art_v9 plus 32 new scenes (6 everyday + 1 sacred + 1 Krishna per reel) and 4 new
panel colour themes (sunset, cobalt, aurora, graphite), for BG 2.48 (same mind in winning and losing), 3.27 (drop the
"I did it all"), 2.71 (fewer cravings, more peace) and 18.48 (every fire has smoke: start anyway)."""
import math
from kit import person, krishna, arjuna, shade
from art_flat import W, H, lin
from art_layers import L, PROC
from art_v4 import FULL, bg_rect, person_layers, hand_pos, glow, text, room, panel, chair
from art_v6 import phone, bubble, sticky, heart, tick, flame, tree, sun_disc, diya, cow
from art_v7 import k_layers, a_layers, cloud, bird, mug, plant, bed, desk, laptop, cam, PANEL_CAM
from art_v8 import window, table, clock_face, star_dots, lotus, big_phone_hand, flame_big
from art_v9 import ALL as V9, monitor, book_open


# ================================================================== helpers
def stars_field(n, seed, region=(0, 0, 1080, 1100), col="#fff"):
    import random
    r = random.Random(seed)
    x0, y0, x1, y1 = region
    return "".join(f'<circle cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.choice([1.5, 2, 2.5, 3.5])}" fill="{col}" opacity="{r.uniform(.4, 1):.2f}"/>' for _ in range(n))


def confetti(seed, n=40, region=(60, 200, 1020, 1100)):
    import random
    r = random.Random(seed)
    cols = ["#ff595e", "#ffca3a", "#8ac926", "#1982c4", "#6a4c93", "#ff924c"]
    x0, y0, x1, y1 = region
    return "".join(f'<rect x="{r.uniform(x0, x1):.0f}" y="{r.uniform(y0, y1):.0f}" width="{r.choice([10, 14, 18])}" height="{r.choice([6, 8])}" '
                   f'fill="{r.choice(cols)}" transform="rotate({r.randint(0, 180)} {r.uniform(x0, x1):.0f} {r.uniform(y0, y1):.0f})"/>' for _ in range(n))


def paper_ball(x, y, r=34, col="#f8f9fa"):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#adb5bd" stroke-width="3"/>'
            f'<path d="M{x-r*.6} {y-r*.2} l{r*.5} {r*.3} l{r*.3} {-r*.5} M{x-r*.2} {y+r*.5} l{r*.4} {-r*.4} l{r*.5} {r*.2}" stroke="#ced4da" stroke-width="3" fill="none"/>')


def guitar(x, y, s=1.0, rot=-30):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-10" y="-260" width="20" height="200" fill="#6b4226"/>'
            '<rect x="-16" y="-290" width="32" height="40" rx="6" fill="#3d2817"/>'
            '<ellipse cx="0" cy="-30" rx="70" ry="60" fill="#d4a373"/><ellipse cx="0" cy="40" rx="90" ry="76" fill="#d4a373"/>'
            '<circle cx="0" cy="0" r="22" fill="#3d2817"/><rect x="-30" y="56" width="60" height="12" fill="#3d2817"/></g>')


def stone(x, y, rx, ry, col):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}"/><ellipse cx="{x-rx*.25:.0f}" cy="{y-ry*.35:.0f}" rx="{rx*.45:.0f}" ry="{ry*.3:.0f}" fill="#fff" opacity=".18"/>'


def tent(x, y, w, h, col):
    return (f'<path d="M{x-w/2} {y} L{x} {y-h} L{x+w/2} {y} Z" fill="{col}"/><path d="M{x-w*.12} {y} L{x} {y-h*.55} L{x+w*.12} {y} Z" fill="{shade(col, .55)}"/>'
            f'<line x1="{x}" y1="{y-h}" x2="{x}" y2="{y-h-50}" stroke="#5c4033" stroke-width="6"/><path d="M{x} {y-h-50} l50 14 l-50 14 Z" fill="#e9c46a"/>')


def banyan(x, base, s=1.0):
    trunk = (f'<path d="M{x-70*s} {base} Q{x-40*s} {base-300*s} {x-30*s} {base-560*s} L{x+30*s} {base-560*s} Q{x+40*s} {base-300*s} {x+80*s} {base} Z" fill="#6b4226"/>'
             + "".join(f'<path d="M{x+dx*s} {base-520*s} Q{x+dx*s*1.05} {base-260*s} {x+dx*s*1.1} {base}" stroke="#7f5539" stroke-width="{6*s:.0f}" fill="none"/>' for dx in (-420, -330, -240, 240, 330, 430)))
    crown = "".join(f'<ellipse cx="{x+dx*s}" cy="{base+dy*s}" rx="{rx*s}" ry="{ry*s}" fill="{c}"/>'
                    for dx, dy, rx, ry, c in [(-300, -640, 260, 150, "#2d6a4f"), (300, -640, 260, 150, "#2d6a4f"), (0, -760, 340, 190, "#40916c"),
                                              (-160, -620, 220, 120, "#40916c"), (180, -600, 220, 120, "#52b788"), (0, -650, 200, 110, "#52b788")])
    return trunk, crown


# ================================================================== reel A: BG 2.48, same mind in winning and losing
def likes_rush():
    bg = bg_rect("lkr", [(0, "#ff6b9a"), (.5, "#c4459b"), (1, "#5a189a")])
    rays = "".join(f'<path d="M540 900 L{540+1400*math.cos(math.radians(a)):.0f} {900+1400*math.sin(math.radians(a)):.0f} L{540+1400*math.cos(math.radians(a+8)):.0f} {900+1400*math.sin(math.radians(a+8)):.0f} Z" fill="#fff" opacity=".07"/>' for a in range(0, 360, 20))
    ph = big_phone_hand("#fff")
    post = ('<rect x="276" y="300" width="528" height="560" rx="20" fill="#90e0ef"/><path d="M276 860 L420 600 L520 720 L640 520 L804 860 Z" fill="#2d6a4f"/>'
            '<path d="M640 520 L600 600 L680 600 Z" fill="#fff"/>' + sun_disc(720, 400, 40, "#fff3b0", "#fff3c4", "lkrs")
            + '<circle cx="320" cy="920" r="26" fill="#ffafcc"/>' + text(360, 930, "you", 30, "#212529", 800, "start"))
    likebar = heart(330, 1000, .8, "#ff006e") + text(400, 1046, "liked by", 30, "#495057", 600, "start")
    counts = [L("c0", text(540, 1150, "♥ 52,000", 72, "#ff006e", 900), pivot=(540, 1125), pop=.5, pulse=(.04, 1, 0)),
              L("c1", text(540, 1220, "+4,800 new followers", 30, "#6c757d", 700), pop=1.2)]
    hs = [L(f"h{i}", heart(x, y, sc, c), drift=(0, -60 - i * 6), alpha=(.3, 1.4 + i * .2)) for i, (x, y, sc, c) in enumerate(
        [(160, 1300, 1.2, "#ff4d6d"), (920, 1200, 1.0, "#ffd6e0"), (140, 800, .8, "#ffd6e0"), (950, 700, 1.3, "#ff4d6d"), (880, 1500, .9, "#fff"), (200, 1600, 1.0, "#fff")])]
    return [L("bg", bg), L("rays", rays, pivot=(540, 900), rotate=6), L("ph", ph), L("post", post), L("likebar", likebar), *counts, *hs,
            PROC("sparks", type="sparks", n=40, color=(255, 230, 250), region=(60, 200, 1020, 1800))]


def rejection_mail():
    bg = room("#2b2d42", "#30334a", "#1d1e2c", 1250) + window(80, 180, 300, 360, "#0b1324", "#3a3f5c", star_dots([(150, 260, 3), (300, 330, 2), (200, 460, 3)]))
    lamp = '<path d="M820 1010 L860 820 L760 760" stroke="#adb5bd" stroke-width="10" fill="none"/><path d="M700 720 L800 700 L780 800 Z" fill="#ffd166"/>' + glow(720, 900, 300, "#ffe8a3", .35, "rml")
    d = desk(1250, "#3d405b", "#6d6875")
    mon = monitor(250, 480, 600, 420, "#f8f9fa",
                  '<rect x="268" y="498" width="564" height="60" fill="#e9ecef"/>' + text(290, 540, "Inbox (1)", 30, "#495057", 800, "start"))
    mail = ('<rect x="300" y="590" width="500" height="280" rx="14" fill="#fff" stroke="#dee2e6" stroke-width="3"/>'
            + text(330, 640, "Re: Your application", 28, "#212529", 800, "start")
            + text(330, 700, "We regret to inform you…", 30, "#d00000", 800, "start")
            + '<rect x="330" y="740" width="420" height="12" rx="6" fill="#e9ecef"/><rect x="330" y="775" width="360" height="12" rx="6" fill="#e9ecef"/><rect x="330" y="810" width="300" height="12" rx="6" fill="#e9ecef"/>')
    F = person(640, 1800, 1.05, pose="sit", expr="sad", shirt="#4361ee", arm_r=-40, arm_l=-30)
    cloudy = cloud(470, 1060, .7, "#4a4e69", .9)
    week = [L(f"w{i}", text(x, y, s, 34, "#8d99ae", 800), pop=1.5 + i * .4, alpha=(.4, 3)) for i, (s, x, y) in enumerate([("MON", 120, 700), ("TUE", 960, 640), ("WED", 980, 1000)])]
    return [L("bg", bg), L("lamp", lamp, alpha=(.8, 3)), L("mon", mon), L("mail", mail, pivot=(550, 730), pop=.4), L("d", d),
            *person_layers(F, "idle"), L("cloudy", cloudy, bobx=(10, 4, 0)), *week]


def mood_coaster():
    bg = bg_rect("mdc", [(0, "#48cae4"), (1, "#caf0f8")])
    pts = [(x, 1050 - 330 * math.sin((x - 40) / 1000 * 2 * math.pi * 1.25)) for x in range(-60, 1160, 20)]
    track = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    rails = (f'<path d="{track}" stroke="#d62828" stroke-width="22" fill="none"/><path d="{track}" stroke="#fcbf49" stroke-width="6" fill="none" transform="translate(0 26)"/>'
             + "".join(f'<line x1="{x:.0f}" y1="{y+20:.0f}" x2="{x:.0f}" y2="1920" stroke="#adb5bd" stroke-width="10"/>' for x, y in pts[::6]))
    ground = '<rect y="1650" width="1080" height="270" fill="#74c69d"/>'
    labels = [("LIKES!", 240, 640, "#2a9d8f", "happy"), ("REJECTED", 640, 1500, "#d00000", "sad"), ("PROMOTED", 900, 600, "#2a9d8f", "happy")]
    def face_emo(x, y, good):
        mouth = f'M{x-26} {y+14} Q{x} {y+40} {x+26} {y+14}' if good else f'M{x-26} {y+30} Q{x} {y+6} {x+26} {y+30}'
        return (f'<circle cx="{x}" cy="{y}" r="60" fill="{"#ffd166" if good else "#a2d2ff"}" stroke="#212529" stroke-width="5"/>'
                f'<circle cx="{x-20}" cy="{y-14}" r="7" fill="#212529"/><circle cx="{x+20}" cy="{y-14}" r="7" fill="#212529"/><path d="{mouth}" stroke="#212529" stroke-width="6" fill="none" stroke-linecap="round"/>')
    tags = [L(f"t{i}", face_emo(x, y - 130 if good == "happy" else y + 130, good == "happy") + text(x, (y - 220) if good == "happy" else (y + 240), s, 40, c, 900),
              pivot=(x, y), pop=.3 + i * .9) for i, (s, x, y, c, good) in enumerate(labels)]
    cx, cy = 440, 1050 - 330 * math.sin((440 - 40) / 1000 * 2 * math.pi * 1.25)
    cart = (f'<g transform="translate({cx:.0f} {cy-40:.0f}) rotate(30)"><rect x="-90" y="-50" width="180" height="70" rx="16" fill="#3a86ff"/>'
            '<circle cx="-50" cy="26" r="18" fill="#212529"/><circle cx="50" cy="26" r="18" fill="#212529"/>'
            '<circle cx="-20" cy="-80" r="34" fill="#c68a5e"/><path d="M-40 -60 L-70 -130 M0 -60 L30 -130" stroke="#ff006e" stroke-width="16" stroke-linecap="round"/>'
            '<ellipse cx="-20" cy="-70" rx="10" ry="12" fill="#7a2e22"/></g>')
    return [L("bg", bg), L("clouds", cloud(200, 250, 1.0) + cloud(820, 330, .8), drift=(14, 0)), L("ground", ground), L("rails", rails), *tags,
            L("cart", cart, pivot=(cx, cy), bob=(26, 1.6, 0), bobx=(14, 1.6, .4))]


def river_cairn():
    sky = bg_rect("rvc", [(0, "#ffb4a2"), (.45, "#ffcdb2"), (.6, "#fde2e4"), (1, "#6d6875")])
    sun = sun_disc(540, 860, 110, "#fff1c1", "#ffe5b4", "rvcs")
    far = '<path d="M0 900 Q200 820 380 880 Q560 800 760 870 Q920 820 1080 880 L1080 960 L0 960 Z" fill="#b5838d" opacity=".7"/>'
    temple = '<path d="M820 880 L850 760 L880 880 Z M860 760 l0 -40" fill="#6d597a" stroke="#6d597a" stroke-width="5"/><rect x="800" y="860" width="100" height="30" fill="#6d597a"/>'
    water = f'<defs>{lin("rvcw", [(0, "#e5989b"), (1, "#355070")])}</defs><rect y="950" width="1080" height="970" fill="url(#rvcw)"/>'
    refl = '<rect x="470" y="960" width="140" height="500" fill="#fff1c1" opacity=".25"/>'
    rock = '<path d="M180 1700 Q540 1520 900 1700 L960 1920 L120 1920 Z" fill="#495057"/><path d="M260 1680 Q540 1560 820 1680" stroke="#6c757d" stroke-width="8" fill="none"/>'
    stones = [("s1", stone(540, 1580, 200, 60, "#6c757d")), ("s2", stone(540, 1480, 150, 50, "#868e96")), ("s3", stone(540, 1395, 110, 40, "#adb5bd")),
              ("s4", stone(540, 1325, 75, 32, "#ced4da")), ("s5", stone(540, 1270, 46, 24, "#dee2e6"))]
    lay = [L(k, v, pivot=(540, 1580 - i * 90), pop=.2 + i * .45) for i, (k, v) in enumerate(stones)]
    dy = diya(540, 1240, .8)
    return [L("sky", sky), L("sun", sun, pivot=(540, 860), pulse=(.03, 4, 0)), L("far", far), L("temple", temple), L("water", water), L("refl", refl, alpha=(.5, 3)),
            PROC("ripples", type="ripples", center=(540, 1200)), L("birds", bird(240, 420, 1.4) + bird(330, 470, 1) + bird(760, 380, 1.2), drift=(18, -4)),
            L("rock", rock), *lay, L("dy", dy, pop=2.6), L("fl", flame(540, 1205, .8), pivot=(540, 1225), sway=(5, 1.2, 0), pop=2.7)]


def krishna_horizon():
    sky = bg_rect("khz", [(0, "#3a0ca3"), (.45, "#f72585"), (.7, "#ff9e00"), (1, "#7b2cbf")])
    sun = sun_disc(540, 1150, 170, "#fff3b0", "#ffd166", "khzs")
    banners = "".join(f'<line x1="{x}" y1="1180" x2="{x}" y2="{1180-h}" stroke="#240046" stroke-width="5"/><path d="M{x} {1180-h} l{40*d} 12 l{-40*d} 14 Z" fill="#240046"/>' for x, h, d in [(80, 160, 1), (160, 120, 1), (230, 180, 1), (860, 150, -1), (930, 190, -1), (1010, 130, -1)])
    hill = '<path d="M-100 1300 Q540 1120 1180 1300 L1180 1920 L-100 1920 Z" fill="#3c096c"/><path d="M-100 1480 Q540 1380 1180 1480 L1180 1920 L-100 1920 Z" fill="#240046"/>'
    wheel = ('<g transform="translate(880 1420)"><circle r="150" fill="none" stroke="#10002b" stroke-width="22"/><circle r="26" fill="#10002b"/>'
             + "".join(f'<line x1="0" y1="0" x2="{150*math.cos(math.radians(a)):.0f}" y2="{150*math.sin(math.radians(a)):.0f}" stroke="#10002b" stroke-width="12"/>' for a in range(0, 360, 30)) + '</g>')
    K = krishna(470, 1720, 1.0, pose="bless")
    A = arjuna(760, 1740, .8, flip=True)
    halo = glow(470, 1180, 300, "#fff3b0", .6, "khzh")
    return [L("sky", sky), L("sun", sun, pivot=(540, 1150), pulse=(.03, 4, 0)), L("banners", banners, bobx=(3, 3, 0)), L("hill", hill),
            L("wheel", wheel), L("halo", halo, pivot=(470, 1180), pulse=(.06, 3, 0)), *a_layers(A), *k_layers(K, (470, 1720)),
            PROC("sparks", type="sparks", n=34, color=(255, 230, 170), region=(200, 700, 900, 1700))]


def free_throw():
    bg = bg_rect("frt", [(0, "#1b263b"), (1, "#0d1b2a")])
    lights = "".join(glow(x, 120, 220, "#fff8e1", .5, f"frl{i}") for i, x in enumerate((180, 540, 900)))
    crowd = "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="{c}"/><rect x="{x-36}" y="{y+28}" width="72" height="80" rx="30" fill="{c}"/>'
                    for y, row in [(560, range(40, 1100, 90)), (680, range(85, 1100, 90))] for x, c in zip(row, ["#415a77", "#778da9", "#415a77", "#5c677d"] * 4))
    floor = '<path d="M0 1200 L1080 1200 L1080 1920 L0 1920 Z" fill="#c68b59"/>' + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#b07548" stroke-width="3"/>' for y in range(1240, 1920, 60))
    key = '<path d="M300 1200 L780 1200 L860 1920 L220 1920 Z" fill="#e76f51" opacity=".45"/><path d="M220 1700 Q540 1820 860 1700" stroke="#fff" stroke-width="8" fill="none"/>'
    hoop = ('<rect x="380" y="300" width="320" height="210" rx="8" fill="#fff" fill-opacity=".9" stroke="#adb5bd" stroke-width="6"/><rect x="480" y="380" width="120" height="90" fill="none" stroke="#e63946" stroke-width="6"/>'
            '<ellipse cx="540" cy="520" rx="80" ry="16" fill="none" stroke="#f77f00" stroke-width="10"/>'
            + "".join(f'<line x1="{470+i*20}" y1="524" x2="{490+i*12}" y2="620" stroke="#fff" stroke-width="3"/>' for i in range(8)))
    F = person(540, 1820, 1.15, pose="stand", expr="focused", shirt="#e63946", arm_r=-170, arm_l=170)
    hc = F.piv["head_c"]
    ballsvg = f'<circle cx="{hc[0]}" cy="{hc[1]-170}" r="56" fill="#f77f00"/><path d="M{hc[0]-56} {hc[1]-170} L{hc[0]+56} {hc[1]-170} M{hc[0]} {hc[1]-226} L{hc[0]} {hc[1]-114}" stroke="#7f3b00" stroke-width="5"/>'
    meter = ('<rect x="80" y="840" width="60" height="300" rx="30" fill="#212529"/>' + text(110, 820, "😐", 50, "#fff"))
    return [L("bg", bg), L("lights", lights, alpha=(.7, 3)), L("crowd", crowd, bob=(5, .7, 0)), L("floor", floor), L("key", key), L("hoop", hoop),
            *person_layers(F, "idle", extra={"arm_r": {"pivot": F.piv["arm_r"], "sway": (2, 2, 0)}, "arm_l": {"pivot": F.piv["arm_l"], "sway": (2, 2, 0)}}),
            L("ball", ballsvg, bob=(10, 2, 0))]


def win_loss_journal():
    bg = bg_rect("wlj", [(0, "#d8e2dc"), (1, "#b7c4bd")])
    tbl = '<rect x="0" y="0" width="1080" height="1920" fill="#a68a64"/>' + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y+40}" stroke="#936639" stroke-width="4" opacity=".5"/>' for y in range(60, 1920, 140))
    book = ('<rect x="90" y="470" width="900" height="900" rx="20" fill="#3a5a40"/><rect x="110" y="490" width="420" height="860" rx="10" fill="#fefae0"/><rect x="550" y="490" width="420" height="860" rx="10" fill="#fefae0"/>'
            '<line x1="540" y1="490" x2="540" y2="1350" stroke="#588157" stroke-width="10"/>'
            + "".join(f'<line x1="140" y1="{y}" x2="500" y2="{y}" stroke="#e9edc9" stroke-width="3"/><line x1="580" y1="{y}" x2="940" y2="{y}" stroke="#e9edc9" stroke-width="3"/>' for y in range(640, 1330, 60)))
    head = text(320, 590, "Today's win", 44, "#2a9d8f", 900) + text(760, 590, "Today's lesson", 44, "#bc6c25", 900)
    lw = [L(f"l{i}", text(x, y, s, 34, "#3d405b", 700, "start"), wipe=(.4 + i * .7, .6)) for i, (s, x, y) in enumerate(
        [("Finished the report", 150, 690), ("Lost the pitch", 590, 690), ("Ran 5 km", 150, 810), ("Ask earlier", 590, 810), ("Called mom", 150, 930), ("Rest, then retry", 590, 930)])]
    tk = tick(470, 1120, 1.4, "#2a9d8f", 14)
    bulb = '<circle cx="760" cy="1110" r="46" fill="#ffd166"/><rect x="738" y="1150" width="44" height="36" rx="8" fill="#adb5bd"/>' + glow(760, 1110, 140, "#ffd166", .5, "wljb")
    pen = '<g transform="rotate(35 900 1500)"><rect x="880" y="1300" width="40" height="320" rx="14" fill="#1d3557"/><path d="M880 1620 L900 1680 L920 1620 Z" fill="#f1faee"/></g>'
    tea = mug(200, 1650, "#e76f51")
    return [L("bg", bg), L("tbl", tbl), L("book", book), L("head", head), *lw, L("tk", tk, pivot=(470, 1110), pop=2.2), L("bulb", bulb, pivot=(760, 1110), pop=2.8, pulse=(.04, 2, 0)),
            L("pen", pen, pivot=(900, 1680), bobx=(16, 1.2, 0)), L("tea", tea)]


def surf_wave():
    sky = bg_rect("srf", [(0, "#ffd6a5"), (.5, "#fdffb6"), (1, "#caffbf")])
    sun = sun_disc(820, 360, 90, "#fff3b0", "#ffe8a3", "srfs")
    sea = f'<defs>{lin("srfw", [(0, "#00b4d8"), (1, "#03045e")])}</defs><rect y="860" width="1080" height="1060" fill="url(#srfw)"/>'
    wave = ('<path d="M-100 1300 Q200 700 560 820 Q760 880 700 1000 Q640 1080 560 1000 Q620 940 560 900 Q300 840 160 1300 Z" fill="#0077b6"/>'
            '<path d="M560 820 Q760 880 700 1000 Q640 1080 560 1000" stroke="#caf0f8" stroke-width="22" fill="none" stroke-linecap="round"/>')
    foam = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".85"/>' for x, y, r in [(600, 990, 16), (640, 1010, 12), (690, 970, 14), (720, 920, 10), (540, 880, 12)])
    swell = '<path d="M-100 1400 Q270 1340 540 1400 T1180 1400 L1180 1920 L-100 1920 Z" fill="#0096c7" opacity=".7"/>'
    F = person(620, 1430, 1.0, pose="stand", expr="happy", shirt="#ff6b35", arm_r=-100, arm_l=100)
    board = '<ellipse cx="640" cy="1440" rx="230" ry="30" fill="#ffbe0b" transform="rotate(-8 640 1440)"/><line x1="420" y1="1470" x2="860" y2="1410" stroke="#fb5607" stroke-width="8"/>'
    grp = person_layers(F, "happy")
    return [L("sky", sky), L("sun", sun, pivot=(820, 360), pulse=(.03, 4, 0)), L("birds", bird(200, 400, 1.2) + bird(280, 460, .9), drift=(14, 0)), L("sea", sea),
            L("wave", wave, pivot=(400, 1300), sway=(1.5, 4, 0)), L("foam", foam, drift=(-8, 6), alpha=(.4, 1.6)), L("board", board, pivot=(640, 1440), sway=(4, 2.4, 0), bob=(14, 2.4, 0)),
            *[{**g, "anim": {**g["anim"], "bob": (14, 2.4, 0)}} for g in grp], L("swell", swell, bobx=(30, 4, 0)),
            PROC("spray", type="sparks", n=30, color=(240, 250, 255), region=(380, 900, 900, 1500))]


# ================================================================== reel B: BG 3.27, drop the "I did it all"
def credit_grab():
    bg = room("#e9ecef", "#dee2e6", "#adb5bd", 1300)
    screen = ('<rect x="380" y="200" width="620" height="420" rx="12" fill="#fff" stroke="#495057" stroke-width="8"/>' + text(690, 270, "Project: SUCCESS", 40, "#2a9d8f", 900)
              + "".join(f'<rect x="{450+i*120}" y="{560-h}" width="80" height="{h}" fill="#4cc9f0"/>' for i, h in enumerate([80, 140, 200, 280])))
    arrow = '<path d="M450 520 L870 300" stroke="#2a9d8f" stroke-width="12" stroke-linecap="round"/><path d="M870 300 l-50 4 l24 40 Z" fill="#2a9d8f"/>'
    spot = '<path d="M260 0 L60 1700 L480 1700 Z" fill="#fff3b0" opacity=".35"/>'
    P = person(270, 1640, 1.05, pose="stand", expr="happy", shirt="#ffb703", arm_r=-140, arm_l=40)
    say = bubble(330, 640, 520, 120, ["I did all of this!"], "#fb8500", "#fb8500", 44)
    tbl = '<rect x="380" y="1420" width="700" height="40" rx="10" fill="#6c757d"/><rect x="380" y="1460" width="700" height="460" fill="#495057"/>'
    team = [person(x, 1600, .78, pose="sit", expr=e, shirt=c, sex=sx, flip=True, arm_r=-60, arm_l=-40) for x, e, c, sx in [(560, "worried", "#8ecae6", "f"), (790, "neutral", "#90be6d", "m"), (1010, "sad", "#cdb4db", "f")]]
    tl = []
    for i, T in enumerate(team):
        tl += person_layers(T, "idle", prefix=f"t{i}", t0=i * .5)
    return [L("bg", bg), L("screen", screen), L("arrow", arrow, wipe=(.2, .8)), L("spot", spot, alpha=(.75, 2)), *tl, L("tbl", tbl),
            *person_layers(P, "happy"), L("say", say, pivot=(330, 640), pop=.5)]


def unseen_helpers():
    bg = bg_rect("unh", [(0, "#14213d"), (1, "#000814")])
    ped = '<rect x="390" y="1300" width="300" height="360" rx="10" fill="#495057"/><rect x="360" y="1270" width="360" height="40" rx="8" fill="#6c757d"/>'
    trophy = ('<path d="M450 980 L630 980 Q630 1150 540 1170 Q450 1150 450 980 Z" fill="#ffc300"/><path d="M450 1010 Q380 1010 390 1070 Q400 1110 455 1110" stroke="#ffc300" stroke-width="16" fill="none"/>'
              '<path d="M630 1010 Q700 1010 690 1070 Q680 1110 625 1110" stroke="#ffc300" stroke-width="16" fill="none"/><rect x="520" y="1170" width="40" height="60" fill="#ffd60a"/><rect x="470" y="1225" width="140" height="45" rx="8" fill="#ffd60a"/>'
              + text(540, 1080, "1", 70, "#b08900", 900))
    spot = glow(540, 1100, 380, "#ffd60a", .45, "unhs")
    ghosts = [(180, 1650, "late nights", "#bde0fe"), (900, 1650, "the team", "#caffbf"), (190, 900, "a mentor", "#ffc8dd"), (890, 900, "a lucky break", "#fdffb6")]
    gl = []
    for i, (x, y, lab, c) in enumerate(ghosts):
        body = (f'<g opacity=".85"><circle cx="{x}" cy="{y-390}" r="62" fill="none" stroke="{c}" stroke-width="6" stroke-dasharray="14 10"/>'
                f'<path d="M{x-90} {y-60} Q{x-90} {y-300} {x} {y-310} Q{x+90} {y-300} {x+90} {y-60} Z" fill="none" stroke="{c}" stroke-width="6" stroke-dasharray="14 10"/></g>'
                + text(x, y, lab, 40, c, 800))
        gl.append(L(f"g{i}", body, pop=.5 + i * .6, alpha=(.55, 2.4 + i * .3)))
    return [L("bg", bg), L("stars", stars_field(50, 3, (0, 0, 1080, 800))), L("spot", spot, pivot=(540, 1100), pulse=(.05, 3, 0)), L("ped", ped), L("trophy", trophy, pivot=(540, 1120), bob=(6, 3, 0)),
            *gl, PROC("tw", type="twinkle", n=40, color=(255, 240, 200), region=(0, 0, 1080, 1900))]


def blame_cloud():
    bg = bg_rect("blc", [(0, "#f8edeb"), (1, "#fec5bb")])
    city = "".join(f'<rect x="{x}" y="{1300-h}" width="{w}" height="{h}" fill="#e8c2ca"/>' for x, w, h in [(0, 160, 420), (170, 120, 600), (300, 200, 380), (520, 140, 520), (680, 180, 440), (880, 200, 620)])
    street = '<rect y="1300" width="1080" height="620" fill="#d8bfd8"/><rect y="1600" width="1080" height="20" fill="#c9a9c9"/>'
    F = person(540, 1780, 1.1, pose="stand", expr="worried", shirt="#6c757d", arm_r=-10, arm_l=10, head_tilt=10)
    hc = F.piv["head_c"]
    cl = cloud(hc[0], hc[1] - 210, 1.2, "#495057", 1)
    bolt = f'<path d="M{hc[0]+40} {hc[1]-170} l-30 70 l30 0 l-24 70 l60 -96 l-30 0 l22 -44 Z" fill="#ffd60a"/>'
    folder = '<rect x="660" y="1400" width="200" height="150" rx="10" fill="#e63946"/>' + text(760, 1490, "FAILED", 36, "#fff", 900)
    thoughts = [L(f"th{i}", text(x, y, s, 38, "#6c757d", 800), pop=.4 + i * .7, alpha=(.5, 2)) for i, (s, x, y) in enumerate([("all my fault", 230, 520), ("only me", 850, 620), ("I ruined it", 260, 760)])]
    return [L("bg", bg), L("city", city), L("street", street), *person_layers(F, "nervous"), L("folder", folder, pivot=(760, 1475), pop=.2),
            L("cl", cl, bobx=(8, 3, 0)), L("bolt", bolt, alpha=(0, .9)), PROC("rain", type="rain", n=40, color=(80, 90, 110), region=(hc[0] - 150, hc[1] - 160, hc[0] + 150, 1800)), *thoughts]


def guna_loom():
    bg = bg_rect("gnl", [(0, "#3d1f0d"), (1, "#1a0d05")])
    lamp = glow(540, 500, 600, "#ffb347", .3, "gnlg")
    frame = ('<rect x="160" y="380" width="40" height="1300" fill="#8b5a2b"/><rect x="880" y="380" width="40" height="1300" fill="#8b5a2b"/>'
             '<rect x="140" y="380" width="800" height="40" rx="10" fill="#a0522d"/><rect x="140" y="1300" width="800" height="40" rx="10" fill="#a0522d"/>')
    warp = "".join(f'<line x1="{x}" y1="420" x2="{x}" y2="1300" stroke="#f1e3c8" stroke-width="3" opacity=".7"/>' for x in range(220, 870, 20))
    cols = ["#fdfcdc", "#e63946", "#1d3557"]
    cloth = "".join(f'<rect x="210" y="{1290-i*24}" width="660" height="22" fill="{cols[i%3]}"/>' for i in range(22))
    pattern = "".join(f'<path d="M{x} {y} l20 -20 l20 20 l-20 20 Z" fill="#ffd166" opacity=".8"/>' for x in range(240, 840, 80) for y in (1060, 1180))
    threads = [L(f"th{i}", f'<path d="M{100+i*30} 1900 Q{300+i*120} 1500 540 {1000-i*20}" stroke="{c}" stroke-width="10" fill="none" stroke-linecap="round"/>', wipe_up=(.2 + i * .4, 1.2)) for i, c in enumerate(cols)]
    shuttle = '<path d="M380 1000 L700 1000 L740 1020 L700 1040 L380 1040 L340 1020 Z" fill="#d4a373" stroke="#6b4226" stroke-width="4"/>'
    labels = text(240, 260, "sattva", 40, "#fdfcdc", 800) + text(540, 230, "rajas", 40, "#ff8a8a", 800) + text(840, 260, "tamas", 40, "#8fb3ff", 800)
    return [L("bg", bg), L("lamp", lamp, pivot=(540, 500), pulse=(.05, 3, 0)), L("frame", frame), L("warp", warp), L("cloth", cloth, wipe_up=(0, 2.5)), L("pattern", pattern, alpha=(.6, 3)),
            *threads, L("shuttle", shuttle, bobx=(150, 2.2, 0)), L("labels", labels, pop=1.2), PROC("dust", type="dust", n=26, color=(255, 210, 150), region=(100, 200, 980, 1800))]


def krishna_banyan():
    sky = bg_rect("kbn", [(0, "#ffe5b4"), (.6, "#ffd6a5"), (1, "#bc6c25")])
    sun = sun_disc(860, 480, 70, "#fff3b0", "#fff3c4", "kbns")
    trunk, crown = banyan(540, 1500, 1.0)
    ground = '<path d="M-100 1480 Q540 1430 1180 1480 L1180 1920 L-100 1920 Z" fill="#a98467"/><path d="M-100 1600 Q540 1560 1180 1600 L1180 1920 L-100 1920 Z" fill="#8d6e53"/>'
    K = krishna(400, 1720, 1.0, pose="bless")
    A = arjuna(780, 1740, .8, flip=True)
    orbs = [L(f"o{i}", f'<circle cx="{x}" cy="{y}" r="34" fill="{c}"/>' + glow(x, y, 90, c, .6, f"kbo{i}"), pivot=(x, y), bob=(14, 2.4, i * .8), pop=.6 + i * .4)
            for i, (x, y, c) in enumerate([(200, 1000, "#fdfcdc"), (300, 900, "#ff4d4d"), (420, 860, "#3a0ca3")])]
    return [L("sky", sky), L("sun", sun, pivot=(860, 480), pulse=(.03, 4, 0)), L("crown", crown, pivot=(540, 900), sway=(.6, 5, 0)), L("trunk", trunk), L("ground", ground),
            *a_layers(A), *k_layers(K, (400, 1720)), *orbs, PROC("leaves", type="dust", n=20, color=(120, 180, 90), region=(60, 600, 1020, 1500))]


def team_highfive():
    bg = room("#caf0f8", "#ade8f4", "#90e0ef", 1500)
    banner = '<path d="M120 300 L960 300 L920 380 L960 460 L120 460 L160 380 Z" fill="#ef476f"/>' + text(540, 405, "WE did it!", 70, "#fff", 900)
    A = person(330, 1780, 1.05, pose="stand", expr="happy", shirt="#118ab2", arm_r=-150, arm_l=20)
    B = person(750, 1780, 1.05, pose="stand", expr="happy", shirt="#06d6a0", sex="f", arm_r=-150, arm_l=20, flip=True)
    C = person(540, 1760, .78, pose="stand", expr="happy", shirt="#ffd166", sex="f", style="bun", arm_r=-120, arm_l=120)
    burst = "".join(f'<line x1="{540+50*math.cos(math.radians(a)):.0f}" y1="{1000+50*math.sin(math.radians(a)):.0f}" x2="{540+120*math.cos(math.radians(a)):.0f}" y2="{1000+120*math.sin(math.radians(a)):.0f}" stroke="#ffd60a" stroke-width="12" stroke-linecap="round"/>' for a in range(0, 360, 30))
    return [L("bg", bg), L("banner", banner, wipe=(.2, .8)), *person_layers(C, "happy", prefix="c"), *person_layers(A, "happy", prefix="a"), *person_layers(B, "happy", prefix="b"),
            L("burst", burst, pivot=(540, 1000), pop=.8, pulse=(.08, .8, 0)), L("conf", confetti(7, 50), drift=(0, 40), alpha=(.6, 2))]


def relay_baton():
    bg = bg_rect("rlb", [(0, "#90e0ef"), (.5, "#caf0f8"), (1, "#caf0f8")])
    stands = '<rect y="520" width="1080" height="300" fill="#8d99ae"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/>' for y in (580, 640, 700, 760) for x, c in zip(range(20, 1100, 40), ["#e63946", "#ffd166", "#06d6a0", "#118ab2", "#f4a261"] * 6))
    track = '<rect y="820" width="1080" height="1100" fill="#e76f51"/>'
    lanes = "".join(f'<line x1="-200" y1="{y}" x2="1300" y2="{y}" stroke="#fff" stroke-width="8"/>' for y in (900, 1250, 1650))
    ticks = "".join(f'<rect x="{x}" y="1440" width="60" height="12" fill="#fff" opacity=".8"/>' for x in range(-400, 2200, 200))
    A = person(380, 1640, 1.0, pose="run", expr="focused", shirt="#3a86ff", arm_r=-80, arm_l=40)
    B = person(760, 1640, 1.0, pose="run", expr="happy", shirt="#ff006e", sex="f", arm_r=-30, arm_l=60, flip=True)
    hx, hy = hand_pos(A, "arm_r", -80)
    baton = f'<rect x="{hx-10}" y="{hy-50}" width="20" height="100" rx="8" fill="#ffbe0b" transform="rotate(70 {hx} {hy})"/>'
    return [L("bg", bg), L("stands", stands, bob=(3, .6, 0)), L("track", track), L("lanes", lanes), L("ticks", ticks, drift=(-180, 0)),
            *person_layers(A, "run", prefix="a"), *person_layers(B, "run", prefix="b", t0=.3), L("baton", baton, bob=(8, .31, 0)),
            L("speed", "".join(f'<line x1="{60}" y1="{y}" x2="{220}" y2="{y}" stroke="#fff" stroke-width="6" stroke-linecap="round"/>' for y in (1150, 1250, 1350)), alpha=(.2, .6))]


def stargazer_small():
    sky = bg_rect("stg", [(0, "#03045e"), (.6, "#023e8a"), (1, "#0077b6")])
    milky = f'<defs>{lin("stgm", [(0, "#03045e"), (.5, "#cdb4db"), (1, "#03045e")], 0, 0, 1, 0)}</defs><rect x="-300" y="300" width="1700" height="260" fill="url(#stgm)" opacity=".35" transform="rotate(-25 540 430)"/>'
    stars = stars_field(160, 11, (0, 0, 1080, 1400))
    shoot = '<path d="M820 200 L540 380" stroke="#fff" stroke-width="5" stroke-linecap="round"/><circle cx="540" cy="380" r="7" fill="#fff"/>'
    hill = '<path d="M-100 1500 Q400 1300 1180 1520 L1180 1920 L-100 1920 Z" fill="#001233"/>'
    F = person(560, 1500, .55, pose="sit", expr="calm", shirt="#ffb703", arm_r=20, arm_l=-20)
    small = text(540, 1720, "one small part of something vast", 40, "#caf0f8", 700)
    return [L("sky", sky), L("milky", milky, alpha=(.6, 5)), L("stars", stars), PROC("tw", type="twinkle", n=70, color=(255, 255, 255), region=(0, 0, 1080, 1300)),
            L("shoot", shoot, wipe=(1.2, .6)), L("hill", hill), *person_layers(F, "idle"), L("small", small, pop=1.6)]


# ================================================================== reel C: BG 2.71, fewer cravings, more peace
def cart_more():
    bg = bg_rect("ctm", [(0, "#ffd60a"), (1, "#ffc300")])
    ph = big_phone_hand("#f8f9fa")
    head = '<rect x="256" y="276" width="568" height="120" rx="48" fill="#3a0ca3"/>' + text(320, 350, "ShopNow", 40, "#fff", 900, "start")
    cart = '<path d="M680 310 l20 0 l20 60 l70 0 l14 -44 l-96 0" stroke="#fff" stroke-width="8" fill="none" stroke-linejoin="round"/><circle cx="728" cy="384" r="9" fill="#fff"/><circle cx="782" cy="384" r="9" fill="#fff"/>'
    items = [("Sneakers", "#ef476f"), ("Headphones", "#118ab2"), ("Smart watch", "#06d6a0"), ("Another hoodie", "#8338ec")]
    il = []
    for i, (n, c) in enumerate(items):
        y = 440 + i * 260
        il.append(L(f"i{i}", f'<rect x="286" y="{y}" width="508" height="230" rx="24" fill="#fff" stroke="#e9ecef" stroke-width="4"/><rect x="306" y="{y+20}" width="190" height="190" rx="20" fill="{c}"/>'
                    + text(520, y + 80, n, 34, "#212529", 800, "start") + f'<rect x="520" y="{y+130}" width="250" height="64" rx="32" fill="#3a0ca3"/>' + text(645, y + 172, "Add to cart", 28, "#fff", 800),
                    slide=(.2 + i * .6, 0, 300)))
    badges = [L(f"b{i}", f'<circle cx="800" cy="300" r="34" fill="#e63946"/>' + text(800, 314, str(i + 1), 36, "#fff", 900), pivot=(800, 300), pop=.5 + i * .6) for i in range(4)]
    return [L("bg", bg), L("ph", ph), *il, L("head", head), L("cart", cart), *badges]


def phone_week():
    left = '<rect width="540" height="1920" fill="#fff3b0"/>'
    right = '<rect x="540" width="540" height="1920" fill="#dee2e6"/>'
    div = '<line x1="540" y1="0" x2="540" y2="1920" stroke="#212529" stroke-width="8"/>'
    lab = text(270, 330, "Day 1", 70, "#e85d04", 900) + text(810, 330, "Day 7", 70, "#6c757d", 900)
    A = person(270, 1600, .95, pose="stand", expr="happy", shirt="#f48c06", arm_r=-120, arm_l=10)
    hx, hy = hand_pos(A, "arm_r", -120)
    newph = phone(hx, hy - 40, 90, 160, "#4cc9f0")
    sparkle = "".join(f'<path d="M{x} {y-24} L{x+7} {y-7} L{x+24} {y} L{x+7} {y+7} L{x} {y+24} L{x-7} {y+7} L{x-24} {y} L{x-7} {y-7} Z" fill="#ffba08"/>' for x, y in [(hx - 90, hy - 140), (hx + 80, hy - 100), (hx + 20, hy - 200)])
    B = person(880, 1600, .95, pose="sit", expr="neutral", shirt="#adb5bd", arm_r=-20, arm_l=-10, flip=True)
    tb = '<rect x="580" y="1300" width="300" height="24" rx="8" fill="#6c757d"/><rect x="600" y="1324" width="18" height="276" fill="#495057"/>'
    oldph = phone(700, 1286, 110, 30, "#495057")
    meh = text(810, 900, "meh.", 60, "#495057", 900)
    want = bubble(810, 620, 380, 110, ["the NEW one…"], "#e85d04", "#e85d04", 36)
    return [L("left", left), L("right", right), L("lab", lab), *person_layers(A, "happy", prefix="a"), L("newph", newph), L("sparkle", sparkle, alpha=(.2, 1)),
            L("tb", tb), L("oldph", oldph), *person_layers(B, "idle", prefix="b"), L("meh", meh, pop=1.2), L("want", want, pivot=(810, 620), pop=2.2), L("div", div)]


def wishlist_scroll():
    bg = room("#22223b", "#2a2a48", "#4a4e69", 1450)
    b = bed(60, 1500, 960, "#9a8c98", "#f2e9e4")
    F = person(560, 1640, 1.0, pose="sit", expr="worried", shirt="#c9ada7", arm_r=-70, arm_l=-60)
    hx, hy = hand_pos(F, "arm_r", -70)
    ph = phone(hx, hy - 30, 60, 100, "#a0c4ff")
    glowp = glow(hx, hy - 30, 260, "#a0c4ff", .35, "wlsg")
    things = [("🚗", "a car"), ("⌚", "a watch"), ("👟", "new shoes"), ("🏠", "a bigger home"), ("📱", "next phone")]
    pts = [(230, 560), (820, 520), (300, 860), (800, 840), (540, 330)]
    tl = []
    for i, ((ic, lab), (x, y)) in enumerate(zip(things, pts)):
        tl.append(L(f"w{i}", f'<circle cx="{x}" cy="{y}" r="110" fill="#fff" fill-opacity=".92"/>' + text(x, y + 20, ic, 90, "#000") + text(x, y + 160, lab, 34, "#f2e9e4", 800),
                    pivot=(x, y), pop=.3 + i * .5, bob=(8, 3, i * .4)))
    dots = "".join(f'<circle cx="{hx-110+i*40}" cy="{hy-170+i*-40}" r="{10+i*5}" fill="#fff" opacity=".8"/>' for i in range(3))
    return [L("bg", bg), L("b", b), L("glowp", glowp, alpha=(.7, 2)), *person_layers(F, "idle"), L("ph", ph), L("dots", dots), *tl]


def offering_palms():
    bg = bg_rect("ofp", [(0, "#590d22"), (.6, "#800f2f"), (1, "#2b0a14")])
    arch = '<path d="M140 1920 L140 600 Q540 140 940 600 L940 1920" stroke="#ffb703" stroke-width="10" fill="none" opacity=".4"/><path d="M200 1920 L200 640 Q540 240 880 640 L880 1920" stroke="#ffb703" stroke-width="4" fill="none" opacity=".3"/>'
    g = glow(540, 960, 520, "#ffd166", .45, "ofpg")
    hands = ('<path d="M300 1150 Q280 1300 420 1360 L540 1380 L540 1250 Q420 1240 360 1120 Z" fill="#c68a5e"/>'
             '<path d="M780 1150 Q800 1300 660 1360 L540 1380 L540 1250 Q660 1240 720 1120 Z" fill="#b5754d"/>'
             '<path d="M300 1150 Q330 1100 370 1130 M780 1150 Q750 1100 710 1130" stroke="#9c6644" stroke-width="6" fill="none"/>'
             '<rect x="340" y="1360" width="160" height="380" rx="70" fill="#c68a5e"/><rect x="580" y="1360" width="160" height="380" rx="70" fill="#b5754d"/>'
             '')
    dy = diya(540, 1230, 1.6)
    fl = flame(540, 1170, 1.6)
    petals = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="9" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, r, c in
                     [(200, 300, 20, "#ff8fab"), (400, 200, 70, "#ffb703"), (700, 260, 120, "#ff8fab"), (900, 400, 40, "#ffb703"), (300, 600, 80, "#ffb703"), (820, 700, 10, "#ff8fab"), (560, 480, 150, "#ffffff")])
    open_txt = text(540, 520, "hold lightly", 54, "#ffe8d6", 800)
    return [L("bg", bg), L("arch", arch), L("g", g, pivot=(540, 960), pulse=(.06, 3, 0)), L("petals", petals, drift=(4, 50), alpha=(.6, 3)), L("hands", hands, bob=(4, 3, 0)),
            L("dy", dy, bob=(4, 3, 0)), L("fl", fl, pivot=(540, 1200), sway=(5, 1.1, 0), bob=(4, 3, 0)), L("open_txt", open_txt, pop=1.5),
            PROC("sparks", type="sparks", n=40, color=(255, 220, 150), region=(200, 500, 880, 1300))]


def krishna_riverbank():
    sky = bg_rect("krb", [(0, "#0b132b"), (.55, "#1c2541"), (1, "#3a506b")])
    moon = glow(800, 360, 260, "#fefae0", .45, "krbm") + '<circle cx="800" cy="360" r="80" fill="#fefae0"/>'
    stars = stars_field(70, 21, (0, 0, 1080, 900))
    far = '<path d="M0 1000 Q300 930 560 980 Q820 920 1080 990 L1080 1040 L0 1040 Z" fill="#1b263b"/>'
    river = f'<defs>{lin("krbr", [(0, "#3a506b"), (1, "#0b132b")])}</defs><path d="M0 1030 L1080 1030 L1080 1400 Q540 1330 0 1420 Z" fill="url(#krbr)"/>'
    mrefl = '<ellipse cx="800" cy="1150" rx="60" ry="14" fill="#fefae0" opacity=".5"/><ellipse cx="800" cy="1210" rx="40" ry="10" fill="#fefae0" opacity=".35"/>'
    bank = '<path d="M-100 1400 Q540 1310 1180 1420 L1180 1920 L-100 1920 Z" fill="#2d6a4f"/><path d="M-100 1560 Q540 1500 1180 1580 L1180 1920 L-100 1920 Z" fill="#1b4332"/>'
    K = krishna(430, 1880, .9, pose="flute")
    A = arjuna(800, 1880, .72, flip=True)
    c = cow(150, 1520, .7)
    notes = [L(f"n{i}", text(x, y, s, 54, "#ffd166", 900), drift=(10, -40), alpha=(.2, 2 + i * .3)) for i, (s, x, y) in enumerate([("♪", 640, 1060), ("♫", 720, 960), ("♪", 600, 880)])]
    return [L("sky", sky), L("stars", stars), L("moon", moon, pivot=(800, 360), pulse=(.03, 4, 0)), L("far", far), L("river", river), L("mrefl", mrefl, alpha=(.4, 2)),
            PROC("ripples", type="ripples", center=(500, 1200)), L("bank", bank), L("c", c), *a_layers(A), *k_layers(K, (430, 1880)), *notes,
            PROC("ff", type="fireflies", n=24, color=(255, 240, 150), region=(40, 1100, 1040, 1800))]


def wait_a_day():
    bg = room("#edf6f9", "#e3f2f5", "#83c5be", 1350)
    t = table(1350, "#ffddd2", "#e29578")
    lap = laptop(400, 1350, "#fff", 1.6)
    btn = '<rect x="250" y="1150" width="300" height="80" rx="40" fill="#adb5bd"/>' + text(400, 1203, "Buy now", 34, "#fff", 900)
    prod = '<rect x="250" y="1000" width="140" height="120" rx="14" fill="#ef476f"/>' + text(470, 1060, "₹4,999", 34, "#212529", 900)
    note = sticky(410, 900, "wait 24h", "#ffd166", -6, 1.4)
    clk = clock_face(830, 520, 140, 0, 0)
    hand = '<line x1="830" y1="520" x2="830" y2="410" stroke="#e63946" stroke-width="10" stroke-linecap="round"/>'
    F = person(860, 1720, .95, pose="sit", expr="calm", shirt="#006d77", arm_r=-70, arm_l=-30, flip=True)
    m = mug(720, 1350, "#83c5be")
    return [L("bg", bg), L("clk", clk), L("hand", hand, pivot=(830, 520), rotate=90), L("t", t), L("lap", lap), L("prod", prod), L("btn", btn),
            L("note", note, pivot=(410, 900), pop=.8, sway=(2, 3, 0)), *person_layers(F, "idle"), L("m", m)]


def share_fence():
    sky = bg_rect("shf", [(0, "#a2d2ff"), (1, "#e0f4ff")])
    sun = sun_disc(160, 260, 70, "#fff3b0", "#fff3c4", "shfs")
    houses = ('<rect x="0" y="560" width="380" height="560" fill="#ffafcc"/><path d="M-20 580 L190 380 L400 580 Z" fill="#cd5d67"/><rect x="120" y="700" width="120" height="140" fill="#bde0fe"/>'
              '<rect x="700" y="600" width="380" height="520" fill="#cdb4db"/><path d="M680 620 L890 420 L1100 620 Z" fill="#7b5ea7"/><rect x="820" y="720" width="120" height="140" fill="#bde0fe"/>')
    grass = '<rect y="1100" width="1080" height="820" fill="#95d5b2"/>'
    fence = "".join(f'<path d="M{x} 1720 L{x} 1400 L{x+25} 1370 L{x+50} 1400 L{x+50} 1720 Z" fill="#fefae0" stroke="#dda15e" stroke-width="3"/>' for x in range(0, 1080, 70)) + '<rect y="1450" width="1080" height="24" fill="#fefae0"/><rect y="1610" width="1080" height="24" fill="#fefae0"/>'
    A = person(330, 1560, 1.0, pose="stand", expr="happy", shirt="#f77f00", arm_r=-80, arm_l=10)
    B = person(760, 1560, 1.0, pose="stand", expr="happy", shirt="#4361ee", sex="f", arm_r=-80, arm_l=10, flip=True)
    hx, hy = hand_pos(A, "arm_r", -80)
    bk = f'<rect x="{hx-20}" y="{hy-70}" width="140" height="100" rx="8" fill="#e63946"/><rect x="{hx-10}" y="{hy-62}" width="20" height="84" fill="#9d0208"/>'
    fl = "".join(lotus(x, 1800, .5, c) for x, c in [(80, "#ff8fab"), (180, "#ffd166"), (950, "#ff8fab")])
    hearts = heart(540, 860, .9, "#ff4d6d") + heart(600, 780, .6, "#ff8fab")
    return [L("sky", sky), L("sun", sun, pivot=(160, 260), pulse=(.03, 4, 0)), L("clouds", cloud(600, 250, .9), drift=(10, 0)), L("houses", houses), L("grass", grass),
            *person_layers(A, "happy", prefix="a"), *person_layers(B, "happy", prefix="b"), L("bk", bk, bob=(6, 2, 0)), L("fence", fence), L("fl", fl, sway=(2, 3, 0), pivot=(540, 1800)),
            L("hearts", hearts, drift=(0, -20), alpha=(.3, 2), pop=.8)]


def simple_picnic():
    sky = bg_rect("spc", [(0, "#ffcad4"), (.5, "#ffe5d9"), (1, "#d8e2dc")])
    sun = sun_disc(820, 520, 110, "#fff1c1", "#ffe5b4", "spcs")
    hills = '<path d="M-100 1100 Q300 950 640 1060 Q900 980 1180 1080 L1180 1920 L-100 1920 Z" fill="#b5e48c"/><path d="M-100 1300 Q540 1180 1180 1300 L1180 1920 L-100 1920 Z" fill="#99d98c"/>'
    tr = tree(150, 1400, 620, "#52b788")
    blanket = ('<path d="M200 1600 L900 1600 L1000 1820 L100 1820 Z" fill="#e63946"/>'
               + "".join(f'<line x1="{200+i*100}" y1="1600" x2="{100+i*128}" y2="1820" stroke="#fff" stroke-width="10" opacity=".6"/>' for i in range(8))
               + '<path d="M150 1700 L950 1700" stroke="#fff" stroke-width="10" opacity=".6"/>')
    A = person(460, 1720, .9, pose="sit", expr="calm", shirt="#577590", arm_r=-30, arm_l=-20)
    B = person(780, 1720, .9, pose="sit", expr="happy", shirt="#f9c74f", sex="f", arm_r=-30, arm_l=-20, flip=True)
    food = '<rect x="560" y="1630" width="70" height="110" rx="16" fill="#43aa8b"/><circle cx="680" cy="1700" r="26" fill="#f94144"/><circle cx="720" cy="1712" r="22" fill="#f9844a"/><path d="M500 1720 q30 -40 60 0 Z" fill="#f9c74f"/>'
    kite = '<path d="M700 300 L770 380 L700 500 L630 380 Z" fill="#7209b7"/><path d="M700 300 L700 500 M630 380 L770 380" stroke="#fff" stroke-width="4"/><path d="M700 500 Q680 560 720 620 Q690 680 720 740" stroke="#7209b7" stroke-width="4" fill="none"/>'
    string = '<path d="M700 500 Q760 1000 800 1350" stroke="#555" stroke-width="2" fill="none"/>'
    return [L("sky", sky), L("sun", sun, pivot=(820, 520), pulse=(.03, 4, 0)), L("hills", hills), L("tr", tr, pivot=(150, 1400), sway=(1, 4, 0)), L("string", string),
            L("kite", kite, pivot=(700, 500), sway=(8, 2.6, 0), bob=(20, 3, 0)), L("blanket", blanket), *person_layers(A, "idle", prefix="a"), *person_layers(B, "happy", prefix="b"),
            L("food", food), PROC("dust", type="dust", n=16, color=(255, 245, 210), region=(0, 300, 1080, 1500))]


# ================================================================== reel D: BG 18.48, every fire has smoke
def rewrite_cursor():
    bg = bg_rect("rwc", [(0, "#212529"), (1, "#343a40")])
    mon = monitor(90, 240, 900, 760, "#fdfdfd")
    title = text(160, 360, "My Novel: Chapter 1", 44, "#212529", 900, "start")
    lines = [L(f"ln{i}", text(160, 470 + i * 90, s, 38, "#495057", 600, "start"), wipe=(i * 1.1, .7)) for i, s in enumerate(["It was a dark and stormy", "It was a dark night. Maybe", "Once upon a ti"])]
    strikes = [L(f"st{i}", f'<line x1="150" y1="{458+i*90}" x2="{150+w}" y2="{458+i*90}" stroke="#d00000" stroke-width="6"/>', wipe=(i * 1.1 + .75, .25)) for i, w in enumerate([480, 500])]
    cursor = '<rect x="430" y="606" width="6" height="56" fill="#212529"/>'
    tally = text(540, 900, "Draft #20", 54, "#adb5bd", 900)
    d = desk(1240, "#495057", "#6c757d")
    balls = "".join(paper_ball(x, y) for x, y in [(160, 1210), (260, 1220), (900, 1206), (840, 1214)])
    kb = '<rect x="240" y="1320" width="600" height="160" rx="18" fill="#adb5bd"/>' + "".join(f'<rect x="{260+c*48}" y="{1340+r*46}" width="40" height="38" rx="6" fill="#f8f9fa"/>' for r in range(3) for c in range(12))
    hands = [L(f"hd{i}", f'<rect x="{x-60}" y="1400" width="120" height="420" rx="56" fill="#577590"/><ellipse cx="{x}" cy="1400" rx="62" ry="50" fill="#c68a5e"/>', bob=(8, .26, i * .13)) for i, x in enumerate((400, 680))]
    return [L("bg", bg), L("mon", mon), L("title", title), *lines, *strikes, L("cursor", cursor, alpha=(0, .8)), L("tally", tally, pop=2.8), L("d", d), L("balls", balls),
            L("kb", kb), *hands]


def unfinished_canvas():
    bg = room("#f1faee", "#e9f5ec", "#a8dadc", 1450)
    easel = '<path d="M380 1700 L520 600 M700 1700 L560 600 M540 600 L540 1750" stroke="#8d5524" stroke-width="18" stroke-linecap="round"/><rect x="300" y="1140" width="480" height="20" fill="#8d5524"/>'
    canvas = '<rect x="300" y="560" width="480" height="580" fill="#fff" stroke="#ced4da" stroke-width="6"/>'
    paint = ('<path d="M310 1130 L310 800 Q420 720 540 820 Q640 900 770 780 L770 1130 Z" fill="#52b788"/>' + sun_disc(420, 680, 50, "#ffd166", "#ffe8a3", "ufcs"))
    sketch = '<path d="M540 980 L620 900 L700 980 Z M560 980 L560 1060 L680 1060 L680 980" stroke="#adb5bd" stroke-width="4" fill="none" stroke-dasharray="10 8"/>'
    note = sticky(720, 600, "not ready", "#ff8fab", 10, 1.2)
    plan = ('<rect x="830" y="300" width="200" height="260" fill="#fff" stroke="#adb5bd" stroke-width="4"/>' + text(930, 350, "PLAN", 30, "#212529", 900)
            + text(930, 400, "v14_final", 22, "#6c757d", 700) + text(930, 440, "_FINAL", 22, "#d00000", 900) + '<rect x="850" y="470" width="160" height="10" fill="#e9ecef"/>')
    F = person(180, 1800, 1.0, pose="stand", expr="worried", shirt="#e76f51", sex="f", style="bun", arm_r=-100, arm_l=10)
    hx, hy = hand_pos(F, "arm_r", -100)
    brush = f'<g transform="rotate(-60 {hx} {hy})"><rect x="{hx-6}" y="{hy-110}" width="12" height="120" fill="#6b4226"/><path d="M{hx-10} {hy-110} L{hx} {hy-150} L{hx+10} {hy-110} Z" fill="#2a9d8f"/></g>'
    return [L("bg", bg), L("plan", plan, pivot=(930, 430), pop=1.6, sway=(2, 3, 0)), L("easel", easel), L("canvas", canvas), L("paint", paint, wipe=(0, 1.2)), L("sketch", sketch),
            L("note", note, pivot=(720, 600), pop=.9), *person_layers(F, "nervous"), L("brush", brush, pivot=F.piv["arm_r"], sway=(3, 2.8, 1.4))]


def crumpled_bin():
    bg = room("#fefae0", "#faedcd", "#d4a373", 1400)
    clk = clock_face(880, 330, 100, 300, 60)
    cal = '<rect x="100" y="240" width="260" height="280" rx="10" fill="#fff" stroke="#ccd5ae" stroke-width="4"/><rect x="100" y="240" width="260" height="70" rx="10" fill="#e63946"/>' + text(230, 290, "DUE", 38, "#fff", 900) + text(230, 440, "TODAY", 54, "#212529", 900)
    t = table(1400, "#bc6c25", "#99582a")
    F = person(560, 1780, 1.05, pose="sit", expr="sad", shirt="#606c38", arm_r=-75, arm_l=-60, head_tilt=14)
    bin_ = '<path d="M770 1500 L1010 1500 L980 1900 L800 1900 Z" fill="#6c757d"/><rect x="760" y="1490" width="260" height="24" rx="10" fill="#495057"/>'
    pile = "".join(paper_ball(x, y, 40) for x, y in [(810, 1470), (880, 1450), (950, 1470), (845, 1410), (920, 1400), (880, 1350), (1000, 1520), (760, 1880)])
    fly = paper_ball(0, 0, 40)
    sheet = '<rect x="260" y="1340" width="200" height="60" rx="6" fill="#fff" transform="rotate(-6 360 1370)"/>'
    return [L("bg", bg), L("clk", clk), L("cal", cal), L("t", t), L("sheet", sheet), *person_layers(F, "idle"), L("bin", bin_), L("pile", pile),
            L("fly", f'<g transform="translate(880 1300)">{fly}</g>', slide=(.6, -500, -300))]


def havan_smoke():
    bg = bg_rect("hvs", [(0, "#1d0f05"), (1, "#3d1f08")])
    halo = glow(540, 1200, 600, "#ff7b00", .45, "hvsg")
    kund = ('<path d="M260 1400 L820 1400 L740 1620 L340 1620 Z" fill="#9c4a1a"/>'
            + "".join(f'<line x1="{x}" y1="1400" x2="{x-20 if x < 540 else x+20}" y2="1620" stroke="#6f2f0c" stroke-width="5"/>' for x in range(320, 800, 80))
            + '<path d="M240 1380 L840 1380 L820 1420 L260 1420 Z" fill="#c1622a"/><path d="M340 1620 L740 1620 L760 1660 L320 1660 Z" fill="#6f2f0c"/>')
    floor = '<rect y="1660" width="1080" height="260" fill="#2b1406"/>'
    fire = flame_big(540, 1400, 1.8)
    fire2 = flame_big(450, 1400, 1.0, "#f77f00", "#fcbf49", "#fff3b0") + flame_big(630, 1400, 1.1, "#f77f00", "#fcbf49", "#fff3b0")
    smoke = [L(f"sm{i}", f'<path d="M{540+dx} 1100 q-60 -100 0 -200 q60 -100 0 -200 q-60 -100 0 -220" stroke="#adb5bd" stroke-width="{70-i*12}" fill="none" stroke-linecap="round" opacity=".28"/>',
               drift=(6 - i * 4, -40), alpha=(.3, 3 + i), sway=(4, 4, i)) for i, dx in enumerate((-40, 30, 0))]
    marigold = "".join(f'<circle cx="{x}" cy="{1700+(i%2)*30}" r="20" fill="{c}"/>' for i, (x, c) in enumerate(zip(range(80, 1080, 70), ["#ff9f1c", "#ffbf69"] * 8)))
    ladle = '<path d="M940 900 L700 1260" stroke="#ced4da" stroke-width="14" stroke-linecap="round"/><ellipse cx="690" cy="1270" rx="34" ry="18" fill="#ced4da"/>'
    return [L("bg", bg), L("halo", halo, pivot=(540, 1200), pulse=(.06, 1.5, 0)), *smoke, L("floor", floor), L("kund", kund),
            L("fire2", fire2, pivot=(540, 1400), sway=(3, .9, .3)), L("fire", fire, pivot=(540, 1400), sway=(4, 1.1, 0), pulse=(.04, .7, 0)), L("ladle", ladle, pivot=(940, 900), sway=(3, 3, 0)),
            L("marigold", marigold), PROC("sparks", type="sparks", n=60, color=(255, 180, 80), region=(300, 700, 780, 1400))]


def krishna_campfire():
    sky = bg_rect("kcf", [(0, "#03071e"), (.7, "#14213d"), (1, "#1b263b")])
    stars = stars_field(110, 33, (0, 0, 1080, 1000))
    tents = tent(120, 1260, 260, 220, "#6c584c") + tent(960, 1240, 280, 240, "#7f5539") + tent(330, 1200, 180, 150, "#5c4033") + tent(760, 1190, 160, 140, "#5c4033")
    ground = '<path d="M-100 1250 Q540 1200 1180 1250 L1180 1920 L-100 1920 Z" fill="#283618"/>'
    halo = glow(560, 1560, 520, "#ff9e00", .5, "kcfh")
    logs = '<path d="M440 1640 L680 1600" stroke="#6b4226" stroke-width="30" stroke-linecap="round"/><path d="M450 1600 L670 1645" stroke="#7f5539" stroke-width="30" stroke-linecap="round"/>'
    fire = flame_big(560, 1610, 1.1)
    smoke = '<path d="M560 1420 q-40 -80 0 -160 q40 -80 0 -170" stroke="#adb5bd" stroke-width="40" fill="none" stroke-linecap="round" opacity=".25"/>'
    K = krishna(300, 1720, .95, pose="bless")
    A = arjuna(830, 1740, .78, flip=True)
    return [L("sky", sky), L("stars", stars), PROC("tw", type="twinkle", n=50, color=(255, 255, 230), region=(0, 0, 1080, 1000)), L("tents", tents), L("ground", ground),
            L("halo", halo, pivot=(560, 1560), pulse=(.06, 1.4, 0)), L("smoke", smoke, drift=(4, -30), alpha=(.3, 3)), *a_layers(A), *k_layers(K, (300, 1720)), L("logs", logs),
            L("fire", fire, pivot=(560, 1610), sway=(4, 1, 0), pulse=(.05, .7, 0)), PROC("sparks", type="sparks", n=40, color=(255, 190, 90), region=(450, 1100, 670, 1600))]


def lopsided_pot():
    bg = room("#ede0d4", "#e6ccb2", "#b08968", 1450)
    shelf = '<rect x="80" y="520" width="920" height="24" fill="#7f5539"/>'
    bowls = "".join(f'<path d="M{x-60} {520} Q{x-70+d} {440} {x-50} {430} L{x+50} {430+d} Q{x+66} {450} {x+60} 520 Z" fill="{c}"/>' for x, d, c in [(200, -14, "#bc6c25"), (420, 10, "#dda15e"), (640, -6, "#9c6644"), (860, 16, "#ddb892")])
    wheelb = '<rect x="260" y="1420" width="560" height="500" rx="30" fill="#6c757d"/><ellipse cx="540" cy="1420" rx="300" ry="60" fill="#495057"/>'
    disc = '<ellipse cx="540" cy="1400" rx="220" ry="44" fill="#adb5bd"/>' + "".join(f'<line x1="{540+200*math.cos(math.radians(a)):.0f}" y1="{1400+40*math.sin(math.radians(a)):.0f}" x2="{540+120*math.cos(math.radians(a)):.0f}" y2="{1400+24*math.sin(math.radians(a)):.0f}" stroke="#868e96" stroke-width="5"/>' for a in range(0, 360, 45))
    pot = '<path d="M440 1400 Q410 1260 470 1200 L620 1180 Q680 1260 640 1400 Z" fill="#b5651d"/><ellipse cx="545" cy="1192" rx="76" ry="16" fill="#7f4f24" transform="rotate(-8 545 1192)"/>'
    F = person(860, 1800, 1.0, pose="sit", expr="happy", shirt="#ffe8d6", sex="f", arm_r=-60, arm_l=-80, flip=True)
    smile = text(300, 900, "good enough", 50, "#7f5539", 900) + text(300, 960, "for version 1", 36, "#9c6644", 700)
    return [L("bg", bg), L("shelf", shelf), L("bowls", bowls), L("wheelb", wheelb), L("disc", disc, alpha=(.9, .3)), L("pot", pot, pivot=(540, 1300), sway=(2, .6, 0)),
            *person_layers(F, "happy"), L("smile", smile, pop=1.4)]


def open_mic():
    bg = bg_rect("omc", [(0, "#10002b"), (1, "#240046")])
    curtain = "".join(f'<path d="M{x} 0 Q{x+40} 600 {x} 1300 L{x+90} 1300 Q{x+130} 600 {x+90} 0 Z" fill="{c}"/>' for x, c in zip(range(-40, 1100, 90), ["#7b2cbf", "#5a189a"] * 8))
    beam = '<path d="M540 -40 L300 1500 L780 1500 Z" fill="#fff3b0" opacity=".25"/>'
    stage = '<rect y="1450" width="1080" height="120" fill="#6b4226"/><rect y="1560" width="1080" height="360" fill="#1b0a2e"/>'
    F = person(540, 1460, 1.05, pose="stand", expr="happy", shirt="#ff6d00", arm_r=-60, arm_l=50)
    gt = guitar(560, 1220, .9, -60)
    mic = '<line x1="380" y1="1460" x2="380" y2="980" stroke="#adb5bd" stroke-width="8"/><rect x="368" y="930" width="24" height="60" rx="12" fill="#495057"/>'
    heads = "".join(f'<circle cx="{x}" cy="{1720+(i%2)*60}" r="54" fill="#0b0014"/><rect x="{x-66}" y="{1770+(i%2)*60}" width="132" height="200" rx="50" fill="#0b0014"/>' for i, x in enumerate(range(80, 1100, 160)))
    notes = [L(f"n{i}", text(x, y, s, 60, c, 900), drift=(8, -50), alpha=(.2, 2 + i * .3)) for i, (s, x, y, c) in enumerate([("♪", 760, 900, "#ffd60a"), ("♫", 850, 760, "#ff8fab"), ("♪", 700, 640, "#caffbf")])]
    clap = text(200, 1700, "👏", 70, "#fff") + text(900, 1660, "👏", 60, "#fff")
    return [L("bg", bg), L("curtain", curtain, sway=(.6, 5, 0), pivot=(540, 0)), L("beam", beam, alpha=(.7, 2.5)), L("stage", stage), L("mic", mic),
            *person_layers(F, "happy"), L("gt", gt, pivot=(560, 1220), sway=(2, 1.2, 0)), *notes, L("heads", heads, bob=(4, 1.5, 0)), L("clap", clap, pop=2, bob=(8, .4, 0))]


def sapling_steps():
    sky = bg_rect("sps", [(0, "#ffe8d6"), (.6, "#fefae0"), (1, "#ccd5ae")])
    sun = sun_disc(860, 300, 90, "#fff3b0", "#fff3c4", "spss")
    steps = "".join(f'<rect x="{80+i*190}" y="{1700-i*190}" width="{1080-(80+i*190)+40}" height="{220+i*190}" fill="{shade("#a3b18a", 1-i*.06)}"/>' for i in range(5))
    sprouts = []
    for i in range(5):
        x, y = 160 + i * 190, 1700 - i * 190
        s = .4 + i * .25
        sp = (f'<path d="M{x} {y} Q{x+4} {y-80*s} {x} {y-150*s}" stroke="#2d6a4f" stroke-width="{6+i*2}" fill="none"/>'
              f'<ellipse cx="{x-30*s}" cy="{y-110*s}" rx="{34*s}" ry="{14*s}" fill="#52b788" transform="rotate(-30 {x-30*s} {y-110*s})"/>'
              f'<ellipse cx="{x+30*s}" cy="{y-140*s}" rx="{34*s}" ry="{14*s}" fill="#40916c" transform="rotate(30 {x+30*s} {y-140*s})"/>')
        sprouts.append(L(f"sp{i}", sp, pivot=(x, y), pop=.3 + i * .45, sway=(3, 3, i * .3)))
    F = person(520, 1320, .85, pose="walk", expr="happy", shirt="#bc4749", arm_r=-20, arm_l=20)
    flag = '<line x1="960" y1="940" x2="960" y2="720" stroke="#6b4226" stroke-width="8"/><path d="M960 720 l100 30 l-100 30 Z" fill="#e63946"/>'
    return [L("sky", sky), L("sun", sun, pivot=(860, 300), pulse=(.03, 4, 0)), L("clouds", cloud(300, 300, .9), drift=(10, 0)), L("steps", steps), L("flag", flag, pivot=(960, 750), sway=(3, 1.5, 0)),
            *sprouts, *person_layers(F, "walk")]


NEW = {
    "shloka_sunset": {"vb": FULL, "layers": panel("#9c3a1e", "#2a0a3a", "#ffd0a0"), "cam": PANEL_CAM},
    "takeaway_sunset": {"vb": FULL, "layers": panel("#86311a", "#220830", "#ffe6a8"), "cam": PANEL_CAM},
    "shloka_cobalt": {"vb": FULL, "layers": panel("#16408f", "#050f2b", "#b3d1ff"), "cam": PANEL_CAM},
    "takeaway_cobalt": {"vb": FULL, "layers": panel("#123679", "#040c22", "#ffe08a"), "cam": PANEL_CAM},
    "shloka_aurora": {"vb": FULL, "layers": panel("#145a5a", "#2a1450", "#a6f4d6"), "cam": PANEL_CAM},
    "takeaway_aurora": {"vb": FULL, "layers": panel("#104c4c", "#221042", "#ffe39a"), "cam": PANEL_CAM},
    "shloka_graphite": {"vb": FULL, "layers": panel("#3b3d45", "#0f1014", "#f2d68a"), "cam": PANEL_CAM},
    "takeaway_graphite": {"vb": FULL, "layers": panel("#33353c", "#0b0c0f", "#ffcf70"), "cam": PANEL_CAM},
}
_SCENES = [("likes_rush", (1.03, 1.10), ((0, 10), (0, -20))), ("rejection_mail", (1.04, 1.12), ((0, -10), (0, 20))),
           ("mood_coaster", (1.03, 1.10), ((-20, 0), (20, 0))), ("river_cairn", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_horizon", (1.03, 1.10), ((0, 10), (0, -20))), ("free_throw", (1.04, 1.12), ((0, 20), (0, -20))),
           ("win_loss_journal", (1.03, 1.10), ((0, 0), (0, -20))), ("surf_wave", (1.04, 1.10), ((20, 0), (-20, 0))),
           ("credit_grab", (1.04, 1.12), ((0, 10), (0, -10))), ("unseen_helpers", (1.03, 1.10), ((0, 0), (0, -20))),
           ("blame_cloud", (1.04, 1.12), ((0, 20), (0, -10))), ("guna_loom", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_banyan", (1.03, 1.10), ((0, 10), (0, -20))), ("team_highfive", (1.04, 1.10), ((0, 20), (0, -20))),
           ("relay_baton", (1.03, 1.08), ((0, 0), (0, 0))), ("stargazer_small", (1.10, 1.02), ((0, -20), (0, 10))),
           ("cart_more", (1.02, 1.10), ((0, 0), (0, -20))), ("phone_week", (1.03, 1.10), ((0, 10), (0, -10))),
           ("wishlist_scroll", (1.04, 1.12), ((0, 20), (0, -10))), ("offering_palms", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_riverbank", (1.03, 1.10), ((0, 10), (0, -20))), ("wait_a_day", (1.04, 1.12), ((20, 10), (-20, -10))),
           ("share_fence", (1.03, 1.10), ((0, 20), (0, -20))), ("simple_picnic", (1.04, 1.10), ((0, 10), (0, -10))),
           ("rewrite_cursor", (1.03, 1.10), ((0, 0), (0, -20))), ("unfinished_canvas", (1.04, 1.12), ((-20, 10), (20, -10))),
           ("crumpled_bin", (1.04, 1.12), ((0, 20), (0, -10))), ("havan_smoke", (1.12, 1.03), ((0, -20), (0, 0))),
           ("krishna_campfire", (1.03, 1.10), ((0, 10), (0, -20))), ("lopsided_pot", (1.04, 1.10), ((0, 20), (0, -20))),
           ("open_mic", (1.03, 1.10), ((0, 10), (0, -20))), ("sapling_steps", (1.04, 1.12), ((-20, 20), (20, -10)))]
for _n, _z, _p in _SCENES:
    assert _n not in V9, f"scene name {_n} already used"
    NEW[_n] = {"vb": FULL, "layers": globals()[_n](), "cam": cam(_z, _p)}
import os as _os
SHOTS = {**V9, **NEW} if _os.environ.get("ART_ALL") else dict(NEW)
ALL = {**V9, **NEW}
