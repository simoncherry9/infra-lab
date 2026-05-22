#!/usr/bin/env python3
"""add_google_analytics.py – Inserta el script Global Site Tag (gtag.js) en todos los archivos HTML de /docs.
El fragmento se inserta justo antes de la etiqueta </head> y solo se agrega una vez.
Reemplaza el placeholder 'XXXX' con tu ID de seguimiento antes de ejecutar.
"""
import os
from pathlib import Path

# ------------------- CONFIGURACIÓN -------------------
GA_ID = "G-520TJ6Q37P"  # ID de medición provisto
# -----------------------------------------------------

snippet = f"""<!-- Google Analytics (Global Site Tag) -->
<script async src=\"https://www.googletagmanager.com/gtag/js?id={GA_ID}\"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA_ID}');
</script>
"""

DOCS_DIR = Path(__file__).resolve().parent.parent / "docs"

for html_path in DOCS_DIR.rglob("*.html"):
    content = html_path.read_text(encoding="utf-8")
    if GA_ID not in content:
        # Insert justo antes de </head>
        if "</head>" in content:
            content = content.replace("</head>", f"{snippet}</head>")
            html_path.write_text(content, encoding="utf-8")
            print(f"[added] {html_path.relative_to(DOCS_DIR)}")
        else:
            print(f"[skip] No </head> found in {html_path}")
    else:
        print(f"[skip] GA already present in {html_path.name}")
"""