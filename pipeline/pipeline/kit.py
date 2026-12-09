"""Character kit (v4 art): expressive modern people, Krishna, Arjuna, chariot. All original vector art.
Every figure returns {"parts": {name: svg}, "piv": {name: (x, y)}} in scene coordinates so parts can animate.
"""
import math

SKIN = {"m": "#c68a5e", "f": "#d39a6e"}


def grad(id_, c1, c2, vertical=True):
    x2, y2 = (0, 1) if vertical else (1, 0)
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')


def rgrad(id_, c1, c2, cx=.38, cy=.35):
    return (f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r=".75">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>')


def shade(hexc, k):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    f = (lambda v: int(max(0, min(255, v * k)))) if k < 1 else (lambda v: int(v + (255 - v) * (k - 1)))
    return "#%02x%02x%02x" % (f(r), f(g), f(b))


_N = [0]


class Fig:
    def __init__(self, x, y, s, flip=False):
        self.x, self.y, self.s, self.flip = x, y, s, flip
        self.parts, self.piv = {}, {}
        _N[0] += 1
        self.uid = f"f{_N[0]}"

    def g(self, body, defs=""):
        sx = -self.s if self.flip else self.s
        out = f'<defs>{defs}</defs><g transform="translate({self.x} {self.y}) scale({sx} {self.s})">{body}</g>'
        for gid in ("shirt_g", "skin_r", "pants_g", "kskin", "kdhoti", "kgold", "armor", "acloth"):
            out = out.replace(f'id="{gid}"', f'id="{gid}_{self.uid}"').replace(f'url(#{gid})', f'url(#{gid}_{self.uid})')
        return out

    def m(self, lx, ly):
        return (self.x + (-lx if self.flip else lx) * self.s, self.y + ly * self.s)


# ------------------------------------------------------------------ faces
def face(cx, cy, expr="neutral", skin="#c68a5e", r=48, eyes_closed=False):
    sk_d = shade(skin, .82)
    out = [f'<circle cx="{cx-r+2}" cy="{cy+4}" r="10" fill="{sk_d}"/><circle cx="{cx+r-2}" cy="{cy+4}" r="10" fill="{sk_d}"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#skin_r)"/>']
    ex, ey = 17, cy - 2
    brows = {"neutral": ((-27, -22), (-8, -23)), "worried": ((-27, -19), (-8, -27)), "sad": ((-27, -18), (-8, -26)),
             "happy": ((-27, -25), (-8, -27)), "calm": ((-27, -23), (-8, -24)), "angry": ((-27, -27), (-8, -17)),
             "focused": ((-27, -22), (-8, -21)), "surprised": ((-27, -29), (-8, -31))}[expr]
    (a1, b1), (a2, b2) = brows
    for sgn in (-1, 1):
        out.append(f'<path d="M{cx + sgn*-a1} {cy+b1} Q{cx + sgn*-(a1+a2)/2} {cy+min(b1,b2)-3} {cx + sgn*-a2} {cy+b2}" '
                   f'stroke="#2a1a10" stroke-width="5" fill="none" stroke-linecap="round"/>')
    if eyes_closed or expr == "calm":
        for sgn in (-1, 1):
            out.append(f'<path d="M{cx+sgn*ex-8} {ey+1} Q{cx+sgn*ex} {ey+7} {cx+sgn*ex+8} {ey+1}" stroke="#2a1a10" stroke-width="4" fill="none" stroke-linecap="round"/>')
    else:
        ry = 11 if expr == "surprised" else 9
        for sgn in (-1, 1):
            out.append(f'<ellipse cx="{cx+sgn*ex}" cy="{ey}" rx="8" ry="{ry}" fill="#fff"/>'
                       f'<circle cx="{cx+sgn*ex+1.5}" cy="{ey+1}" r="5.5" fill="#22160e"/>'
                       f'<circle cx="{cx+sgn*ex+3.5}" cy="{ey-1.5}" r="1.8" fill="#fff"/>')
    out.append(f'<path d="M{cx+2} {cy+4} Q{cx+7} {cy+14} {cx} {cy+16}" stroke="{sk_d}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    mouth = {"neutral": f"M{cx-10} {cy+27} Q{cx} {cy+30} {cx+10} {cy+27}",
             "worried": f"M{cx-11} {cy+30} Q{cx-4} {cy+26} {cx} {cy+29} Q{cx+5} {cy+32} {cx+11} {cy+28}",
             "sad": f"M{cx-12} {cy+32} Q{cx} {cy+24} {cx+12} {cy+32}",
             "happy": f"M{cx-15} {cy+24} Q{cx} {cy+40} {cx+15} {cy+24}",
             "calm": f"M{cx-11} {cy+26} Q{cx} {cy+34} {cx+11} {cy+26}",
             "angry": f"M{cx-13} {cy+33} Q{cx} {cy+25} {cx+13} {cy+33}",
             "focused": f"M{cx-9} {cy+28} L{cx+9} {cy+28}",
             "surprised": f"M{cx-7} {cy+29} Q{cx} {cy+20} {cx+7} {cy+29} Q{cx} {cy+38} {cx-7} {cy+29}"}[expr]
    fill = "#7a2e22" if expr in ("happy", "surprised") else "none"
    out.append(f'<path d="{mouth}" stroke="#6b2a1e" stroke-width="4.5" fill="{fill}" stroke-linecap="round"/>')
    if expr in ("happy", "calm"):
        out.append(f'<circle cx="{cx-28}" cy="{cy+16}" r="9" fill="#e8806a" opacity=".35"/><circle cx="{cx+28}" cy="{cy+16}" r="9" fill="#e8806a" opacity=".35"/>')
    if expr == "angry":
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#d62828" opacity=".22"/>')
    return "".join(out)


def hair_back(cx, cy, style, col, r=48):
    if style == "long":
        return f'<path d="M{cx-r-4} {cy-10} Q{cx-r-10} {cy+50} {cx-r+10} {cy+78} L{cx+r-10} {cy+78} Q{cx+r+10} {cy+50} {cx+r+4} {cy-10} Z" fill="{shade(col, .8)}"/>'
    if style == "bun":
        return f'<circle cx="{cx}" cy="{cy-r-12}" r="24" fill="{col}"/>'
    return ""


def hair_front(cx, cy, style, col, r=48):
    hi = shade(col, 1.35)
    if style in ("long", "bun"):
        return (f'<path d="M{cx-r-4} {cy+6} Q{cx-r-2} {cy-r-14} {cx} {cy-r-10} Q{cx+r+2} {cy-r-14} {cx+r+4} {cy+6} '
                f'Q{cx+r-6} {cy-20} {cx+10} {cy-30} Q{cx-20} {cy-24} {cx-r+8} {cy-4} Z" fill="{col}"/>'
                f'<path d="M{cx-18} {cy-r-4} Q{cx+6} {cy-r-10} {cx+24} {cy-r+2}" stroke="{hi}" stroke-width="5" fill="none" opacity=".6" stroke-linecap="round"/>')
    return (f'<path d="M{cx-r-3} {cy+2} Q{cx-r-6} {cy-r-16} {cx+4} {cy-r-12} Q{cx+r+8} {cy-r-10} {cx+r+3} {cy+2} '
            f'Q{cx+r-4} {cy-24} {cx+18} {cy-30} Q{cx-6} {cy-22} {cx-r+6} {cy-8} Z" fill="{col}"/>'
            f'<path d="M{cx-14} {cy-r-6} Q{cx+8} {cy-r-12} {cx+26} {cy-r}" stroke="{hi}" stroke-width="5" fill="none" opacity=".55" stroke-linecap="round"/>')


# ------------------------------------------------------------------ modern person
def person(x, y, s=1.0, pose="stand", shirt="#2a9d8f", pants="#2b2d42", sex="m", hair="#21160f", style=None,
           expr="neutral", flip=False, arm_l=6, arm_r=-6, eyes_closed=False, head_tilt=0, head_scale=1.0):
    F = Fig(x, y, s, flip)
    skin = SKIN[sex]
    style = style or ("short" if sex == "m" else "long")
    sh_l, sh_d = shade(shirt, 1.12), shade(shirt, .72)
    defs = grad("shirt_g", sh_l, sh_d) + rgrad("skin_r", shade(skin, 1.12), shade(skin, .85)) + grad("pants_g", shade(pants, 1.15), shade(pants, .75))
    if pose in ("stand", "walk", "run"):
        hip, sy, neck, hc = (0, -262), -440, (0, -462), (0, -522)
    else:  # sit / desk / couch
        hip, sy, neck, hc = (-110, -215), -395, (-110, -417), (-110, -477)
    hx, hy = hip
    # legs
    if pose in ("stand", "walk", "run"):
        for side, name in ((-1, "leg_l"), (1, "leg_r")):
            lx = hx + side * 24
            body = (f'<path d="M{lx} {hy} L{lx + side*2} -18" stroke="{pants}" stroke-width="48" stroke-linecap="round"/>'
                    f'<ellipse cx="{lx + side*2 + 14}" cy="-8" rx="32" ry="14" fill="#1b1b22"/>')
            F.parts[name] = F.g(body, defs)
            F.piv[name] = F.m(lx, hy)
    else:
        body = (f'<path d="M{hx-10} {hy+5} L40 {hy+5}" stroke="{pants}" stroke-width="56" stroke-linecap="round"/>'
                f'<path d="M40 {hy+5} L46 -16" stroke="{shade(pants, .85)}" stroke-width="46" stroke-linecap="round"/>'
                f'<ellipse cx="64" cy="-8" rx="32" ry="14" fill="#1b1b22"/>')
        F.parts["legs"] = F.g(body, defs)
        F.piv["legs"] = F.m(40, -10)
    # torso
    tx = hx
    torso = (f'<rect x="{tx-13}" y="{neck[1]-6}" width="26" height="34" fill="{shade(skin,.88)}"/>'
             f'<path d="M{tx-60} {sy+14} Q{tx-60} {sy-6} {tx-30} {sy-10} L{tx+30} {sy-10} Q{tx+60} {sy-6} {tx+60} {sy+14} '
             f'L{tx+52} {hy+8} Q{tx} {hy+18} {tx-52} {hy+8} Z" fill="url(#shirt_g)"/>'
             f'<path d="M{tx-16} {sy-10} L{tx} {sy+14} L{tx+16} {sy-10}" fill="{shade(skin,.92)}"/>'
             f'<path d="M{tx-52} {hy+2} Q{tx} {hy+12} {tx+52} {hy+2}" stroke="{sh_d}" stroke-width="6" fill="none" opacity=".6"/>')
    F.parts["torso"] = F.g(torso, defs)
    F.piv["hip"] = F.m(hx, hy + 10)
    # arms
    for side, name, ang in ((-1, "arm_l", arm_l), (1, "arm_r", arm_r)):
        ax = tx + side * 56
        a = (-ang if side < 0 else ang)
        body = (f'<g transform="rotate({ang} {ax} {sy+6})"><path d="M{ax} {sy+6} L{ax} {sy+170}" stroke="{shirt}" stroke-width="34" stroke-linecap="round"/>'
                f'<circle cx="{ax}" cy="{sy+188}" r="17" fill="{skin}"/></g>')
        F.parts[name] = F.g(body, defs)
        F.piv[name] = F.m(ax, sy + 6)
    # head
    cx, cy = hc
    if hair_back(cx, cy, style, hair):
        F.parts["hair_back"] = F.g(f'<g transform="rotate({head_tilt} {cx} {neck[1]}) translate({cx} {neck[1]}) scale({head_scale}) translate({-cx} {-neck[1]})">{hair_back(cx, cy, style, hair)}</g>', defs)
    head = (f'<g transform="rotate({head_tilt} {cx} {neck[1]}) translate({cx} {neck[1]}) scale({head_scale}) translate({-cx} {-neck[1]})">'
            f'{face(cx, cy, expr, skin, eyes_closed=eyes_closed)}{hair_front(cx, cy, style, hair)}</g>')
    F.parts["head"] = F.g(head, defs)
    F.piv["neck"] = F.m(cx, neck[1] + 4)
    F.piv["head_c"] = F.m(cx, cy)
    return F


def anims_person(F, mood="idle", t0=0.0):
    """Default motion recipes per mood -> list of (part, anim) in draw order."""
    p = F.piv
    legs = [k for k in ("legs", "leg_l", "leg_r") if k in F.parts]
    A = {k: {} for k in F.parts}
    A["torso"] = {"pivot": p["hip"], "breathe": (.018, 2.8)}
    A["head"] = {"pivot": p["neck"], "sway": (2.5, 3.0, t0)}
    for k in ("arm_l", "arm_r"):
        A[k] = {"pivot": p[k], "sway": (3, 2.8, t0 + (0 if k == "arm_l" else 1.4))}
    if mood == "nervous":
        A["head"] = {"pivot": p["neck"], "sway": (5, 1.9, t0), "bob": (2, 2.4, 0)}
        if "legs" in A: A["legs"] = {"pivot": p["legs"], "bob": (5, .32, 0)}
    if mood == "angry":
        A["head"] = {"pivot": p["neck"], "sway": (3, .5, t0), "bobx": (2, .25, 0)}
        A["arm_r"] = {"pivot": p["arm_r"], "sway": (14, .5, 0)}
    if mood == "typing":
        A["arm_r"] = {"pivot": p["arm_r"], "sway": (3, .26, 0)}
        A["arm_l"] = {"pivot": p["arm_l"], "sway": (3, .26, .13)}
        A["head"] = {"pivot": p["neck"], "sway": (2.5, 1.5, 0)}
    if mood == "walk":
        A["leg_l"] = {"pivot": p["leg_l"], "sway": (16, 1.0, 0)}
        A["leg_r"] = {"pivot": p["leg_r"], "sway": (16, 1.0, .5)}
        A["arm_l"] = {"pivot": p["arm_l"], "sway": (14, 1.0, .5)}
        A["arm_r"] = {"pivot": p["arm_r"], "sway": (14, 1.0, 0)}
        A["torso"]["bob"] = (5, .5, 0); A["head"]["bob"] = (5, .5, 0)
    if mood == "run":
        A["leg_l"] = {"pivot": p["leg_l"], "sway": (32, .62, 0), "bob": (8, .31, 0)}
        A["leg_r"] = {"pivot": p["leg_r"], "sway": (32, .62, .31), "bob": (8, .31, 0)}
        A["arm_l"] = {"pivot": p["arm_l"], "sway": (35, .62, .31), "bob": (8, .31, 0)}
        A["arm_r"] = {"pivot": p["arm_r"], "sway": (35, .62, 0), "bob": (8, .31, 0)}
        A["torso"] = {"pivot": p["hip"], "bob": (8, .31, 0)}
        A["head"] = {"pivot": p["neck"], "bob": (8, .31, 0), "sway": (2, .62, 0)}
    if mood == "happy":
        A["head"] = {"pivot": p["neck"], "sway": (4, 1.6, t0), "bob": (3, .8, 0)}
    if "hair_back" in F.parts:
        A["hair_back"] = dict(A["head"])
    order = legs + ["hair_back", "arm_l", "torso", "head", "arm_r"]
    return [(k, A[k]) for k in order if k in F.parts]


# ------------------------------------------------------------------ Krishna (standing, teaching)
def krishna(x, y, s=1.0, flip=False, pose="bless"):
    F = Fig(x, y, s, flip)
    blue, blue_d, gold, gold_d, yellow = "#3f78c8", "#244f8f", "#f0c24b", "#b8861f", "#f6c445"
    defs = (rgrad("kskin", "#6a9ee0", blue_d) + grad("kdhoti", "#ffd86b", "#d99a16") + grad("kgold", "#ffe08a", gold_d)
            + rgrad("skin_r", "#6a9ee0", blue_d))
    body = (f'<path d="M-62 -300 Q-80 -150 -70 -10 L70 -10 Q80 -150 62 -300 Z" fill="url(#kdhoti)"/>'
            + "".join(f'<path d="M{-50+i*20} -280 Q{-46+i*20} -150 {-54+i*22} -14" stroke="#c98a10" stroke-width="3" fill="none" opacity=".55"/>' for i in range(6))
            + f'<ellipse cx="-34" cy="-6" rx="30" ry="12" fill="{blue_d}"/><ellipse cx="34" cy="-6" rx="30" ry="12" fill="{blue_d}"/>'
            f'<path d="M-58 -455 Q-64 -470 -40 -478 L40 -478 Q64 -470 58 -455 L62 -300 L-62 -300 Z" fill="url(#kskin)"/>'
            f'<path d="M-64 -310 L64 -310 L60 -285 L-60 -285 Z" fill="url(#kgold)"/>'
            f'<path d="M-40 -470 Q0 -400 40 -470" stroke="url(#kgold)" stroke-width="9" fill="none"/>'
            f'<path d="M-46 -472 Q0 -360 46 -472" stroke="#ffe7a3" stroke-width="5" fill="none"/>'
            + "".join(f'<circle cx="{-52 + 104*i/14:.0f}" cy="{-470 + 140*math.sin(math.pi*i/14):.0f}" r="9" fill="{c}"/>'
                      for i, c in enumerate(["#f25c54", "#fff", "#f4a261"] * 5))
            + f'<path d="M-30 -478 Q-60 -430 -70 -300" stroke="{yellow}" stroke-width="16" fill="none" opacity=".85"/>')
    F.parts["body"] = F.g(body, defs)
    arm_rest = (f'<path d="M58 -462 Q84 -380 76 -300" stroke="url(#kskin)" stroke-width="30" stroke-linecap="round" fill="none"/>'
                f'<rect x="64" y="-372" width="26" height="10" rx="5" fill="url(#kgold)"/><circle cx="76" cy="-290" r="17" fill="{blue}"/>')
    F.parts["arm_rest"] = F.g(arm_rest, defs)
    F.piv["arm_rest"] = F.m(58, -462)
    arm_bless = (f'<path d="M-56 -462 Q-110 -420 -118 -560" stroke="url(#kskin)" stroke-width="30" stroke-linecap="round" fill="none"/>'
                 f'<rect x="-128" y="-520" width="22" height="10" rx="5" fill="url(#kgold)" transform="rotate(-10 -117 -515)"/>'
                 f'<rect x="-136" y="-612" width="34" height="50" rx="14" fill="{blue}"/><rect x="-104" y="-590" width="12" height="26" rx="6" fill="{blue}" transform="rotate(30 -98 -577)"/>'
                 f'<path d="M-130 -600 L-130 -580 M-122 -604 L-122 -580 M-114 -604 L-114 -580" stroke="{blue_d}" stroke-width="2" opacity=".6"/>')
    if pose == "flute":
        arm_rest = (f'<path d="M58 -462 Q100 -470 120 -540" stroke="url(#kskin)" stroke-width="30" stroke-linecap="round" fill="none"/>'
                    f'<circle cx="122" cy="-548" r="16" fill="{blue}"/>')
        arm_bless = (f'<path d="M-56 -462 Q-40 -500 10 -520" stroke="url(#kskin)" stroke-width="30" stroke-linecap="round" fill="none"/>'
                     f'<path d="M-24 -512 L190 -566" stroke="#7a4a1d" stroke-width="13" stroke-linecap="round"/>'
                     f'<path d="M40 -528 l0 0 M80 -538 l0 0 M120 -548 l0 0" stroke="#2b1a0e" stroke-width="5" stroke-linecap="round"/>'
                     f'<path d="M-10 -515 l8 -2 M170 -561 l8 -2" stroke="{gold}" stroke-width="15"/>'
                     f'<circle cx="16" cy="-522" r="15" fill="{blue}"/>')
        F.parts["arm_rest"] = F.g(arm_rest, defs)
    F.parts["arm_bless"] = F.g(arm_bless, defs)
    F.piv["arm_bless"] = F.m(-56, -462)
    cx, cy = 0, -540
    F.parts["hair"] = F.g('<path d="M-50 -560 Q-66 -500 -54 -455 Q0 -440 54 -455 Q66 -500 50 -560 Z" fill="#141018"/>', defs)
    head = (f'<rect x="-14" y="-500" width="28" height="30" fill="{blue_d}"/>'
            f'{face(cx, cy, "calm", blue, r=50)}'
            f'<path d="M-50 -556 Q0 -592 50 -556 L46 -540 Q0 -560 -46 -540 Z" fill="#141018"/>'
            f'<circle cx="-50" cy="-520" r="7" fill="url(#kgold)"/><circle cx="50" cy="-520" r="7" fill="url(#kgold)"/>'
            f'<path d="M-48 -575 L-56 -640 L-28 -615 L0 -668 L28 -615 L56 -640 L48 -575 Q0 -592 -48 -575 Z" fill="url(#kgold)" stroke="{gold_d}" stroke-width="3"/>'
            f'<circle cx="0" cy="-612" r="10" fill="#e63946"/><circle cx="-30" cy="-596" r="6" fill="#2a9d8f"/><circle cx="30" cy="-596" r="6" fill="#2a9d8f"/>'
            f'<path d="M-44 -585 Q0 -598 44 -585" stroke="#fff3c4" stroke-width="3" fill="none"/>'
            f'<path d="M-6 {cy-30} L0 {cy-44} L6 {cy-30} Z" fill="#fff4cf"/>')
    F.parts["head"] = F.g(head, defs)
    F.piv["neck"] = F.m(0, -478)
    feather = (f'<g><path d="M10 -640 Q30 -700 22 -760" stroke="#2c6e49" stroke-width="5" fill="none"/>'
               f'<ellipse cx="24" cy="-735" rx="20" ry="36" fill="#2a9d8f" transform="rotate(10 24 -735)"/>'
               f'<ellipse cx="25" cy="-738" rx="12" ry="22" fill="#1d3557" transform="rotate(10 25 -738)"/>'
               f'<ellipse cx="26" cy="-740" rx="6" ry="10" fill="#e9c46a" transform="rotate(10 26 -740)"/></g>')
    F.parts["feather"] = F.g(feather, defs)
    F.piv["feather"] = F.m(12, -640)
    return F


# ------------------------------------------------------------------ Arjuna (kneeling, head bowed, bow set down)
def arjuna(x, y, s=1.0, flip=False):
    F = Fig(x, y, s, flip)
    skin = "#c98b62"
    defs = grad("armor", "#f2d27a", "#a87a22") + rgrad("skin_r", shade(skin, 1.12), shade(skin, .82)) + grad("acloth", "#f1e3c6", "#c8b48e")
    body = (f'<path d="M-90 -10 Q-100 -120 -40 -130 L60 -130 Q90 -120 80 -10 Z" fill="url(#acloth)"/>'
            f'<ellipse cx="-70" cy="-6" rx="34" ry="12" fill="{shade(skin,.8)}"/>'
            f'<path d="M-46 -320 Q-56 -335 -30 -342 L34 -342 Q58 -335 50 -320 L56 -130 L-52 -130 Z" fill="url(#armor)"/>'
            + "".join(f'<path d="M-44 {-300+i*34} Q0 {-288+i*34} 50 {-300+i*34}" stroke="#8a5f15" stroke-width="3" fill="none" opacity=".6"/>' for i in range(5))
            + f'<circle cx="0" cy="-250" r="16" fill="#e63946" stroke="#8a5f15" stroke-width="4"/>')
    F.parts["body"] = F.g(body, defs)
    F.piv["hip"] = F.m(0, -130)
    arms = (f'<path d="M-40 -325 Q-70 -250 -20 -215" stroke="{skin}" stroke-width="28" stroke-linecap="round" fill="none"/>'
            f'<path d="M44 -325 Q70 -250 20 -215" stroke="{skin}" stroke-width="28" stroke-linecap="round" fill="none"/>'
            f'<path d="M-14 -238 Q0 -268 14 -238 L10 -206 L-10 -206 Z" fill="{skin}"/>'
            f'<rect x="-58" y="-290" width="22" height="9" rx="4" fill="url(#armor)"/><rect x="38" y="-290" width="22" height="9" rx="4" fill="url(#armor)"/>')
    F.parts["arms"] = F.g(arms, defs)
    F.piv["arms"] = F.m(0, -330)
    cx, cy = 4, -395
    head = (f'<rect x="-10" y="-360" width="26" height="24" fill="{shade(skin,.85)}"/>'
            f'<g transform="rotate(18 4 -350)">{face(cx, cy, "sad", skin, r=44, eyes_closed=True)}'
            f'<path d="M-42 -405 Q-40 -452 4 -450 Q48 -452 50 -405 Q30 -430 4 -428 Q-22 -430 -42 -405 Z" fill="#1d1410"/>'
            f'<path d="M-36 -432 L-30 -478 L-10 -456 L4 -490 L18 -456 L38 -478 L44 -432 Q4 -446 -36 -432 Z" fill="url(#armor)" stroke="#8a5f15" stroke-width="3"/>'
            f'<circle cx="4" cy="-462" r="7" fill="#2a9d8f"/></g>')
    F.parts["head"] = F.g(head, defs)
    F.piv["neck"] = F.m(4, -345)
    bow = (f'<path d="M150 -10 Q250 -200 170 -420" stroke="#7a4a1d" stroke-width="12" fill="none" stroke-linecap="round"/>'
           f'<path d="M150 -10 L170 -420" stroke="#f1e3c6" stroke-width="2.5"/>'
           f'<rect x="196" y="-230" width="14" height="40" rx="5" fill="url(#armor)"/>')
    F.parts["bow"] = F.g(bow, defs)
    return F


def horse_silhouette(x, y, s, col, flip=False):
    """Galloping horse silhouette facing left (origin on the ground under the barrel)."""
    sx = -s if flip else s
    return (f'<g transform="translate({x} {y}) scale({sx} {s})" fill="{col}">'
            '<path d="M-60 -170 C-40 -200 120 -205 170 -175 C195 -160 195 -125 170 -110 C120 -95 -20 -95 -50 -115 Z"/>'
            '<path d="M-50 -170 C-80 -200 -100 -240 -110 -265 L-75 -275 C-60 -240 -35 -205 -10 -185 Z"/>'
            '<path d="M-110 -265 C-130 -262 -165 -235 -175 -218 C-178 -210 -168 -204 -160 -208 C-140 -222 -112 -232 -88 -242 Z"/>'
            '<path d="M-90 -270 L-80 -296 L-72 -268 Z"/>'
            '<path d="M-75 -275 C-55 -262 -38 -232 -18 -200 C-45 -214 -62 -240 -82 -262 Z"/>'
            '<path d="M170 -165 C210 -170 236 -140 252 -108 C226 -124 202 -134 176 -140 Z"/>'
            '<path d="M-40 -125 C-70 -100 -95 -80 -118 -72 L-110 -58 C-85 -70 -55 -88 -25 -110 Z"/>'
            '<path d="M-20 -115 C-25 -80 -10 -55 -25 -30 L-12 -26 C2 -55 -5 -85 -2 -112 Z"/>'
            '<path d="M150 -120 C175 -90 200 -70 226 -60 L231 -73 C205 -84 186 -100 171 -125 Z"/>'
            '<path d="M130 -110 C120 -70 125 -40 110 -10 L124 -6 C140 -40 138 -75 148 -112 Z"/></g>')
