#!/usr/bin/env python3
"""Copia style.css e script.js dentro ogni pagina HTML, tra i marcatori
STYLE:START/END e SCRIPT:START/END. Da eseguire dalla radice del repo
dopo ogni modifica a style.css o script.js:  python3 tools/sync.py
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

css = open("style.css", encoding="utf-8").read().rstrip("\n")
js = open("script.js", encoding="utf-8").read().rstrip("\n")

STYLE = re.compile(r"(<!-- STYLE:START -->\s*<style>\n).*?(\n</style>\s*<!-- STYLE:END -->)", re.S)
SCRIPT = re.compile(r"(<!-- SCRIPT:START -->\s*<script>\n).*?(\n</script>\s*<!-- SCRIPT:END -->)", re.S)

errors = 0
for path in sorted(glob.glob("*.html")):
    html = open(path, encoding="utf-8").read()
    if not STYLE.search(html) or not SCRIPT.search(html):
        print(f"ATTENZIONE: marcatori mancanti in {path}, file saltato")
        errors += 1
        continue
    new = STYLE.sub(lambda m: m.group(1) + css + m.group(2), html)
    new = SCRIPT.sub(lambda m: m.group(1) + js + m.group(2), new)
    if new != html:
        open(path, "w", encoding="utf-8").write(new)
        print(f"aggiornato  {path}")
    else:
        print(f"invariato   {path}")

sys.exit(1 if errors else 0)
