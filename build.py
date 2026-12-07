"""Build the single self-contained page.

Reads src/template.html, replaces every {{name}} with src/images/name.jpg
as a base64 data URI, and writes index.html at the repo root.

    python3 build.py
"""
import base64, pathlib, re

root = pathlib.Path(__file__).parent
tpl = (root / "src" / "template.html").read_text(encoding="utf-8")

def embed(m):
    data = (root / "src" / "images" / f"{m.group(1)}.jpg").read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(data).decode()

(root / "index.html").write_text(re.sub(r"\{\{(\w+)\}\}", embed, tpl), encoding="utf-8")
print("Built index.html")
