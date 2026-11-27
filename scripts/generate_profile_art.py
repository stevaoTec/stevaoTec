"""Generate the profile's original SVG art with Python's standard library.

The symbols are custom illustrations; no external font, image or script is
embedded. All labels remain available through SVG titles and README alt text.
Run from any directory: python3 scripts/generate_profile_art.py
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
INK = "#122426"
GOLD = "#c8a876"
IVORY = "#f3ead7"
SANS = "'Segoe UI',Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"


def svg(width, height, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
            f'height="{height}" viewBox="0 0 {width} {height}" role="img" '
            f'aria-labelledby="title"><title id="title">{escape(title)}</title>'
            f'{body}</svg>\n')


def write(name, content):
    p = ASSETS / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


ATOM = '''<g fill="none" stroke="currentColor" stroke-width="1.8">
<ellipse cx="19" cy="19" rx="17" ry="6.4"/>
<ellipse cx="19" cy="19" rx="17" ry="6.4" transform="rotate(60 19 19)"/>
<ellipse cx="19" cy="19" rx="17" ry="6.4" transform="rotate(120 19 19)"/>
</g><circle cx="19" cy="19" r="3.1" fill="currentColor"/>'''
SHIELD = '''<path d="M4 2h30l-3 30-12 4-12-4Z" fill="currentColor" opacity=".16"/>
<path d="M4 2h30l-3 30-12 4-12-4Z" fill="none" stroke="currentColor" stroke-width="1.5"/>'''
ICONS = {
    "react": ATOM,
    "html5": SHIELD + '''<path d="M11 10h17l-.5 4H16l.4 4h10.7L26 27l-7 2-7-2-.5-5h4l.2 2 3.3 1 3.3-1 .3-3H12Z" fill="currentColor"/>''',
    "css3": SHIELD + '''<path d="M11 10h17l-1.5 17-7.5 2-7-2-.5-5h4l.2 2 3.3 1 3.5-1 .3-4H14l-.4-4h10l.2-2H11Z" fill="currentColor"/>''',
    "javascript": '''<rect x="3" y="3" width="32" height="32" rx="4" fill="currentColor"/><text x="8" y="27" font-family="Arial,sans-serif" font-weight="700" font-size="19" fill="#132426">JS</text>''',
    "tailwind": '''<path d="M2 18q4-11 12-7c5 2 7 8 12 4q3-2 5-5-3 12-12 8c-5-2-6-7-11-5q-4 1-6 5Zm5 10q4-11 12-7c5 2 7 8 12 4q3-2 5-5-3 12-12 8c-5-2-6-7-11-5q-4 1-6 5Z" fill="currentColor"/>''',
    "react-native": ATOM,
    "python": '''<path d="M19 2c-9 0-9 3-9 9h11v3H7c-5 0-6 4-6 9s3 7 8 7v-6c0-5 3-7 8-7h10c3 0 4-3 4-7S29 2 19 2Z" fill="currentColor"/><path d="M19 36c9 0 9-3 9-9H17v-3h14c5 0 6-4 6-9 0-3-1-5-4-6v6c0 5-3 7-8 7H15c-3 0-4 3-4 7s2 7 8 7Z" fill="currentColor" opacity=".55"/><circle cx="16" cy="7" r="1.5" fill="#132426"/><circle cx="23" cy="31" r="1.5" fill="#132426"/>''',
    "sql": '''<g fill="none" stroke="currentColor" stroke-width="1.9"><ellipse cx="19" cy="8" rx="13" ry="5"/><path d="M6 8v22c0 7 26 7 26 0V8M6 19c0 7 26 7 26 0M6 29c0 7 26 7 26 0"/></g>''',
}

TECH = [
    ("react", "React", "#8fc5cf"),
    ("html5", "HTML5", "#e4a58d"),
    ("css3", "CSS3", "#9db7d3"),
    ("javascript", "JavaScript", "#e3c989"),
    ("tailwind", "Tailwind CSS", "#90c9c2"),
    ("react-native", "React Native", "#a9ced5"),
    ("python", "Python", "#d9bf87"),
    ("sql", "SQL", "#bbbea0"),
]


def tech_badge(slug, label, accent):
    body = f'''<path d="M10 1h188l9 9v44l-9 9H10l-9-9V10Z" fill="{INK}" stroke="{GOLD}" stroke-opacity=".4"/>
<path d="M8 20v24M199 20v24" stroke="{accent}" opacity=".7"/>
<g transform="translate(15 13)" color="{accent}">{ICONS[slug]}</g>
<text x="65" y="39" font-family="{SANS}" font-size="18" font-weight="600" fill="{IVORY}">{escape(label)}</text>'''
    return svg(208, 64, f"Tecnologia: {label}", body)


def creator_mark():
    return svg(120, 120, "Emblema do criador: uma raposa entre dois círculos dourados", f'''
<circle cx="60" cy="60" r="58" fill="{INK}"/>
<circle cx="60" cy="60" r="53" fill="none" stroke="{GOLD}"/>
<path d="M60 1l4 6-4 6-4-6ZM60 107l4 6-4 6-4-6Z" fill="{GOLD}"/>
<path d="M12 56h10M98 56h10M12 63h10M98 63h10" stroke="{GOLD}" stroke-opacity=".7"/>
<path d="M29 26l24 17h14l24-17-5 42q-3 22-26 29-23-7-26-29Z" fill="{IVORY}"/>
<path d="M36 37l15 14-13 6ZM84 37L69 51l13 6ZM60 44l5 12-5 8-5-8Z" fill="#af4e49"/>
<path d="M40 64q6 0 12 7M80 64q-6 0-12 7" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
<path d="M39 74l12 4-9 3ZM81 74l-12 4 9 3Z" fill="#af4e49"/>
<path d="M55 82h10l-5 5Z" fill="{INK}"/>
''')


def craft_seal():
    return svg(1000, 126, "Código com identidade. Ideias fora do óbvio.", f'''
<defs><linearGradient id="bg" x2="100%" y2="0"><stop stop-color="#14292a"/><stop offset="1" stop-color="#1d2b2b"/></linearGradient></defs>
<rect width="1000" height="126" rx="10" fill="url(#bg)"/>
<rect x="8" y="8" width="984" height="110" rx="6" fill="none" stroke="{GOLD}" stroke-opacity=".45"/>
<rect x="32" y="29" width="65" height="65" rx="3" fill="#a54943"/>
<g stroke="{IVORY}" fill="none" stroke-width="3"><path d="M46 47q19 5 38 0M49 55h32M54 55v24M76 55v24M52 65h26"/></g>
<text x="126" y="58" font-family="{SERIF}" font-size="29" fill="{IVORY}">Código com identidade. Ideias fora do óbvio.</text>
<text x="127" y="87" font-family="{SANS}" font-size="15" letter-spacing="1.5" fill="#c9bc9f">IMAGINAR · EXPERIMENTAR · CRIAR</text>
<path d="M895 34l25 29-25 29-25-29Z" fill="none" stroke="{GOLD}" opacity=".5"/>
<path d="M920 34l25 29-25 29-25-29Z" fill="none" stroke="{GOLD}" opacity=".5"/>
''')


def pine(x, y, scale=1, color="#193d39"):
    return f'<g transform="translate({x} {y}) scale({scale})" fill="{color}"><path d="M0 0-13 23h6l-13 18h12l-16 23h48L8 41h12L7 23h6Z"/><path d="M-2 53h4v20h-4Z"/></g>'


RPG = '''<circle cx="355" cy="42" r="27" fill="#e0c28a"/>
<path d="M0 133 99 35l66 63 58-53 107 88Z" fill="#456b65"/><path d="M57 77l42-42 29 28-14-3-12 9-10-9-17 14Z" fill="#c4d0ba"/>
<path d="M180 133 284 70l89 43 107-39v59Z" fill="#254b45"/>
<g fill="#122c2e" stroke="#b7bd92" stroke-width="1.4"><path d="M304 131V88h34V68h26v20h34v43Z"/><path d="M296 90h50l-25-14ZM330 70h42l-21-17ZM355 90h51l-25-14Z"/>
<path d="M313 97h7v10h-7ZM379 97h7v10h-7Z" fill="#e6c18b" stroke="none"/><path d="M344 130v-17q7-12 14 0v17"/></g>
<path d="M351 53V33m0 0 21 6-21 7" stroke="#cba870" fill="#a84d43"/>
<path d="M0 132q120-26 215-3t265-8v13H0Z" fill="#10292c"/>'''
LUME = '''<circle cx="346" cy="66" r="76" fill="#9a734b" opacity=".14"/>
<g fill="none" stroke="#d9be88"><circle cx="346" cy="66" r="48" opacity=".45"/><circle cx="346" cy="66" r="35" opacity=".65"/>
<path d="M346 5v122M286 66h120M303 23l86 86M389 23l-86 86" opacity=".35"/>
<ellipse cx="346" cy="66" rx="86" ry="24" transform="rotate(-25 346 66)" opacity=".5"/></g>
<path d="M346 30l8 28 28 8-28 8-8 28-8-28-28-8 28-8Z" fill="#f1d8a3"/>
<path d="M113 133 256 35l41 98Z" fill="#e8bd79" opacity=".12"/><path d="M0 133 201 94l68 39Z" fill="#e8bd79" opacity=".09"/>
<circle cx="292" cy="33" r="2" fill="#efca94"/><circle cx="421" cy="91" r="2" fill="#efca94"/>'''
JAPAN = '''<circle cx="367" cy="51" r="41" fill="#b75c50"/>
<path d="M70 134 210 32l135 102Z" fill="#486264"/><path d="M167 63l43-31 37 28-20-5-13 9-11-10-19 12Z" fill="#ded8c2"/>
<path d="M0 134q100-48 206-13t274-28v41Z" fill="#243d3e"/>
<g fill="#a64d43" stroke="#172f33" stroke-width="3"><path d="M310 59q58 15 115 0l-6 12q-49 10-103 0Z"/><path d="M322 80h92v8h-92Z"/><path d="M331 70h12l-3 64h-14ZM393 70h12l5 64h-14Z"/></g>
<path d="M0 25q79-8 132 34M35 23l35-15M72 36l30-10" fill="none" stroke="#7d5f4b" stroke-width="4"/>
<g fill="#d7a79b"><circle cx="32" cy="24" r="6"/><circle cx="69" cy="32" r="5"/><circle cx="99" cy="45" r="6"/><circle cx="106" cy="24" r="4"/><circle cx="130" cy="58" r="4"/></g>'''
ANGELICA = '''<path d="M265 7h157l-17 120H248Z" fill="#d8b49a" opacity=".09"/>
<rect x="281" y="30" width="132" height="78" rx="9" fill="#273c3d" stroke="#c9a99c" stroke-width="2"/>
<path d="M299 30l12-14h35l12 14" fill="#273c3d" stroke="#c9a99c" stroke-width="2"/>
<circle cx="350" cy="69" r="28" fill="#142d30" stroke="#c9a99c" stroke-width="2"/><circle cx="350" cy="69" r="18" fill="#7d625f"/><circle cx="350" cy="69" r="10" fill="#203639"/><circle cx="357" cy="62" r="4" fill="#e4c5b0" opacity=".8"/>
<rect x="294" y="43" width="13" height="6" rx="2" fill="#e4c5b0"/>
<path d="M0 121h480M0 130h480" stroke="#c9a99c" opacity=".15"/>
<g stroke="#b89686" opacity=".3"><path d="M40 121v9M70 121v9M100 121v9M130 121v9M160 121v9M190 121v9M220 121v9M250 121v9M280 121v9M310 121v9M340 121v9M370 121v9M400 121v9M430 121v9"/></g>'''
FRIEREN = '''<circle cx="354" cy="54" r="34" fill="#9993b5" opacity=".23"/>
<path d="M0 133 105 59l92 74M128 133 223 66l108 67M283 133l96-71 101 54v17" fill="#384c56"/>
<path d="M353 26l6 22 21 6-21 7-6 22-7-22-21-7 21-6Z" fill="#e6dcc5"/>
<path d="M323 17l-48 103" stroke="#b3aaa2" stroke-width="3"/>
<path d="M312 17l12-5 5 11-11 5Z" fill="#b4a5c7" stroke="#d1c3a7"/>
<g fill="#d5cce5"><circle cx="412" cy="30" r="2"/><circle cx="263" cy="45" r="2"/><circle cx="393" cy="91" r="1.5"/><path d="M433 63v10m-5-5h10M234 23v10m-5-5h10" stroke="#d5cce5"/></g>
<path d="M0 130q90-25 190-3t290-6v13H0Z" fill="#152f33"/>'''
OLHAR = '''<circle cx="370" cy="50" r="38" fill="#e0bc86" opacity=".65"/>
<path d="M0 133 160 42l90 91M195 133l98-81 136 81Z" fill="#58685d"/>
<path d="M0 133q110-57 245-10t235-10v20Z" fill="#213e3a"/>
<g fill="none" stroke="#d3ccb0" stroke-width="1.5"><path d="M312 36h-15v15M414 36h15v15M312 103h-15V88M414 103h15V88"/>
<circle cx="363" cy="69" r="27"/><path d="M363 42l22 14-2 27-24 13-23-16 2-26Z" opacity=".7"/><path d="M349 48l14 21h25M386 84l-23-15-24 14M363 42v27l-3 26" opacity=".6"/></g>'''

PROJECTS = [
    ("rpg-on", "01", "RPG-ON", "Aventura, fantasia e mundos para explorar.", "RPG / JOGOS", "#adc6ad", RPG),
    ("lume-studio", "02", "Lume Studio", "Luz, composição e experiências digitais.", "DESIGN / ESTÚDIO", "#dec391", LUME),
    ("japan", "03", "Japan", "Uma viagem pela estética japonesa.", "CULTURA / WEB", "#e1ada0", JAPAN),
    ("angelica", "04", "Angélica", "Histórias contadas por imagens e movimento.", "FILMES / PORTFÓLIO", "#ddbeb0", ANGELICA),
    ("frieren", "05", "Frieren", "Magia, personagens e o universo dos animes.", "ANIME / WEB", "#c7bfdc", FRIEREN),
    ("olhar", "06", "Olhar Omega", "Fotografia para enxergar outras histórias.", "FOTOGRAFIA / ARTE", "#c6ccac", OLHAR),
]


def project_card(slug, n, name, description, label, accent, scene):
    trees = "".join(pine(x, y, s) for x, y, s in [(21,72,.8),(54,98,.47),(451,87,.68)]) if slug in {"rpg-on","frieren","olhar"} else ""
    body = f'''<defs>
<linearGradient id="sky" x2="0" y2="100%"><stop stop-color="#102329"/><stop offset="1" stop-color="#304b48"/></linearGradient>
<clipPath id="scene"><rect width="480" height="134" rx="10"/></clipPath>
</defs>
<rect width="480" height="260" rx="12" fill="{INK}"/>
<g clip-path="url(#scene)"><rect width="480" height="134" fill="url(#sky)"/>{scene}{trees}</g>
<path d="M14 134h452" stroke="{accent}" stroke-opacity=".5"/>
<rect x="20" y="17" width="33" height="29" rx="3" fill="#14282b" stroke="{accent}" stroke-opacity=".65"/>
<text x="36.5" y="36" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="{accent}">{n}</text>
<text x="65" y="36" font-family="{SANS}" font-size="10" letter-spacing="1.7" fill="{IVORY}">{escape(label)}</text>
<text x="22" y="172" font-family="{SERIF}" font-size="29" font-weight="bold" fill="{IVORY}">{escape(name)}</text>
<text x="22" y="199" font-family="{SANS}" font-size="14" fill="#c6c9ba">{escape(description)}</text>
<path d="M22 216h436" stroke="{GOLD}" stroke-opacity=".2"/>
<text x="22" y="241" font-family="{SANS}" font-size="11" letter-spacing="1.6" fill="{accent}">EXPLORAR ESTE MUNDO</text>
<path d="M433 239l13-13M433 226h13v13" fill="none" stroke="{accent}" stroke-width="1.5"/>
<rect x="5" y="5" width="470" height="250" rx="8" fill="none" stroke="{accent}" stroke-opacity=".35"/>
'''
    return svg(480, 260, f"{name}: {description}", body)


def main():
    write("creator-mark.svg", creator_mark())
    write("craft-seal.svg", craft_seal())
    for slug, label, accent in TECH:
        write(f"stack/{slug}.svg", tech_badge(slug, label, accent))
    for project in PROJECTS:
        write(f"projects/{project[0]}.svg", project_card(*project))
    print("Generated 16 SVG assets.")


if __name__ == "__main__":
    main()
