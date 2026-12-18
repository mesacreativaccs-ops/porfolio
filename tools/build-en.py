#!/usr/bin/env python3
"""Genera la portada inglesa en/index.html a partir de index.html.

index.html (español) es la fuente de la estructura. Los textos ingleses están en
tools/textos-en.json (clave data-i18n -> texto). Este programa los vuelca en el HTML para que
/en/ se lea en inglés sin JavaScript, con su propia canónica y hreflang.
Los vídeos, portadas y fuentes no se duplican: /en/ los carga con ../assets/.

Uso, desde la raíz del repositorio:  python3 tools/build-en.py
Ejecútalo cada vez que cambies index.html y sube los dos archivos.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://porfolio.mesacreativaccs.workers.dev/"
src = (ROOT / "index.html").read_text(encoding="utf-8")

# 1. Textos ingleses
en = json.loads((ROOT / "tools" / "textos-en.json").read_text(encoding="utf-8"))

# Textos de la cabecera que no están en el objeto `en`
HEAD = {
    "og_desc": "More than 25 years editing television for Venevisión, Discovery Channel, TV Azteca, HBO and Sony.",
    "og_alt": "Post-production suite with editing monitors and the name Robert Arocha",
}

out = src
esc = lambda t: html.escape(t, quote=True)

def sub1(pattern, repl, text, flags=0):
    """Sustituye exactamente una vez; si no encuentra el patrón, falla."""
    new, n = re.subn(pattern, repl, text, count=1, flags=flags)
    if n != 1:
        raise SystemExit(f"No encontrado: {pattern}")
    return new

# 2. Idioma, título, descripción y etiquetas para buscadores y redes
out = sub1(r'<html lang="es">', '<html lang="en">', out)
out = sub1(r"<title>.*?</title>", f"<title>{esc(en['_title'])}</title>", out)
out = sub1(r'(<meta name="description" content=")[^"]*', r"\g<1>" + esc(en["_desc"]), out)
out = sub1(r'<link rel="canonical" href="[^"]*">\n(?:<link rel="alternate" hreflang[^\n]*\n)*',
           f'<link rel="canonical" href="{SITE}en/">\n'
           f'<link rel="alternate" hreflang="en" href="{SITE}en/">\n'
           f'<link rel="alternate" hreflang="es" href="{SITE}">\n'
           f'<link rel="alternate" hreflang="x-default" href="{SITE}">\n', out)
out = sub1(r'(<meta property="og:title" content=")[^"]*', r"\g<1>" + esc(en["_title"]), out)
out = sub1(r'(<meta property="og:description" content=")[^"]*', r"\g<1>" + esc(HEAD["og_desc"]), out)
out = sub1(r'(<meta property="og:image:alt" content=")[^"]*', r"\g<1>" + esc(HEAD["og_alt"]), out)
out = sub1(r'(<meta property="og:url" content=")[^"]*', r"\g<1>" + SITE + "en/", out)
out = sub1(r'<meta property="og:locale" content="es_ES">\n<meta property="og:locale:alternate" content="en_US">',
           '<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="es_ES">', out)

# 3. Textos visibles (data-i18n) y etiquetas accesibles (data-i18n-aria)
head_end = out.index("<body")
script_start = out.index("<script>\n(() =>")
body = out[head_end:script_start]
missing = []

def put_text(m):
    k = m.group(3)
    if k not in en:
        missing.append(k)
        return m.group(0)
    return f"<{m.group(1)}{m.group(2)} data-i18n=\"{k}\"{m.group(4)}>{esc(en[k])}</{m.group(1)}>"

body = re.sub(r'<(\w+)([^>]*?)\sdata-i18n="(\w+)"([^>]*)>(.*?)</\1>', put_text, body, flags=re.S)

def put_aria(m):
    tag = m.group(0)
    k = re.search(r'data-i18n-aria="(\w+)"', tag).group(1)
    if k not in en:
        missing.append("aria:" + k)
        return tag
    return re.sub(r'aria-label="[^"]*"', f'aria-label="{esc(en[k])}"', tag)

body = re.sub(r'<[^>]*\sdata-i18n-aria="\w+"[^>]*>', put_aria, body)
if missing:
    raise SystemExit("Faltan traducciones en `en`: " + ", ".join(missing))

# Textos alternativos (alt) y descripciones emergentes (title) sin data-i18n
ATTRS = {
    'alt="Panel de Prospector en un móvil"': 'alt="Prospector dashboard on a phone"',
    'alt="Demo de Cotiza y Cierra en un móvil"': 'alt="Cotiza y Cierra demo on a phone"',
    'alt="Código QR con la dirección de este porfolio"': 'alt="QR code with the address of this portfolio"',
    'alt="Portada de mesacreativaccs.com en un móvil"': 'alt="Home page of mesacreativaccs.com on a phone"',
    'alt="Portada de mesacreativaccs.com/es en un móvil"': 'alt="Home page of mesacreativaccs.com/es on a phone"',
    'alt="Portada del curso de publicación web en un móvil"': 'alt="Home page of the web publishing course on a phone"',
    'title="Venevisión: auxiliar de iluminación, 1987–1990"': 'title="Venevisión: lighting assistant, 1987–1990"',
    'title="Venevisión: operador de audio, programación en vivo, compaginación y edición de audio analógica, 1990–1993"':
        'title="Venevisión: audio operator for live programming, audio assembly and analog audio editing, 1990–1993"',
    'title="Venevisión: edición de audio no lineal, banda internacional, foley y mezcla, 1993–1998"':
        'title="Venevisión: nonlinear audio editing, international audio track (M&amp;E), foley and mixing, 1993–1998"',
    'title="Venevisión: editor de vídeo en Avid Media Composer y dirección de postproducción, 1998–2002"':
        'title="Venevisión: video editor on Avid Media Composer and post-production direction, 1998–2002"',
    'title="Venevisión: editor de postproducción, 2002–2004"': 'title="Venevisión: post-production editor, 2002–2004"',
    'title="Canal TLT: fundador y gerente del departamento de postproducción, 2016–2021"':
        'title="Canal TLT: founder and manager of the post-production department, 2016–2021"',
}
for es_attr, en_attr in ATTRS.items():
    if es_attr not in body:
        raise SystemExit("No encontrado: " + es_attr)
    body = body.replace(es_attr, en_attr)

# Enlaces de idioma y asunto del correo
body = sub1(r'<a class="lang" href="en/" hreflang="en" lang="en">English</a>',
            '<a class="lang" href="../" hreflang="es" lang="es">Español</a>', body)
body = sub1(r'subject=Proyecto%20de%20postproducci%C3%B3n', "subject=Post-production%20project", body)
out = out[:head_end] + body + out[script_start:]

# 4. Rutas: los medios se comparten con la portada española
out = re.sub(r'(href|src)="assets/', r'\1="../assets/', out)
out = re.sub(r'(srcset|imagesrcset)="([^"]*)"',
             lambda m: m.group(1) + '="' + re.sub(r'(^|, )assets/', r'\1../assets/', m.group(2)) + '"', out)
out = out.replace("url(assets/", "url(../assets/")
out = sub1(r'const BASE = "assets/video/";', 'const BASE = "../assets/video/";', out)
out = sub1(r'"assets/preview/"', '"../assets/preview/"', out)

# 5. En /en/ no hace falta el cambio de idioma por JavaScript
out = sub1(r"\n  /\* Idioma:[^\n]*\n[^\n]*\n", "\n", out)

dest = ROOT / "en" / "index.html"
dest.parent.mkdir(exist_ok=True)
banner = "<!-- Generado con tools/build-en.py a partir de index.html. No lo edites a mano. -->\n"
dest.write_text(out.replace("<!DOCTYPE html>\n", "<!DOCTYPE html>\n" + banner, 1), encoding="utf-8")
print(f"en/index.html generado ({len(en)} textos ingleses)")
