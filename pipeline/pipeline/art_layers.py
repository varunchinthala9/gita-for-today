"""v3 shot library: every shot is a stack of separately animated layers.
SHOTS[name] = {"vb": (x,y,w,h) in scene units, "cam": {...}, "layers": [layer, ...]}
layer = {"id", "svg": body-string (scene units), "anim": {...}}  or a procedural layer {"id", "proc": {...}}
anim keys (all optional, combinable; units are scene units / degrees / seconds):
  pivot (x,y)          rotate deg/s         sway (amp_deg, period, phase)
  bob (amp, period, phase)  bobx (amp, period, phase)  drift (vx, vy)
  pulse (amp, period, phase)  breathe (amp, period)  alpha (min, period)  pop start  slide (start, dx, dy)
"""
import math, random
from art_flat import W, H, P, lin, rad, mandala, stars, horse

DEFS = ""


def L(id_, body, **anim):
    return {"id": id_, "svg": body, "anim": anim}


def PROC(id_, **p):
    return {"id": id_, "proc": p}


# ------------------------------------------------------------------ shared pieces
def panel_layers(top, bottom, accent=P['gold']):
    from art_flat import corner
    bg = (f'<defs>{lin("pbg", [(0, top), (1, bottom)])}</defs><rect width="{W}" height="{H}" fill="url(#pbg)"/>')
    frame = (f'<rect x="50" y="50" width="{W-100}" height="{H-100}" fill="none" stroke="{accent}" stroke-opacity=".55" stroke-width="3"/>'
             f'{corner(70, 70, 0, accent)}{corner(W-70, 70, 90, accent)}{corner(W-70, H-70, 180, accent)}{corner(70, H-70, 270, accent)}')
    return [L("bg", bg),
            L("mand_big", mandala(540, 960, 560, accent, .11, 24, 4), pivot=(540, 960), rotate=4),
            L("mand_small", mandala(540, 960, 280, accent, .14, 12, 3), pivot=(540, 960), rotate=-9),
            PROC("sparks", type="sparks", n=70, color=(241, 210, 122), region=(80, 200, 1000, 1850)),
            L("frame", frame)]


def chariot_parts(x, y, s):
    t = f'translate({x} {y}) scale({s})'
    g = lambda body: f'<g transform="{t}">{body}</g>'
    flag = g(f'''<rect x="150" y="-640" width="8" height="330" fill="{P['deepgold']}"/>
  <path d="M158 -640 Q220 -660 280 -605 Q220 -585 158 -568 Z" fill="{P['saffron']}"/>''')
    body = g(f'''<path d="M-150 -300 L230 -300 L260 -170 L-170 -170 Z" fill="{P['wine']}"/>
  <path d="M-150 -300 L230 -300 L236 -275 L-155 -275 Z" fill="{P['gold']}"/>
  <path d="M-170 -190 L258 -190 L260 -170 L-170 -170 Z" fill="{P['gold']}"/>
  <path d="M-175 -170 L-330 -150" stroke="{P['deepgold']}" stroke-width="12"/>''')
    arjuna = g(f'''<path d="M120 -300 Q130 -420 175 -425 Q225 -420 230 -300 Z" fill="{P['skin']}"/>
  <path d="M110 -300 L240 -300 L235 -340 L115 -340 Z" fill="{P['cream']}"/>
  <circle cx="160" cy="-455" r="36" fill="{P['skin']}"/>
  <path d="M128 -478 L150 -520 L172 -490 L192 -515 L196 -470 Z" fill="{P['gold']}"/>
  <path d="M60 -305 Q30 -420 95 -520" stroke="{P['earth']}" stroke-width="9" fill="none"/>
  <path d="M95 -520 L60 -305" stroke="{P['cream']}" stroke-width="2"/>''')
    krishna = g(f'''<path d="M-110 -300 L-30 -300 L-40 -470 L-100 -470 Z" fill="{P['gold']}"/>
  <path d="M-102 -470 L-38 -470 L-30 -560 L-108 -560 Z" fill="{P['krishna']}"/>
  <rect x="-80" y="-588" width="20" height="32" fill="{P['krishna']}"/>
  <circle cx="-70" cy="-620" r="38" fill="{P['krishna']}"/>
  <path d="M-104 -640 L-90 -690 L-70 -660 L-50 -692 L-36 -640 Z" fill="{P['gold']}"/>
  <path d="M-48 -688 Q-20 -760 -5 -700 Q-18 -705 -48 -688 Z" fill="{P['teal']}"/>
  <circle cx="-22" cy="-712" r="9" fill="{P['krishna_d']}"/>
  <path d="M-108 -545 Q-150 -500 -175 -390" stroke="{P['krishna']}" stroke-width="20" stroke-linecap="round" fill="none"/>
  <path d="M-175 -390 L-330 -250" stroke="{P['earth']}" stroke-width="4"/>''')
    k_arm = g(f'''<path d="M-30 -545 Q20 -520 60 -490" stroke="{P['krishna']}" stroke-width="20" stroke-linecap="round" fill="none"/>''')
    wheel = g(f'''<circle cx="40" cy="-150" r="150" fill="none" stroke="{P['deepgold']}" stroke-width="22"/>
  {''.join(f'<line x1="40" y1="-150" x2="{40+140*math.cos(math.radians(a)):.0f}" y2="{-150+140*math.sin(math.radians(a)):.0f}" stroke="{P["deepgold"]}" stroke-width="9"/>' for a in range(0,360,30))}
  <circle cx="40" cy="-150" r="28" fill="{P['gold']}"/>''')
    m = lambda lx, ly: (x + lx * s, y + ly * s)
    return dict(flag=flag, body=body, arjuna=arjuna, krishna=krishna, k_arm=k_arm, wheel=wheel,
                flag_pivot=m(154, -320), krishna_pivot=m(-70, -300), arjuna_pivot=m(175, -300), arm_pivot=m(-30, -545))


def kurukshetra_layers():
    rnd = random.Random(3)
    sky = f'<defs>{lin("ksky", [(0, "#f7c59f"), (.5, P["saffron"]), (1, P["orange"])])}</defs><rect width="{W}" height="{H}" fill="url(#ksky)"/>'
    rays = "".join(f'<path d="M640 640 L{640+1400*math.cos(math.radians(a-4)):.0f} {640+1400*math.sin(math.radians(a-4)):.0f} L{640+1400*math.cos(math.radians(a+4)):.0f} {640+1400*math.sin(math.radians(a+4)):.0f} Z" fill="#fff6d8" opacity=".16"/>' for a in range(0, 360, 20))
    sun = f'<defs>{rad("ksun", [(0, "#fff3c4", 1), (.6, P["gold"], .9), (1, P["gold"], 0)])}</defs>' + '<circle cx="640" cy="640" r="330" fill="url(#ksun)"/><circle cx="640" cy="640" r="170" fill="#fff0c2" opacity=".95"/>'
    clouds1 = '<path d="M0 420 Q120 400 200 430 Q300 410 360 440" stroke="#fff" stroke-opacity=".45" stroke-width="18" fill="none" stroke-linecap="round"/>'
    clouds2 = '<path d="M700 330 Q800 310 880 335 Q960 320 1020 345" stroke="#fff" stroke-opacity=".4" stroke-width="16" fill="none" stroke-linecap="round"/>'
    rows = []
    for yy, sc, col in [(980, .6, "#b4553f"), (1010, .8, "#8f3f30")]:
        f = []
        for i in range(18):
            x = i * 72 - 60 + rnd.uniform(-20, 20)
            hgt = rnd.uniform(90, 160) * sc
            f.append(f'<rect x="{x:.0f}" y="{yy-hgt:.0f}" width="5" height="{hgt:.0f}" fill="{col}"/>'
                     f'<path d="M{x+5:.0f} {yy-hgt:.0f} l{34*sc:.0f} {10*sc:.0f} l-{34*sc:.0f} {12*sc:.0f}Z" fill="{col}"/>')
        f.append(f'<path d="M-100 {yy} ' + " ".join(f'Q{i*90-55} {yy-28*sc} {i*90-10} {yy}' for i in range(15)) + f' L1180 {yy+40} L-100 {yy+40}Z" fill="{col}"/>')
        rows.append("".join(f))
    ground = f'<defs>{lin("kgr", [(0, P["ochre"]), (1, P["earth"])])}</defs><rect y="1030" width="{W}" height="{H-1030}" fill="url(#kgr)"/><ellipse cx="520" cy="1265" rx="470" ry="40" fill="#000" opacity=".15"/>'
    c = chariot_parts(640, 1262, .95)
    return [
        L("sky", sky), L("rays", rays, pivot=(640, 640), rotate=5), L("sun", sun, pivot=(640, 640), pulse=(.03, 3.0, 0)),
        L("cloud1", clouds1, drift=(14, 0)), L("cloud2", clouds2, drift=(-10, 0)),
        L("army_far", rows[0], bobx=(6, 7, 0)), L("army_near", rows[1], bobx=(10, 6, 1.5)),
        L("ground", ground),
        L("horse2", horse(70, 1272, .92, body="#efe3cc", shade="#d2bf9f"), pivot=(160, 1272), sway=(1.6, 1.3, .5), bob=(4, .65, .3)),
        L("horse1", horse(150, 1250, .92, body="#fbf4e6", shade="#e2d3b8"), pivot=(240, 1250), sway=(1.8, 1.2, 0), bob=(5, .6, 0)),
        L("flag", c["flag"], pivot=c["flag_pivot"], sway=(3.5, 1.6, 0)),
        L("arjuna", c["arjuna"], pivot=c["arjuna_pivot"], breathe=(.025, 3.2)),
        L("chariot", c["body"]),
        L("krishna", c["krishna"], pivot=c["krishna_pivot"], sway=(1.6, 3.4, 0)),
        L("k_arm", c["k_arm"], pivot=c["arm_pivot"], sway=(6, 2.2, 0)),
        L("wheel", c["wheel"]),
        PROC("dust", type="dust", n=40, color=(255, 236, 200), region=(0, 700, 1080, 1500)),
    ]


def person_parts(x, y, s, shirt=P['teal'], pants="#2b2d42", skin=P['skin'], hair="#2b1d14"):
    t = f'translate({x} {y}) scale({s})'
    chair = f'''<g transform="{t}"><rect x="-10" y="-150" width="150" height="20" rx="8" fill="#8d99ae"/>
  <rect x="0" y="-130" width="12" height="130" fill="#6c7891"/><rect x="118" y="-130" width="12" height="130" fill="#6c7891"/>
  <rect x="-5" y="-330" width="20" height="200" rx="8" fill="#8d99ae"/></g>'''
    legs = f'''<g transform="{t}"><path d="M20 -170 L130 -170 L140 -10 L112 -10 L102 -140 L30 -140 Z" fill="{pants}"/>
  <rect x="104" y="-12" width="48" height="16" rx="7" fill="#1d1d1d"/></g>'''
    torso = f'''<g transform="{t}"><path d="M15 -340 Q20 -380 70 -385 Q115 -380 120 -340 L115 -160 L20 -160 Z" fill="{shirt}"/>
  <rect x="58" y="-410" width="22" height="30" fill="{skin}"/>
  <path d="M110 -330 Q160 -270 175 -235" stroke="{shirt}" stroke-width="26" stroke-linecap="round" fill="none"/>
  <rect x="150" y="-285" width="90" height="120" rx="6" fill="{P['cream']}" transform="rotate(-12 195 -225)"/>
  <rect x="150" y="-285" width="90" height="16" rx="6" fill="{P['saffron']}" transform="rotate(-12 195 -225)"/>
  <circle cx="178" cy="-232" r="16" fill="{skin}"/></g>'''
    head = f'''<g transform="{t}"><circle cx="69" cy="-440" r="40" fill="{skin}"/>
  <path d="M29 -445 Q30 -490 72 -488 Q112 -486 110 -440 Q96 -470 64 -466 Q40 -462 29 -445 Z" fill="{hair}"/>
  <circle cx="92" cy="-442" r="4" fill="#2b1d14"/></g>'''
    m = lambda lx, ly: (x + lx * s, y + ly * s)
    return chair, legs, torso, head, m(126, -10), m(69, -400), m(68, -160)


def interview_layers():
    bg = f'''<defs>{lin("iw", [(0, "#dfe7f2"), (1, "#c6d3e6")])}</defs><rect width="{W}" height="{H}" fill="url(#iw)"/>
<rect y="1180" width="{W}" height="{H-1180}" fill="#9aa9c0"/><rect y="1170" width="{W}" height="18" fill="#7d8ca6"/>
<rect x="640" y="520" width="330" height="660" fill="#6d597a"/><rect x="660" y="540" width="290" height="640" fill="#7f6a8c"/>
<circle cx="920" cy="870" r="14" fill="{P['gold']}"/>
<rect x="700" y="620" width="210" height="80" rx="10" fill="{P['white']}"/>
<text x="805" y="673" font-family="Arial, sans-serif" font-size="34" font-weight="700" fill="#4a3f57" text-anchor="middle" letter-spacing="3">INTERVIEW</text>
<circle cx="300" cy="430" r="95" fill="{P['white']}" stroke="#5c677d" stroke-width="12"/>
{''.join(f'<line x1="{300+75*math.cos(math.radians(a)):.0f}" y1="{430+75*math.sin(math.radians(a)):.0f}" x2="{300+85*math.cos(math.radians(a)):.0f}" y2="{430+85*math.sin(math.radians(a)):.0f}" stroke="#5c677d" stroke-width="6"/>' for a in range(0,360,30))}
<path d="M120 1180 L105 1080 L195 1080 L180 1180 Z" fill="{P['orange']}"/>'''
    plant = '<path d="M150 1080 Q90 980 110 900 Q150 970 150 1080 Z M150 1080 Q200 960 250 930 Q220 1010 150 1080 Z M150 1080 Q150 960 160 860 Q185 970 150 1080Z" fill="#3c8d6b"/>'
    hand_m = '<line x1="300" y1="430" x2="300" y2="360" stroke="#2b2d42" stroke-width="9" stroke-linecap="round"/>'
    hand_s = f'<line x1="300" y1="445" x2="300" y2="355" stroke="{P["orange"]}" stroke-width="5" stroke-linecap="round"/><circle cx="300" cy="430" r="9" fill="{P["orange"]}"/>'
    chair, legs, torso, head, foot_p, neck_p, seat_p = person_parts(300, 1185, 1.15)
    bubble = f'''<circle cx="560" cy="700" r="16" fill="{P['white']}" opacity=".95"/><circle cx="600" cy="640" r="24" fill="{P['white']}" opacity=".95"/>
<ellipse cx="560" cy="530" rx="110" ry="80" fill="{P['white']}"/>
<text x="560" y="565" font-family="Arial, sans-serif" font-size="100" font-weight="700" fill="{P['orange']}" text-anchor="middle">?</text>'''
    return [L("bg", bg), L("plant", plant, pivot=(150, 1080), sway=(2.5, 3, 0)),
            L("min", hand_m, pivot=(300, 430), rotate=30), L("sec", hand_s, pivot=(300, 430), rotate=220),
            L("chair", chair), L("legs", legs, pivot=foot_p, bob=(5, .32, 0)),
            L("torso", torso, pivot=seat_p, breathe=(.02, 2.6)),
            L("head", head, pivot=neck_p, sway=(4, 2.2, 0), bob=(2, 2.6, 0)),
            L("bubble", bubble, pivot=(560, 600), pop=0.5, bob=(10, 1.8, 0)),
            PROC("dust", type="dust", n=25, color=(255, 255, 255), region=(0, 200, 1080, 1200))]


def clock_layers():
    days = "".join(f'<text x="{250 + (i % 7) * 95}" y="{1310 + (i // 7) * 80}" font-family="Arial" font-size="34" fill="#5c4a3a" text-anchor="middle">{i + 1}</text>' for i in range(28))
    bg = f'''<defs>{lin("cw", [(0, "#e8d9c4"), (1, "#d3bfa3")])}</defs><rect width="{W}" height="{H}" fill="url(#cw)"/>
<rect x="180" y="1150" width="720" height="440" rx="18" fill="{P['white']}" stroke="#bfa98a" stroke-width="4"/>
<rect x="180" y="1150" width="720" height="90" rx="18" fill="{P['orange']}"/>
<text x="540" y="1212" font-family="Arial" font-size="44" font-weight="700" fill="#fff" text-anchor="middle" letter-spacing="4">RESULT WEEK</text>{days}'''
    face = f'''<circle cx="540" cy="700" r="330" fill="#000" opacity=".08" transform="translate(14 18)"/>
<circle cx="540" cy="700" r="330" fill="{P['white']}" stroke="#4a4e69" stroke-width="30"/>
{''.join(f'<line x1="{540+270*math.cos(math.radians(a)):.0f}" y1="{700+270*math.sin(math.radians(a)):.0f}" x2="{540+300*math.cos(math.radians(a)):.0f}" y2="{700+300*math.sin(math.radians(a)):.0f}" stroke="#4a4e69" stroke-width="{14 if a % 90 == 0 else 7}" stroke-linecap="round"/>' for a in range(0, 360, 30))}'''
    circ = f'<circle cx="535" cy="1458" r="38" fill="none" stroke="{P["orange"]}" stroke-width="7"/>'
    return [L("bg", bg), L("face", face, pivot=(540, 700), pulse=(.012, 1.0, 0)),
            L("min", '<line x1="540" y1="700" x2="540" y2="450" stroke="#2b2d42" stroke-width="16" stroke-linecap="round"/>', pivot=(540, 700), rotate=60),
            L("sec", f'<line x1="540" y1="760" x2="540" y2="420" stroke="{P["orange"]}" stroke-width="7" stroke-linecap="round"/><circle cx="540" cy="700" r="20" fill="{P["orange"]}"/>', pivot=(540, 700), rotate=360),
            L("circle", circ, pivot=(535, 1458), pulse=(.18, .8, 0))]


def night_layers():
    bg = f'''<defs>{lin("nr", [(0, "#1d2440"), (1, "#121729")])}</defs><rect width="{W}" height="{H}" fill="url(#nr)"/>
<rect x="600" y="260" width="360" height="460" rx="14" fill="#0b1026" stroke="#3a4570" stroke-width="16"/>
<line x1="780" y1="260" x2="780" y2="720" stroke="#3a4570" stroke-width="10"/><line x1="600" y1="490" x2="960" y2="490" stroke="#3a4570" stroke-width="10"/>
<rect x="60" y="1060" width="960" height="70" rx="20" fill="#5b4b8a"/><rect x="40" y="1120" width="1000" height="380" rx="26" fill="#3d3366"/>
<rect x="80" y="980" width="260" height="110" rx="45" fill="#e8e4f5"/>'''
    moon = '<circle cx="840" cy="390" r="60" fill="#f5f0d0"/><circle cx="866" cy="372" r="52" fill="#0b1026"/>'
    moonglow = f'<defs>{rad("mg", [(0, "#f5f0d0", .35), (1, "#f5f0d0", 0)])}</defs><circle cx="830" cy="395" r="150" fill="url(#mg)"/>'
    blanket = '<path d="M300 1000 Q620 940 1000 1010 L1000 1140 L300 1140 Z" fill="#7b6cc0"/>'
    head = f'''<circle cx="220" cy="975" r="72" fill="{P['skin']}"/>
<path d="M150 960 Q160 890 230 892 Q290 896 292 950 Q250 920 205 930 Q175 940 150 960 Z" fill="#2b1d14"/>
<ellipse cx="200" cy="975" rx="11" ry="13" fill="#fff"/><circle cx="203" cy="977" r="6" fill="#1a1a1a"/>
<ellipse cx="248" cy="975" rx="11" ry="13" fill="#fff"/><circle cx="251" cy="977" r="6" fill="#1a1a1a"/>
<path d="M205 1010 Q225 1000 245 1010" stroke="#7a4a30" stroke-width="5" fill="none"/>'''
    glow = f'<defs>{rad("pg", [(0, "#9ad1ff", .55), (1, "#9ad1ff", 0)])}</defs><circle cx="330" cy="900" r="150" fill="url(#pg)"/>'
    phone = '<rect x="300" y="860" width="70" height="120" rx="12" fill="#222" transform="rotate(-18 335 920)"/><rect x="306" y="868" width="58" height="100" rx="8" fill="#9ad1ff" transform="rotate(-18 335 920)"/>'
    bubble = f'''<circle cx="400" cy="800" r="18" fill="#fff" opacity=".92"/><circle cx="450" cy="730" r="28" fill="#fff" opacity=".92"/>
<ellipse cx="560" cy="600" rx="150" ry="110" fill="#fff"/><text x="560" y="648" font-family="Arial" font-size="130" font-weight="700" fill="{P['orange']}" text-anchor="middle">?</text>'''
    return [L("bg", bg), PROC("stars", type="twinkle", n=26, color=(255, 255, 255), region=(610, 270, 950, 710)),
            L("moonglow", moonglow, pivot=(830, 395), pulse=(.12, 3.5, 0)), L("moon", moon),
            L("blanket", blanket, pivot=(650, 1140), breathe=(.05, 3.0)),
            L("head", head, pivot=(225, 1040), sway=(5, 2.6, 0)),
            L("glow", glow, alpha=(.45, .9)), L("phone", phone, pivot=(335, 920), sway=(4, 1.7, 0)),
            L("bubble", bubble, pivot=(560, 650), pop=0.6, bob=(12, 1.9, 0))]


def phone_layers():
    bg = f'<defs>{lin("pb", [(0, "#f7d9a8"), (1, "#f4a259")])}</defs><rect width="{W}" height="{H}" fill="url(#pb)"/>'
    mand = mandala(540, 820, 560, '#fff', .2, 20, 3)
    device = f'''<path d="M250 2100 L300 1350 Q310 1260 400 1250 L420 1250 L420 2100 Z" fill="{P['skin']}"/>
<rect x="300" y="380" width="480" height="960" rx="60" fill="#1f2233"/>
<rect x="325" y="440" width="430" height="840" rx="30" fill="#f4f6fb"/>
<rect x="470" y="400" width="140" height="18" rx="9" fill="#3a3e55"/>
<text x="540" y="560" font-family="Arial" font-size="40" font-weight="700" fill="#2b2d42" text-anchor="middle">Application status</text>
<rect x="365" y="610" width="350" height="16" rx="8" fill="#dfe3ee"/><rect x="365" y="610" width="230" height="16" rx="8" fill="{P['teal']}"/>
<circle cx="540" cy="830" r="95" fill="none" stroke="#dfe3ee" stroke-width="20"/>
<rect x="365" y="1010" width="350" height="34" rx="10" fill="#e6e9f2"/><rect x="365" y="1070" width="260" height="34" rx="10" fill="#e6e9f2"/>
<rect x="365" y="1130" width="300" height="34" rx="10" fill="#e6e9f2"/>
<path d="M300 1300 Q330 1180 420 1200 L470 1260 Q430 1300 360 1310 Z" fill="{P['skin_d']}"/>'''
    spin = f'<path d="M540 735 A95 95 0 0 1 635 830" stroke="{P["orange"]}" stroke-width="20" fill="none" stroke-linecap="round"/>'
    notif = f'''<rect x="250" y="250" width="580" height="150" rx="34" fill="#fff" stroke="#e1e4ee" stroke-width="3"/>
<circle cx="325" cy="325" r="40" fill="{P['orange']}"/><text x="325" y="342" font-family="Arial" font-size="46" font-weight="700" fill="#fff" text-anchor="middle">!</text>
<text x="390" y="312" font-family="Arial" font-size="34" font-weight="700" fill="#2b2d42">Interview result</text>
<text x="390" y="360" font-family="Arial" font-size="30" fill="#6b7088">Decision pending…</text>'''
    hold = (10, 3.0, 0)
    return [L("bg", bg), L("mand", mand, pivot=(540, 820), rotate=8),
            L("device", device, pivot=(540, 860), bob=hold, sway=(1.5, 3.0, .7)),
            L("spin", spin, pivot=(540, 830), rotate=330, bob=hold),
            L("notif", notif, pivot=(540, 325), slide=(0.35, 0, -260), bob=(6, 2.2, 1)),
            PROC("dust", type="dust", n=30, color=(255, 255, 255), region=(0, 0, 1080, 1920))]


def focus_layers():
    bg = f'''<defs>{lin("fw", [(0, "#fbe8c8"), (1, "#f3d5a5")])}</defs><rect width="{W}" height="{H}" fill="url(#fw)"/>
<rect x="140" y="300" width="330" height="420" rx="16" fill="{P['white']}" stroke="#d8bf96" stroke-width="5"/>
<rect x="140" y="300" width="330" height="70" rx="16" fill="{P['teal']}"/>
<text x="305" y="348" font-family="Arial" font-size="34" font-weight="700" fill="#fff" text-anchor="middle">TODAY</text>
{''.join(f'<rect x="180" y="{410 + i*80}" width="44" height="44" rx="8" fill="none" stroke="#7a6a55" stroke-width="5"/><rect x="246" y="{422 + i*80}" width="{180 - i*25}" height="20" rx="10" fill="#e3d5bd"/>' for i in range(4))}'''
    lamp_glow = f'<defs>{rad("fl", [(0, "#fff3c4", .9), (1, "#fff3c4", 0)])}</defs><circle cx="790" cy="760" r="420" fill="url(#fl)"/>'
    desk = '''<rect x="0" y="1230" width="1080" height="40" fill="#a0673a"/><rect x="0" y="1270" width="1080" height="650" fill="#c99a6b"/>
<rect x="60" y="1270" width="40" height="400" fill="#8a5630"/><rect x="980" y="1270" width="40" height="400" fill="#8a5630"/>
<path d="M800 1230 L870 1000 L900 1010 L840 1230 Z" fill="#4a4e69"/><path d="M830 1010 L990 940 L1010 990 L880 1050 Z" fill="#4a4e69"/>
<path d="M190 1230 L220 1130 L300 1130 L330 1230 Z" fill="#fff" opacity=".9"/>'''
    laptop = '<rect x="430" y="1060" width="330" height="180" rx="12" fill="#2b2d42"/><rect x="400" y="1225" width="390" height="20" rx="8" fill="#4a4e69"/>'
    screen = '<rect x="445" y="1075" width="300" height="150" rx="8" fill="#9ad1ff"/>'
    lines = "".join(f'<rect x="465" y="{1090 + i*26}" width="{90 + (i*53) % 150}" height="10" rx="5" fill="#2b5c8a" opacity=".55"/>' for i in range(5))
    body = f'<path d="M170 1230 Q165 1000 250 960 L370 960 Q440 1000 440 1230 Z" fill="{P["saffron"]}"/><rect x="290" y="900" width="34" height="70" fill="{P["skin"]}"/>'
    head = f'''<circle cx="307" cy="860" r="62" fill="{P['skin']}"/>
<path d="M245 855 Q250 790 310 790 Q370 792 370 856 Q345 822 307 825 Q270 828 245 855 Z" fill="#2b1d14"/>
<path d="M336 872 Q350 880 362 870" stroke="#7a4a30" stroke-width="4" fill="none"/><circle cx="345" cy="852" r="5" fill="#2b1d14"/>'''
    arm = f'<path d="M400 1010 Q460 1100 520 1190" stroke="{P["saffron"]}" stroke-width="44" stroke-linecap="round" fill="none"/><circle cx="530" cy="1205" r="26" fill="{P["skin"]}"/>'
    tick = lambda i: f'<path d="M186 {432 + i*80} l14 14 l26 -30" stroke="{P["teal"]}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return [L("bg", bg), L("lamp", lamp_glow, pivot=(790, 760), pulse=(.05, 2.4, 0)),
            *[L(f"t{i}", tick(i), pivot=(206, 432 + i * 80), pop=0.4 + 0.5 * i) for i in range(3)],
            L("body", body, pivot=(300, 1230), breathe=(.015, 2.8)),
            L("head", head, pivot=(307, 925), sway=(3, 1.4, 0)),
            L("desk", desk), L("laptop", laptop), L("screen", screen, alpha=(.75, 1.1)),
            L("lines", lines, drift=(0, -9)),
            L("arm", arm, pivot=(400, 1010), sway=(2.2, .28, 0)),
            PROC("dust", type="dust", n=30, color=(255, 246, 220), region=(450, 300, 1080, 1200))]


def lotus_layers():
    from art_flat import lotus
    bg = f'''<defs>{lin("ls", [(0, "#2e3a73"), (.45, "#c5729b"), (.7, "#f6bd9b"), (1, "#f7d9a8")])}</defs>
<rect width="{W}" height="{H}" fill="url(#ls)"/>'''
    sun = f'<defs>{rad("lsun", [(0, "#fff6d5", 1), (.5, P["gold"], .8), (1, P["gold"], 0)])}</defs>' + '<circle cx="540" cy="1000" r="360" fill="url(#lsun)"/><circle cx="540" cy="1000" r="150" fill="#fff1c9"/>'
    hills = '<path d="M0 990 Q180 940 330 980 Q480 930 640 975 Q820 925 1080 970 L1080 1010 L0 1010Z" fill="#5a4a7a" opacity=".7"/>'
    water = f'<defs>{lin("lw", [(0, "#4b6aa8"), (1, "#1f2f5e")])}</defs>' + '<rect y="1000" width="1080" height="920" fill="url(#lw)"/><rect x="470" y="1000" width="140" height="420" fill="#fff1c9" opacity=".18"/>'
    return [L("bg", bg), PROC("stars", type="twinkle", n=30, color=(255, 255, 255), region=(0, 0, 1080, 520)),
            L("sun", sun, pivot=(540, 1000), pulse=(.04, 3.2, 0)), L("hills", hills), L("water", water),
            PROC("ripples", type="ripples", center=(540, 1170)),
            L("lotus", lotus(540, 1150, 1.25), pivot=(540, 1170), bob=(9, 3.6, 0), sway=(2.5, 4.2, .5)),
            PROC("fireflies", type="fireflies", n=22, color=(255, 230, 150), region=(60, 700, 1020, 1500))]


IV_CLOSE = (150, 360, 620, 1102)
KU_CLOSE = (330, 380, 560, 996)
FULL = (0, 0, W, H)

SHOTS = {
    "interview_close": {"vb": IV_CLOSE, "layers": interview_layers(), "cam": {"zoom": (1.04, 1.14), "pan": ((0, 30), (0, -20))}},
    "clock": {"vb": FULL, "layers": clock_layers(), "cam": {"zoom": (1.12, 1.02), "pan": ((0, -40), (0, 0))}},
    "night": {"vb": FULL, "layers": night_layers(), "cam": {"zoom": (1.05, 1.15), "pan": ((40, 0), (-40, -20))}},
    "phone": {"vb": FULL, "layers": phone_layers(), "cam": {"zoom": (1.04, 1.12), "pan": ((0, 40), (0, -10))}},
    "shloka": {"vb": FULL, "layers": panel_layers("#3a0f22", "#16081a"), "cam": {"zoom": (1.0, 1.05), "pan": ((0, 0), (0, 0))}},
    "kurukshetra": {"vb": FULL, "layers": kurukshetra_layers(), "cam": {"zoom": (1.06, 1.12), "pan": ((-50, 0), (50, -10))}},
    "kurukshetra_close": {"vb": KU_CLOSE, "layers": kurukshetra_layers(), "cam": {"zoom": (1.14, 1.04), "pan": ((30, -20), (-20, 10))}},
    "focus": {"vb": FULL, "layers": focus_layers(), "cam": {"zoom": (1.05, 1.13), "pan": ((-40, 20), (30, -10))}},
    "lotus": {"vb": FULL, "layers": lotus_layers(), "cam": {"zoom": (1.04, 1.12), "pan": ((0, -40), (0, 20))}},
    "takeaway": {"vb": FULL, "layers": panel_layers(P['night'], "#0b0d1f"), "cam": {"zoom": (1.0, 1.04), "pan": ((0, 0), (0, 0))}},
}
