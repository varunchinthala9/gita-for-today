"""v2 shot library: full scenes, close-up framings (viewBox crops of the vector art) and animated overlay parts.
SHOTS[name] = {"svg": callable -> svg string, "overlays": [(id, svg_callable, anim, params)]}
anim: "rotate" (pivot x,y in 1080x1920 shot space, deg/s), "pop" (start s), "float" (amp px, period s)
"""
import re, math
from art_flat import (W, H, P, svg, lin, rad, mandala, stars, scene_hook, scene_panel, scene_kurukshetra,
                      scene_interview, scene_lotus, person_seated)


def reframe(svg_str, vb):
    x, y, w, h = vb
    return re.sub(r'viewBox="[^"]+"', f'viewBox="{x} {y} {w} {h}"', svg_str, count=1)


def overlay(body, vb=None):
    s = svg(body)
    return reframe(s, vb) if vb else s


# ---------------------------------------------------------------- new scenes
def scene_clock():
    defs = lin("wall", [(0, "#e8d9c4"), (1, "#d3bfa3")])
    days = "".join(
        f'<text x="{250 + (i % 7) * 95}" y="{1310 + (i // 7) * 80}" font-family="Arial" font-size="34" fill="#5c4a3a" text-anchor="middle">{i + 1}</text>'
        for i in range(28))
    body = f'''<rect width="{W}" height="{H}" fill="url(#wall)"/>
<circle cx="540" cy="700" r="330" fill="#000" opacity=".08" transform="translate(14 18)"/>
<circle cx="540" cy="700" r="330" fill="{P['white']}" stroke="#4a4e69" stroke-width="30"/>
{''.join(f'<line x1="{540+270*math.cos(math.radians(a)):.0f}" y1="{700+270*math.sin(math.radians(a)):.0f}" x2="{540+300*math.cos(math.radians(a)):.0f}" y2="{700+300*math.sin(math.radians(a)):.0f}" stroke="#4a4e69" stroke-width="{14 if a % 90 == 0 else 7}" stroke-linecap="round"/>' for a in range(0, 360, 30))}
<rect x="180" y="1150" width="720" height="440" rx="18" fill="{P['white']}" stroke="#bfa98a" stroke-width="4"/>
<rect x="180" y="1150" width="720" height="90" rx="18" fill="{P['orange']}"/>
<text x="540" y="1212" font-family="Arial" font-size="44" font-weight="700" fill="#fff" text-anchor="middle" letter-spacing="4">RESULT WEEK</text>
{days}
<circle cx="535" cy="1458" r="38" fill="none" stroke="{P['orange']}" stroke-width="7"/>'''
    return svg(body, defs)


def ov_clock_min():
    return overlay(f'<line x1="540" y1="700" x2="540" y2="450" stroke="#2b2d42" stroke-width="16" stroke-linecap="round"/>')


def ov_clock_sec():
    return overlay(f'<line x1="540" y1="760" x2="540" y2="420" stroke="{P["orange"]}" stroke-width="7" stroke-linecap="round"/>'
                   f'<circle cx="540" cy="700" r="20" fill="{P["orange"]}"/>')


def scene_night():
    defs = lin("room", [(0, "#1d2440"), (1, "#121729")]) + rad("glow", [(0, "#9ad1ff", .55), (1, "#9ad1ff", 0)])
    body = f'''<rect width="{W}" height="{H}" fill="url(#room)"/>
<rect x="600" y="260" width="360" height="460" rx="14" fill="#0b1026" stroke="#3a4570" stroke-width="16"/>
{stars(18, 4, 700).replace('<circle', '<circle transform="translate(0 0)"')}
<circle cx="840" cy="390" r="60" fill="#f5f0d0"/><circle cx="866" cy="372" r="52" fill="#0b1026"/>
<line x1="780" y1="260" x2="780" y2="720" stroke="#3a4570" stroke-width="10"/>
<line x1="600" y1="490" x2="960" y2="490" stroke="#3a4570" stroke-width="10"/>
<rect x="60" y="1060" width="960" height="70" rx="20" fill="#5b4b8a"/>
<rect x="40" y="1120" width="1000" height="380" rx="26" fill="#3d3366"/>
<rect x="80" y="980" width="260" height="110" rx="45" fill="#e8e4f5"/>
<path d="M300 1000 Q620 940 1000 1010 L1000 1140 L300 1140 Z" fill="#7b6cc0"/>
<circle cx="220" cy="975" r="72" fill="{P['skin']}"/>
<path d="M150 960 Q160 890 230 892 Q290 896 292 950 Q250 920 205 930 Q175 940 150 960 Z" fill="#2b1d14"/>
<ellipse cx="200" cy="975" rx="11" ry="13" fill="#fff"/><circle cx="203" cy="977" r="6" fill="#1a1a1a"/>
<ellipse cx="248" cy="975" rx="11" ry="13" fill="#fff"/><circle cx="251" cy="977" r="6" fill="#1a1a1a"/>
<path d="M205 1010 Q225 1000 245 1010" stroke="#7a4a30" stroke-width="5" fill="none"/>
<circle cx="330" cy="900" r="150" fill="url(#glow)"/>
<rect x="300" y="860" width="70" height="120" rx="12" fill="#222" transform="rotate(-18 335 920)"/>
<rect x="306" y="868" width="58" height="100" rx="8" fill="#9ad1ff" transform="rotate(-18 335 920)"/>'''
    return svg(body, defs)


def ov_bubble_q(vb=None):
    return overlay(f'''<circle cx="400" cy="800" r="18" fill="#fff" opacity=".92"/><circle cx="450" cy="730" r="28" fill="#fff" opacity=".92"/>
<ellipse cx="560" cy="600" rx="150" ry="110" fill="#fff"/>
<text x="560" y="648" font-family="Arial" font-size="130" font-weight="700" fill="{P['orange']}" text-anchor="middle">?</text>''', vb)


def scene_phone():
    defs = lin("bg", [(0, "#f7d9a8"), (1, "#f4a259")])
    body = f'''<rect width="{W}" height="{H}" fill="url(#bg)"/>
{mandala(540, 820, 520, '#fff', .18, 20, 3)}
<path d="M250 1920 L300 1350 Q310 1260 400 1250 L420 1250 L420 1920 Z" fill="{P['skin']}"/>
<rect x="300" y="380" width="480" height="960" rx="60" fill="#1f2233"/>
<rect x="325" y="440" width="430" height="840" rx="30" fill="#f4f6fb"/>
<rect x="470" y="400" width="140" height="18" rx="9" fill="#3a3e55"/>
<text x="540" y="560" font-family="Arial" font-size="40" font-weight="700" fill="#2b2d42" text-anchor="middle">Application status</text>
<rect x="365" y="610" width="350" height="16" rx="8" fill="#dfe3ee"/>
<rect x="365" y="610" width="230" height="16" rx="8" fill="{P['teal']}"/>
<circle cx="540" cy="830" r="95" fill="none" stroke="#dfe3ee" stroke-width="20"/>
<rect x="365" y="1010" width="350" height="34" rx="10" fill="#e6e9f2"/>
<rect x="365" y="1070" width="260" height="34" rx="10" fill="#e6e9f2"/>
<rect x="365" y="1130" width="300" height="34" rx="10" fill="#e6e9f2"/>
<path d="M300 1300 Q330 1180 420 1200 L470 1260 Q430 1300 360 1310 Z" fill="{P['skin_d']}"/>'''
    return svg(body, defs)


def ov_spinner():
    return overlay(f'<path d="M540 735 A95 95 0 0 1 635 830" stroke="{P["orange"]}" stroke-width="20" fill="none" stroke-linecap="round"/>')


def ov_notif():
    return overlay(f'''<g><rect x="250" y="250" width="580" height="150" rx="34" fill="#fff" stroke="#e1e4ee" stroke-width="3"/>
<circle cx="325" cy="325" r="40" fill="{P['orange']}"/><text x="325" y="342" font-family="Arial" font-size="46" font-weight="700" fill="#fff" text-anchor="middle">!</text>
<text x="390" y="312" font-family="Arial" font-size="34" font-weight="700" fill="#2b2d42">Interview result</text>
<text x="390" y="360" font-family="Arial" font-size="30" fill="#6b7088">Decision pending…</text></g>''')


def scene_focus():
    defs = lin("wall", [(0, "#fbe8c8"), (1, "#f3d5a5")]) + rad("lamp", [(0, "#fff3c4", .9), (1, "#fff3c4", 0)])
    body = f'''<rect width="{W}" height="{H}" fill="url(#wall)"/>
<circle cx="790" cy="760" r="420" fill="url(#lamp)"/>
<rect x="140" y="300" width="330" height="420" rx="16" fill="{P['white']}" stroke="#d8bf96" stroke-width="5"/>
<rect x="140" y="300" width="330" height="70" rx="16" fill="{P['teal']}"/>
<text x="305" y="348" font-family="Arial" font-size="34" font-weight="700" fill="#fff" text-anchor="middle">TODAY</text>
{''.join(f'<rect x="180" y="{410 + i*80}" width="44" height="44" rx="8" fill="none" stroke="#7a6a55" stroke-width="5"/><rect x="246" y="{422 + i*80}" width="{180 - i*25}" height="20" rx="10" fill="#e3d5bd"/>' for i in range(4))}
<rect x="0" y="1230" width="{W}" height="40" fill="#a0673a"/>
<rect x="0" y="1270" width="{W}" height="{H-1270}" fill="#c99a6b"/>
<rect x="60" y="1270" width="40" height="400" fill="#8a5630"/><rect x="980" y="1270" width="40" height="400" fill="#8a5630"/>
<path d="M800 1230 L870 1000 L900 1010 L840 1230 Z" fill="#4a4e69"/>
<path d="M830 1010 L990 940 L1010 990 L880 1050 Z" fill="#4a4e69"/>
<rect x="430" y="1060" width="330" height="180" rx="12" fill="#2b2d42"/>
<rect x="445" y="1075" width="300" height="150" rx="8" fill="#9ad1ff"/>
<rect x="400" y="1225" width="390" height="20" rx="8" fill="#4a4e69"/>
<path d="M190 1230 L220 1130 L300 1130 L330 1230 Z" fill="#fff" opacity=".9"/>
<path d="M170 1230 Q165 1000 250 960 L370 960 Q440 1000 440 1230 Z" fill="{P['saffron']}"/>
<rect x="290" y="900" width="34" height="70" fill="{P['skin']}"/>
<circle cx="307" cy="860" r="62" fill="{P['skin']}"/>
<path d="M245 855 Q250 790 310 790 Q370 792 370 856 Q345 822 307 825 Q270 828 245 855 Z" fill="#2b1d14"/>
<path d="M336 872 Q350 880 362 870" stroke="#7a4a30" stroke-width="4" fill="none"/>
<circle cx="345" cy="852" r="5" fill="#2b1d14"/>
<path d="M400 1010 Q460 1100 520 1190" stroke="{P['saffron']}" stroke-width="44" stroke-linecap="round" fill="none"/>
<circle cx="530" cy="1205" r="26" fill="{P['skin']}"/>'''
    return svg(body, defs)


def ov_ticks():
    return overlay("".join(
        f'<path d="M186 {432 + i*80} l14 14 l26 -30" stroke="{P["teal"]}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        for i in range(3)))


def ov_ticks_i(i):
    return lambda: overlay(f'<path d="M186 {432 + i*80} l14 14 l26 -30" stroke="{P["teal"]}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


IV_CLOSE = (150, 360, 620, 1102)
KU_CLOSE = (330, 380, 560, 996)

SHOTS = {
    "interview_close": {"svg": lambda: reframe(scene_interview(), IV_CLOSE), "zoom": (1.0, 1.10),
                        "overlays": []},
    "clock": {"svg": scene_clock, "zoom": (1.06, 1.0),
              "overlays": [("min", ov_clock_min, "rotate", {"pivot": (540, 700), "speed": 40}),
                           ("sec", ov_clock_sec, "rotate", {"pivot": (540, 700), "speed": 300})]},
    "night": {"svg": scene_night, "zoom": (1.0, 1.08),
              "overlays": [("q", lambda: ov_bubble_q(), "pop", {"start": 0.7})]},
    "phone": {"svg": scene_phone, "zoom": (1.0, 1.07),
              "overlays": [("spin", ov_spinner, "rotate", {"pivot": (540, 830), "speed": 330}),
                           ("notif", ov_notif, "pop", {"start": 0.4})]},
    "shloka": {"svg": lambda: scene_panel("#3a0f22", "#16081a"), "zoom": (1.0, 1.05), "overlays": []},
    "kurukshetra": {"svg": scene_kurukshetra, "zoom": (1.0, 1.08), "overlays": []},
    "kurukshetra_close": {"svg": lambda: reframe(scene_kurukshetra(), KU_CLOSE), "zoom": (1.08, 1.0), "overlays": []},
    "focus": {"svg": scene_focus, "zoom": (1.0, 1.08),
              "overlays": [(f"t{i}", ov_ticks_i(i), "pop", {"start": 0.5 + 0.55 * i}) for i in range(3)]},
    "lotus": {"svg": scene_lotus, "zoom": (1.0, 1.07), "overlays": []},
    "takeaway": {"svg": lambda: scene_panel(P['night'], "#0b0d1f"), "zoom": (1.0, 1.04), "overlays": []},
}
