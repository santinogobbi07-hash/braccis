# -*- coding: utf-8 -*-
"""
Braccis - armar el archivo para subir a Cloudflare
==================================================

Junta en un .zip SOLO lo que forma el sitio (paginas, estilos, codigo,
fotos y el catalogo PDF) y lo deja listo para la direccion definitiva:

  - cambia la direccion de GitHub por la del dominio propio
  - saca el "no indexar", para que el sitio aparezca en Google
  - en la politica de privacidad nombra a Cloudflare en vez de GitHub

Antes de guardar revisa que no falte ningun archivo y que las reglas de
seguridad sean las mismas en las cinco paginas y en _headers.

No modifica nada del proyecto: trabaja sobre una copia en memoria.

Como se usa
-----------
    python herramientas/armar_entrega.py
    python herramientas/armar_entrega.py https://otradireccion.com.ar

El resultado queda en descargas/Braccis-pagina-para-subir.zip. Ese es el
archivo que se arrastra a Cloudflare Pages.
"""

import os
import re
import sys
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALIDA = os.path.join(RAIZ, "descargas", "Braccis-pagina-para-subir.zip")
DOMINIO = "https://braccis.com.ar"

PAGINAS = ["index.html", "catalogo.html", "contacto.html",
           "arrepentimiento.html", "privacidad.html"]
CARPETAS = ["css", "js", "img", "docs", "video"]
NO_VAN = {"video/LEEME.txt"}

# Limites de Cloudflare Pages al arrastrar un archivo
MAX_ARCHIVOS = 1000
MAX_BYTES = 25 * 1024 * 1024


def reemplazar(texto, patron, nuevo, donde):
    """Reemplaza exactamente una vez. Si no encuentra el texto, corta."""
    texto, veces = re.subn(patron, lambda m: nuevo, texto, flags=re.S)
    if veces != 1:
        sys.exit("ERROR en %s: se esperaba encontrar una vez %r y aparece %d"
                 % (donde, patron[:60], veces))
    return texto


def reglas(csp):
    """Las reglas de carga como diccionario, para poder compararlas."""
    partes = [p.strip().split() for p in csp.split(";") if p.strip()]
    return {p[0]: sorted(p[1:]) for p in partes}


def main():
    base = (sys.argv[1] if len(sys.argv) > 1 else DOMINIO).strip().rstrip("/")
    if not base.startswith("https://"):
        sys.exit("La direccion tiene que empezar con https://")

    # 1. Juntar solo lo que forma el sitio
    archivos = {}
    for nombre in PAGINAS + ["_headers"]:
        with open(os.path.join(RAIZ, nombre), "rb") as f:
            archivos[nombre] = f.read()
    for carpeta in CARPETAS:
        for actual, _, nombres in os.walk(os.path.join(RAIZ, carpeta)):
            for n in nombres:
                ruta = os.path.join(actual, n)
                rel = os.path.relpath(ruta, RAIZ).replace(os.sep, "/")
                if rel in NO_VAN or n.startswith("."):
                    continue
                with open(ruta, "rb") as f:
                    archivos[rel] = f.read()

    # 2. Pasar las paginas a la direccion definitiva
    csp_paginas = set()
    for pagina in PAGINAS:
        s = archivos[pagina].decode("utf-8")
        s = reemplazar(s, r'[ \t]*<!-- =+ IMPORTANTE =+.*?-->\r?\n[ \t]*<meta name="robots"[^>]*>\r?\n',
                       "", pagina)
        s = reemplazar(s, r'<meta property="og:image" content="[^"]*">',
                       '<meta property="og:image" content="%s/img/compartir.jpg">' % base, pagina)
        propia = base + "/" + ("" if pagina == "index.html" else pagina)
        s = reemplazar(s, r'<meta property="og:url" content="[^"]*">',
                       '<meta property="og:url" content="%s">' % propia, pagina)
        if pagina == "privacidad.html":
            s = reemplazar(s, r"GitHub Pages, donde está alojada la página\.",
                           "Cloudflare, donde está alojada la página.", pagina)
        if "github.io" in s:
            sys.exit("ERROR: en %s todavia aparece la direccion de GitHub" % pagina)
        csp_paginas.add(re.search(r'http-equiv="Content-Security-Policy" content="([^"]*)"', s).group(1))
        archivos[pagina] = s.encode("utf-8")

    # 3. Controles
    if len(csp_paginas) != 1:
        sys.exit("ERROR: las cinco paginas no tienen las mismas reglas de seguridad")
    en_headers = reglas(re.search(r"^\s*Content-Security-Policy:\s*(.+?)\s*$",
                                  archivos["_headers"].decode("utf-8"), re.M).group(1))
    for solo_cabecera in ("frame-ancestors", "upgrade-insecure-requests"):
        en_headers.pop(solo_cabecera, None)
    if en_headers != reglas(csp_paginas.pop()):
        sys.exit("ERROR: las reglas de _headers no coinciden con las de las paginas")

    for pagina in PAGINAS:
        s = archivos[pagina].decode("utf-8")
        for ref in re.findall(r'(?:href|src|poster)="([^"#?:]+)(?:[?#][^"]*)?"', s):
            if ref not in archivos:
                sys.exit("ERROR: %s usa %s y ese archivo no esta" % (pagina, ref))
    if len(archivos) > MAX_ARCHIVOS:
        sys.exit("ERROR: son %d archivos y Cloudflare acepta %d" % (len(archivos), MAX_ARCHIVOS))
    for nombre, contenido in archivos.items():
        if len(contenido) > MAX_BYTES:
            sys.exit("ERROR: %s pesa mas de 25 MB" % nombre)

    # 4. Guardar. Con fecha fija, para que el .zip solo cambie si cambia
    #    algo de adentro.
    os.makedirs(os.path.dirname(SALIDA), exist_ok=True)
    with zipfile.ZipFile(SALIDA, "w", zipfile.ZIP_DEFLATED) as z:
        for nombre in sorted(archivos):
            info = zipfile.ZipInfo(nombre, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, archivos[nombre])

    print("Listo: %s" % os.path.relpath(SALIDA, RAIZ))
    print("  direccion: %s" % base)
    print("  %d archivos, %.1f MB" % (len(archivos), os.path.getsize(SALIDA) / 1048576.0))


if __name__ == "__main__":
    main()
