"""Flat-illustration backgrounds for Gita reels (original artwork, SVG).
Each function returns an SVG string with viewBox 1080x1920.
"""
import math

W, H = 1080, 1920
P = dict(
    night="#151a36", indigo="#232a57", violet="#3b2f63", maroon="#5e1a33", wine="#7a2443",
    saffron="#f4a259", orange="#e76f51", gold="#e9c46a", deepgold="#c99a3b", cream="#fdf0d5",
    teal="#2a9d8f", krishna="#3d6fb6", krishna_d="#2d568f", skin="#c98b62", skin_d="#a8714d",
    ochre="#d9a05b", earth="#9c6b3c", white="#fffaf0", pink="#f6bd9b",
)


def svg(body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            f'<defs>{defs}</defs>{body}</svg>')


def lin(id_, stops, x1=0, y1=0, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def rad(id_, stops):
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<radialGradient id="{id_}">{s}</radialGradient>'


def mandala(cx, cy, r, color, opacity=0.25, petals=16, rings=4):
    out = [f'<g opacity="{opacity}" fill="none" stroke="{color}" stroke-width="3">']
    for k in range(rings):
        rr = r * (0.35 + 0.65 * k / max(rings - 1, 1))
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{rr:.1f}"/>')
    for i in range(petals):
        a = 360 * i / petals
        pr = r * 0.62
        out.append(
            f'<g transform="rotate({a:.2f} {cx} {cy})">'
            f'<path d="M{cx} {cy - r*0.36:.1f} Q{cx + r*0.13:.1f} {cy - pr:.1f} {cx} {cy - r*0.98:.1f} '
            f'Q{cx - r*0.13:.1f} {cy - pr:.1f} {cx} {cy - r*0.36:.1f}Z"/></g>')
    for i in range(petals * 2):
        a = math.radians(360 * i / (petals * 2))
        out.append(f'<circle cx="{cx + r*1.06*math.sin(a):.1f}" cy="{cy - r*1.06*math.cos(a):.1f}" r="6" fill="{color}" stroke="none"/>')
    out.append('</g>')
    return "".join(out)


def stars(n, seed=7, ymax=1100):
    import random
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, ymax), rnd.uniform(1.2, 3.6)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{rnd.uniform(.3,.9):.2f}"/>')
    return "".join(out)


def horse(x, y, s=1.0, body="#f3e9d8", shade="#d8c7ab", mane="#6b4b2a", flip=False):
    """Stylised flat horse facing left, origin at hooves-left."""
    t = f'translate({x} {y}) scale({-s if flip else s} {s})'
    return f'''<g transform="{t}">
  <rect x="40" y="-120" width="16" height="120" rx="7" fill="{shade}"/>
  <rect x="150" y="-120" width="16" height="120" rx="7" fill="{shade}"/>
  <rect x="68" y="-118" width="17" height="118" rx="7" fill="{body}"/>
  <rect x="178" y="-118" width="17" height="118" rx="7" fill="{body}"/>
  <ellipse cx="120" cy="-150" rx="100" ry="50" fill="{body}"/>
  <path d="M40 -175 L-5 -265 L30 -285 L78 -180 Z" fill="{body}"/>
  <path d="M-5 -265 L-58 -232 L-50 -212 L8 -228 Z" fill="{body}"/>
  <path d="M30 -285 L18 -305 L8 -280 Z" fill="{body}"/>
  <path d="M28 -284 L82 -186 L64 -178 L10 -272 Z" fill="{mane}"/>
  <path d="M215 -165 Q262 -150 250 -80 Q236 -120 210 -140 Z" fill="{mane}"/>
  <circle cx="-14" cy="-256" r="5" fill="#3a2a1a"/>
  <path d="M-58 -232 L40 -160 L120 -150" stroke="{P['deepgold']}" stroke-width="5" fill="none"/>
</g>'''


def chariot(x, y, s=1.0, silhouette=None):
    """Chariot with Krishna (charioteer, front) and Arjuna (seated, bow down). Origin at ground under wheel."""
    c = (lambda col: silhouette or col)
    return f'''<g transform="translate({x} {y}) scale({s})">
  <!-- flag -->
  <rect x="150" y="-640" width="8" height="330" fill="{c(P['deepgold'])}"/>
  <path d="M158 -640 L280 -605 L158 -568 Z" fill="{c(P['saffron'])}"/>
  <!-- chariot body -->
  <path d="M-150 -300 L230 -300 L260 -170 L-170 -170 Z" fill="{c(P['wine'])}"/>
  <path d="M-150 -300 L230 -300 L236 -275 L-155 -275 Z" fill="{c(P['gold'])}"/>
  <path d="M-170 -190 L258 -190 L260 -170 L-170 -170 Z" fill="{c(P['gold'])}"/>
  <path d="M-175 -170 L-330 -150" stroke="{c(P['deepgold'])}" stroke-width="12"/>
  <!-- Arjuna seated (rear, right), head bowed -->
  <path d="M120 -300 Q130 -420 175 -425 Q225 -420 230 -300 Z" fill="{c(P['skin'])}"/>
  <path d="M110 -300 L240 -300 L235 -340 L115 -340 Z" fill="{c(P['cream'])}"/>
  <circle cx="160" cy="-455" r="36" fill="{c(P['skin'])}"/>
  <path d="M128 -478 L150 -520 L172 -490 L192 -515 L196 -470 Z" fill="{c(P['gold'])}"/>
  <path d="M60 -305 Q30 -420 95 -520" stroke="{c(P['earth'])}" stroke-width="9" fill="none"/>
  <path d="M95 -520 L60 -305" stroke="{c(P['cream'])}" stroke-width="2"/>
  <!-- Krishna standing (front, left) holding reins, turned back -->
  <path d="M-110 -300 L-30 -300 L-40 -470 L-100 -470 Z" fill="{c(P['gold'])}"/>
  <path d="M-102 -470 L-38 -470 L-30 -560 L-108 -560 Z" fill="{c(P['krishna'])}"/>
  <path d="M-108 -560 L-30 -560 L-60 -470 Z" fill="{c(P['krishna_d'])}" opacity=".5"/>
  <rect x="-80" y="-588" width="20" height="32" fill="{c(P['krishna'])}"/>
  <circle cx="-70" cy="-620" r="38" fill="{c(P['krishna'])}"/>
  <path d="M-104 -640 L-90 -690 L-70 -660 L-50 -692 L-36 -640 Z" fill="{c(P['gold'])}"/>
  <path d="M-48 -688 Q-20 -760 -5 -700 Q-18 -705 -48 -688 Z" fill="{c(P['teal'])}"/>
  <circle cx="-22" cy="-712" r="9" fill="{c(P['krishna_d'])}"/>
  <path d="M-108 -545 Q-150 -500 -175 -390" stroke="{c(P['krishna'])}" stroke-width="20" stroke-linecap="round" fill="none"/>
  <path d="M-175 -390 L-330 -250" stroke="{c(P['earth'])}" stroke-width="4"/>
  <path d="M-30 -545 Q20 -520 60 -490" stroke="{c(P['krishna'])}" stroke-width="20" stroke-linecap="round" fill="none"/>
  <!-- wheel -->
  <circle cx="40" cy="-150" r="150" fill="none" stroke="{c(P['deepgold'])}" stroke-width="22"/>
  {''.join(f'<line x1="40" y1="-150" x2="{40+140*math.cos(math.radians(a)):.0f}" y2="{-150+140*math.sin(math.radians(a)):.0f}" stroke="{c(P["deepgold"])}" stroke-width="9"/>' for a in range(0,360,30))}
  <circle cx="40" cy="-150" r="28" fill="{c(P['gold'])}"/>
</g>'''


def scene_hook():
    defs = lin("sky", [(0, P['night']), (.55, P['violet']), (1, P['wine'])]) + \
        rad("glow", [(0, P['gold'], .95), (.45, P['saffron'], .55), (1, P['saffron'], 0)])
    body = f'''<rect width="{W}" height="{H}" fill="url(#sky)"/>{stars(120)}
<circle cx="540" cy="900" r="520" fill="url(#glow)"/>
<circle cx="540" cy="900" r="250" fill="{P['gold']}" opacity=".9"/>
{mandala(540, 900, 380, P['gold'], .35, 20, 3)}
<path d="M0 1180 Q270 1080 540 1130 Q800 1180 1080 1090 L1080 {H} L0 {H} Z" fill="#1a1230"/>
{chariot(560, 1135, .78, silhouette='#1a1230')}
{horse(170, 1135, .78, body='#1a1230', shade='#1a1230', mane='#1a1230')}
{horse(110, 1150, .78, body='#1a1230', shade='#1a1230', mane='#1a1230')}
<rect y="1130" width="{W}" height="{H-1130}" fill="#1a1230"/>'''
    return svg(body, defs)


def corner(x, y, rot, col):
    return (f'<g transform="translate({x} {y}) rotate({rot})" fill="none" stroke="{col}" stroke-width="4">'
            '<path d="M0 0 L140 0 M0 0 L0 140"/><path d="M20 20 L90 20 M20 20 L20 90"/>'
            f'<circle cx="20" cy="20" r="8" fill="{col}"/><path d="M40 40 Q70 40 70 70 Q40 70 40 40Z"/></g>')


def scene_panel(top, bottom, accent=P['gold']):
    defs = lin("bg", [(0, top), (1, bottom)])
    body = f'''<rect width="{W}" height="{H}" fill="url(#bg)"/>
{mandala(540, 960, 520, accent, .10, 24, 4)}
{mandala(540, 960, 260, accent, .12, 12, 3)}
<rect x="50" y="50" width="{W-100}" height="{H-100}" fill="none" stroke="{accent}" stroke-opacity=".55" stroke-width="3"/>
{corner(70, 70, 0, accent)}{corner(W-70, 70, 90, accent)}{corner(W-70, H-70, 180, accent)}{corner(70, H-70, 270, accent)}'''
    return svg(body, defs)


def scene_kurukshetra():
    defs = lin("sky", [(0, "#f7c59f"), (.5, P['saffron']), (1, P['orange'])]) + \
        lin("ground", [(0, P['ochre']), (1, P['earth'])]) + \
        rad("sun", [(0, "#fff3c4", 1), (.6, P['gold'], .9), (1, P['gold'], 0)])
    flags = []
    import random
    rnd = random.Random(3)
    for row, (yy, sc, col) in enumerate([(980, .6, "#b4553f"), (1010, .8, "#8f3f30")]):
        for i in range(16):
            x = i * 72 + rnd.uniform(-20, 20)
            hgt = rnd.uniform(90, 160) * sc
            flags.append(f'<rect x="{x:.0f}" y="{yy-hgt:.0f}" width="5" height="{hgt:.0f}" fill="{col}"/>'
                         f'<path d="M{x+5:.0f} {yy-hgt:.0f} l{34*sc:.0f} {10*sc:.0f} l-{34*sc:.0f} {12*sc:.0f}Z" fill="{col}"/>')
        flags.append(f'<path d="M0 {yy} ' + " ".join(f'Q{i*90+45} {yy-28*sc} {i*90+90} {yy}' for i in range(12)) + f' L{W} {yy+40} L0 {yy+40}Z" fill="{col}"/>')
    body = f'''<rect width="{W}" height="{H}" fill="url(#sky)"/>
<circle cx="640" cy="640" r="330" fill="url(#sun)"/>
<circle cx="640" cy="640" r="170" fill="#fff0c2" opacity=".95"/>
<path d="M0 420 Q120 400 200 430 Q300 410 360 440" stroke="#fff" stroke-opacity=".4" stroke-width="18" fill="none" stroke-linecap="round"/>
<path d="M700 330 Q800 310 880 335 Q960 320 1020 345" stroke="#fff" stroke-opacity=".35" stroke-width="16" fill="none" stroke-linecap="round"/>
{''.join(flags)}
<rect y="1030" width="{W}" height="{H-1030}" fill="url(#ground)"/>
<ellipse cx="520" cy="1265" rx="470" ry="40" fill="#000" opacity=".15"/>
{horse(150, 1250, .92, body="#fbf4e6", shade="#e2d3b8")}
{horse(70, 1272, .92, body="#efe3cc", shade="#d2bf9f")}
{chariot(640, 1262, .95)}'''
    return svg(body, defs)


def person_seated(x, y, s=1.0, shirt=P['teal'], pants="#2b2d42", skin=P['skin'], hair="#2b1d14"):
    return f'''<g transform="translate({x} {y}) scale({s})">
  <rect x="-10" y="-150" width="150" height="20" rx="8" fill="#8d99ae"/>
  <rect x="0" y="-130" width="12" height="130" fill="#6c7891"/><rect x="118" y="-130" width="12" height="130" fill="#6c7891"/>
  <rect x="-5" y="-330" width="20" height="200" rx="8" fill="#8d99ae"/>
  <path d="M20 -170 L130 -170 L140 -10 L112 -10 L102 -140 L30 -140 Z" fill="{pants}"/>
  <rect x="104" y="-12" width="48" height="16" rx="7" fill="#1d1d1d"/>
  <path d="M15 -340 Q20 -380 70 -385 Q115 -380 120 -340 L115 -160 L20 -160 Z" fill="{shirt}"/>
  <rect x="58" y="-410" width="22" height="30" fill="{skin}"/>
  <circle cx="69" cy="-440" r="40" fill="{skin}"/>
  <path d="M29 -445 Q30 -490 72 -488 Q112 -486 110 -440 Q96 -470 64 -466 Q40 -462 29 -445 Z" fill="{hair}"/>
  <path d="M110 -330 Q160 -270 175 -235" stroke="{shirt}" stroke-width="26" stroke-linecap="round" fill="none"/>
  <rect x="150" y="-285" width="90" height="120" rx="6" fill="{P['cream']}" transform="rotate(-12 195 -225)"/>
  <rect x="150" y="-285" width="90" height="16" rx="6" fill="{P['saffron']}" transform="rotate(-12 195 -225)"/>
  <circle cx="178" cy="-232" r="16" fill="{skin}"/>
</g>'''


def scene_interview():
    defs = lin("wall", [(0, "#dfe7f2"), (1, "#c6d3e6")])
    body = f'''<rect width="{W}" height="{H}" fill="url(#wall)"/>
<rect y="1180" width="{W}" height="{H-1180}" fill="#9aa9c0"/>
<rect y="1170" width="{W}" height="18" fill="#7d8ca6"/>
<!-- door -->
<rect x="640" y="520" width="330" height="660" fill="#6d597a"/>
<rect x="660" y="540" width="290" height="640" fill="#7f6a8c"/>
<circle cx="920" cy="870" r="14" fill="{P['gold']}"/>
<rect x="700" y="620" width="210" height="80" rx="10" fill="{P['white']}"/>
<text x="805" y="673" font-family="Arial, sans-serif" font-size="34" font-weight="700" fill="#4a3f57" text-anchor="middle" letter-spacing="3">INTERVIEW</text>
<!-- clock -->
<circle cx="300" cy="430" r="95" fill="{P['white']}" stroke="#5c677d" stroke-width="12"/>
{''.join(f'<line x1="{300+75*math.cos(math.radians(a)):.0f}" y1="{430+75*math.sin(math.radians(a)):.0f}" x2="{300+85*math.cos(math.radians(a)):.0f}" y2="{430+85*math.sin(math.radians(a)):.0f}" stroke="#5c677d" stroke-width="6"/>' for a in range(0,360,30))}
<line x1="300" y1="430" x2="300" y2="370" stroke="#2b2d42" stroke-width="9" stroke-linecap="round"/>
<line x1="300" y1="430" x2="350" y2="455" stroke="{P['orange']}" stroke-width="7" stroke-linecap="round"/>
<!-- plant -->
<path d="M120 1180 L105 1080 L195 1080 L180 1180 Z" fill="{P['orange']}"/>
<path d="M150 1080 Q90 980 110 900 Q150 970 150 1080 Z M150 1080 Q200 960 250 930 Q220 1010 150 1080 Z M150 1080 Q150 960 160 860 Q185 970 150 1080Z" fill="#3c8d6b"/>
<!-- person waiting -->
{person_seated(300, 1185, 1.15)}
<!-- thought bubble: result? -->
<circle cx="560" cy="700" r="16" fill="{P['white']}" opacity=".95"/>
<circle cx="600" cy="640" r="24" fill="{P['white']}" opacity=".95"/>
<ellipse cx="560" cy="530" rx="110" ry="80" fill="{P['white']}"/>
<text x="560" y="565" font-family="Arial, sans-serif" font-size="100" font-weight="700" fill="{P['orange']}" text-anchor="middle">?</text>'''
    return svg(body, defs)


def lotus(cx, cy, s=1.0):
    pet = []
    for a, col, l in [(-60, "#f5a3b5", 150), (60, "#f5a3b5", 150), (-35, "#f78fa7", 175), (35, "#f78fa7", 175), (0, "#fbc4d0", 190)]:
        pet.append(f'<path transform="rotate({a} 0 0)" d="M0 0 Q{l*0.38:.0f} {-l*0.5:.0f} 0 {-l} Q{-l*0.38:.0f} {-l*0.5:.0f} 0 0Z" fill="{col}" stroke="#e07a95" stroke-width="3"/>')
    return f'''<g transform="translate({cx} {cy}) scale({s})">
<ellipse cx="-150" cy="20" rx="170" ry="38" fill="#3c8d6b"/><ellipse cx="170" cy="25" rx="150" ry="34" fill="#2f7a5c"/>
{''.join(pet)}<circle cx="0" cy="-30" r="20" fill="{P['gold']}"/></g>'''


def scene_lotus():
    defs = lin("sky", [(0, "#2e3a73"), (.45, "#c5729b"), (.7, "#f6bd9b"), (1, "#f7d9a8")]) + \
        lin("water", [(0, "#4b6aa8"), (1, "#1f2f5e")]) + rad("sun", [(0, "#fff6d5", 1), (.5, P['gold'], .8), (1, P['gold'], 0)])
    ripples = "".join(f'<ellipse cx="540" cy="{1170+i*70}" rx="{220+i*110}" ry="{14+i*6}" fill="none" stroke="#fff" stroke-opacity="{.35-i*.05:.2f}" stroke-width="4"/>' for i in range(6))
    body = f'''<rect width="{W}" height="{H}" fill="url(#sky)"/>{stars(40, 11, 500)}
<circle cx="540" cy="1000" r="360" fill="url(#sun)"/><circle cx="540" cy="1000" r="150" fill="#fff1c9"/>
<path d="M0 990 Q180 940 330 980 Q480 930 640 975 Q820 925 1080 970 L1080 1010 L0 1010Z" fill="#5a4a7a" opacity=".7"/>
<rect y="1000" width="{W}" height="{H-1000}" fill="url(#water)"/>
<rect x="470" y="1000" width="140" height="420" fill="#fff1c9" opacity=".18"/>
{ripples}
{lotus(540, 1150, 1.25)}'''
    return svg(body, defs)


SCENES = {
    "hook": scene_hook,
    "shloka": lambda: scene_panel("#3a0f22", "#16081a"),
    "kurukshetra": scene_kurukshetra,
    "interview": scene_interview,
    "lotus": scene_lotus,
    "takeaway": lambda: scene_panel(P['night'], "#0b0d1f"),
}
