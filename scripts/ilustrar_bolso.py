"""Compõe as versões estreitas das ilustrações usando a arte do próprio perfil."""

from base64 import b64encode
from xml.etree import ElementTree as ET

from ilustrar_kumo import ART, CHARACTER_MOTION, MONO, SANS, SERIF, character, save, seal, wave_scene


SVG = "http://www.w3.org/2000/svg"
XLINK = "http://www.w3.org/1999/xlink"
NS = {"s": SVG}
ET.register_namespace("", SVG)
ET.register_namespace("xlink", XLINK)


def layer(root, selector):
    element = root.find(selector, NS)
    if element is None:
        raise ValueError(f"Camada ausente na arte original: {selector}")
    return ET.tostring(element, encoding="unicode")


def cover():
    scene = wave_scene(480, 211, True, "kanagawa-bolso.jpg")
    body = f'''<rect x="1" y="1" width="358" height="260" rx="5" fill="#f3e9d4" stroke="#baa78a" stroke-width="2"/>
      <g transform="translate(7 7) scale(.72)">{scene}</g>
      <text x="12" y="179" font-family="{MONO}" font-size="16" fill="#843e37">@stevaoTec</text>
      <text x="10" y="221" font-family="{SERIF}" font-size="46" font-weight="700" textLength="177" lengthAdjust="spacingAndGlyphs" fill="#233d49">Estevão</text>
      <text x="194" y="221" font-family="{SERIF}" font-size="47" font-style="italic" textLength="104" lengthAdjust="spacingAndGlyphs" fill="#913e36">Silva.</text>
      {seal(315,189,1.25)}
      <path d="M12 230h336" stroke="#b49a7b"/>
      <text x="13" y="251" font-family="{SANS}" font-size="18" font-weight="700" fill="#2b4a55">Chamar o Kumo</text>
      <path d="M157 245h30m-8-5 8 5-8 5" fill="none" stroke="#934139" stroke-width="2"/>'''
    fly = ".firefly{animation:visit 12s ease-in-out infinite}@keyframes visit{0%,100%{transform:translate(-7px,-9px)}35%{transform:translate(15px,2px)}55%{transform:translate(18px,9px)}}"
    save("capa-de-bolso.svg", 360, 262, "Estevão Silva e Kumo em Kanagawa",
         "Kumo observa um vaga-lume com a lanterna na mão. O nome de Estevão fica abaixo da gravura.", body, CHARACTER_MOTION + fly)


def caption(title, category, dark=False):
    ink, accent = ("#f6e9ce", "#ebc197") if dark else ("#283e49", "#87483d")
    return f'''<text x="13" y="190" font-family="{MONO}" font-size="15" letter-spacing=".8" fill="{accent}">{category}</text>
      <text x="11" y="226" font-family="{SERIF}" font-size="33" font-weight="700" fill="{ink}">{title}</text>
      <circle cx="329" cy="209" r="13" fill="none" stroke="{accent}"/>
      <path d="m324 214 10-10m-8 0h8v8" fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'''


def lumina():
    original = ET.parse(ART / "lumina.svg").getroot()
    scene = original.find('s:g[@clip-path="url(#print)"]', NS)
    boat = scene.find('s:g[@class="boat"]', NS)
    # A janela estreita enquadra o farol, por isso trazemos o mesmo barco para perto dele.
    scene.remove(boat)
    inset = ET.SubElement(scene, f"{{{SVG}}}g", {"transform": "translate(390 -6)"})
    inset.append(boat)
    # A lua e as montanhas mantêm a mesma ordem de pintura da paisagem larga.
    full_moon = next(el for el in scene if el.get("fill") == "#c95c4c")
    full_moon.set("transform", "translate(296 22) scale(.83)")
    full_moon_band = next(el for el in scene if el.get("stroke") == "#f9ad80")
    full_moon_band.set("transform", "translate(296 22) scale(.83)")
    body = f'''{layer(original, "s:defs")}{layer(original, "s:style")}
      <rect x="1" y="1" width="358" height="238" rx="5" fill="#26343e" stroke="#a98c78" stroke-width="2"/>
      <defs><clipPath id="janela"><rect x="8" y="8" width="344" height="160"/></clipPath></defs>
      <g clip-path="url(#janela)"><svg x="8" y="8" width="344" height="160" viewBox="635 35 471 219" overflow="hidden" preserveAspectRatio="xMidYMid slice">{ET.tostring(scene, encoding="unicode")}</svg></g>
      {caption("Lumina", "RPG-ON", dark=True)}'''
    save("lumina-de-bolso.svg", 360, 240, "RPG-ON, o farol de Lumina",
         "Uma embarcação atravessa um braço do vale sob a luz do farol. O título fica abaixo da paisagem.", body)


def map_card():
    original = ET.parse(ART / "mapa-do-farol.svg").getroot()
    scene = layer(original, 's:g[@clip-path="url(#map)"]')
    body = f'''{layer(original, "s:defs")}{layer(original, "s:style")}
      <rect x="1" y="1" width="358" height="238" rx="5" fill="#f1e5cd" stroke="#b9a58c" stroke-width="2"/>
      <svg x="8" y="8" width="344" height="160" viewBox="225 20 447 208" preserveAspectRatio="xMidYMid meet">{scene}</svg>
      {caption("Farol de Lumina", "MAPA DO KUMO")}'''
    save("trilha-de-bolso.svg", 360, 240, "A trilha do farol",
         "Kumo segue a trilha pontilhada entre as árvores e o farol de Lumina.", body)


def photo_card():
    photo = b64encode((ART / "shinjuku.jpg").read_bytes()).decode("ascii")
    body = f'''<rect x="1" y="1" width="358" height="239" rx="5" fill="#2a3d3f" stroke="#a69b81" stroke-width="2"/>
      <rect x="7" y="7" width="346" height="153" fill="#eee2c8"/>
      <image x="11" y="11" width="338" height="145" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{photo}"/>
      <g class="finder" fill="none" stroke="#fff2d7" stroke-width="1.8">
        <path d="M26 40V24h16m276 0h16v16m0 85v17h-16m-276 0H26v-17"/>
      </g>
      <circle cx="52" cy="198" r="33" fill="#415350"/>
      <g transform="translate(48 199) scale(.36)">{character("camera")}</g>
      <text x="97" y="188" font-family="{MONO}" font-size="15" letter-spacing=".8" fill="#ebc398">TÓQUIO À NOITE</text>
      <text x="94" y="224" font-family="{SERIF}" font-size="36" font-weight="700" fill="#f7ead0">Shinjuku</text>
      <path d="m322 215 12-12m-10 0h10v10" fill="none" stroke="#eac49b" stroke-width="2"/>'''
    motion = CHARACTER_MOTION + ".finder{transform-origin:180px 83px;animation:focus 8s ease-in-out infinite}@keyframes focus{0%,12%,45%,100%{transform:scale(1)}23%,32%{transform:scale(.94)}}"
    save("postal-de-bolso.svg", 360, 241, "Shinjuku, postal de Kumo",
         "A fotografia noturna do portão de Kabukichō, de Basile Morin, ocupa toda a largura. Kumo segura a câmera abaixo.", body, motion)


def studio_cards():
    for slug, title, category in [("yugen", "Yūgen", "ATLAS DO JAPÃO"), ("lume", "Lume", "ESTÚDIO DIGITAL")]:
        root = ET.parse(ART / f"{slug}.svg").getroot()
        original = root.find(".//s:image", NS)
        image = original.attrib[f"{{{XLINK}}}href"]
        dark = slug == "lume"
        paper, ink, accent = ("#2b2b2f", "#f5ead5", "#e4bd98") if dark else ("#f2e7d1", "#263e48", "#914a3e")
        if dark:
            art = f'''<rect x="181" y="7" width="171" height="150" fill="#373539"/>
              <g transform="rotate(-20 266 83)" fill="none" stroke="#a99e91" stroke-width=".8" opacity=".58">
                <ellipse cx="266" cy="83" rx="78" ry="50"/><ellipse cx="266" cy="83" rx="67" ry="39"/>
              </g><image x="228" y="33" width="78" height="89" preserveAspectRatio="xMidYMid meet" xlink:href="{image}"/>'''
        else:
            art = f'''<image x="181" y="7" width="171" height="150" preserveAspectRatio="xMidYMid slice" xlink:href="{image}"/>'''
        body = f'''<rect x="1" y="1" width="358" height="162" rx="5" fill="{paper}" stroke="{accent}" stroke-width="1.4"/>
          {art}<path d="M12 41h155m-155 70h155" fill="none" stroke="{accent}" opacity=".58"/>
          <text x="13" y="29" font-family="{MONO}" font-size="15" fill="{accent}">{category}</text>
          <text x="10" y="96" font-family="{SERIF}" font-size="45" font-weight="700" fill="{ink}">{title}</text>
          <text x="13" y="141" font-family="{SANS}" font-size="18" fill="{ink}">Visitar</text>
          <path d="m77 137 10-10m-8 0h8v8" stroke="{accent}" fill="none" stroke-width="2"/>'''
        save(f"{slug}-de-bolso.svg", 360, 164, title, "Emblema original de Lume Studio." if dark else "Vista do pagode de Yasaka, fotografado por Josep M. Gracia.", body)


def route_stamp(slug, title, drawing):
    body = f'''<circle cx="16" cy="22" r="13.5" fill="#efe4cf" stroke="#ac8b72"/>
      <g transform="translate(4 10)" fill="none" stroke="#384e54" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">{drawing}</g>'''
    save(f"rota-{slug}.svg", 32, 44, title, title, body)


def contact_tickets():
    for slug, label, handle, paper, ink, edge in [
        ("linkedin", "LinkedIn", "Estevão Silva", "#294752", "#fff3df", "#c5b48c"),
        ("instagram", "Instagram", "@stevin_yo", "#f4e8d0", "#702e30", "#b27d66"),
    ]:
        root = ET.parse(ART / f"bilhete-{slug}.svg").getroot()
        logo = root.find('s:g[@transform="translate(15 16)"]', NS)
        icon = "".join(ET.tostring(el, encoding="unicode") for el in logo)
        for wide in (True, False):
            w, h = (264, 65) if wide else (140, 48)
            tx, ty = (51, 29) if wide else (36, 21)
            ico_x, ico_y, scale = (15, 20, 1) if wide else (8, 12, .82)
            arrow = f'''<path d="M{w-44} 5v{h-10}" stroke="{edge}" stroke-dasharray="2 3"/>
              <circle cx="{w-24}" cy="{h/2}" r="11.5" fill="none" stroke="{edge}"/>
              <path d="m{w-28} {h/2+4} 8-8m-7 0h7v7" fill="none" stroke="{ink}" stroke-linecap="round" stroke-width="1.8"/>''' if wide else ""
            body = f'''<path d="M7 1h{w-14}l6 6v{h/2-12}q-6 5 0 10V{h-7}l-6 6H7l-6-6V7Z" fill="{paper}" stroke="{edge}" stroke-width="1.6"/>
              <path d="M4 8v{h-16}" stroke="{edge}" stroke-width="2.3"/>
              <g transform="translate({ico_x} {ico_y}) scale({scale})" fill="none" stroke="{ink}">{icon}</g>
              <text x="{tx}" y="{ty}" font-family="{SANS}" font-size="{20 if wide else 17}" font-weight="700" fill="{ink}">{label}</text>
              <text x="{tx}" y="{ty+18}" font-family="{SANS}" font-size="{15 if wide else 13}" fill="{ink}">{handle}</text>
              {arrow}'''
            size = "inteiro" if wide else "curto"
            save(f"contato-{slug}-{size}.svg", w, h, label, handle, body)


def atlas():
    stations = [
        (40, 48, "RPG-ON", "Farol de Lumina", "#af6952"),
        (198, 48, "Japan", "Atlas do Japão", "#4a797a"),
        (198, 113, "Lume", "Direção de arte", "#ae8b63"),
        (40, 113, "Angélica", "Cinema", "#7c715f"),
        (40, 178, "Frieren", "Anime", "#857792"),
        (198, 178, "Olhar Omega", "Fotografia", "#b57350"),
    ]
    cards = ""
    for x, y, name, caption_text, color in stations:
        cards += f'''<circle cx="{x-17}" cy="{y-6}" r="5" fill="{color}" stroke="#f1e7d2" stroke-width="2"/>
          <text x="{x}" y="{y}" font-family="{SERIF}" font-weight="700" font-size="20" fill="#273d46">{name}</text>
          <text x="{x}" y="{y+20}" font-family="{SANS}" font-size="14.5" fill="#4a5553">{caption_text}</text>'''
    body = f'''<rect x="1" y="1" width="358" height="211" rx="5" fill="#f1e7d2" stroke="#baa58b" stroke-width="2"/>
      <path d="M23 172V26q0-10 10-10h138q10 0 10 10v146" fill="none" stroke="#ad8272" stroke-width="1.6" stroke-dasharray="4 4"/>
      {cards}'''
    save("atlas-de-bolso.svg", 360, 213, "Mapa dos seis projetos de Estevão",
         "Seis paradas para jogar, explorar o Japão, conhecer Lume, ver filmes, anime e fotografia.", body)


if __name__ == "__main__":
    cover()
    lumina()
    map_card()
    photo_card()
    studio_cards()
    atlas()
    contact_tickets()
    route_stamp("mapa", "Mapa", '<path d="m3 6 6-2 6 3 6-2v13l-6 2-6-3-6 2Zm6-2v13m6-10v13"/>')
    route_stamp("camera", "Câmera", '<path d="M3 8h4l2-3h6l2 3h4v11H3Z"/><circle cx="12" cy="13" r="3.3"/>')
    route_stamp("codigo", "Código", '<path d="m8 7-5 5 5 5m8-10 5 5-5 5m-3-13-2.5 16"/>')
