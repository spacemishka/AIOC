"""Baut bestueckung.html aus board.json + Template."""
import os

TOOLS = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(TOOLS), "bestueckung.html")

data = open(os.path.join(TOOLS, "board.json"), encoding="utf-8").read()
html = open(os.path.join(TOOLS, "bestueckung_template.html"), encoding="utf-8").read()
if "__DATA__" not in html:
    raise SystemExit("Platzhalter __DATA__ fehlt im Template")
open(OUT, "w", encoding="utf-8").write(html.replace("__DATA__", data))
print("geschrieben:", OUT, round(os.path.getsize(OUT) / 1024, 1), "KB")
