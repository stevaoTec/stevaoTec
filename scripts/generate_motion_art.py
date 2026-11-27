"""Build the self-contained SVGs used by the GitHub profile.

The scenery is embedded from assets/art. Only small foreground elements move.
Open the output as an image to see the same effect that appears in the README.
Run with Python 3: python3 scripts/generate_motion_art.py
"""

import base64
from html import escape
from pathlib import Path

from generate_profile_art import ATOM, ICONS, SANS, SERIF, TECH, write


ART = Path(__file__).resolve().parents[1] / "assets" / "art"
INK = "#101c1f"
PAPER = "#f2e4cc"
GOLD = "#d7b687"


def picture(width, height, title, body, motion=""):
    style = (
        '<style>@media (prefers-reduced-motion: no-preference) {'
        f"{motion}"
        "}</style>"
        if motion
        else ""
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
  width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
<title id="title">{escape(title)}</title>
{style}
{body}
</svg>
'''


def backdrop(name, width, height, y=0):
    jpeg = base64.b64encode((ART / f"{name}.jpg").read_bytes()).decode("ascii")
    return (
        f'<image width="{width}" height="{height}" y="{y}" '
        'preserveAspectRatio="xMidYMid slice" '
        f'xlink:href="data:image/jpeg;base64,{jpeg}"/>'
    )


def petal(x, y, speed, delay, color="#f0bbaa", scale=1):
    return f'''<g transform="translate({x} {y}) scale({scale})">
<path class="petal" style="animation-duration:{speed}s;animation-delay:{delay}s"
  d="M-5 1Q0-6 6-2 5 3-2 4Z" fill="{color}" opacity=".60"/>
</g>'''


def mote(x, y, radius, delay, color="#f7d090"):
    return f'''<g transform="translate({x} {y})">
<circle class="mote" style="animation-delay:{delay}s" r="{radius}" fill="{color}" opacity=".65"/>
</g>'''


SCENE_MOTION = """
.petal { animation: petal-drift 14s linear infinite; }
.haze { animation: haze-drift 20s ease-in-out infinite alternate; }
.lantern { animation: lantern-warmth 5.8s ease-in-out infinite alternate; }
.mote { animation: rise 9s ease-in-out infinite; }
@keyframes petal-drift {
  0% { transform: translate(-42px,-30px) rotate(0deg); opacity: 0; }
  18% { opacity: .72; }
  66% { transform: translate(40px,38px) rotate(195deg); opacity: .66; }
  100% { transform: translate(118px,75px) rotate(320deg); opacity: 0; }
}
@keyframes haze-drift { from { transform: translateX(-34px); } to { transform: translateX(44px); } }
@keyframes lantern-warmth { from { opacity: .28; } to { opacity: .68; } }
@keyframes rise {
  0%,100% { transform: translate(0,8px); opacity: .08; }
  54% { transform: translate(18px,-23px); opacity: .74; }
}
"""


def panorama(name, title, lanterns, petals, motes, haze=None):
    glow = "".join(
        f'<ellipse class="lantern" cx="{x}" cy="{y}" rx="{radius}" ry="{radius * .92}" '
        'fill="url(#warmth)" opacity=".44"/>'
        for x, y, radius in lanterns
    )
    drift = "".join(petal(*args) for args in petals)
    sparks = "".join(mote(*args) for args in motes)
    mist = (
        f'<ellipse class="haze" cx="{haze[0]}" cy="{haze[1]}" rx="310" ry="23" '
        'fill="url(#mist)" opacity=".21"/>'
        if haze else ""
    )
    body = f'''<defs>
  <clipPath id="frame"><rect width="1200" height="504" rx="16"/></clipPath>
  <radialGradient id="warmth"><stop stop-color="#ffce83" stop-opacity=".7"/>
    <stop offset="1" stop-color="#faad67" stop-opacity="0"/></radialGradient>
  <radialGradient id="mist"><stop stop-color="#ecdfc0"/>
    <stop offset="1" stop-color="#ecdfc0" stop-opacity="0"/></radialGradient>
  <linearGradient id="edge" x2="0" y2="100%">
    <stop stop-color="#10191a" stop-opacity=".25"/>
    <stop offset=".28" stop-color="#10191a" stop-opacity="0"/>
    <stop offset=".78" stop-color="#10191a" stop-opacity="0"/>
    <stop offset="1" stop-color="#10191a" stop-opacity=".3"/>
  </linearGradient>
</defs>
<g clip-path="url(#frame)">
  <rect width="1200" height="504" fill="#142725"/>
  {backdrop(name, 1200, 504)}
  <rect width="1200" height="504" fill="url(#edge)"/>
  {mist}{glow}{drift}{sparks}
  <rect x="12" y="12" width="1176" height="480" rx="9" fill="none" stroke="#f3d6a4" opacity=".40"/>
  <path d="M12 45V13h36m1104 0h36v32M12 459v32h36m1104 0h36v-32"
    fill="none" stroke="#f4d49d" stroke-width="2.4" opacity=".75"/>
</g>'''
    return picture(1200, 504, title, body, SCENE_MOTION)


def kumo():
    motion = """
    .robot { animation: float 4.6s ease-in-out infinite; }
    .shadow { transform-origin: 136px 150px; animation: shadow 4.6s ease-in-out infinite; }
    .eyes { transform-origin: 137px 83px; animation: blink 7.3s ease-in-out infinite; }
    .signal { transform-origin: 137px 21px; animation: signal 5.7s ease-out infinite; }
    .signal-echo { animation-delay: -1.2s; }
    .spark { animation: glint 6s ease-in-out infinite alternate; }
    @keyframes float { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-6px); } }
    @keyframes shadow { 50% { transform: scaleX(.83); opacity: .29; } }
    @keyframes blink {
      0%, 43%, 49%, 88%, 94%, 100% { transform: scaleY(1); }
      46%, 91% { transform: scaleY(.14); }
    }
    @keyframes signal {
      0%, 19% { transform: scale(.7); opacity: .58; }
      60%,100% { transform: scale(2.3); opacity: 0; }
    }
    @keyframes glint { from { opacity: .32; } to { opacity: .86; } }
    """
    body = f'''<defs>
  <linearGradient id="shell" x2="0" y2="100%"><stop stop-color="#fff3da"/><stop offset="1" stop-color="#c2a183"/></linearGradient>
  <linearGradient id="copper" x2="100%" y2="0"><stop stop-color="#713233"/><stop offset=".56" stop-color="#c56f58"/><stop offset="1" stop-color="#85403b"/></linearGradient>
  <radialGradient id="visor"><stop stop-color="#263f42"/><stop offset="1" stop-color="#111b20"/></radialGradient>
  <radialGradient id="sun"><stop stop-color="#8d403e"/><stop offset="1" stop-color="#52272e"/></radialGradient>
  <linearGradient id="jet" x2="0" y2="100%"><stop stop-color="#9fdad0" stop-opacity=".65"/><stop offset="1" stop-color="#73c5bf" stop-opacity="0"/></linearGradient>
</defs>
<circle cx="137" cy="84" r="69" fill="#172629" stroke="#b8986e" stroke-opacity=".6"/>
<circle cx="137" cy="84" r="62" fill="none" stroke="#d7b687" stroke-opacity=".24" stroke-dasharray="1 4"/>
<circle cx="137" cy="79" r="54" fill="url(#sun)" opacity=".9"/>
<path d="M75 97q22-21 44-13t40-5 45-5M72 106q32-10 46-7t40-1 49-10M80 115q20-6 37-4t45-3"
  fill="none" stroke="#e1bd91" stroke-opacity=".29"/>
<path d="M30 69h25m-11-7h18M215 100h30m-24 8h18"
  stroke="#a97d57" stroke-linecap="round" opacity=".72"/>
<g class="spark" fill="#bd8256">
  <path d="M52 49l4 7 7 4-7 4-4 7-4-7-7-4 7-4ZM218 45l3 5 6 3-6 3-3 5-3-5-5-3 5-3Z"/>
  <circle cx="33" cy="94" r="2.2"/><circle cx="233" cy="81" r="2"/>
</g>
<ellipse class="shadow" cx="137" cy="151" rx="38" ry="5" fill="#111d20" opacity=".62"/>
<g class="robot">
  <path d="M124 127h25l-4 18h-17Z" fill="url(#jet)" opacity=".85"/>
  <path d="M109 108h55l-7 19-14 8h-14l-14-9Z" fill="url(#copper)" stroke="#211e22" stroke-width="2"/>
  <path d="M127 116h20l-4 7h-12Z" fill="#253238" stroke="#d6ae82"/>
  <path d="M132 120h10" stroke="#b1e9d1" stroke-width="2" stroke-linecap="round"/>
  <path d="M92 85h-6v17h12m78-17h11v17h-12" fill="none" stroke="#221f25" stroke-width="10" stroke-linejoin="round"/>
  <path d="M93 87h-6v12h9m84-12h6v12h-9" fill="none" stroke="#d99774" stroke-width="3" stroke-linejoin="round"/>
  <path d="M101 61 95 29 123 47h26l29-18-7 33q9 5 11 15v18q-2 21-24 23h-43q-23-2-24-24V77q0-10 10-16Z"
    fill="url(#shell)" stroke="#22262a" stroke-width="2.5"/>
  <path d="M101 37l16 13-12 8ZM172 37l-16 13 12 8Z" fill="url(#copper)"/>
  <path d="M120 51q16-4 33 0" fill="none" stroke="#fff7e0" stroke-linecap="round"/>
  <path d="M132 52l5-6 5 6-5 7Z" fill="#ab4a42"/>
  <rect x="100" y="63" width="74" height="41" rx="15" fill="url(#visor)" stroke="#564a42" stroke-width="1.5"/>
  <path d="M107 73q4-5 12-5h36q7 0 12 5" fill="none" stroke="#a2c5bb" opacity=".36"/>
  <g class="eyes" fill="#b6f1d7">
    <rect x="115" y="77" width="13" height="13" rx="5"/><rect x="146" y="77" width="13" height="13" rx="5"/>
  </g>
  <path d="M133 94q4 3 8 0" fill="none" stroke="#8dc7b9" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M105 108l7 1m49 0 7-1" stroke="#9e4b44" stroke-width="2.4" stroke-linecap="round"/>
  <path d="M137 44V25" stroke="#dbb68a" stroke-width="2.4"/><circle cx="137" cy="21" r="4.5" fill="#f4cf9a"/>
  <g fill="none" stroke="#ebc389" stroke-width="1">
    <circle class="signal" cx="137" cy="21" r="7" opacity=".41"/>
    <circle class="signal signal-echo" cx="137" cy="21" r="9.5" opacity=".24"/>
  </g>
</g>'''
    return picture(272, 164, "Kumo, um pequeno robô raposa que flutua e pisca", body, motion)


def skill_seal(slug, label, accent, index):
    symbol = ICONS[slug]
    if slug == "react-native":
        symbol = (
            '<rect x="8" y="0" width="22" height="38" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>'
            f'<g transform="translate(8 6) scale(.58)">{ATOM}</g>'
            '<path d="M16 33h6" stroke="currentColor" stroke-linecap="round"/>'
        )
    motion = f"""
.shine {{ animation: scan 13s ease-in-out {index * -1.25:.2f}s infinite; }}
@keyframes scan {{
  0%, 74%, 100% {{ transform: translateX(-42px); opacity: 0; }}
  76% {{ opacity: .32; }}
  91% {{ transform: translateX(234px); opacity: 0; }}
}}
"""
    body = f'''<defs>
  <clipPath id="clip"><path d="M9 1h180l8 8v44l-8 8H9l-8-8V9Z"/></clipPath>
  <linearGradient id="tile" x2="100%" y2="100%"><stop stop-color="#1f3234"/><stop offset="1" stop-color="#0f1c20"/></linearGradient>
  <linearGradient id="ray"><stop stop-color="{accent}" stop-opacity="0"/><stop offset=".5" stop-color="{accent}" stop-opacity=".46"/>
  <stop offset="1" stop-color="{accent}" stop-opacity="0"/></linearGradient>
</defs>
<g clip-path="url(#clip)">
  <rect width="198" height="62" fill="url(#tile)"/>
  <path d="M0 0h52v62H0ZM166 0h32v62h-32Z" fill="{accent}" opacity=".06"/>
  <path d="M172 23l7 8-7 8-7-8Zm14 0 7 8-7 8-7-8Z" stroke="{accent}" fill="none" opacity=".18"/>
  <path class="shine" d="M0 0h24L0 62h-24Z" fill="url(#ray)" opacity="0"/>
</g>
<path d="M9 1h180l8 8v44l-8 8H9l-8-8V9Z" fill="none" stroke="{accent}" stroke-opacity=".66"/>
<path d="M52 12v38" stroke="{accent}" opacity=".32"/>
<g color="{accent}" transform="translate(11 13) scale(.9)">{symbol}</g>
<text x="63" y="38" fill="{PAPER}" font-family="{SANS}" font-size="17.5" font-weight="700">{escape(label)}</text>'''
    return picture(198, 62, label, body, motion)


PROJECTS = [
    ("rpg-on", "RPG-ON", "Explore um mundo de fantasia.", "JOGO WEB", "#b9d3aa"),
    ("lume-studio", "Lume Studio", "Luz e direção de arte na web.", "ESTÚDIO", "#e8c98c"),
    ("japan", "Japan", "Uma viagem pela estética japonesa.", "EXPERIÊNCIA WEB", "#e7ada1"),
    ("angelica", "Angélica", "Um portfólio de filmes e histórias.", "AUDIOVISUAL", "#ecc3b2"),
    ("frieren", "Frieren", "Uma galeria inspirada no anime.", "GALERIA", "#d2c5ee"),
    ("olhar", "Olhar Omega", "Fotografia e jeitos de ver.", "FOTOGRAFIA", "#d6d5aa"),
]

PROJECT_EFFECTS = {
    "rpg-on": "".join(mote(x,y,r,d,"#dfecab") for x,y,r,d in [
        (116,161,2,-2), (189,161,2.1,-5), (245,148,2,-7), (375,163,2.5,-4), (466,155,2,-1), (505,134,1.7,-8),
    ]),
    "lume-studio": '''<path class="prism" d="M323 153 555 59l-3 7-229 90Z" fill="#ffe4a9" opacity=".3"/>
      <path class="prism prism-echo" d="M321 154 96 227l14-2 213-67Z" fill="#ffe4a9" opacity=".3"/>
      <path class="prism" d="M450 40l2 7 7 2-7 2-2 7-2-7-7-2 7-2Z" fill="#ffe4a9" opacity=".45"/>''',
    "japan": "".join(petal(*args) for args in [
        (60,31,13,-3,"#fed0b4",.8), (153,64,14,-6,"#f7bcb2",.86), (337,46,15,-8,"#f7bcb2",.9), (425,97,13,-4,"#fed0b4",.72),
    ]),
    "angelica": '''<defs><pattern id="perfs" width="6" height="33" patternUnits="userSpaceOnUse">
      <rect width="6" height="12" rx="1.4" fill="#ffddb6"/>
      </pattern></defs><g class="film" fill="url(#perfs)" opacity=".58">
      <rect x="14" y="-33" width="6" height="330"/><rect x="580" y="-33" width="6" height="330"/>
      </g>''',
    "frieren": '''<g class="constellation" fill="#e9e2ff" opacity=".65">
      <path d="M104 45l2 7 7 2-7 2-2 7-2-7-7-2 7-2ZM491 58l2 6 6 2-6 2-2 6-2-6-6-2 6-2Z"/>
      <circle cx="124" cy="70" r="2"/><circle cx="145" cy="79" r="1.6"/>
      <path d="M104 54l20 16 21 9" stroke="#e9e2ff" stroke-opacity=".62" fill="none"/>
      </g><circle class="constellation constellation-echo" cx="521" cy="75" r="2" fill="#d4ccfd" opacity=".65"/>''',
    "olhar": '''<g class="focus" fill="none" stroke="#f8e6ba" stroke-width="1.4" opacity=".65">
      <path d="M251 84V66h18m62 0h18v18m0 32v18h-18m-62 0h-18v-18"/>
      <circle cx="300" cy="100" r="3" stroke-width="1"/>
      </g>''',
}

CARD_MOTION = SCENE_MOTION + """
.prism { animation: prism 8s ease-in-out infinite alternate; }
.prism-echo { animation-delay: -2.4s; }
.film { animation: film-roll 4.2s linear infinite; }
.constellation { animation: sparkle 7s ease-in-out infinite alternate; }
.constellation-echo { animation-delay: -3s; }
.focus { transform-origin: 300px 100px; animation: focus 8s ease-in-out infinite; }
@keyframes prism { from { opacity: .11; } to { opacity: .68; } }
@keyframes film-roll { from { transform: translateY(-33px); } to { transform: translateY(0); } }
@keyframes sparkle { from { opacity: .24; } to { opacity: .85; } }
@keyframes focus {
  0%,100% { transform: scale(1); opacity: .48; }
  35%,65% { transform: scale(.81); opacity: .8; }
}
"""


def world_card(slug, name, description, kind, accent):
    body = f'''<defs>
  <clipPath id="clip"><rect x="1" y="1" width="598" height="253" rx="13"/></clipPath>
  <linearGradient id="shade" x2="0" y2="100%">
    <stop offset=".2" stop-color="#111e22" stop-opacity="0"/>
    <stop offset="1" stop-color="#111e22" stop-opacity=".76"/>
  </linearGradient>
  <linearGradient id="panel" x2="100%" y2="100%">
    <stop stop-color="#182a2d"/><stop offset="1" stop-color="#101d21"/>
  </linearGradient>
</defs>
<rect x="1" y="1" width="598" height="376" rx="13" fill="url(#panel)" stroke="{accent}" stroke-opacity=".6" stroke-width="1.5"/>
<g clip-path="url(#clip)">
  {backdrop(slug, 600, 254)}
  {PROJECT_EFFECTS[slug]}
  <rect width="600" height="254" fill="url(#shade)"/>
</g>
<path d="M7 254h586" stroke="{accent}" opacity=".42"/>
<text x="25" y="233" fill="{accent}" font-weight="700" font-size="15" letter-spacing="2.2" font-family="{SANS}">{escape(kind)}</text>
<text x="24" y="300" fill="{PAPER}" font-family="{SERIF}" font-weight="700" font-size="37">{escape(name)}</text>
<text x="25" y="336" fill="#ded3bf" font-family="{SANS}" font-size="21">{escape(description)}</text>
<path d="M25 355h320" stroke="{accent}" opacity=".23"/>
<circle cx="543" cy="316" r="27" fill="{accent}" fill-opacity=".089" stroke="{accent}" stroke-opacity=".55"/>
<path d="M536 323l14-14m-12 0h12v12" fill="none" stroke="{accent}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'''
    return picture(600, 378, f"{name} — {description}", body, CARD_MOTION)


ROUTE = "M168 142C262 77 348 91 447 121S668 163 751 135C874 93 921 200 802 279S571 311 495 264 326 307 167 283"
DESTINATIONS = [
    (168, 142, "RPG-ON"), (447, 121, "Lume Studio"), (751, 135, "Japan"),
    (802, 279, "Angélica"), (495, 264, "Frieren"), (167, 283, "Olhar Omega"),
]
MAP_MOTION = """
.traveler { opacity: .88; animation: route 15s linear infinite; }
.beacon { transform-box: fill-box; transform-origin: center; animation: echo 6s ease-out infinite; }
.compass { animation: compass 7.3s ease-in-out infinite alternate; }
@keyframes route { from { stroke-dashoffset: .05; } to { stroke-dashoffset: -1.05; } }
@keyframes echo { 0%,19% { transform: scale(.72); opacity: .52; } 84%,100% { transform: scale(1.52); opacity: .03; } }
@keyframes compass { from { opacity: .44; } to { opacity: .92; } }
"""


def atlas():
    labels = "".join(
        f'''<g transform="translate({x} {y})">
<circle class="beacon" r="18" stroke="#ae5349" fill="none" stroke-width="1.4"
  opacity=".35" style="animation-delay:{-index * .8}s"/>
<circle r="11" fill="#8f3c37" stroke="#f6e5c7" stroke-width="2"/>
<circle r="3.1" fill="#fae4bf"/>
<path d="M0 13v9" stroke="#694d42"/>
<rect x="-72" y="22" width="144" height="27" rx="5" fill="#f3e3c4" stroke="#9a7f63" stroke-opacity=".8"/>
<text y="40" text-anchor="middle" font-family="{SANS}" fill="#372e2b" font-size="14" font-weight="700">{escape(name)}</text>
</g>'''
        for index, (x, y, name) in enumerate(DESTINATIONS)
    )
    mountain_ink = "".join(
        f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="#5f6954" stroke-width="1.35">'
        '<path d="M-26 18 2-20l18 25 13-17 22 30M-6-9l8 4 6-5m21 4 4 4 5-1M-32 25h35m9 0h37"/>'
        '</g>'
        for x, y, s in [(268, 140, 1.1), (579, 114, 1), (654, 232, 1.08), (110, 218, .7), (349, 241, .87), (865, 162, .9), (286, 296, .58)]
    )
    body = f'''<defs>
 <linearGradient id="paper"><stop stop-color="#e5cba2"/><stop offset=".49" stop-color="#f1dfbe"/><stop offset="1" stop-color="#dfc29a"/></linearGradient>
 <pattern id="grain" width="24" height="19" patternUnits="userSpaceOnUse">
  <path d="M2 5h2m8 8h1m8-9h1" stroke="#6b553c" opacity=".18" stroke-width=".8"/>
 </pattern>
 <pattern id="water" width="32" height="12" patternUnits="userSpaceOnUse">
  <path d="M1 9q7-6 14 0t14 0" fill="none" stroke="#657b69" stroke-opacity=".32"/>
 </pattern>
 <clipPath id="frame"><rect width="1000" height="385" rx="13"/></clipPath>
</defs>
<g clip-path="url(#frame)">
  <rect width="1000" height="385" fill="url(#paper)"/>
  <rect width="1000" height="385" fill="url(#grain)"/>
  <path d="M-9 184q74-65 154-58 66 5 136-32 85-45 183-22 55 13 98 1 115-32 195 10 90 45 249 27v275H0Z"
    fill="#a5ad89" fill-opacity=".62" stroke="#7e8566" stroke-width="1.4"/>
  <path d="M0 224q136-27 206-7 69 19 131-2t133-14q95 11 156-12t124 23q96 52 250-16"
    fill="none" stroke="#617f77" stroke-opacity=".54" stroke-width="17"/>
  <path d="M0 224q136-27 206-7 69 19 131-2t133-14q95 11 156-12t124 23q96 52 250-16"
    fill="none" stroke="#e9e1bc" stroke-opacity=".64" stroke-width="1.6"/>
  <path d="M0 362q143-15 235 23H0ZM996 79v46q-79-14-122-46Z" fill="url(#water)"/>
  {mountain_ink}
  <path d="{ROUTE}" fill="none" stroke="#8f483b" stroke-width="2.5" stroke-dasharray="5 8" opacity=".83"/>
  <path class="traveler" d="{ROUTE}" pathLength="1" fill="none" stroke="#fff1c9" stroke-linecap="round"
    stroke-width="5" stroke-dasharray=".011 1.089" opacity="0"/>
  {labels}
  <rect x="11" y="11" width="978" height="363" rx="8" fill="none" stroke="#987b59" stroke-opacity=".75"/>
  <text x="31" y="54" font-family="{SERIF}" font-size="27" fill="#4a372b">Atlas dos mundos</text>
  <path d="M31 66h213" stroke="#987b59" stroke-opacity=".65"/>
  <g transform="translate(933 47)">
    <circle r="25" fill="none" stroke="#876546" stroke-opacity=".65"/>
    <path class="compass" d="M0-21 5-5 21 0 5 5 0 21-5 5-21 0-5-5Z" fill="#8b503e"/>
    <circle r="3" fill="#e4c592"/>
  </g>
</g>'''
    return picture(1000, 385, "Atlas ilustrado de RPG-ON, Lume Studio, Japan, Angélica, Frieren e Olhar Omega", body, MAP_MOTION)


def main():
    write("motion/kumo.svg", kumo())
    write("motion/portal.svg", panorama(
        "torii", "Portal torii ao entardecer, com pétalas ao vento, névoa e lanternas",
        [(1071, 299, 30), (1155, 325, 34)],
        [(135, 109, 15, -4), (203, 163, 17, -9), (453, 160, 13, -2), (746, 306, 16, -5, "#f7d4af", .8),
         (878, 354, 15, -12), (982, 160, 18, -4), (1016, 349, 15, -7), (568, 372, 18, -11, "#ecccad", .8)],
        [(1100, 364, 1.9, -1), (1035, 380, 2, -3), (1159, 355, 1.8, -5)],
        haze=(724, 313),
    ))
    write("motion/kitsune.svg", panorama(
        "kitsune", "A kitsune no bosque, sob uma lanterna acesa e brasas flutuantes",
        [(779, 122, 83), (655, 296, 23), (843, 280, 22)],
        [(311, 140, 15, -6), (524, 140, 18, -3), (430, 326, 16, -9), (692, 337, 16, -4)],
        [(699, 290, 2.4, -2), (743, 260, 2.8, -4), (795, 216, 2, -6), (701, 369, 2.1, -8),
         (872, 348, 2.6, -3), (518, 369, 2, -7), (1035, 142, 2, -5)],
    ))
    for index, (slug, label, accent) in enumerate(TECH):
        write(f"motion/stack/{slug}.svg", skill_seal(slug, label, accent, index))
    for project in PROJECTS:
        write(f"motion/worlds/{project[0]}.svg", world_card(*project))
    write("motion/atlas.svg", atlas())


if __name__ == "__main__":
    main()
