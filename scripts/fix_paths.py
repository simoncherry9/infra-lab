#!/usr/bin/env python3
"""Fix absolute paths in generated docs for GitHub Pages.
Replaces occurrences of "/css/style.css" with "css/style.css" and
"/index.html" with "index.html" in all .html files under docs.
"""
import os
from pathlib import Path

def fix_file(path: Path):
    text = path.read_text(encoding='utf-8')
    text = text.replace('/css/style.css', 'css/style.css')
    text = text.replace('/index.html', 'index.html')
    path.write_text(text, encoding='utf-8')

def main():
    docs_dir = Path(__file__).resolve().parent.parent / 'docs'
    for html_file in docs_dir.rglob('*.html'):
        fix_file(html_file)
    print('Paths fixed in', len(list(docs_dir.rglob('*.html'))), 'files')

if __name__ == '__main__':
    main()
