"""Desenha o mesmo Kumo nas capas e nos dois bilhetes do perfil."""

from base64 import b64encode
from html import escape
from pathlib import Path


ART = Path(__file__).resolve().parents[1] / "assets" / "edicao"
PAPER = "#f5ecda"
INK = "#292528"
RED = "#ad3138"
SANS = "Arial,Liberation Sans,sans-serif"
SERIF = "Georgia,Bitstream Charter,DejaVu Serif,serif"
MONO = "Consolas,Liberation Mono,monospace"


def save(name, width, height, title, description, body, motion=""):
    style = ""
    if motion:
        style = f"<style>@media (prefers-reduced-motion: no-preference) {{{motion}}}</style>"
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
 width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title>
<desc id="desc">{escape(description)}</desc>
{style}
{body}
</svg>
'''
    (ART / name).write_text(svg, encoding="utf-8")


def character(pose):
    """Todas as articulações usam o mesmo sistema de coordenadas, com o visor em (0,-18)."""
    if pose == "camera":
        hands = '''<path d="M-33 39q-10 0-10 12t18 12l12-7m46-17q12 3 11 13t-21 11" fill="#c9ae91" stroke="#2c2929" stroke-width="4"/>
        <g class="camera">
          <path d="M-23 29h8l4-6H6l4 6h14v24h-47Z" fill="#3e4c4c" stroke="#252729" stroke-width="3" stroke-linejoin="round"/>
          <circle cx="1" cy="41" r="10" fill="#e4c9a1" stroke="#26272a" stroke-width="2.5"/>
          <circle cx="1" cy="41" r="6" fill="#344348"/><path d="M-2 40q0-3 4-3" fill="none" stroke="#bcd0bf" stroke-width="2"/>
          <path d="M-18 34h5m24-2h5" stroke="#f2d6ab" stroke-width="2.5"/>
          <path d="M-26 41q7-4 9 1l3 7-5 7q-7 0-10-6Zm49-2q-7-3-9 3l-2 7 5 5q9-2 10-8Z" fill="#f7ecda" stroke="#30272b" stroke-width="2.4"/>
        </g>'''
        eye_marks = '''<rect x="-28" y="-26" width="12" height="15" rx="5"/>
        <path d="M13-18q7-9 16-1" stroke="#ffe2a2" stroke-width="4.5" stroke-linecap="round" fill="none"/>'''
    else:
        hands = '''<g class="wave">
          <path d="M-33 39q-11 8-19 2l-12-12 6-8 14 9 6-7Z" fill="#be9f82" stroke="#30272b" stroke-width="3.3"/>
          <circle cx="-52" cy="36" r="4" fill="#f7d5a7" stroke="#30272b" stroke-width="2"/>
          <g class="palm" stroke="#30272b" stroke-width="2.7" stroke-linejoin="round">
            <path d="M-65 31q-10-1-12-10l-4-11q0-5 4-4l5 8-3-15q1-5 5-2l5 15 1-13q2-4 5-1v14l4-4q4-2 5 3l-6 13q-3 6-9 7Z" fill="#f9efd8"/>
            <path d="M-70 20q5-3 9 0" fill="none" stroke="#c38971" stroke-width="2"/>
          </g>
        </g>
        <path d="M33 37q11 0 14 10l1 16-10 2-7-12Z" fill="#c2a48a" stroke="#30272b" stroke-width="3"/>
        <path d="M39 57q6-4 10 0l2 7q-1 8-6 10l-5-1-3-4-1-7Z" fill="#f7ecd8" stroke="#30272b" stroke-width="3"/>
        <path d="M43 63v5m4-6v5" stroke="#8b675a" stroke-width="1.8" stroke-linecap="round"/>'''
        eye_marks = '''<rect x="-29" y="-26" width="12" height="15" rx="5"/>
        <rect x="15" y="-26" width="12" height="15" rx="5"/>'''
    return f'''<g class="float">
  <g class="tail" stroke="#352a2d" stroke-width="3.3" stroke-linejoin="round">
    <path d="M23 61q24 15 39 5 14-9 12-23l-5 5q5-15 1-29 19 4 29 25l-1 20-6-4q-8 25-34 31-21 4-39-8Z" fill="#d77b56"/>
    <path d="M74 43l-5 5q5-15 1-29 19 4 29 25l-1 20-6-4-6-10-5 6Z" fill="#f9e9c9"/>
    <path d="M54 73q9 3 13 11m-22-8 5 11" fill="none" stroke="#93564b" stroke-width="2.5"/>
  </g>
  <g fill="#373537" stroke="#30292d" stroke-width="3">
    <path d="M-23 72h13l-1 17-14 1Z"/><path d="M9 73h14l4 17-15-1Z"/>
    <path d="M-27 84q7-4 16 0l2 10q-11 5-25 2-1-7 7-12Z" fill="#eddfc3"/>
    <path d="M12 84q8-4 15 1 8 6 7 12-14 3-24-3Z" fill="#eddfc3"/>
  </g>
  <path d="M-31 29q3-10 18-13h26q15 3 19 13l5 30-11 17q-24 8-50 0l-12-17Z" fill="#eee2c8" stroke="#30292d" stroke-width="3.6"/>
  <path d="M-32 51q5 21 20 23m40-24-3 12-5 6" fill="none" stroke="#b89c80" stroke-width="3"/>
  <path d="M-18 49h36l-4 15h-28Z" fill="#555558" stroke="#30292d" stroke-width="2"/>
  <path d="M-10 55h12m4 0h3" stroke="#f4cc91" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M18 28q-13 16-39 34" fill="none" stroke="#705248" stroke-width="3.7"/>
  <g transform="rotate(-8 -20 64)">
    <rect x="-31" y="59" width="23" height="17" rx="3" fill="#ae6951" stroke="#392d30" stroke-width="2.4"/>
    <path d="m-30 60 10 7 11-6" fill="#e0a777" stroke="#643e35" stroke-width="1.6"/>
    <circle cx="-20" cy="66" r="1.6" fill="#f5d094"/>
  </g>
  <g class="scarf"><path d="M19 19q18 5 31-4-2 10-13 18l10 3q-14 7-29-1Z" fill="#ad3638" stroke="#3b292c" stroke-width="2.6"/></g>
  <path d="M-29 18q25 12 57-1l1 11q-27 13-57 1Z" fill="#cc5347" stroke="#35282c" stroke-width="2.8"/>
  <path d="M-24 24q13 6 23 5" fill="none" stroke="#f2a074" stroke-width="2"/>
  <g class="neck">
    <g class="antenna">
      <path d="M3-58q5-17 18-23" fill="none" stroke="#35292c" stroke-width="3.8"/>
      <circle cx="23" cy="-82" r="5.2" fill="#ffe0a3" stroke="#34282b" stroke-width="2.8"/>
      <circle class="radio" cx="23" cy="-82" r="9.5" fill="none" stroke="#ffdfae" stroke-width="1.7" opacity=".55"/>
    </g>
    <path d="M-47-34q-6-20-5-35 15 4 29 17 22-6 43 0 15-15 31-20 3 21-4 38 9 9 9 25-1 23-24 32-28 9-62 1-26-7-27-32 0-16 10-26Z"
      fill="#f9ecd4" stroke="#30272b" stroke-width="3.8" stroke-linejoin="round"/>
    <path d="M-46-60q9 5 17 13l-14 7ZM29-47q8-9 16-14l-2 21Z" fill="#cb5b50"/>
    <path d="M-39-38q10-8 22-9m51 8-10-4" fill="none" stroke="#ddc5a4" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M0-51l7 7-7 6-7-6Z" fill="#bf4641"/>
    <path d="M-40-33q19-6 39-4 21-3 40 3 9 6 9 18v5q-1 13-17 17-30 7-62 0-15-4-15-17v-6q0-10 6-16Z"
      fill="#2c2d32" stroke="#382c30" stroke-width="2.4"/>
    <path d="M-39-23q2-6 10-7l19-1" fill="none" stroke="#b6aaa0" stroke-opacity=".55" stroke-width="1.8" stroke-linecap="round"/>
    <g class="gaze"><g class="lids" fill="#ffe2a2">{eye_marks}</g></g>
    <path d="M-5-4q5 5 10-1" fill="none" stroke="#f8cd9d" stroke-width="2.6" stroke-linecap="round"/>
    <path d="M-44 3l10 5-6 1-8-4Zm88 0L34 8l6 1 8-4Z" fill="#c65b4f"/>
    <path d="M-31 17q11 4 21 4" stroke="#dcc3a4" fill="none" stroke-width="2.1" stroke-linecap="round"/>
  </g>
  {hands}
</g>'''


CHARACTER_MOTION = '''
.float { animation: hoverbody 5s ease-in-out infinite; }
.neck { transform-origin: 0px 20px; animation: follow 9s ease-in-out infinite; }
.tail { transform-origin: 24px 62px; animation: swish 5s ease-in-out infinite; }
.wave { transform-origin: -33px 35px; animation: greet 9s ease-in-out infinite; }
.scarf { transform-origin: 19px 23px; animation: cloth 3.5s ease-in-out infinite; }
.gaze { animation: glance 9s ease-in-out infinite; }
.lids { transform-origin: 0px -18px; animation: blink 7.8s ease-in-out infinite; }
.radio { transform-origin: 23px -82px; animation: listen 5s ease-out infinite; }
@keyframes hoverbody { 0%,100% {transform:translateY(0)} 50% {transform:translateY(-5px)} }
@keyframes follow { 0%,36%,85%,100% {transform:rotate(0)} 48%,70% {transform:rotate(-6deg)} }
@keyframes swish { 0%,100% {transform:rotate(-3deg)} 50% {transform:rotate(9deg)} }
@keyframes greet { 0%,10%,58%,100% {transform:rotate(0)} 18%,34% {transform:rotate(18deg)} 26%,43% {transform:rotate(-8deg)} }
@keyframes cloth { 0%,100% {transform:rotate(-2deg)} 50% {transform:rotate(7deg)} }
@keyframes glance { 0%,36%,88%,100% {transform:translate(0,0)} 47%,68% {transform:translate(-5px,-2px)} }
@keyframes blink { 0%,41%,46%,70%,74%,100% {transform:scaleY(1)} 43%,72% {transform:scaleY(.12)} }
@keyframes listen { 0%,18% {transform:scale(.75);opacity:.55} 66%,100% {transform:scale(1.72);opacity:0} }
'''


def crane():
    return '''<g class="crane" stroke="#542f31" stroke-width="1.65" stroke-linejoin="round">
    <path d="M-25-6-7-2 9-24l-1 17 21-5-11 8-5 11-7 2-7-4-13 3Z" fill="#f9e6c5"/>
    <path d="M-25-6-4 4l12-11-2 14-7-4-13 3Z" fill="#ce5b47"/>
    <path d="M-4 4 9-24 3-8Zm12-11 21-5-10 5" fill="none"/>
    </g>'''


def sun_and_robot(x, y, scale):
    return f'''<g transform="translate({x} {y}) scale({scale})">
    <defs>
      <clipPath id="sun"><circle r="113"/></clipPath>
      <pattern id="waves" width="42" height="20" patternUnits="userSpaceOnUse">
        <g fill="none" stroke="#f5c59d" stroke-width=".9">
        <path d="M-21 20a21 21 0 0 1 42 0m-36 0a15 15 0 0 1 30 0m-24 0a9 9 0 0 1 18 0M21 20a21 21 0 0 1 42 0m-36 0a15 15 0 0 1 30 0m-24 0a9 9 0 0 1 18 0"/>
        </g>
      </pattern>
    </defs>
    <circle r="120" fill="none" stroke="#9d6559" stroke-width=".9" stroke-dasharray="1.8 4.8"/>
    <circle r="113" fill="#b43e40"/>
    <g clip-path="url(#sun)">
      <path d="M-125 47Q-56 22-6 42q56 20 131-13v91h-250Z" fill="#98343b"/>
      <path d="M-125 54Q-56 29-6 49q56 21 131-13v89h-250Z" fill="url(#waves)" opacity=".48"/>
      <path d="M-119-45h44q9 0 12-5m114 0h62m-51-6h50" fill="none" stroke="#ffccab" stroke-width="1.3" opacity=".6"/>
    </g>
    <ellipse cx="2" cy="103" rx="39" ry="5.2" fill="#642f38" opacity=".67"/>
    {character("wave")}
    </g>'''


def cover(mobile):
    if mobile:
        width, height = 540, 292
        tag_x, split, bottom = 18, 310, 271
        first = '<text x="15" y="149" font-size="73" textLength="265" lengthAdjust="spacingAndGlyphs">ESTEVÃO</text>'
        last = '<text x="18" y="221" font-size="85" textLength="180" lengthAdjust="spacingAndGlyphs">Silva.</text>'
        stage = sun_and_robot(406, 141, .96)
        flight = '<g transform="translate(288 88) scale(.60)">'
        label_x, label_y = 409, 279
    else:
        width, height = 1120, 312
        tag_x, split, bottom = 40, 615, 283
        first = '<text x="34" y="164" font-size="139" textLength="550" lengthAdjust="spacingAndGlyphs">ESTEVÃO</text>'
        last = '<text x="40" y="267" font-size="131" textLength="339" lengthAdjust="spacingAndGlyphs">Silva.</text>'
        stage = sun_and_robot(860, 150, 1.15)
        flight = '<g transform="translate(667 122) scale(.94)">'
        label_x, label_y = 1019, 279
    handle_y = 45 if mobile else 42
    handle_size = 18 if mobile else 20
    rule_y = handle_y + 11
    body = f'''<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="7" fill="{PAPER}" stroke="#b6a58c" stroke-width="2"/>
    <path d="M{tag_x} {rule_y}H{int(split * .58)}M{tag_x} {bottom}H{split-15}" fill="none" stroke="#b5a595" stroke-width="1"/>
    <path d="M{tag_x} {rule_y}h38" stroke="{RED}" stroke-width="2.6"/>
    <text x="{tag_x}" y="{handle_y}" fill="{RED}" font-family="{MONO}" font-weight="700" font-size="{handle_size}" letter-spacing="1.4">@stevaoTec</text>
    <g font-family="{SANS}" font-weight="900" fill="{INK}">{first}</g>
    <g font-family="{SERIF}" font-style="italic" font-weight="700" fill="{INK}">{last}</g>
    {stage}
    {flight}
       <path d="M-48 14q-11 5-17 17t-17 11" stroke="#a34a43" stroke-width="1.5" stroke-dasharray="3 4" fill="none"/>
       {crane()}
    </g>
    <g transform="translate({label_x} {label_y})" fill="{RED}"><path d="M-25-6h17" stroke="{RED}" stroke-width="1.6"/>
      <text font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="1.7">KUMO</text>
    </g>'''
    flight_motion = '''
    .crane { animation: drift 9s ease-in-out infinite; }
    @keyframes drift { 0%,100% {transform:translate(0,0) rotate(-4deg)} 25% {transform:translate(11px,-7px) rotate(3deg)} 52% {transform:translate(23px,0) rotate(9deg)} 75% {transform:translate(10px,5px) rotate(-3deg)} }
    '''
    filename = "kumo-correio-mobile.svg" if mobile else "kumo-correio.svg"
    save(filename, width, height, "Estevão Silva e Kumo", "O robô de orelhas de raposa acena e acompanha o voo de uma dobradura.", body, CHARACTER_MOTION + flight_motion)


def social_button(network, subtitle, bg, ink, line, icon):
    outline = "M9 1H177L185 9V21Q177 27.5 185 34V46L177 54H9L1 46V9Z"
    body = f'''<path d="{outline}" fill="{bg}" stroke="{line}" stroke-width="1.7"/>
    <g transform="translate(14 15)" fill="none" stroke="{ink}">{icon}</g>
    <text x="49" y="25" font-family="{SANS}" font-size="18.5" font-weight="700" fill="{ink}">{network}</text>
    <text x="49" y="42" font-family="{SANS}" font-size="14" fill="{ink}">{subtitle}</text>
    <path d="M151 5v45" stroke="{ink}" stroke-opacity=".55" stroke-dasharray="2 3"/>
    <path d="m161 32 10-10m-8 0h8v8" fill="none" stroke="{ink}" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8"/>'''
    save(f"{network.lower()}.svg", 186, 55, f"{network} de Estevão Silva", subtitle, body)


def buttons():
    linkedin = '''<rect width="24" height="24" rx="3.8" stroke-width="1.7"/>
      <circle cx="6.5" cy="6.6" r="1.5" fill="currentColor" color="#fff3df" stroke="none"/>
      <path d="M6.5 10v8m5-8v8m0-4.7q0-4 3.4-4 3.4 0 3.4 3.8V18" stroke-width="2.8" stroke-linecap="round"/>'''
    ig = '''<rect x=".8" y=".8" width="22.4" height="22.4" rx="6.1" stroke-width="2.2"/>
      <circle cx="12" cy="12" r="5.2" stroke-width="2.1"/>
      <circle cx="18.2" cy="5.9" r="1.45" fill="#702e30" stroke="none"/>'''
    social_button("LinkedIn", "Estevão Silva", "#95323a", "#fff3df", "#c98d81", linkedin)
    social_button("Instagram", "@stevin_yo", "#f4e8d0", "#702e30", "#b99f84", ig)


def tool_stamps():
    """Pequenos pictogramas editoriais; o nome acessível fica em texto no README."""
    stamps = [
        ("gemini", "Gemini", "#f0e7f2", "#62466a", '''
         <path d="M15 4q1 8 9 11-8 2-9 11-2-9-10-11 8-3 10-11Z" fill="currentColor"/>
         <path class="glint" d="M25 4q0 3 4 4-4 1-4 4-1-3-4-4 3-1 4-4Z" fill="currentColor"/>'''),
        ("chatgpt", "ChatGPT", "#dcece1", "#215348", '''
         <path d="M9 8h13q3 0 3 3v7q0 3-3 3h-7l-5 4v-4H9q-3 0-3-3v-7q0-3 3-3Z"/>
         <path d="M11 13h10m-10 4h6m4 8 4 2v-5" opacity=".85"/>'''),
        ("claude", "Claude", "#f5e3d4", "#8e422d", '''
         <g stroke-width="2.4"><path d="M16 5v7m5-6-3 6m7-3-6 5m8-1-7 3m7 4-7-2m3 8-5-6m0 8-2-7m-5 5 3-7m-8 4 7-6m-8 1 7-2m-6-6 7 4m-3-9 4 7"/></g>'''),
        ("antigravity", "Antigravity IDE", "#e0e7f2", "#35496f", '''
         <path d="M5 20q4 0 6-6l2-5q1-4 4-4t5 5l2 5q1 3 4 4" stroke-width="2.8"/>
         <path d="M10 24q6-3 13 0m-10 3h7" stroke-width="1.6" opacity=".8"/>'''),
        ("codex", "Codex IDE", "#374047", "#faebcf", '''
         <rect x="4.5" y="6" width="23" height="20" rx="3" stroke-width="1.2" opacity=".75"/>
         <path d="m9 12 5 4-5 4" stroke-width="2.2"/><path class="caret" d="M17 20h6" stroke-width="2.2"/>'''),
        ("vscode", "VS Code", "#dbe8ed", "#25566c", '''
         <path d="m5 10 3-2 6 5 9-7 4 2v16l-4 2-9-7-6 5-3-2 6-6Z" fill="currentColor" stroke="none"/>
         <path d="m17 16 5-4v8Z" fill="#dbe8ed" stroke="none"/>'''),
    ]
    effects = {
        "gemini": ".glint { animation: brilho 6s ease-in-out infinite; } @keyframes brilho { 0%,38%,100% {opacity:1} 65% {opacity:.4} }",
        "codex": ".caret { animation: cursor 3.4s ease-in-out infinite; } @keyframes cursor { 0%,32%,100% {opacity:1} 60%,76% {opacity:.3} }",
    }
    for slug, label, background, ink, symbol in stamps:
        body = f'''<path d="M5 1h21l5 5v21l-4 4H5l-4-4V5Z" fill="{background}" stroke="{ink}" stroke-width="1.2"/>
        <g color="{ink}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{symbol}</g>'''
        save(f"selo-{slug}.svg", 32, 32, label, f"Selo ilustrado de {label}.", body, effects.get(slug, ""))


def photo_card():
    photo = b64encode((ART / "shinjuku.jpg").read_bytes()).decode("ascii")
    body = f'''<defs><clipPath id="negative"><rect x="269" y="22" width="402" height="196" rx="2"/></clipPath></defs>
    <rect x="1" y="1" width="684" height="246" rx="7" fill="#26383a" stroke="#69746d" stroke-width="2"/>
    <g fill="none" stroke="#c2b794">
      <path d="M16 39h212m-212 144h212" opacity=".45"/>
      <path d="M239 13v221" stroke-dasharray="3 5" opacity=".5"/>
    </g>
    <text x="18" y="28" font-family="{MONO}" font-size="14" letter-spacing="1.4" fill="#fae2b7">CÂMERA DO KUMO</text>
    <circle cx="126" cy="106" r="55" fill="#40504b"/>
    <g fill="none" stroke="#b1b598" stroke-width="1" opacity=".55">
       <path d="M60 74h11m-17 7h13m116 68h12m-7-7h13"/>
       <circle cx="126" cy="106" r="60" stroke-dasharray="2 5"/>
    </g>
    <g transform="translate(119 108) scale(.67)">{character("camera")}</g>
    <text x="15" y="215" font-family="{SERIF}" font-weight="700" font-size="39" fill="{PAPER}">Shinjuku</text>
    <text x="19" y="234" font-family="{MONO}" font-size="13" letter-spacing="1.6" fill="#e0d0af">TÓQUIO À NOITE</text>
    <path d="M259 13h421v223H259Z" fill="#efe1c6"/>
    <g clip-path="url(#negative)">
      <image x="269" y="22" width="402" height="196" preserveAspectRatio="xMidYMid slice"
        xlink:href="data:image/jpeg;base64,{photo}"/>
      <rect class="develop" x="269" y="22" width="402" height="196" fill="#4e3c36" opacity="0"/>
      <g class="finder" stroke="#fff0cc" stroke-width="2" fill="none" opacity=".88">
        <path d="M302 67V46h23m291 0h22v21m0 104v21h-22m-291 0h-23v-21"/>
      </g>
    </g>
    <path d="M269 226h43m4 0h7" stroke="#a3483f" stroke-width="2"/>
    <circle cx="658" cy="227" r="3" fill="#a3483f"/>'''
    motion = CHARACTER_MOTION + '''
    .camera {transform-origin:0px 45px;animation:shutter 8s ease-in-out infinite}
    .finder {transform-origin:470px 120px;animation:focus 8s ease-in-out infinite}
    .develop {animation:expose 8s ease-in-out infinite}
    @keyframes shutter {0%,14%,38%,100% {transform:translateY(0)} 20%,30% {transform:translateY(-5px) rotate(-3deg)} }
    @keyframes focus {0%,12%,42%,100% {transform:scale(1)} 22%,32% {transform:scale(.9)} }
    @keyframes expose {0%,26%,45%,100% {opacity:0} 32% {opacity:.22} }
    '''
    save("postal-toquio.svg", 686, 248, "Shinjuku, Tóquio", "Kumo segura uma câmera ao lado da fotografia noturna de Kabukichō, de Basile Morin.", body, motion)


ROUTE = [(0, 0), (21, -13), (51, -12), (78, -35), (103, -37), (134, -59), (164, -55), (193, -75), (220, -73)]


def map_card():
    route = "M" + " ".join(f"{x} {y}" for x, y in ROUTE)
    firs = "".join(f'<use xlink:href="#fir" x="{x}" y="{y}"/>' for x, y in
                   [(261,73),(276,80),(284,61),(300,75),(481,173),(498,181),(518,169),(564,157),(577,166)])
    body = f'''<defs>
    <clipPath id="map"><rect x="225" y="12" width="447" height="224"/></clipPath>
    <pattern id="grid" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M26 0H0v26" fill="none" stroke="#e6ddbd" stroke-width=".8" opacity=".35"/></pattern>
    <path id="fir" d="m0-7-4 7h2l-4 5H0v3-3h6l-4-5h2Z" fill="#5f7c70"/>
    </defs>
    <rect x="1" y="1" width="684" height="246" rx="7" fill="#f1e4c9" stroke="#b9a58c" stroke-width="2"/>
    <path d="M18 40h189m-189 151h189M215 14v220" fill="none" stroke="#ae9680"/>
    <text x="18" y="29" fill="#85343b" font-family="{MONO}" font-size="14" letter-spacing="1.3">MAPA DO KUMO</text>
    <text x="16" y="98" font-family="{SERIF}" font-weight="700" font-size="40" fill="{INK}">Farol de</text>
    <text x="15" y="148" font-family="{SERIF}" font-style="italic" font-weight="700" font-size="47" fill="{INK}">Lumina</text>
    <text x="18" y="219" font-family="{MONO}" font-size="15" letter-spacing="1.5" fill="#85343b">RPG-ON</text>
    <g clip-path="url(#map)">
       <rect x="225" y="12" width="447" height="224" fill="#527c7e"/>
       <rect x="225" y="12" width="447" height="224" fill="url(#grid)"/>
       <path d="M239 57q25-20 51-14t54-10q24-16 65-3t60 5q21-3 46 6t66-4q28-7 46 3M245 65q20-12 49-10t53-9q35-17 62-4" fill="none" stroke="#d7d4b8" opacity=".57"/>
       <path d="M206 48q50 18 75 6 43-18 73 6 21 19 59 5 43-14 64 4 28 17 61-1 21-13 42-8l10 11-13 10 2 16-18 6-12 12q8 17 7 32 2 17 26 25t15 35q-5 12 10 43H206Z" fill="#d5d5b6" stroke="#e7e2c1" stroke-width="6" stroke-linejoin="round"/>
       <g fill="none" stroke="#829381" stroke-width="1.3">
        <path d="M223 96q38-8 59-1 34 10 56-4t43-11q33 5 58 0t48 5q19 10 43-1m-311 24q41-12 65-2t55-6q19-13 42-11t41 1M224 213q36-24 70-22 42 3 75-18 18-12 45-11t40-10q25-15 61-6m-280 80q33-24 64-22t66-14q25-18 52-16t46-11q19-11 43-9"/>
        <path d="M327 66q12-7 21 1t23 6m107 137q24 10 45-7t43-10"/>
       </g>
       {firs}
       <g transform="translate(311 166)">
         <path d="{route}" stroke="#f0e4c4" stroke-width="8" stroke-linejoin="round" fill="none"/>
         <path d="{route}" stroke="#943a39" stroke-width="2.5" stroke-linejoin="round" stroke-dasharray="4 4" fill="none"/>
         <circle r="5" fill="#f2dcaa" stroke="#833135" stroke-width="2"/>
         <g class="courier"><path d="M-8-9l5 3q3-1 6 0l5-3-1 10q-2 4-7 6-6-2-7-6Z" fill="#f8ddb0" stroke="#693338" stroke-width="1.9"/>
         <path d="m-4-2 2 1m4 0 2-1" stroke="#693338" stroke-width="1.5" stroke-linecap="round"/></g>
       </g>
       <g transform="translate(550 88)">
         <path d="M-8 14-5-14h9l4 28Z" fill="#f7e4bd" stroke="#4c4543" stroke-width="2"/>
         <path d="M-6 3h12v4H-6Z" fill="#ad5047"/>
         <path d="M-7-15v-9H6v9Z" fill="#ffe19a" stroke="#4c4543" stroke-width="2"/>
         <path d="M-10-24 0-32l10 8ZM-11 14h22v4h-22Z" fill="#554549"/>
         <g class="lamp" stroke="#fff0ba" stroke-linecap="round" stroke-width="2.1"><path d="m-16-20-7-2m38 1 9-3m-9 10 7 2"/></g>
       </g>
       <g transform="translate(636 44)" stroke="#e8dfc3" fill="none"><circle r="12"/><path d="M0-9 4 5 0 2-4 5Z" fill="#eee0bd"/></g>
       <text x="636" y="26" text-anchor="middle" font-family="{MONO}" font-size="10" fill="#fff2d2">N</text>
    </g>'''
    stops = []
    for index, (x, y) in enumerate(ROUTE):
        pct = round(12 + index * 8)
        stops.append(f"{pct}% {{transform:translate({x}px,{y}px)}}")
    motion = '''
    .courier {animation:walk 11s ease-in-out infinite}
    .lamp {animation:shine 5s ease-in-out infinite}
    @keyframes shine {0%,100% {opacity:.45} 50% {opacity:1}}
    @keyframes walk {0%,12% {transform:translate(0,0);opacity:1}''' + "".join(stops) + '''
    84% {transform:translate(220px,-73px);opacity:1}
    90% {transform:translate(220px,-73px);opacity:0}
    91% {transform:translate(0,0);opacity:0} 100% {transform:translate(0,0);opacity:1} }
    '''
    save("mapa-do-farol.svg", 686, 248, "O caminho do farol de Lumina", "Num croqui do litoral, o marcador de raposa acompanha uma trilha pontilhada até o farol.", body, motion)


if __name__ == "__main__":
    cover(mobile=False)
    cover(mobile=True)
    buttons()
    tool_stamps()
    photo_card()
    map_card()
