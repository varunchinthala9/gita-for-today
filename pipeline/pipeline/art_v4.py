"""v4 scene library (richer art) for all shloka videos. Same layer schema as art_layers.py."""
import math, random
import kit
from kit import person, anims_person, krishna, arjuna, horse_silhouette, grad, rgrad, shade, face
from art_flat import W, H, P, lin, rad, mandala, stars, chariot, corner, lotus
from art_layers import L, PROC, clock_layers, phone_layers, lotus_layers

FULL = (0, 0, W, H)


def bg_rect(id_, stops, vertical=True):
    return f'<defs>{lin(id_, stops)}</defs><rect width="{W}" height="{H}" fill="url(#{id_})"/>'


def person_layers(F, mood="idle", prefix="p", t0=0.0, extra=None):
    out = []
    for k, an in anims_person(F, mood, t0):
        if extra and k in extra:
            an = {**an, **extra[k]}
        out.append(L(f"{prefix}_{k}", F.parts[k], **an))
    return out


def hand_pos(F, arm, ang, sy_len=188):
    """Scene position of a hand for an arm rotated by ang (deg, svg sense)."""
    px, py = F.piv[arm]
    a = math.radians(ang)
    dx, dy = -math.sin(a) * sy_len * F.s, math.cos(a) * sy_len * F.s
    if F.flip:
        dx = -dx
    return px + dx, py + dy


def glow(cx, cy, r, col, a=.6, id_="gl"):
    return f'<defs>{rad(id_, [(0, col, a), (1, col, 0)])}</defs><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{id_})"/>'


def text(x, y, s, size, col, weight=700, anchor="middle", family="Arial, sans-serif"):
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anchor}">{s}</text>'


# ================================================================== sacred
def lotus_ornament(cx, cy, s, col):
    pet = "".join(f'<path transform="rotate({a} {cx} {cy})" d="M{cx} {cy} Q{cx+16*s} {cy-30*s} {cx} {cy-62*s} Q{cx-16*s} {cy-30*s} {cx} {cy}Z" fill="none" stroke="{col}" stroke-width="3"/>' for a in (-60, -30, 0, 30, 60))
    return pet + f'<path d="M{cx-120*s} {cy+6} Q{cx} {cy+30*s} {cx+120*s} {cy+6}" stroke="{col}" stroke-width="3" fill="none"/>'


def panel(top, bottom, accent=P['gold']):
    frame = (f'<rect x="50" y="50" width="{W-100}" height="{H-100}" fill="none" stroke="{accent}" stroke-opacity=".6" stroke-width="3"/>'
             f'<rect x="66" y="66" width="{W-132}" height="{H-132}" fill="none" stroke="{accent}" stroke-opacity=".3" stroke-width="2"/>'
             f'{corner(70, 70, 0, accent)}{corner(W-70, 70, 90, accent)}{corner(W-70, H-70, 180, accent)}{corner(70, H-70, 270, accent)}'
             f'{lotus_ornament(540, 215, 1.0, accent)}{lotus_ornament(540, 1760, .8, accent)}')
    return [L("bg", bg_rect("pbg", [(0, top), (1, bottom)])),
            L("glow", glow(540, 900, 700, accent, .16, "pg"), pivot=(540, 900), pulse=(.06, 4, 0)),
            L("mand_big", mandala(540, 960, 600, accent, .12, 28, 4), pivot=(540, 960), rotate=4),
            L("mand_small", mandala(540, 960, 300, accent, .16, 14, 3), pivot=(540, 960), rotate=-9),
            PROC("sparks", type="sparks", n=80, color=(255, 214, 120), region=(80, 200, 1000, 1850)),
            L("frame", frame)]


def kuru_wide():
    sky = bg_rect("ks", [(0, "#2b1d4e"), (.38, "#a8325e"), (.62, "#f26b38"), (.8, "#ffb347"), (1, "#ffd27a")])
    rays = "".join(f'<path d="M540 900 L{540+1600*math.cos(math.radians(a-3)):.0f} {900+1600*math.sin(math.radians(a-3)):.0f} L{540+1600*math.cos(math.radians(a+3)):.0f} {900+1600*math.sin(math.radians(a+3)):.0f} Z" fill="#fff2c8" opacity=".13"/>' for a in range(0, 360, 15))
    sun = glow(540, 900, 520, "#fff1c1", .9, "sg") + '<circle cx="540" cy="900" r="230" fill="#fff4d2"/>'
    hills = '<path d="M0 1010 Q160 950 320 990 Q520 930 700 985 Q880 940 1080 990 L1080 1100 L0 1100Z" fill="#7a2d4a" opacity=".75"/>'
    rnd = random.Random(9)
    def army(yy, sc, col, n=22):
        f = []
        for i in range(n):
            x = i * 60 - 80 + rnd.uniform(-15, 15)
            hgt = rnd.uniform(120, 210) * sc
            f.append(f'<rect x="{x:.0f}" y="{yy-hgt:.0f}" width="{4*sc:.1f}" height="{hgt:.0f}" fill="{col}"/>')
            if i % 3 == 0:
                f.append(f'<path d="M{x+4*sc:.0f} {yy-hgt:.0f} q{30*sc:.0f} {8*sc:.0f} {44*sc:.0f} {2*sc:.0f} q-{8*sc:.0f} {12*sc:.0f} -{44*sc:.0f} {16*sc:.0f}Z" fill="{col}"/>')
            else:
                f.append(f'<path d="M{x-6*sc:.0f} {yy-hgt:.0f} l{8*sc:.0f} -{22*sc:.0f} l{8*sc:.0f} {22*sc:.0f}Z" fill="{col}"/>')
        f.append(f'<path d="M-100 {yy} ' + " ".join(f'Q{i*80-60} {yy-40*sc} {i*80-20} {yy}' for i in range(18)) + f' L1180 {yy+60} L-100 {yy+60}Z" fill="{col}"/>')
        return "".join(f)
    ground = '<rect y="1120" width="1080" height="800" fill="#2a1420"/><path d="M0 1120 Q540 1090 1080 1120 L1080 1140 L0 1140Z" fill="#3a1a28"/>'
    sil = "#2a1420"
    ch = chariot(700, 1210, .85, silhouette=sil)
    banner = f'<g><rect x="826" y="666" width="8" height="140" fill="{sil}"/><path d="M834 666 Q900 650 950 690 Q900 705 834 716Z" fill="{sil}"/></g>'
    birds = "".join(f'<path d="M{x} {y} q12 -10 24 0 q12 -10 24 0" stroke="#3b1a2e" stroke-width="5" fill="none"/>' for x, y in [(160, 520), (230, 470), (300, 540), (780, 420), (850, 380)])
    return [L("sky", sky), L("rays", rays, pivot=(540, 900), rotate=4), L("sun", sun, pivot=(540, 900), pulse=(.025, 3, 0)),
            L("birds", birds, drift=(28, -4), bob=(6, 1.4, 0)),
            L("hills", hills, bobx=(5, 9, 0)), L("army_far", army(1060, .55, "#5e2338"), bobx=(6, 7, 0)),
            L("army_near", army(1110, .8, "#3d1a2b", 20), bobx=(10, 6, 2)), L("ground", ground),
            L("horse_b", horse_silhouette(330, 1205, .78, sil), pivot=(330, 1205), bob=(7, .55, .25), sway=(2, 1.1, 0)),
            L("horse_a", horse_silhouette(250, 1215, .8, sil), pivot=(250, 1215), bob=(7, .55, 0), sway=(2, 1.1, .5)),
            L("chariot", ch, bob=(3, .55, 0)), L("banner", banner, pivot=(830, 806), sway=(4, 1.4, 0)),
            PROC("dust", type="dust", n=60, color=(255, 210, 160), region=(0, 950, 1080, 1500))]


def kuru_close():
    sky = bg_rect("kc", [(0, "#3d2160"), (.45, "#c2456a"), (.75, "#f59a4a"), (1, "#ffcf7a")])
    halo = glow(400, 900, 430, "#ffe9a8", .85, "kh") + '<circle cx="400" cy="860" r="190" fill="none" stroke="#fff3c4" stroke-width="5" opacity=".7"/>'
    rays = "".join(f'<path d="M400 860 L{400+900*math.cos(math.radians(a-2.5)):.0f} {860+900*math.sin(math.radians(a-2.5)):.0f} L{400+900*math.cos(math.radians(a+2.5)):.0f} {860+900*math.sin(math.radians(a+2.5)):.0f} Z" fill="#fff6d8" opacity=".12"/>' for a in range(0, 360, 12))
    K = krishna(400, 1330, 1.12)
    A = arjuna(800, 1330, 1.12)
    rail = (f'<defs>{lin("rl", [(0, "#ffd77a"), (1, "#a86e1c")])}{lin("rw", [(0, "#8a2140"), (1, "#4a0f22")])}</defs>'
            f'<rect x="-20" y="1300" width="1120" height="90" fill="url(#rw)"/><rect x="-20" y="1290" width="1120" height="22" fill="url(#rl)"/>'
            f'<rect x="-20" y="1380" width="1120" height="16" fill="url(#rl)"/>'
            + "".join(f'<circle cx="{x}" cy="1345" r="16" fill="none" stroke="url(#rl)" stroke-width="5"/><circle cx="{x}" cy="1345" r="5" fill="#ffd77a"/>' for x in range(40, 1080, 100))
            + '<rect x="-20" y="1396" width="1120" height="600" fill="#2b0f1e"/>')
    return [L("sky", sky), L("rays", rays, pivot=(400, 860), rotate=-3), L("halo", halo, pivot=(400, 880), pulse=(.05, 3.2, 0)),
            PROC("bokeh", type="fireflies", n=26, color=(255, 230, 170), region=(0, 200, 1080, 1250)),
            L("k_hair", K.parts["hair"], pivot=K.piv["neck"], sway=(1.5, 3.6, 0)),
            L("k_body", K.parts["body"], pivot=(400, 1330), breathe=(.012, 3.6)),
            L("k_arm_rest", K.parts["arm_rest"], pivot=K.piv["arm_rest"], sway=(2, 3.6, 1)),
            L("k_head", K.parts["head"], pivot=K.piv["neck"], sway=(2, 3.6, 0)),
            L("k_feather", K.parts["feather"], pivot=K.piv["feather"], sway=(7, 2.0, 0)),
            L("k_arm", K.parts["arm_bless"], pivot=K.piv["arm_bless"], sway=(4, 2.4, 0)),
            L("a_bow", A.parts["bow"]), L("a_body", A.parts["body"], pivot=A.piv["hip"], breathe=(.02, 2.6)),
            L("a_arms", A.parts["arms"], pivot=A.piv["hip"], breathe=(.02, 2.6)),
            L("a_head", A.parts["head"], pivot=A.piv["neck"], sway=(2.5, 2.6, .4)),
            L("rail", rail)]


# ================================================================== modern scenes
def room(wall1, wall2, floor, floor_y=1180):
    return (bg_rect("rw", [(0, wall1), (1, wall2)]) +
            f'<rect y="{floor_y}" width="{W}" height="{H-floor_y}" fill="{floor}"/><rect y="{floor_y-10}" width="{W}" height="14" fill="{shade(floor,.8)}"/>')


def chair(x, y, col="#8d99ae"):
    return (f'<rect x="{x-150}" y="{y-235}" width="200" height="22" rx="10" fill="{col}"/>'
            f'<rect x="{x-140}" y="{y-213}" width="14" height="213" fill="{shade(col,.8)}"/><rect x="{x+22}" y="{y-213}" width="14" height="213" fill="{shade(col,.8)}"/>'
            f'<rect x="{x-162}" y="{y-470}" width="26" height="250" rx="12" fill="{col}"/>')


def wall_clock(cx, cy, r=80):
    ticks = "".join(f'<line x1="{cx+(r-18)*math.cos(math.radians(a)):.0f}" y1="{cy+(r-18)*math.sin(math.radians(a)):.0f}" x2="{cx+(r-8)*math.cos(math.radians(a)):.0f}" y2="{cy+(r-8)*math.sin(math.radians(a)):.0f}" stroke="#4a4e69" stroke-width="5"/>' for a in range(0, 360, 30))
    face_ = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fffaf0" stroke="#4a4e69" stroke-width="10"/>{ticks}'
    mn = f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-r+22}" stroke="#2b2d42" stroke-width="7" stroke-linecap="round"/>'
    sc = f'<line x1="{cx}" y1="{cy+12}" x2="{cx}" y2="{cy-r+14}" stroke="#e76f51" stroke-width="3.5"/><circle cx="{cx}" cy="{cy}" r="7" fill="#e76f51"/>'
    return face_, mn, sc


def interview():
    bg = room("#e3ebf5", "#c9d6e8", "#9aa9c0") + (
        f'<rect x="660" y="500" width="320" height="690" rx="6" fill="#6d597a"/><rect x="680" y="520" width="280" height="670" fill="#80698f"/>'
        f'<circle cx="940" cy="870" r="13" fill="{P["gold"]}"/><rect x="715" y="600" width="210" height="76" rx="10" fill="#fff"/>'
        + text(820, 651, "INTERVIEW", 32, "#4a3f57") + chair(820, 1185, "#a3aec2") +
        '<path d="M110 1180 L95 1080 L195 1080 L180 1180 Z" fill="#e76f51"/>')
    plant = '<path d="M145 1080 Q80 980 100 890 Q145 960 145 1080Z M145 1080 Q205 960 255 930 Q225 1010 145 1080Z M145 1080 Q145 950 160 850 Q185 965 145 1080Z" fill="#3c8d6b"/>'
    cf, cm, cs = wall_clock(330, 400)
    F = person(420, 1185, 1.18, pose="sit", expr="worried", shirt="#2a9d8f", arm_r=-28, arm_l=4)
    ch = chair(420, 1185)
    folder = f'<g transform="rotate(-14 {hand_pos(F, "arm_r", -28)[0]} {hand_pos(F, "arm_r", -28)[1]})"><rect x="{hand_pos(F,"arm_r",-28)[0]-10}" y="{hand_pos(F,"arm_r",-28)[1]-90}" width="96" height="124" rx="6" fill="#fdf0d5"/><rect x="{hand_pos(F,"arm_r",-28)[0]-10}" y="{hand_pos(F,"arm_r",-28)[1]-90}" width="96" height="18" rx="6" fill="#f4a259"/></g>'
    bubble = f'<circle cx="610" cy="690" r="15" fill="#fff"/><circle cx="650" cy="630" r="22" fill="#fff"/><ellipse cx="640" cy="520" rx="105" ry="78" fill="#fff"/>' + text(640, 556, "?", 100, "#e76f51")
    return [L("bg", bg), L("plant", plant, pivot=(145, 1080), sway=(2.5, 3, 0)), L("cf", cf),
            L("cm", cm, pivot=(330, 400), rotate=40), L("cs", cs, pivot=(330, 400), rotate=260), L("chair", ch),
            *person_layers(F, "nervous"), L("folder", folder, pivot=F.piv["arm_r"], sway=(3, 2.8, 1.4)),
            L("bubble", bubble, pivot=(640, 560), pop=0.5, bob=(10, 1.8, 0)),
            PROC("dust", type="dust", n=25, color=(255, 255, 255), region=(0, 200, 1080, 1200))]


def night_bed(expr="worried", alarm=False):
    bg = bg_rect("nb", [(0, "#1c2342"), (1, "#0f1428")]) + (
        '<rect x="600" y="240" width="380" height="480" rx="14" fill="#0b1026" stroke="#3a4570" stroke-width="16"/>'
        '<line x1="790" y1="240" x2="790" y2="720" stroke="#3a4570" stroke-width="10"/><line x1="600" y1="480" x2="980" y2="480" stroke="#3a4570" stroke-width="10"/>'
        '<rect x="40" y="1000" width="1000" height="70" rx="20" fill="#4b3f7a"/><rect x="20" y="1060" width="1040" height="420" rx="26" fill="#30285a"/>'
        '<rect x="60" y="880" width="320" height="150" rx="60" fill="#e8e4f5"/>')
    if alarm:
        bg = bg.replace("#1c2342", "#ffd9a0").replace("#0f1428", "#f4b183").replace("#0b1026", "#bfe3ff")
    moon = ('<circle cx="860" cy="360" r="56" fill="#f5f0d0"/><circle cx="884" cy="344" r="48" fill="#0b1026"/>' if not alarm else
            glow(880, 360, 160, "#fff6c8", .9, "ms") + '<circle cx="880" cy="360" r="60" fill="#fff3b0"/>')
    head = (f'<g>{kit.hair_back(220, 905, "short", "#21160f")}</g><defs>{rgrad("skin_r", shade("#c68a5e",1.12), shade("#c68a5e",.85))}</defs>'
            f'{face(220, 905, expr, "#c68a5e", r=62)}{kit.hair_front(220, 905, "short", "#21160f", r=62)}')
    blanket = '<path d="M260 950 Q600 880 1040 960 L1040 1080 L260 1080 Z" fill="#7b6cc0"/><path d="M300 960 Q620 905 1000 970" stroke="#9b8fd8" stroke-width="8" fill="none"/>'
    layers = [L("bg", bg), L("moon", moon, pivot=(860, 360), pulse=(.04, 3, 0))]
    if not alarm:
        layers.append(PROC("stars", type="twinkle", n=26, color=(255, 255, 255), region=(610, 250, 970, 710)))
    layers += [L("head", head, pivot=(220, 980), sway=(5 if not alarm else 2, 2.4, 0)),
               L("blanket", blanket, pivot=(650, 1080), breathe=(.05, 3.0))]
    if alarm:
        stand = '<rect x="820" y="1000" width="220" height="400" rx="10" fill="#8a5a3c"/>'
        clockb = ('<circle cx="930" cy="900" r="80" fill="#e63946"/><circle cx="930" cy="900" r="62" fill="#fffaf0"/>'
                  '<circle cx="870" cy="830" r="26" fill="#e63946"/><circle cx="990" cy="830" r="26" fill="#e63946"/>'
                  '<line x1="930" y1="900" x2="930" y2="855" stroke="#222" stroke-width="7"/><line x1="930" y1="900" x2="962" y2="910" stroke="#222" stroke-width="6"/>'
                  '<rect x="880" y="975" width="16" height="30" fill="#e63946"/><rect x="964" y="975" width="16" height="30" fill="#e63946"/>')
        ring = "".join(f'<path d="M{930+s*110} {840} q{s*30} 60 0 120" stroke="#e63946" stroke-width="7" fill="none" stroke-linecap="round"/>' for s in (-1, 1))
        zz = text(470, 760, "Z", 70, "#7b6cc0", family="Georgia") + text(540, 690, "z", 54, "#7b6cc0", family="Georgia") + text(595, 640, "z", 40, "#7b6cc0", family="Georgia")
        hand = '<path d="M760 990 Q800 960 830 975" stroke="#c68a5e" stroke-width="30" stroke-linecap="round" fill="none"/>'
        layers += [L("stand", stand), L("clock", clockb, pivot=(930, 900), bobx=(5, .09, 0), sway=(4, .18, 0)),
                   L("ring", ring, pivot=(930, 900), pulse=(.12, .35, 0)), L("zz", zz, drift=(10, -25), alpha=(.3, 1.5)),
                   L("hand", hand, pivot=(760, 990), sway=(10, 1.2, 0))]
    else:
        glw = glow(360, 820, 160, "#9ad1ff", .55, "pgw")
        ph = '<rect x="330" y="770" width="74" height="126" rx="12" fill="#222" transform="rotate(-18 367 833)"/><rect x="336" y="778" width="62" height="106" rx="8" fill="#9ad1ff" transform="rotate(-18 367 833)"/>'
        bub = '<circle cx="420" cy="700" r="18" fill="#fff" opacity=".92"/><circle cx="470" cy="630" r="28" fill="#fff" opacity=".92"/><ellipse cx="580" cy="510" rx="150" ry="110" fill="#fff"/>' + text(580, 558, "?", 130, "#e76f51")
        layers += [L("glow", glw, alpha=(.45, .9)), L("phone", ph, pivot=(367, 833), sway=(4, 1.7, 0)),
                   L("bubble", bub, pivot=(580, 560), pop=0.6, bob=(12, 1.9, 0))]
    return layers


def desk_scene(expr="focused", mood="typing", screen="code", night=False, shirt="#f4a261", sex="f"):
    w1, w2 = ("#2a2f4f", "#1a1d33") if night else ("#fbe8c8", "#f3d5a5")
    bg = bg_rect("dw", [(0, w1), (1, w2)]) + (
        f'<rect x="120" y="280" width="340" height="430" rx="16" fill="#fffaf0" stroke="#d8bf96" stroke-width="5"/>'
        f'<rect x="120" y="280" width="340" height="72" rx="16" fill="#2a9d8f"/>' + text(290, 330, "TODAY", 34, "#fff") +
        "".join(f'<rect x="160" y="{392+i*80}" width="44" height="44" rx="8" fill="none" stroke="#7a6a55" stroke-width="5"/><rect x="226" y="{404+i*80}" width="{190-i*25}" height="20" rx="10" fill="#e3d5bd"/>' for i in range(4)))
    lamp = glow(820, 780, 440, "#fff3c4", .85 if not night else .5, "lg")
    desk = ('<rect x="0" y="1220" width="1080" height="44" fill="#a0673a"/><rect x="0" y="1264" width="1080" height="700" fill="#c99a6b"/>'
            '<path d="M840 1220 L905 1000 L935 1010 L878 1220 Z" fill="#4a4e69"/><path d="M868 1010 L1010 945 L1030 995 L912 1048 Z" fill="#4a4e69"/>'
            '<rect x="70" y="1150" width="110" height="74" rx="10" fill="#f4f1de"/><path d="M180 1170 q30 10 0 34" stroke="#f4f1de" stroke-width="10" fill="none"/>')
    F = person(300, 1225, 1.15, pose="sit", expr=expr, shirt=shirt, sex=sex, arm_r=-62, arm_l=-55)
    laptop = '<path d="M520 1060 L820 1060 L800 1222 L540 1222 Z" fill="#2b2d42"/><rect x="480" y="1212" width="400" height="18" rx="8" fill="#4a4e69"/>'
    scr = '<path d="M536 1074 L804 1074 L788 1208 L552 1208 Z" fill="#9ad1ff"/>' if screen == "code" else '<path d="M536 1074 L804 1074 L788 1208 L552 1208 Z" fill="#fdecea"/>'
    if screen == "code":
        content = "".join(f'<rect x="{565 + (i%2)*20}" y="{1090 + i*24}" width="{80 + (i*53) % 130}" height="10" rx="5" fill="#2b5c8a" opacity=".55"/>' for i in range(5))
        content_anim = {"drift": (0, -8)}
    else:
        content = ('<rect x="552" y="1084" width="236" height="28" fill="#e63946"/>' + text(670, 1105, "Application update", 18, "#fff")
                   + text(670, 1140, "We regret to inform", 18, "#7a1e1e", 600) + text(670, 1166, "you that…", 18, "#7a1e1e", 600))
        content_anim = {"pop": 0.3}
    tick = lambda i: f'<path d="M166 {414+i*80} l14 14 l26 -30" stroke="#2a9d8f" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    layers = [L("bg", bg), L("lamp", lamp, pivot=(820, 780), pulse=(.05, 2.4, 0))]
    if screen == "code":
        layers += [L(f"t{i}", tick(i), pivot=(186, 414 + i * 80), pop=0.4 + 0.5 * i) for i in range(3)]
    layers += person_layers(F, mood) + [L("desk", desk), L("laptop", laptop), L("screen", scr, alpha=(.8, 1.1)), L("content", content, **content_anim),
                                        PROC("dust", type="dust", n=30, color=(255, 246, 220), region=(450, 300, 1080, 1200))]
    if night:
        layers.append(L("rain_win", '<rect x="620" y="260" width="360" height="420" rx="12" fill="#3a4570" opacity=".4"/>'))
    return layers


def couch():
    bg = bg_rect("cw", [(0, "#151a33"), (1, "#0d1022")]) + (
        '<rect x="0" y="1200" width="1080" height="720" fill="#2a2440"/>'
        '<rect x="640" y="300" width="300" height="200" rx="10" fill="#1e2440" stroke="#353d66" stroke-width="10"/>')
    cf, cm, cs = wall_clock(250, 380, 70)
    cm = cm.replace(f'y2="{380-70+22}"', 'y2="340"')
    sofa_back = '<rect x="80" y="760" width="920" height="300" rx="60" fill="#5b4b8a"/>'
    sofa_front = '<rect x="40" y="1020" width="1000" height="200" rx="50" fill="#4a3d75"/><rect x="40" y="980" width="130" height="240" rx="50" fill="#41356a"/><rect x="910" y="980" width="130" height="240" rx="50" fill="#41356a"/>'
    F = person(560, 1215, 1.2, pose="sit", expr="sad", shirt="#6c757d", arm_r=-150, arm_l=10)
    hx, hy = hand_pos(F, "arm_r", -150)
    phone = f'<g transform="rotate(-10 {hx} {hy})"><rect x="{hx-34}" y="{hy-70}" width="68" height="120" rx="12" fill="#1b1b22"/><rect x="{hx-28}" y="{hy-62}" width="56" height="104" rx="8" fill="#9ad1ff"/></g>'
    feed = "".join(f'<rect x="{hx-24}" y="{hy-58+i*26}" width="48" height="18" rx="4" fill="{c}" opacity=".85"/>' for i, c in enumerate(["#e76f51", "#2a9d8f", "#f4a261", "#8e7dbe"]))
    lightg = glow(hx, hy - 20, 260, "#7fc8ff", .55, "fg")
    snacks = '<path d="M820 1220 l40 -50 l40 50 Z" fill="#e9c46a"/><rect x="200" y="1230" width="90" height="26" rx="8" fill="#e76f51" transform="rotate(12 245 1243)"/>'
    return [L("bg", bg), L("cf", cf), L("cm", cm), L("cs", cs, pivot=(250, 380), rotate=300), L("sofa_back", sofa_back),
            *person_layers(F, "idle", extra={"head": {"sway": (2, 4, 0)}}), L("lightg", lightg, alpha=(.55, .7)),
            L("phone", phone, pivot=F.piv["arm_r"], sway=(3, 2.8, 1.4)), L("feed", feed, drift=(0, -14), alpha=(.6, .5)),
            L("sofa_front", sofa_front), L("snacks", snacks)]


def stairs():
    bg = bg_rect("sw", [(0, "#ffe9b8"), (1, "#f2c48c")])
    light = glow(900, 300, 520, "#fffbe6", .95, "dl") + '<rect x="790" y="140" width="220" height="320" rx="10" fill="#fffdf2"/>'
    steps = "".join(f'<rect x="{80 + i*90}" y="{1500 - i*95}" width="{1100}" height="95" fill="{shade("#c08552", 1 + i*0.015 if i else 1)}"/>' for i in range(14))
    steps += "".join(f'<rect x="{80 + i*90}" y="{1500 - i*95}" width="1100" height="10" fill="#e0b080"/>' for i in range(14))
    F = person(540, 1220, 1.0, pose="walk", expr="focused", shirt="#e76f51", arm_l=20, arm_r=-20)
    return [L("bg", bg), L("light", light, pivot=(900, 300), pulse=(.05, 2.6, 0)),
            PROC("sparks", type="sparks", n=40, color=(255, 240, 190), region=(500, 100, 1080, 900)),
            L("steps", steps), *person_layers(F, "walk", extra={k: {"drift": (24, -25)} for k in F.parts})]


def run_park():
    sky = bg_rect("rs", [(0, "#ffcf9e"), (.5, "#ffe3b3"), (1, "#bfe3c0")])
    sun = glow(780, 520, 380, "#fff3c4", .95, "rsg") + '<circle cx="780" cy="520" r="130" fill="#fff5d1"/>'
    hills = '<path d="M-200 1050 Q100 900 400 1000 Q700 880 1000 990 Q1200 940 1400 1000 L1400 1300 L-200 1300 Z" fill="#7fb77e"/>'
    trees = "".join(f'<g><rect x="{x-10}" y="{1010-h}" width="20" height="{h}" fill="#6b4226"/><circle cx="{x}" cy="{1010-h}" r="{h*0.45:.0f}" fill="#4f9d69"/><circle cx="{x-25}" cy="{1010-h+20}" r="{h*0.32:.0f}" fill="#5bb07a"/></g>' for x, h in [(-60, 200), (180, 240), (420, 190), (700, 230), (960, 210), (1220, 240), (1480, 200)])
    path_ = '<path d="M-200 1250 Q540 1150 1400 1240 L1400 1920 L-200 1920 Z" fill="#e6c79c"/><rect x="-200" y="1340" width="1800" height="600" fill="#9ccc8a"/>'
    F = person(500, 1300, 1.05, pose="run", expr="happy", shirt="#2a9d8f", sex="f", style="bun", arm_l=30, arm_r=-30)
    return [L("sky", sky), L("sun", sun, pivot=(780, 520), pulse=(.03, 3, 0)), L("hills", hills, drift=(-14, 0)),
            L("trees", trees, drift=(-80, 0)), L("path", path_), *person_layers(F, "run"),
            PROC("dust", type="dust", n=30, color=(255, 255, 240), region=(0, 300, 1080, 1300))]


def peak():
    sky = bg_rect("pk", [(0, "#3a3f8f"), (.4, "#f08a5d"), (.7, "#ffcf7a"), (1, "#ffe8b0")])
    sun = glow(540, 980, 520, "#fff3c4", .95, "pkg") + '<circle cx="540" cy="980" r="170" fill="#fff6d6"/>'
    rays = "".join(f'<path d="M540 980 L{540+1500*math.cos(math.radians(a-3)):.0f} {980+1500*math.sin(math.radians(a-3)):.0f} L{540+1500*math.cos(math.radians(a+3)):.0f} {980+1500*math.sin(math.radians(a+3)):.0f} Z" fill="#fff" opacity=".12"/>' for a in range(0, 360, 18))
    mtn = '<path d="M-100 1300 L250 1000 L420 1150 L620 980 L900 1220 L1180 1100 L1180 1920 L-100 1920 Z" fill="#5b3d6e" opacity=".8"/>'
    peak_ = '<path d="M150 1920 L540 1240 L930 1920 Z" fill="#3b2550"/><path d="M540 1240 L600 1345 L560 1330 L520 1360 L480 1330 Z" fill="#6c4a85"/>'
    F = person(540, 1250, .95, pose="stand", expr="happy", shirt="#e9c46a", arm_l=150, arm_r=-150)
    birds = "".join(f'<path d="M{x} {y} q12 -10 24 0 q12 -10 24 0" stroke="#3b2550" stroke-width="5" fill="none"/>' for x, y in [(200, 560), (270, 510), (800, 470), (860, 430)])
    return [L("sky", sky), L("rays", rays, pivot=(540, 980), rotate=5), L("sun", sun, pivot=(540, 980), pulse=(.03, 3, 0)),
            L("birds", birds, drift=(22, -6), bob=(6, 1.3, 0)), L("mtn", mtn), L("peak", peak_),
            *person_layers(F, "happy", extra={"arm_l": {"sway": (6, 1.6, 0)}, "arm_r": {"sway": (6, 1.6, .8)}}),
            PROC("sparks", type="sparks", n=40, color=(255, 240, 190), region=(100, 500, 1000, 1300))]


def rain_street():
    sky = bg_rect("rn", [(0, "#4a5568"), (1, "#2d3748")])
    city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1300-y}" fill="{c}"/>' + "".join(f'<rect x="{x+15+j*30}" y="{y+30+i*55}" width="14" height="26" fill="#f6e05e" opacity="{.25 if (i+j)%3 else .6}"/>' for i in range(int((1150-y)/55)) for j in range(int((w-20)/30)))
                   for x, y, w, c in [(-20, 600, 220, "#3c4658"), (200, 480, 200, "#343d4e"), (420, 650, 180, "#3c4658"), (620, 420, 240, "#2f3746"), (880, 560, 220, "#3c4658")])
    clouds = '<ellipse cx="200" cy="250" rx="300" ry="90" fill="#5a6577"/><ellipse cx="760" cy="200" rx="360" ry="100" fill="#556073"/>'
    street = '<rect y="1300" width="1080" height="620" fill="#1f2633"/><ellipse cx="420" cy="1420" rx="260" ry="34" fill="#3b4a63" opacity=".7"/>'
    F = person(420, 1400, 1.05, pose="stand", expr="sad", shirt="#6c757d", arm_r=-160, arm_l=4)
    hx, hy = hand_pos(F, "arm_r", -160)
    umb = (f'<line x1="{hx}" y1="{hy+40}" x2="{hx}" y2="{hy-180}" stroke="#222" stroke-width="7"/>'
           f'<path d="M{hx-230} {hy-170} Q{hx} {hy-380} {hx+230} {hy-170} Q{hx+170} {hy-200} {hx+115} {hy-170} Q{hx+57} {hy-200} {hx} {hy-170} Q{hx-57} {hy-200} {hx-115} {hy-170} Q{hx-170} {hy-200} {hx-230} {hy-170} Z" fill="#1d3557"/>')
    return [L("sky", sky), L("clouds", clouds, drift=(10, 0)), L("city", city), L("street", street),
            PROC("ripples", type="ripples", center=(420, 1420)),
            *person_layers(F, "idle", extra={"head": {"sway": (2, 3.4, 0)}}),
            L("umb", umb, pivot=(hx, hy + 40), sway=(2.5, 2.2, 0)),
            PROC("rain", type="rain", n=140, color=(200, 215, 235), region=(0, 0, 1080, 1700))]


def sky_clear():
    sky = bg_rect("scl", [(0, "#5fa8d3"), (1, "#cae9ff")])
    sun = glow(540, 700, 420, "#fff3c4", .95, "scs") + '<circle cx="540" cy="700" r="150" fill="#fff6d0"/>'
    rainbow = "".join(f'<path d="M80 1300 A460 460 0 0 1 1000 1300" stroke="{c}" stroke-width="26" fill="none" opacity=".55" transform="translate(0 {i*26})"/>' for i, c in enumerate(["#e63946", "#f4a261", "#e9c46a", "#2a9d8f", "#457b9d", "#8e7dbe"]))
    cl = lambda cx, cy, s, col: f'<g fill="{col}"><ellipse cx="{cx}" cy="{cy}" rx="{180*s}" ry="{70*s}"/><circle cx="{cx-70*s}" cy="{cy-30*s}" r="{70*s}"/><circle cx="{cx+40*s}" cy="{cy-50*s}" r="{90*s}"/></g>'
    hills = '<path d="M0 1400 Q270 1280 540 1360 Q810 1270 1080 1380 L1080 1920 L0 1920 Z" fill="#7fb77e"/>'
    return [L("sky", sky), L("sun", sun, pivot=(540, 700), pulse=(.05, 2.5, 0)), L("rainbow", rainbow, pop=1.4),
            L("cloud_l", cl(420, 720, 1.4, "#7d8597"), drift=(-150, 0)), L("cloud_r", cl(680, 640, 1.2, "#8d96a7"), drift=(160, -10)),
            L("cloud_s", cl(200, 330, .8, "#e9eef5"), drift=(-40, 0)), L("hills", hills),
            PROC("dust", type="dust", n=30, color=(255, 255, 255), region=(0, 300, 1080, 1400))]


def sun_walk(expr="happy"):
    sky = bg_rect("swk", [(0, "#8ecae6"), (1, "#e0f4ff")])
    sun = glow(850, 380, 300, "#fff3c4", .95, "swg") + '<circle cx="850" cy="380" r="100" fill="#fff6d0"/>'
    far = '<path d="M-200 1100 Q200 980 600 1060 Q1000 960 1400 1060 L1400 1300 L-200 1300 Z" fill="#90be6d"/>'
    flowers = "".join(f'<g><line x1="{x}" y1="1420" x2="{x}" y2="1360" stroke="#43aa8b" stroke-width="5"/><circle cx="{x}" cy="1355" r="14" fill="{c}"/><circle cx="{x}" cy="1355" r="5" fill="#f9c74f"/></g>' for x, c in zip(range(-100, 1500, 70), ["#f94144", "#f8961e", "#f9c74f", "#f3722c", "#577590"] * 6))
    ground = '<rect y="1220" width="1080" height="700" fill="#b5e48c"/><path d="M-100 1320 Q540 1250 1180 1320 L1180 1400 L-100 1400 Z" fill="#e6c79c"/>'
    F = person(480, 1330, 1.0, pose="walk", expr=expr, shirt="#f4a261", arm_l=20, arm_r=-20)
    return [L("sky", sky), L("sun", sun, pivot=(850, 380), pulse=(.04, 3, 0)), L("far", far, drift=(-12, 0)), L("ground", ground),
            L("flowers", flowers, drift=(-70, 0)), *person_layers(F, "walk"),
            PROC("dust", type="dust", n=25, color=(255, 255, 240), region=(0, 300, 1080, 1300))]


def feed():
    bg = bg_rect("fd", [(0, "#ffd6e0"), (1, "#c8b6ff")])
    mand = mandala(540, 860, 560, "#fff", .2, 20, 3)
    device = ('<path d="M250 2100 L300 1350 Q310 1260 400 1250 L420 1250 L420 2100 Z" fill="#c68a5e"/>'
              '<rect x="290" y="300" width="500" height="1060" rx="60" fill="#1f2233"/><rect x="314" y="360" width="452" height="940" rx="30" fill="#fff"/>'
              '<path d="M300 1300 Q330 1180 420 1200 L470 1260 Q430 1300 360 1310 Z" fill="#a8714d"/>')
    cards = ""
    items = [("#ffb703", "New car!", "car"), ("#219ebc", "Bali trip", "beach"), ("#e63946", "Promoted!", "trophy"), ("#8338ec", "Engaged", "ring"), ("#06d6a0", "Startup raised $2M", "rocket"), ("#fb8500", "Dream house", "house")]
    for i, (c, cap, _) in enumerate(items * 2):
        y = 400 + i * 230
        cards += (f'<rect x="334" y="{y}" width="412" height="210" rx="18" fill="#f5f5f7"/><rect x="350" y="{y+16}" width="380" height="130" rx="12" fill="{c}"/>'
                  f'<circle cx="372" cy="{y+178}" r="16" fill="#ddd"/>' + text(400, y + 186, cap, 26, "#222", 700, "start"))
    clip = '<defs><clipPath id="scr"><rect x="314" y="360" width="452" height="940" rx="30"/></clipPath></defs>'
    hearts = [L(f"h{i}", f'<path d="M{x} {y} c-20 -30 -60 -10 -40 20 l40 40 l40 -40 c20 -30 -20 -50 -40 -20Z" fill="#ff4d6d"/>', pivot=(x, y), pop=0.5 + i * 0.45, drift=(0, -40)) for i, (x, y) in enumerate([(820, 900), (200, 700), (860, 520), (180, 1050)])]
    return [L("bg", bg), L("mand", mand, pivot=(540, 860), rotate=8), L("device", device, bob=(8, 3, 0)),
            L("cards", f'{clip}<g clip-path="url(#scr)">{cards}</g>', drift=(0, -130), bob=(8, 3, 0)), *hearts]


def crossroads():
    sky = bg_rect("cr", [(0, "#a2d2ff"), (1, "#fdf0d5")])
    ground = '<rect y="1150" width="1080" height="770" fill="#c9b18a"/><path d="M440 1920 L520 1150 L560 1150 L640 1920 Z" fill="#e6d3b3"/><path d="M0 1350 L540 1180 L1080 1350 L1080 1420 L540 1230 L0 1420 Z" fill="#e6d3b3"/>'
    hills = '<path d="M0 1160 Q270 1060 540 1120 Q810 1050 1080 1150 L1080 1180 L0 1180Z" fill="#8ab17d"/>'
    post = '<rect x="760" y="560" width="22" height="620" fill="#7a5230"/>'
    signs = [("Engineer", -8, 600, "#e76f51"), ("Doctor", 10, 690, "#2a9d8f"), ("MBA abroad", -6, 780, "#457b9d"), ("Govt job", 8, 870, "#8e7dbe")]
    sign_layers = []
    for i, (lab, rot, y, c) in enumerate(signs):
        dirx = 1 if i % 2 == 0 else -1
        x0 = 771
        body = (f'<g transform="rotate({rot} {x0} {y})"><path d="M{x0} {y-34} L{x0+dirx*230} {y-34} L{x0+dirx*270} {y} L{x0+dirx*230} {y+34} L{x0} {y+34} Z" fill="{c}"/>'
                + text(x0 + dirx * 125, y + 13, lab, 32, "#fff") + '</g>')
        sign_layers.append(L(f"sign{i}", body, pivot=(x0, y), sway=(3, 2 + i * .3, i * .4)))
    F = person(380, 1350, 1.05, pose="stand", expr="worried", shirt="#f4a261", sex="f", arm_l=8, arm_r=-8)
    marks = text(380, 640, "?", 90, "#e76f51") + text(250, 700, "?", 60, "#e76f51") + text(510, 700, "?", 60, "#e76f51")
    return [L("sky", sky), L("hills", hills), L("ground", ground), L("post", post), *sign_layers,
            *person_layers(F, "nervous", extra={"head": {"sway": (8, 2.6, 0)}}), L("marks", marks, pivot=(380, 680), pop=0.6, bob=(8, 1.6, 0))]


def painter():
    bg = room("#fff1e6", "#fde2e4", "#c9a37a", 1300)
    win = '<rect x="620" y="260" width="380" height="460" rx="12" fill="#bde0fe" stroke="#fff" stroke-width="18"/>' + glow(810, 490, 300, "#fff8e1", .8, "pw")
    easel = '<path d="M520 1300 L640 700 L760 1300" stroke="#8d5524" stroke-width="18" fill="none"/><rect x="490" y="1040" width="300" height="20" fill="#8d5524"/>'
    canvas_ = '<rect x="470" y="660" width="340" height="390" fill="#fffdf7" stroke="#d4a373" stroke-width="8"/>'
    art = (f'<defs>{lin("pa", [(0, "#ffafcc"), (1, "#ffd166")])}</defs><rect x="484" y="674" width="312" height="362" fill="url(#pa)"/>'
           '<circle cx="640" cy="880" r="70" fill="#fff3b0"/><path d="M484 960 Q560 900 640 950 Q720 900 796 960 L796 1036 L484 1036 Z" fill="#2a9d8f"/>'
           '<path d="M540 760 q12 -10 24 0 q12 -10 24 0" stroke="#3d405b" stroke-width="5" fill="none"/>')
    F = person(300, 1300, 1.05, pose="stand", expr="happy", shirt="#8e7dbe", sex="m", arm_r=-80, arm_l=10)
    hx, hy = hand_pos(F, "arm_r", -80)
    brush = f'<line x1="{hx}" y1="{hy}" x2="{hx+60}" y2="{hy-50}" stroke="#6b4226" stroke-width="9" stroke-linecap="round"/><circle cx="{hx+62}" cy="{hy-52}" r="9" fill="#e76f51"/>'
    pal = '<ellipse cx="160" cy="1210" rx="90" ry="50" fill="#d4a373"/>' + "".join(f'<circle cx="{120+i*30}" cy="{1200 + (i%2)*16}" r="12" fill="{c}"/>' for i, c in enumerate(["#e63946", "#ffd166", "#06d6a0", "#118ab2"]))
    return [L("bg", bg), L("win", win, pivot=(810, 490), pulse=(.03, 3, 0)), L("easel", easel), L("canvas", canvas_),
            L("art", art, wipe=(0.2, 2.6)), *person_layers(F, "happy", extra={"arm_r": {"sway": (10, .9, 0)}}),
            L("brush", brush, pivot=F.piv["arm_r"], sway=(10, .9, 0)), L("pal", pal),
            PROC("sparks", type="sparks", n=30, color=(255, 200, 220), region=(450, 600, 850, 1100))]


def traffic():
    sky = bg_rect("tf", [(0, "#ff9f68"), (1, "#ffd6a5")])
    city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1250-y}" fill="{c}"/>' for x, y, w, c in [(0, 700, 200, "#b56576"), (180, 560, 180, "#9a5867"), (360, 760, 200, "#b56576"), (560, 600, 220, "#8d4f5f"), (780, 720, 300, "#a65d6e")])
    road = '<rect y="1250" width="1080" height="670" fill="#3d3d4e"/>' + "".join(f'<rect x="{x}" y="1560" width="80" height="14" fill="#f1faee"/>' for x in range(0, 1080, 160))
    def car(x, y, s, col):
        return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 -40 L-160 -120 L120 -120 L180 -40 L220 -30 L220 30 L-220 30 L-220 -30 Z" fill="{col}"/>'
                f'<path d="M-140 -110 L-110 -50 L10 -50 L10 -110 Z M30 -110 L30 -50 L150 -50 L110 -110 Z" fill="#cde7f0"/>'
                f'<circle cx="-130" cy="30" r="40" fill="#222"/><circle cx="130" cy="30" r="40" fill="#222"/><circle cx="-130" cy="30" r="16" fill="#888"/><circle cx="130" cy="30" r="16" fill="#888"/></g>')
    back = car(170, 1380, .8, "#577590") + car(930, 1390, .8, "#90be6d")
    main = car(560, 1520, 1.25, "#e63946")
    driver = (f'<defs>{rgrad("skin_r", shade("#c68a5e",1.12), shade("#c68a5e",.85))}</defs>'
              f'{face(520, 1400, "angry", "#c68a5e", r=40)}{kit.hair_front(520, 1400, "short", "#21160f", r=40)}')
    brake = '<rect x="-230" y="-25" width="24" height="30" fill="#ff1f1f"/>'
    honk = "".join(f'<path d="M{870+i*40} {1380} q30 30 0 60" stroke="#ffd166" stroke-width="8" fill="none" stroke-linecap="round"/>' for i in range(3))
    steam = "".join(f'<circle cx="{520+dx}" cy="{1320}" r="{r}" fill="#fff" opacity=".7"/>' for dx, r in [(-30, 14), (0, 20), (30, 14)])
    lights = f'<g transform="translate(560 1520) scale(1.25)">{brake}</g><g transform="translate(930 1390) scale(.8)">{brake}</g>'
    return [L("sky", sky), L("city", city), L("road", road), L("back", back, bob=(2, .4, 0)), L("main", main, bob=(3, .25, 0)),
            L("driver", driver, pivot=(520, 1440), sway=(5, .5, 0), bob=(3, .25, 0)), L("lights", lights, alpha=(.3, .6)),
            L("honk", honk, pivot=(900, 1410), pulse=(.2, .4, 0), alpha=(.2, .4)), L("steam", steam, drift=(0, -60), alpha=(.2, .8))]


def angry_text():
    bg = bg_rect("at", [(0, "#ffadad"), (1, "#ff7b7b")])
    mand = mandala(540, 860, 560, "#fff", .18, 20, 3)
    device = ('<path d="M250 2100 L300 1350 Q310 1260 400 1250 L420 1250 L420 2100 Z" fill="#c68a5e"/>'
              '<rect x="290" y="300" width="500" height="1060" rx="60" fill="#1f2233"/><rect x="314" y="360" width="452" height="940" rx="30" fill="#f4f6fb"/>'
              '<rect x="314" y="360" width="452" height="90" rx="30" fill="#e9ecf5"/>' + text(540, 418, "Rahul", 32, "#222")
              + '<path d="M300 1300 Q330 1180 420 1200 L470 1260 Q430 1300 360 1310 Z" fill="#a8714d"/>')
    msgs = [("left", "Why didn't you reply??", 500, "#e9ecf5", "#222"), ("right", "I was busy!", 600, "#4361ee", "#fff"),
            ("left", "You ALWAYS do this", 700, "#e9ecf5", "#222"), ("right", "Seriously?!", 800, "#e63946", "#fff"),
            ("right", "FINE. Whatever!!", 900, "#e63946", "#fff")]
    out = [L("bg", bg), L("mand", mand, pivot=(540, 860), rotate=-10), L("device", device, bob=(6, 1.0, 0), bobx=(3, .2, 0))]
    for i, (side, msg, y, c, tc) in enumerate(msgs):
        x0 = 340 if side == "left" else 740
        w = 30 + len(msg) * 17
        xb = x0 if side == "left" else x0 - w
        body = f'<rect x="{xb}" y="{y-36}" width="{w}" height="62" rx="26" fill="{c}"/>' + text(xb + w / 2, y + 6, msg, 28, tc, 600)
        out.append(L(f"m{i}", body, pivot=(xb + w / 2, y), pop=0.3 + i * 0.5, bob=(6, 1.0, 0)))
    out.append(L("typing", '<rect x="340" y="1180" width="400" height="70" rx="35" fill="#fff" stroke="#ccc" stroke-width="3"/>' + text(390, 1226, "|", 40, "#e63946", 400, "start"), alpha=(.2, .5), bob=(6, 1.0, 0)))
    return out


def breathe():
    bg = bg_rect("br", [(0, "#cde7d8"), (1, "#f6f1e9")])
    sun = glow(540, 700, 600, "#fff8e1", .9, "brg")
    F = person(540, 1360, 1.15, pose="stand", expr="calm", shirt="#52b788", sex="f", style="bun", arm_l=25, arm_r=-25)
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="8" fill="#74c69d" transform="rotate({r} {x} {y})"/>' for x, y, r in [(150, 400, 20), (900, 600, -30), (300, 900, 45), (820, 300, 10), (1000, 1000, -15), (90, 1100, 60)])
    ground = '<ellipse cx="540" cy="1370" rx="300" ry="40" fill="#95d5b2" opacity=".6"/>'
    return [L("bg", bg), L("sun", sun, pivot=(540, 700), pulse=(.08, 4, 0)), PROC("ripples", type="breath", center=(540, 950)),
            L("ground", ground), L("leaves", leaves, drift=(20, 30), sway=(2, 4, 0)),
            *person_layers(F, "idle", extra={"torso": {"breathe": (.04, 4)}, "head": {"bob": (6, 4, 0)}})]


def regret():
    bg = bg_rect("rg", [(0, "#232946"), (1, "#121629")])
    lamp = '<rect x="860" y="380" width="14" height="900" fill="#444"/><path d="M820 380 L914 380 L890 330 L844 330 Z" fill="#666"/>' + glow(867, 500, 340, "#ffe8a3", .5, "rl")
    bench = '<rect x="140" y="1180" width="760" height="40" rx="10" fill="#8d6b4f"/><rect x="180" y="1220" width="24" height="120" fill="#5c4033"/><rect x="840" y="1220" width="24" height="120" fill="#5c4033"/><rect x="140" y="1000" width="760" height="30" rx="10" fill="#8d6b4f"/>'
    F = person(520, 1340, 1.05, pose="sit", expr="sad", shirt="#6c757d", arm_r=-40, arm_l=10, head_tilt=12)
    ground = '<rect y="1340" width="1080" height="580" fill="#1b1f3a"/>'
    return [L("bg", bg), L("lamp", lamp, pivot=(867, 500), pulse=(.04, 2, 0)), L("ground", ground), L("bench", bench),
            *person_layers(F, "idle", extra={"head": {"sway": (2, 4, 0)}}), PROC("rain", type="rain", n=60, color=(170, 180, 220), region=(0, 0, 1080, 1340))]


# ================================================================== scenes added for 6.35 / 6.17
def notif_card(x, y, col, title, sub, w=380):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="104" rx="26" fill="#fff" stroke="#e1e4ee" stroke-width="3"/>'
            f'<circle cx="{x+52}" cy="{y+52}" r="30" fill="{col}"/>' + text(x + 96, y + 46, title, 28, "#2b2d42", 700, "start")
            + text(x + 96, y + 82, sub, 24, "#6b7088", 400, "start"))


def distracted():
    layers = desk_scene("worried", "idle", "code", shirt="#457b9d", sex="m")
    cards = [(560, 300, "#e63946", "New message", "Hey, you free?"), (90, 420, "#f4a261", "Sale: 50% off", "Only today!"),
             (600, 560, "#2a9d8f", "12 new likes", "on your photo"), (120, 760, "#8338ec", "Breaking news", "Tap to read"),
             (580, 840, "#ffb703", "Reminder", "Reply to emails")]
    for i, (x, y, c, t1, t2) in enumerate(cards):
        layers.append(L(f"n{i}", notif_card(x, y, c, t1, t2), pivot=(x + 190, y + 52), pop=0.25 + i * 0.42, bob=(6, 1.6 + i * .2, i * .3)))
    return layers


def icon(kind, cx, cy, r=46, col="#fff"):
    base = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'
    k = {
        "mail": f'<rect x="{cx-24}" y="{cy-16}" width="48" height="32" rx="4" fill="#e63946"/><path d="M{cx-24} {cy-16} L{cx} {cy+4} L{cx+24} {cy-16}" stroke="#fff" stroke-width="4" fill="none"/>',
        "bell": f'<path d="M{cx-20} {cy+12} Q{cx-20} {cy-24} {cx} {cy-24} Q{cx+20} {cy-24} {cx+20} {cy+12} Z" fill="#f4a261"/><circle cx="{cx}" cy="{cy+18}" r="6" fill="#f4a261"/>',
        "play": f'<rect x="{cx-26}" y="{cy-18}" width="52" height="36" rx="10" fill="#ff0033"/><path d="M{cx-6} {cy-9} L{cx+10} {cy} L{cx-6} {cy+9} Z" fill="#fff"/>',
        "cart": f'<path d="M{cx-24} {cy-16} L{cx-14} {cy-16} L{cx-6} {cy+10} L{cx+20} {cy+10} L{cx+24} {cy-8} L{cx-10} {cy-8}" stroke="#2a9d8f" stroke-width="5" fill="none"/><circle cx="{cx-2}" cy="{cy+20}" r="5" fill="#2a9d8f"/><circle cx="{cx+16}" cy="{cy+20}" r="5" fill="#2a9d8f"/>',
        "chat": f'<path d="M{cx-26} {cy-18} h52 v30 h-30 l-12 12 v-12 h-10 Z" fill="#4361ee"/>',
        "heart": f'<path d="M{cx} {cy+20} c-30 -20 -30 -44 -12 -46 c8 0 12 6 12 10 c0 -4 4 -10 12 -10 c18 2 18 26 -12 46Z" fill="#ff4d6d"/>',
        "clock": f'<circle cx="{cx}" cy="{cy}" r="22" fill="none" stroke="#2b2d42" stroke-width="5"/><path d="M{cx} {cy-12} L{cx} {cy} L{cx+10} {cy+6}" stroke="#2b2d42" stroke-width="5" fill="none"/>',
        "money": text(cx, cy + 16, "₹", 48, "#2a9d8f", 800),
    }[kind]
    return base + k


def chaos_mind():
    bg = bg_rect("cm", [(0, "#3a0ca3"), (1, "#7209b7")]) + glow(540, 760, 700, "#f72585", .35, "cmg")
    F = person(540, 1820, 2.3, pose="stand", expr="worried", shirt="#4cc9f0", arm_l=6, arm_r=-6)
    hx, hy = F.piv["head_c"]
    ring1 = "".join(icon(k, hx + 330 * math.cos(math.radians(a)), hy + 330 * math.sin(math.radians(a))) for k, a in zip(["mail", "bell", "play", "cart"], [0, 90, 180, 270]))
    ring2 = "".join(icon(k, hx + 470 * math.cos(math.radians(a)), hy + 470 * math.sin(math.radians(a)), 40) for k, a in zip(["chat", "heart", "clock", "money"], [45, 135, 225, 315]))
    swirl = "".join(f'<path d="M{hx-220+i*20} {hy-260} q60 -60 120 0 t120 0" stroke="#fff" stroke-width="5" fill="none" opacity=".35"/>' for i in range(3))
    return [L("bg", bg), L("swirl", swirl, pivot=(hx, hy - 260), sway=(8, 1.5, 0)), *person_layers(F, "nervous"),
            L("ring1", ring1, pivot=(hx, hy), rotate=28), L("ring2", ring2, pivot=(hx, hy), rotate=-18),
            PROC("sparks", type="sparks", n=40, color=(255, 200, 255), region=(0, 200, 1080, 1700))]


def late_work():
    layers = desk_scene("sad", "typing", "code", night=True, shirt="#6c757d", sex="m")
    digital = ('<rect x="560" y="300" width="300" height="130" rx="18" fill="#111827"/>' + text(710, 395, "2:07 AM", 66, "#ef4444", 700, "middle", "Courier New, monospace"))
    cups = "".join(f'<path d="M{x} 1222 l8 -70 h56 l8 70 Z" fill="{c}"/><rect x="{x+6}" y="1170" width="60" height="10" fill="#fff" opacity=".5"/>' for x, c in [(70, "#e9c46a"), (150, "#f4a261"), (230, "#e76f51")])
    steam = "".join(f'<path d="M{x} 1140 q12 -20 0 -40 q-12 -20 0 -40" stroke="#fff" stroke-width="5" fill="none" opacity=".5"/>' for x in (110, 190, 270))
    yawn = text(330, 690, "Z", 54, "#9aa5c0", 700, "middle", "Georgia") + text(380, 640, "z", 40, "#9aa5c0", 700, "middle", "Georgia")
    layers.insert(2, L("digital", digital, alpha=(.75, 1.0)))
    layers += [L("cups", cups), L("steam", steam, drift=(0, -30), alpha=(.2, 1.2)), L("yawn", yawn, drift=(8, -20), alpha=(.2, 1.5))]
    return layers


def balance():
    bg = bg_rect("bl", [(0, "#fdf0d5"), (1, "#f7d6a8")]) + glow(540, 760, 600, "#fff8e1", .9, "blg")
    stand = '<rect x="522" y="700" width="36" height="760" rx="10" fill="#8d5524"/><path d="M380 1500 L700 1500 L640 1440 L440 1440 Z" fill="#6b4226"/><circle cx="540" cy="700" r="30" fill="#e9c46a"/>'
    beam = '<rect x="170" y="688" width="740" height="26" rx="13" fill="#b5651d"/><circle cx="190" cy="701" r="16" fill="#e9c46a"/><circle cx="890" cy="701" r="16" fill="#e9c46a"/>'
    def pan(cx, label, items, col):
        return (f'<line x1="{cx}" y1="701" x2="{cx-130}" y2="980" stroke="#6b4226" stroke-width="4"/><line x1="{cx}" y1="701" x2="{cx+130}" y2="980" stroke="#6b4226" stroke-width="4"/>'
                f'<path d="M{cx-160} 980 Q{cx} 1060 {cx+160} 980 Z" fill="{col}"/>{items}' + text(cx, 1110, label, 44, "#3d2c1e", 800))
    work = pan(190, "WORK", '<rect x="120" y="900" width="140" height="80" rx="8" fill="#2b2d42"/><rect x="130" y="910" width="120" height="58" rx="5" fill="#9ad1ff"/><path d="M230 980 l6 -46 h40 l6 46 Z" fill="#e76f51"/>', "#d4a373")
    rest = pan(890, "REST", '<path d="M830 980 Q860 900 930 930 Q900 935 890 960 Q880 985 830 980 Z" fill="#ffd166"/><rect x="900" y="940" width="70" height="40" rx="18" fill="#cdb4db"/><circle cx="860" cy="890" r="14" fill="#fff"/>', "#a3c4bc")
    return [L("bg", bg), L("stand", stand),
            L("work", work, bob=(28, 3.2, 0)), L("rest", rest, bob=(28, 3.2, 1.6)),
            L("beam", beam, pivot=(540, 701), sway=(4.5, 3.2, .8)),
            PROC("sparks", type="sparks", n=35, color=(255, 210, 120), region=(100, 300, 1000, 1400))]


IV = (60, 260, 760, 1351)
SHOTS = {
    "kuru_wide": {"vb": FULL, "layers": kuru_wide(), "cam": {"zoom": (1.04, 1.12), "pan": ((-40, 0), (40, -20))}},
    "kuru_close": {"vb": FULL, "layers": kuru_close(), "cam": {"zoom": (1.06, 1.14), "pan": ((-20, 20), (20, -20))}},
    "shloka": {"vb": FULL, "layers": panel("#3a0f22", "#16081a"), "cam": {"zoom": (1.0, 1.04), "pan": ((0, 0), (0, 0))}},
    "takeaway": {"vb": FULL, "layers": panel(P['night'], "#0b0d1f"), "cam": {"zoom": (1.0, 1.04), "pan": ((0, 0), (0, 0))}},
    "interview": {"vb": IV, "layers": interview(), "cam": {"zoom": (1.04, 1.12), "pan": ((0, 30), (0, -20))}},
    "clock": {"vb": FULL, "layers": clock_layers(), "cam": {"zoom": (1.12, 1.02), "pan": ((0, -40), (0, 0))}},
    "night": {"vb": FULL, "layers": night_bed(), "cam": {"zoom": (1.05, 1.15), "pan": ((40, 0), (-40, -20))}},
    "phone": {"vb": FULL, "layers": phone_layers(), "cam": {"zoom": (1.04, 1.12), "pan": ((0, 40), (0, -10))}},
    "focus": {"vb": FULL, "layers": desk_scene(), "cam": {"zoom": (1.05, 1.13), "pan": ((-40, 20), (30, -10))}},
    "lotus": {"vb": FULL, "layers": lotus_layers(), "cam": {"zoom": (1.04, 1.12), "pan": ((0, -40), (0, 20))}},
    "couch": {"vb": FULL, "layers": couch(), "cam": {"zoom": (1.04, 1.14), "pan": ((0, 30), (0, -20))}},
    "alarm": {"vb": FULL, "layers": night_bed("sad", alarm=True), "cam": {"zoom": (1.05, 1.12), "pan": ((40, 0), (-30, 0))}},
    "stairs": {"vb": FULL, "layers": stairs(), "cam": {"zoom": (1.06, 1.12), "pan": ((-30, 40), (40, -40))}},
    "run": {"vb": FULL, "layers": run_park(), "cam": {"zoom": (1.06, 1.12), "pan": ((-20, 0), (20, 0))}},
    "peak": {"vb": FULL, "layers": peak(), "cam": {"zoom": (1.12, 1.03), "pan": ((0, -40), (0, 0))}},
    "rain": {"vb": FULL, "layers": rain_street(), "cam": {"zoom": (1.04, 1.12), "pan": ((-30, 0), (20, -20))}},
    "rejected": {"vb": FULL, "layers": desk_scene("sad", "idle", "reject", night=True, shirt="#6c757d", sex="m"), "cam": {"zoom": (1.04, 1.16), "pan": ((40, 30), (60, 10))}},
    "sky_clear": {"vb": FULL, "layers": sky_clear(), "cam": {"zoom": (1.04, 1.10), "pan": ((0, 20), (0, -20))}},
    "sun_walk": {"vb": FULL, "layers": sun_walk(), "cam": {"zoom": (1.06, 1.12), "pan": ((-20, 0), (20, 0))}},
    "calm_walk": {"vb": FULL, "layers": sun_walk("calm"), "cam": {"zoom": (1.06, 1.12), "pan": ((-20, 0), (20, 0))}},
    "feed": {"vb": FULL, "layers": feed(), "cam": {"zoom": (1.04, 1.10), "pan": ((0, 30), (0, -20))}},
    "crossroads": {"vb": FULL, "layers": crossroads(), "cam": {"zoom": (1.04, 1.12), "pan": ((-20, 20), (20, -20))}},
    "painter": {"vb": FULL, "layers": painter(), "cam": {"zoom": (1.05, 1.12), "pan": ((20, 20), (-20, -10))}},
    "traffic": {"vb": FULL, "layers": traffic(), "cam": {"zoom": (1.04, 1.12), "pan": ((-30, 20), (30, 0))}},
    "angry_text": {"vb": FULL, "layers": angry_text(), "cam": {"zoom": (1.04, 1.10), "pan": ((0, 20), (0, -20))}},
    "regret": {"vb": FULL, "layers": regret(), "cam": {"zoom": (1.04, 1.12), "pan": ((0, 20), (0, -20))}},
    "breathe": {"vb": FULL, "layers": breathe(), "cam": {"zoom": (1.08, 1.02), "pan": ((0, -20), (0, 0))}},
    "distracted": {"vb": FULL, "layers": distracted(), "cam": {"zoom": (1.04, 1.12), "pan": ((0, 20), (0, -20))}},
    "chaos_mind": {"vb": FULL, "layers": chaos_mind(), "cam": {"zoom": (1.04, 1.12), "pan": ((0, 0), (0, -30))}},
    "late_work": {"vb": FULL, "layers": late_work(), "cam": {"zoom": (1.04, 1.14), "pan": ((30, 20), (50, 0))}},
    "balance": {"vb": FULL, "layers": balance(), "cam": {"zoom": (1.06, 1.12), "pan": ((0, 20), (0, -10))}},
}
