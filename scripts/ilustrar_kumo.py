"""Desenha Kumo, suas cenas e os selos do perfil."""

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
    """Desenho articulado do guia. As mãos mudam conforme o objeto da cena."""
    if pose == "camera":
        eyes = '''<path d="M-36-21q5-11 12-8 7 4 4 13-3 7-9 6-9-2-7-11Z"/>
            <path d="M11-18q7-11 16-3" stroke="#ffe2a5" stroke-width="4.5" fill="none" stroke-linecap="round"/>'''
        hands = '''<g class="camera">
          <path d="M-29 36h13l6-7H6l6 6h15v27h-56Z" fill="#425155" stroke="#20313a" stroke-width="3"/>
          <path d="M-25 39h13m24-1h10" stroke="#d2bc95" stroke-width="2.5"/>
          <circle cx="1" cy="48" r="12" fill="#cfa976" stroke="#213440" stroke-width="2.5"/>
          <circle cx="1" cy="48" r="8" fill="#243f4a"/><path d="M-3 48q1-4 6-4" stroke="#b8dbd0" fill="none" stroke-width="2"/>
          <path d="M-30 44q7-4 10 1l3 7-4 8q-9-1-12-8Zm58-2q-6-3-9 3l-3 9 6 5q8-3 9-10Z" fill="#f8e5c6" stroke="#24353e" stroke-width="2.5"/>
        </g>'''
    else:
        eyes = '''<path d="M-36-21q5-11 12-8 7 4 4 13-3 7-9 6-9-2-7-11Z"/>
            <path d="M9-23q5-10 12-8 7 3 5 13-2 8-9 8-9-1-8-13Z"/>
            <g fill="#fffae0"><ellipse cx="-29" cy="-24" rx="2.1" ry="3"/><ellipse cx="17" cy="-26" rx="2.1" ry="3"/></g>'''
        hands = '''<g class="arm">
          <path d="M-36 35q-5 4-10 6l-11-6-6 8 13 11q7 3 15-2l10-7" fill="#a2ac9c" stroke="#233640" stroke-width="3.1"/>
          <circle cx="-48" cy="48" r="3.6" fill="#dbb77d" stroke="#37414a" stroke-width="1.7"/>
          <g class="lamp" transform-origin="-60 37">
            <ellipse class="glow" cx="-62" cy="67" rx="40" ry="42" fill="url(#lamplight)" opacity=".68"/>
            <path d="M-71 55q1-15 10-17t8 17" fill="none" stroke="#27363b" stroke-width="2.4"/>
            <path d="M-74 55q-7 5-6 16t8 16q10 4 21-1 7-4 7-16t-8-16Z" fill="url(#silk)" stroke="#3e3432" stroke-width="2.6"/>
            <path d="M-78 61q16 5 30 0m-32 7q15 5 35 0m-34 7q15 5 34 0m-32 6q14 5 29 0" fill="none" stroke="#9b603d" stroke-width="1.25"/>
            <path d="M-69 60q-4 10 0 17" fill="none" stroke="#fff5bf" stroke-width="2.5" stroke-linecap="round"/>
            <path d="M-73 53h22v4h-22Zm3 32h17v4h-17Z" fill="#554135"/>
            <path d="M-62 89v5m0 0-3 6m3-6 3 6" stroke="#d88a56" stroke-width="1.6" stroke-linecap="round"/>
          </g>
          <path d="M-62 31q6-3 10 2l2 5-5 6-8-1-5-6q0-5 6-6Z" fill="#f5dfbc" stroke="#2b3a40" stroke-width="2.7"/>
          <path d="m-62 35 5 1m-7 2 5 2" fill="none" stroke="#a17b64" stroke-width="1.4" stroke-linecap="round"/>
        </g>
        <path d="M36 53q5-4 11-1l5 8-3 10-6 3-6-5-3-8Z" fill="#f7e8cf" stroke="#29383d" stroke-width="3"/>
        <path d="m42 61 2 6m2-7 2 5" stroke="#a78470" stroke-width="1.6"/>'''
    return f'''<defs>
      <linearGradient id="shell" x2=".85" y2="1"><stop stop-color="#fff4d9"/><stop offset=".47" stop-color="#fff1d4"/><stop offset="1" stop-color="#cdb497"/></linearGradient>
      <linearGradient id="glass" x2=".9" y2="1"><stop stop-color="#415a60"/><stop offset=".45" stop-color="#293e49"/><stop offset="1" stop-color="#172a35"/></linearGradient>
      <linearGradient id="coat" x2=".9" y2="1"><stop stop-color="#436778"/><stop offset=".55" stop-color="#315165"/><stop offset="1" stop-color="#203a50"/></linearGradient>
      <linearGradient id="silk" x2="1" y2=".18"><stop stop-color="#d47a4a"/><stop offset=".48" stop-color="#ffdfa0"/><stop offset="1" stop-color="#db8957"/></linearGradient>
      <radialGradient id="lamplight"><stop stop-color="#ffde8c" stop-opacity=".94"/><stop offset=".35" stop-color="#ffcb72" stop-opacity=".38"/><stop offset="1" stop-color="#ffc977" stop-opacity="0"/></radialGradient>
    </defs>
    <g class="float" stroke-linejoin="round" stroke-linecap="round">
      <g class="tail" stroke="#263641" stroke-width="3.3">
        <path d="M22 69q20 13 37 3 16-9 17-27l-7 7q6-14 4-33 10 5 18 19 5-13 4-20 20 24 14 45l-7-5q-4 25-27 36-25 13-54-1Z" fill="#ca7957"/>
        <path d="M73 19q10 5 18 19 5-13 4-20 20 24 14 45l-7-5-7 7-8-16-7 6-4-10-7 7q6-15 4-33Z" fill="url(#shell)"/>
        <path d="M43 81q11 4 18 16m-8-17q12 3 16 12m-1-18q12-1 18 7" fill="none" stroke="#875344" stroke-width="1.9"/>
      </g>
      <g stroke="#233640" stroke-width="3">
        <path d="M-26 72h16l1 19-17 3Zm35 0h15l5 20-16-2Z" fill="#607177"/>
        <path d="M-26 84q7-4 15-1l2 11q-12 7-29 4 0-9 12-14Zm38-2q7-3 15 2 9 5 11 13-14 5-28-3Z" fill="url(#shell)"/>
        <path d="M-37 98q13 2 27-4m21 1q13 5 26 2" fill="none" stroke="#a0795c" stroke-width="2.2"/>
      </g>
      <path d="M-20 18q6-5 17-4h12q17 0 25 13l18 24-15 10-7-8 1 19-9 11q-29 8-55-1l-5-11 4-16-11 5-11-13 19-19Z" fill="url(#coat)" stroke="#233640" stroke-width="3.6"/>
      <path d="m-16 19 17 16 20-17 5 6L6 44l-5 16-8-2 4-20-19-14Z" fill="#e3c9a1" stroke="#324552" stroke-width="1.7"/>
      <path d="m-40 47 7 9m69-8 11 8M-33 72q12 6 29 6m10 0q14-1 25-6" fill="none" stroke="#c4c1a2" stroke-width="2"/>
      <g fill="none" stroke="#97b6ae" stroke-width="1" opacity=".9">
        <path d="m-28 64 6-4 6 4-6 4Zm1 0h10m-5-3v6m28-2 6-4 6 4-6 4Zm1 0h10m-5-3v6"/>
      </g>
      <path d="M-33 55q26 8 62-2l1 7q-30 10-63 3Z" fill="#ae5948" stroke="#382e32" stroke-width="1.7"/>
      <path d="M20 20q-10 19-44 48" fill="none" stroke="#24323a" stroke-width="6"/>
      <path d="M20 20q-10 19-44 48" fill="none" stroke="#b48a60" stroke-width="3.5"/>
      <g transform="rotate(-8 -22 67)">
        <path d="M-33 61h23l-1 15q-10 5-23-1Z" fill="#a16950" stroke="#30383a" stroke-width="2.5"/>
        <path d="m-33 61 12 7 11-7" fill="#dfab75" stroke="#624939" stroke-width="1.5"/><circle cx="-21" cy="68" r="1.8" fill="#fce4a8"/>
        <path d="m-31 59 6-6 6 4 7-6-3 10Z" fill="#f4ddbe" stroke="#705f52" stroke-width="1"/>
      </g>
      <g class="scarf">
        <path d="M17 19q17 8 31 1t26-4q-11 4-17 14l8 4q-21 9-43-2Z" fill="#b94840" stroke="#493238" stroke-width="2.6"/>
        <path d="M28 26q15 4 29-3" fill="none" stroke="#ec9b70" stroke-width="1.7"/>
      </g>
      <path d="M-27 15q24 11 55 0l1 10q-23 11-52 3Z" fill="#d2624d" stroke="#3b3436" stroke-width="2.6"/>
      <path d="m-18 20 13 3" fill="none" stroke="#f4b082" stroke-width="1.9"/>
      <g class="neck">
        <path d="M6-55q1-18 14-27" fill="none" stroke="#35464a" stroke-width="3"/>
        <circle cx="22" cy="-84" r="4" fill="#f4c886" stroke="#34414a" stroke-width="2"/>
        <g class="ear">
          <path d="M-47-34q-13-23-11-46 23 8 38 27Z" fill="url(#shell)" stroke="#283842" stroke-width="3.8"/>
          <path d="M-51-69q14 8 23 18l-16 8Z" fill="#bd594e"/><path d="m-48-60 11 8" stroke="#eed1aa" stroke-width="1.7"/>
        </g>
        <path d="M18-52q17-20 37-28 3 24-10 47Z" fill="url(#shell)" stroke="#283842" stroke-width="3.8"/>
        <path d="m28-51 21-18-6 24Z" fill="#b55a4f"/><path d="m35-51 9-9" stroke="#f0d1a8" stroke-width="1.7"/>
        <path d="M-51-39q10-18 33-18 20-5 42 0 25 2 30 24 10 11 6 31-4 17-26 26-30 9-56-1-25-8-34-24-5-13 5-38Z"
          fill="url(#shell)" stroke="#263843" stroke-width="3.7"/>
        <path d="M-54-29q3-8 9-13m87-4q11 9 13 25M-36 14q9 6 24 8" fill="none" stroke="#c7ac8c" stroke-width="2"/>
        <path d="M-43-36q12-9 24-10l-6 6-18 7Zm51-10q16-1 30 7l-2 3-21-4Z" fill="#bd564a"/>
        <path d="M-49-29q8-9 24-9 14 0 25 3 12-6 30-5 19 2 22 15 5 17-7 25-9 7-25 10-16 3-28 0-29-2-39-13-8-10-2-26Z"
          fill="url(#glass)" stroke="#29383f" stroke-width="2.6"/>
        <path d="M-43-23q4-9 16-10m9-1 7 1m24-1 12-2" fill="none" stroke="#b6c8b9" stroke-width="1.7" opacity=".7"/>
        <g class="gaze"><g class="lids" fill="#ffdb93">{eyes}</g></g>
        <path d="M-6-2q5 6 13-1" fill="none" stroke="#f6c28a" stroke-width="2.4"/>
        <g fill="#bc5147"><path d="m-46 3 11 5-5 2-10-6Zm4 7 10 4-5 1-8-4Zm84-9L30 8l6 1 12-7Zm2 6-11 6 6-1 7-4Z"/></g>
        <path d="M-8-48q-5-1-4-5 1-3 5-3 3-6 8-4 4 1 4 4 5-1 7 2 2 4-4 5Z" fill="#c58b57" stroke="#8c604c" stroke-width="1.3"/>
        <g fill="#d2b081" stroke="#776d62" stroke-width="1.4"><circle cx="54" cy="-12" r="4.6"/><path d="m52-12 4-1"/></g>
      </g>
      {hands}
    </g>'''


CHARACTER_MOTION = '''
.float {animation:breathe 6s ease-in-out infinite}
.neck {transform-origin:0px 17px;animation:notice 12s ease-in-out infinite}
.ear {transform-origin:-38px -44px;animation:ear 12s ease-in-out infinite}
.gaze {animation:glance 12s ease-in-out infinite}
.lids {transform-origin:0px -20px;animation:blink 8s ease-in-out infinite}
.arm {transform-origin:-32px 35px;animation:raise 12s ease-in-out infinite}
.lamp {transform-origin:-60px 37px;animation:sway 6s ease-in-out infinite}
.glow {animation:answer 12s ease-in-out infinite}
.tail {transform-origin:24px 66px;animation:sweep 6s ease-in-out infinite}
.scarf {transform-origin:19px 23px;animation:cloth 4s ease-in-out infinite}
@keyframes breathe {50% {transform:translateY(-2.2px)}}
@keyframes notice {0%,20%,78%,100% {transform:rotate(0)} 36%,55% {transform:rotate(-6deg)}}
@keyframes ear {0%,21%,61%,100% {transform:rotate(0)} 31%,42% {transform:rotate(-9deg)}}
@keyframes glance {0%,18%,78%,100% {transform:translate(0,0)} 29%,54% {transform:translate(-4px,2px)}}
@keyframes blink {0%,37%,43%,78%,83%,100% {transform:scaleY(1)} 40%,81% {transform:scaleY(.14)}}
@keyframes raise {0%,32%,83%,100% {transform:rotate(0)} 48%,63% {transform:rotate(15deg)}}
@keyframes sway {0%,100% {transform:rotate(-5deg)} 50% {transform:rotate(6deg)}}
@keyframes answer {0%,30%,82%,100% {opacity:.56} 46%,65% {opacity:1}}
@keyframes sweep {0%,100% {transform:rotate(-3deg)} 50% {transform:rotate(6deg)}}
@keyframes cloth {0%,100% {transform:rotate(-2deg)} 50% {transform:rotate(5deg)}}
'''


def wave_scene(width, height, mobile, image_file="kanagawa.jpg"):
    bitmap = b64encode((ART / image_file).read_bytes()).decode("ascii")
    scale = .95 if mobile else 1.44
    cx = width * (.755 if mobile else .725)
    cy = height * .49
    foot = cy + 99 * scale
    return f'''<defs>
      <clipPath id="print"><rect width="{width}" height="{height}"/></clipPath>
      <linearGradient id="sea-ink" x1="0" x2="1" y1="0" y2=".86"><stop offset=".33" stop-color="#24445b" stop-opacity="0"/><stop offset="1" stop-color="#233f53" stop-opacity=".38"/></linearGradient>
    </defs>
    <g clip-path="url(#print)">
      <image width="{width}" height="{height}" preserveAspectRatio="xMidYMin slice" xlink:href="data:image/jpeg;base64,{bitmap}"/>
      <rect width="{width}" height="{height}" fill="url(#sea-ink)"/>
      <g transform="translate({cx:.1f} {foot:.1f}) scale({scale})">
        <path d="M-175 13q97-16 165-13 53 1 136-30l21-11-4 22Q100 27-1 45l-159 6Z" fill="#233e4a" stroke="#23333e" stroke-width="2.4"/>
        <path d="M-168 12q83-17 158-13 56 0 135-30l22-11-3 8Q64 7-10 8q-91-3-149 10Z" fill="#bd9269" stroke="#454a46" stroke-width="1.7"/>
        <path d="M-141 14q71-11 130-8 77-1 143-31M-75 23q104-5 156-25" fill="none" stroke="#b2a080" stroke-width="1.25" opacity=".8"/>
      </g>
      <g transform="translate({cx:.1f} {cy:.1f}) scale({scale})">
        {character("lantern")}
        <g transform="translate(-86 14)"><g class="firefly">
          <circle r="7" fill="#b35e3c" opacity=".38"/><circle r="4" fill="#ffdd89" stroke="#785638" stroke-width="1.2"/>
          <path d="m-5-3-3-4m12 3 2-3" fill="none" stroke="#fff4c2" stroke-width="1.4" stroke-linecap="round"/>
        </g></g>
      </g>
    </g>'''


def seal(x, y, scale=1):
    return f'''<g transform="translate({x} {y}) scale({scale}) rotate(-4 12 12)">
      <path d="m1 2 22-1 1 21-23 2Z" fill="#a43e39"/><path d="m4 5 16-1 1 15-17 2Z" fill="none" stroke="#f0d9af" stroke-width=".8"/>
      <path d="M6 15q-2-4 2-5 1-4 5-3 3 0 3 3 4-1 4 3-1 3-5 2Z" fill="none" stroke="#fae7bc" stroke-width="1.3"/>
    </g>'''


def cover(mobile):
    if mobile:
        width, height = 540, 342
        scene = f'<g transform="translate(9 9)">{wave_scene(522,207,True)}</g>'
        type_block = f'''<text x="19" y="240" font-family="{MONO}" font-size="15" letter-spacing="1" fill="#92433c">@stevaoTec</text>
        <text x="16" y="298" font-family="{SERIF}" font-weight="700" font-size="66" textLength="256" lengthAdjust="spacingAndGlyphs" fill="#223944">Estevão</text>
        <text x="284" y="298" font-family="{SERIF}" font-style="italic" font-size="68" textLength="165" lengthAdjust="spacingAndGlyphs" fill="#963f38">Silva.</text>
        {seal(478,252,1.65)}
        <path d="M19 310h501" stroke="#bca686"/>
        <text x="20" y="330" font-family="{SANS}" font-weight="700" font-size="16" fill="#374f5b">Chamar o Kumo</text>
        <path d="M147 325h22m-6-4 6 4-6 4" fill="none" stroke="#934139" stroke-width="1.7"/>'''
    else:
        width, height = 1120, 352
        scene = f'<g transform="translate(480 10)">{wave_scene(630,332,False)}</g>'
        type_block = f'''<path d="M20 17v318" fill="none" stroke="#b7a88c"/><path d="M0 61h22M0 170h22M0 281h22" stroke="#385563" stroke-width="2.6"/>
        <text x="44" y="48" font-family="{MONO}" font-size="18" letter-spacing="1.5" fill="#92433c">@stevaoTec</text>
        <path d="M44 62h83m8 0h13" fill="none" stroke="#a2493e" stroke-width="2"/>
        <text x="35" y="176" font-family="{SERIF}" font-weight="700" font-size="114" textLength="407" lengthAdjust="spacingAndGlyphs" fill="#223944">Estevão</text>
        <text x="41" y="270" font-family="{SERIF}" font-style="italic" font-size="114" textLength="269" lengthAdjust="spacingAndGlyphs" fill="#963f38">Silva.</text>
        {seal(363,224,1.65)}
        <path d="M43 292h395" fill="none" stroke="#bca686"/>
        <text x="44" y="323" font-family="{SANS}" font-size="20" font-weight="700" fill="#374f5b">Chamar o Kumo</text>
        <path d="M210 316h37m-7-5 7 5-7 5" fill="none" stroke="#934139" stroke-width="1.8"/>'''
    body = f'''<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="4" fill="#f3e9d4" stroke="#baaa90" stroke-width="2"/>
    {scene}{type_block}'''
    firefly_motion = '''
    .firefly {animation:approach 12s ease-in-out infinite}
    @keyframes approach {0%,100% {transform:translate(-10px,-12px);opacity:.7} 30% {transform:translate(17px,1px);opacity:1} 52% {transform:translate(21px,10px);opacity:.9} 77% {transform:translate(2px,-6px);opacity:.64}}
    '''
    filename = "kumo-kanagawa-mobile.svg" if mobile else "kumo-kanagawa.svg"
    save(filename, width, height, "Estevão Silva e o guia Kumo", "Kumo usa um casaco índigo e ergue a lanterna ao avistar um vaga-lume diante da Grande Onda de Kanagawa.", body, CHARACTER_MOTION + firefly_motion)


def social_button(network, subtitle, bg, ink, line, icon):
    outline = "M8 1h178l5 6v15q-7 5.5 0 11V49l-5 6H8l-7-7V8Z"
    body = f'''<defs><clipPath id="ticket"><path d="{outline}"/></clipPath></defs>
    <path d="{outline}" fill="{bg}" stroke="{line}" stroke-width="1.6"/>
    <g clip-path="url(#ticket)">
      <g stroke="{ink}" fill="none" opacity=".17" stroke-width="1.4">
        <path d="M150 17q16-30 32 0t32 0m-61 0q13-23 26 0t26 0m-49 0q10-17 20 0t20 0m-36 0q6-10 13 0t13 0"/>
        <path d="M154 58q16-30 32 0t32 0m-61 0q13-23 26 0t26 0m-49 0q10-17 20 0t20 0"/>
      </g>
      <path d="M4 6v44" stroke="{line}" stroke-width="4"/>
    </g>
    <circle cx="27" cy="28" r="18" fill="none" stroke="{line}"/>
    <g transform="translate(15 16)" fill="none" stroke="{ink}">{icon}</g>
    <text x="53" y="25" font-family="{SANS}" font-size="18.5" font-weight="700" fill="{ink}">{network}</text>
    <text x="53" y="43" font-family="{SANS}" font-size="14" fill="{ink}">{subtitle}</text>
    <path d="M150 5v46" stroke="{ink}" stroke-opacity=".45" stroke-dasharray="2 3"/>
    <circle cx="170" cy="28" r="10.5" fill="{bg}" stroke="{line}"/>
    <path class="arrow" d="m166 32 8-8m-6.7 0h6.7v6.7" fill="none" stroke="{ink}" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8"/>'''
    motion = ".arrow{animation:depart 9s ease-in-out infinite}@keyframes depart{0%,68%,90%,100%{transform:translate(0,0)}78%{transform:translate(1.8px,-1.8px)}}"
    save(f"bilhete-{network.lower()}.svg", 192, 56, f"{network} de Estevão Silva", subtitle, body, motion)


def buttons():
    linkedin = '''<rect width="24" height="24" rx="3.8" stroke-width="1.7"/>
      <circle cx="6.5" cy="6.6" r="1.5" fill="currentColor" color="#fff3df" stroke="none"/>
      <path d="M6.5 10v8m5-8v8m0-4.7q0-4 3.4-4 3.4 0 3.4 3.8V18" stroke-width="2.8" stroke-linecap="round"/>'''
    ig = '''<rect x=".8" y=".8" width="22.4" height="22.4" rx="6.1" stroke-width="2.2"/>
      <circle cx="12" cy="12" r="5.2" stroke-width="2.1"/>
      <circle cx="18.2" cy="5.9" r="1.45" fill="#702e30" stroke="none"/>'''
    social_button("LinkedIn", "Estevão Silva", "#294752", "#fff3df", "#bfaf8e", linkedin)
    social_button("Instagram", "@stevin_yo", "#f4e8d0", "#702e30", "#ae7861", ig)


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


def gallery_prints():
    # Cada estampa tem sua própria cena e um rodapé comum que permanece imóvel.
    frames = []
    for i, x in enumerate((21, 112, 203)):
        frames.append(f'''<g transform="translate({x} 23)">
          <rect width="86" height="68" fill="#dfcba7"/>
          <circle cx="{56-i*13}" cy="{21+i*2}" r="12" fill="#bb6852"/>
          <path d="M0 53q19-16 38-11t48-9v35H0Z" fill="#b0a38a"/>
          <path d="M0 61q23-8 39-4t47-8v19H0Z" fill="#6b7872"/>
          <path d="M0 65q23-2 44-5t42-3" fill="none" stroke="#e4c9a8" stroke-width="1.2"/>
          <path d="M{12+i*7} 68q6-22 8-38m-8 28q-3-12-8-16m13 2q5-10 10-15" fill="none" stroke="#444e4c" stroke-width="1.4"/>
        </g>''')
    film = '''<defs><pattern id="perf" width="13" height="6" patternUnits="userSpaceOnUse">
      <rect x="2" y="1" width="6.5" height="3.5" rx=".8" fill="#c6b99c"/></pattern></defs>
      <rect x="9" y="9" width="292" height="99" fill="#303733"/>
      <path d="M15 13h280v6H15Zm0 83h280v6H15Z" fill="url(#perf)"/>''' + ''.join(frames) + '''
      <path class="light-leak" d="M218 23h12v68h-12Z" fill="#fff0ba" opacity=".13"/>
      <path d="M6 15v10m0 64v11m299-85v10m0 64v11" stroke="#a85343" stroke-width="2"/>'''
    project_print("angelica-filme", "Angélica", "PORTFÓLIO DE FILMES", "#f0e4cd", "#323e3d", "#a35643", film,
                  "Uma tira de filme mostra o sol atravessando três quadros de uma mesma paisagem.",
                  ".light-leak{animation:projector 9s ease-in-out infinite}@keyframes projector{0%,38%,90%,100%{opacity:0;transform:translateX(-6px)}58%{opacity:.25}74%{opacity:0;transform:translateX(43px)}}")

    flowers = ""
    for x, y, angle, scale in ((18,94,-15,1),(35,98,12,.8),(62,105,-11,.7),(251,100,-7,.9),(280,99,7,1.08),(296,104,8,.75)):
        flowers += f'<use xlink:href="#bell" transform="translate({x} {y}) rotate({angle}) scale({scale})"/>'
    frieren = '''<defs>
        <clipPath id="land"><rect x="9" y="9" width="292" height="99"/></clipPath>
        <linearGradient id="dusk" x2="0" y2="1"><stop stop-color="#494b6c"/><stop offset="1" stop-color="#afa5ac"/></linearGradient>
        <g id="bell"><path d="M0 12q-4-15 3-31m-3 15q-11-5-9-11 7 3 8 8" fill="#435a53" stroke="#293e40" stroke-width="1.1"/>
          <path d="m1-13 1-6 4-1 4 5-4 .2-1 2Zm-5 7 .3-6 3-2 5 4-3.6 1.2-1 2.3Z" fill="#baaacf"/>
        </g></defs>
      <g clip-path="url(#land)">
        <rect x="8" y="8" width="295" height="101" fill="url(#dusk)"/>
        <circle cx="192" cy="40" r="18.5" fill="#f2dcb4"/>
        <path d="M0 86 43 63l16 5 43-32 19 11 22-12 37 31 22-12 18 8 23-22 38 26 38-5v50H0Z" fill="#838092"/>
        <path d="m76 57 26-21 19 11 21-12-18 18-9-2-9-6-9 5 8-10Z" fill="#c8bfc2"/>
        <path d="M0 86q34-15 60-8t54-3l44-20 24 9 16-4 30 10 47-11 36 7v43H0Z" fill="#5c7072"/>
        <path d="M0 100q41-19 78-12t68-1q34-15 66-9t47-1l46-4v38H0Z" fill="#41565b"/>
        <path d="M155 109q-6-5 8-9t25-10q4-3-3-4 13 1 10 6-3 4-18 9t-7 8Z" fill="#b8ab9b"/>
        <g class="swallows" fill="none" stroke="#31394b" stroke-linecap="round" stroke-width="1.7">
          <path d="M56 31q4-2 8 3 2-5 7-6m2 8q3-1 6 2 2-4 5-4"/>
        </g>''' + flowers + '</g>'
    project_print("frieren-travessia", "Frieren", "GALERIA DE ANIME", "#eae4e7", "#393d55", "#746680", frieren,
                  "A lua nasce sobre um vale de flores lilases. Duas andorinhas passam acima das montanhas.",
                  ".swallows{animation:soar 13s ease-in-out infinite}@keyframes soar{0%,100%{transform:translate(0,0)}55%{transform:translate(13px,-5px)}}")

    blades = ''.join(f'<use xlink:href="#blade" transform="rotate({60*i})"/>' for i in range(6))
    omega = '''<defs>
      <clipPath id="darkroom"><rect x="9" y="9" width="292" height="99"/></clipPath>
      <path id="blade" d="M0-43a43 43 0 0 1 37.24 21.5L15.6 9 0 18 10-5Z" fill="#945843" stroke="#f2bb82" stroke-width="1.05"/>
      <linearGradient id="redlight"><stop stop-color="#283a42"/><stop offset=".68" stop-color="#354046"/><stop offset="1" stop-color="#845044"/></linearGradient>
      </defs><g clip-path="url(#darkroom)">
        <rect x="9" y="9" width="292" height="99" fill="url(#redlight)"/>
        <g fill="none" stroke="#ac8d73" stroke-width="1">
          <path d="M23 45V22h25m213 0h25v20M23 75v19h25m211 0h27V75" opacity=".75"/>
          <path d="M34 58h59m135 0h45" stroke-dasharray="3 5"/>
          <path d="M46 53v10m19-8v6m180-9v11m17-8v6" opacity=".76"/>
        </g>
        <g transform="translate(158 58)">
          <circle r="51" fill="#283039" stroke="#a58b6d" stroke-width="1.5"/>
          <circle r="47" fill="#4b4845" stroke="#d7b28d" stroke-dasharray="1 3" stroke-width="2"/>
          <circle r="43" fill="#202f39"/>
          <g class="iris">''' + blades + '''</g>
          <circle r="9" fill="#254858"/><path class="gleam" d="M-5 0q1-5 6-5" stroke="#ebc59e" stroke-width="1.7" fill="none"/>
        </g>
        <path d="m154 13 4-5 4 5Z" fill="#efbd8e"/>
      </g>'''
    project_print("olhar-omega", "Olhar Omega", "FOTOGRAFIA", "#e6ddcd", "#293b43", "#9d5842", omega,
                  "Seis lâminas de cobre formam o diafragma de uma objetiva sob a luz da câmara escura.",
                  ".iris,.gleam{transform-origin:0px 0px;animation:aperture 10s ease-in-out infinite}@keyframes aperture{0%,25%,78%,100%{transform:rotate(0)}48%,55%{transform:rotate(13deg)}}")


def project_print(slug, title, category, paper, ink, accent, scene, description, motion):
    body = f'''<rect x="1" y="1" width="308" height="168" rx="4" fill="{paper}" stroke="{accent}" stroke-width="1.6"/>
      {scene}
      <text x="12" y="127" font-family="{MONO}" font-size="12" letter-spacing="1.3" fill="{ink}">{category}</text>
      <text x="10" y="158" font-family="{SERIF}" font-size="32" font-weight="bold" fill="{ink}">{title}</text>
      <circle cx="284" cy="144" r="12" fill="none" stroke="{accent}" stroke-width="1.3"/>
      <path d="m279 149 10-10m-8 0h8v8" fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'''
    save(f"{slug}.svg", 310, 170, title, description, body, motion)


if __name__ == "__main__":
    cover(mobile=False)
    cover(mobile=True)
    buttons()
    tool_stamps()
    photo_card()
    map_card()
    gallery_prints()
