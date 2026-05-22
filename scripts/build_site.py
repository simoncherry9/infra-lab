#!/usr/bin/env python3
"""build_site.py – Genera sitio estático listo para GitHub Pages (carpeta /docs)

Este script:
1. Convierte todos los markdown bajo `site/content/` a HTML.
2. Genera una página `index.html` con lista de artículos.
3. Añade una barra de navegación simple a cada página.
4. Copia recursos (assets, css, js, tools, scripts) a la carpeta `/docs`.
5. Crea `robots.txt` y `sitemap.xml`.
"""
import os
import markdown
from pathlib import Path

# ------------------------------------------------------------
# 1. Definir rutas
# ------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent  # proyecto raíz
CONTENT_DIR = BASE_DIR / "site" / "content"
DOCS_DIR = BASE_DIR / "docs"
ASSETS_DIR = DOCS_DIR / "assets"
CSS_DIR = DOCS_DIR / "css"
JS_DIR = DOCS_DIR / "js"
TOOLS_DIR = DOCS_DIR / "tools"

# Crear estructura básica de GitHub Pages
for path in [DOCS_DIR, ASSETS_DIR, CSS_DIR, JS_DIR, TOOLS_DIR]:
    path.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------
# 2. Copiar scripts y herramientas descargables
# ------------------------------------------------------------
# Copiar todo bajo `scripts/` y `tools/` (solo archivos, sin subdirs profundos)
for src_dir in [BASE_DIR / "scripts", BASE_DIR / "tools"]:
    if src_dir.is_dir():
        for item in src_dir.iterdir():
            if item.is_file():
                dest = TOOLS_DIR / item.name
                dest.write_bytes(item.read_bytes())

# ------------------------------------------------------------
# 3. Convertir markdown a HTML y registrar páginas
# ------------------------------------------------------------
pages = []  # lista de (slug, title)
for md_file in CONTENT_DIR.glob("*.md"):
    md_text = md_file.read_text(encoding="utf-8")
    html_body = markdown.markdown(md_text, extensions=["tables", "fenced_code", "codehilite"])
    # Extraer título (primer encabezado nivel 1 o 2)
    first_line = md_text.splitlines()[0]
    title = first_line.lstrip('# ').strip() if first_line.startswith('#') else md_file.stem.replace('_', ' ').title()
    slug = md_file.stem + ".html"
    pages.append((slug, title))
    # Plantilla HTML con navegación básica y meta tags
    html_template = f"""<!DOCTYPE html>
<html lang=\"es\">
<head>
    <meta charset=\"UTF-8\">
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
    <title>{title}</title>
    <meta name=\"description\" content=\"Artículo técnico sobre {title} – guía práctica y recursos útiles.\">
    <meta property=\"og:title\" content=\"{title}\">
    <meta property=\"og:description\" content=\"Artículo técnico sobre {title}.\">
    <meta property=\"og:type\" content=\"website\">
    <meta property=\"og:url\" content=\"{{CANONICAL_URL}}\">
    <link rel=\"canonical\" href=\"{{CANONICAL_URL}}\">
    <link rel=\"stylesheet\" href=\"css/style.css\">
</head>
<body>
    <nav class=\"topnav\">
        <a href=\"/index.html\">Inicio</a>
        <a href=\"/index.html\">Artículos</a>
    </nav>
    <main class=\"content\">
        {html_body}
    </main>
    <footer class=\"footer\">
        <p>© 2026 Affiliate Income Project</p>
    </footer>
</body>
</html>"""
    (DOCS_DIR / slug).write_text(html_template, encoding="utf-8")

# ------------------------------------------------------------
# 4. Generar index.html con listado de páginas
# ------------------------------------------------------------
index_items = "\n".join([f'<li><a href="{slug}">{title}</a></li>' for slug, title in pages])
index_html = f"""<!DOCTYPE html>
<html lang=\"es\">
<head>
    <meta charset=\"UTF-8\">
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
    <title>Affiliate Income – Recursos Técnicos</title>
    <link rel=\"stylesheet\" href=\"/css/style.css\">
</head>
<body>
    <nav class=\"topnav\"><a href=\"/index.html\">Inicio</a></nav>
    <main class=\"content\">
        <h1>Affiliate Income – Recursos Técnicos</h1>
        <ul>
            {index_items}
        </ul>
    </main>
    <footer class=\"footer\"><p>© 2026 Affiliate Income Project</p></footer>
</body>
</html>"""
(DOCS_DIR / "index.html").write_text(index_html, encoding="utf-8")

# ------------------------------------------------------------
# 5. Añadir estilo CSS básico
# ------------------------------------------------------------
css_content = """/* style.css – diseño minimalista y oscuro */
body {font-family: Arial, Helvetica, sans-serif; background:#1e1e1e; color:#e0e0e0; margin:0; padding:0; line-height:1.6;}
.topnav {background:#111; padding:0.5rem; text-align:center;}
.topnav a {color:#9ad; margin:0 1rem; text-decoration:none; font-weight:bold;}
.topnav a:hover {color:#fff;}
.content {max-width:800px; margin:auto; padding:1rem;}
footer {background:#111; color:#777; text-align:center; padding:0.5rem; position:fixed; bottom:0; width:100%;}
"""
(CSS_DIR / "style.css").write_text(css_content, encoding="utf-8")

# ------------------------------------------------------------
# 6. robots.txt
# ------------------------------------------------------------
robots_txt = "User-agent: *\nAllow: /\n"
(DOCS_DIR / "robots.txt").write_text(robots_txt, encoding="utf-8")

# ------------------------------------------------------------
# 7. sitemap.xml (listado simple de URLs locales)
# ------------------------------------------------------------
url_entries = "\n".join([f"  <url><loc>{slug}</loc></url>" for slug, _ in pages] + ["  <url><loc>index.html</loc></url>"])
sitemap_xml = f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>
<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">
{url_entries}
</urlset>
"""
(DOCS_DIR / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

print("Build completed. HTML files are in /docs")