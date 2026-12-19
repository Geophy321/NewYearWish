"""Step 2: build the single-file animation page.

Takes  template.html            the animation code (HTML + canvas JavaScript), with three placeholders
       assets/assets.json       made by make_assets.py
       assets/GreatVibes-Regular.woff2   the script font (SIL Open Font License 1.1)
Writes ../index.html            one self-contained file: opens in any browser, no internet needed

Usage: python make_assets.py && python build.py
"""
import base64, json, pathlib

HERE = pathlib.Path(__file__).parent
assets = json.load(open(HERE / "assets" / "assets.json"))
letters = assets.pop("letters")
font = base64.b64encode((HERE / "assets" / "GreatVibes-Regular.woff2").read_bytes()).decode()

page = (HERE / "template.html").read_text(encoding="utf-8")
for key, value in (("__ASSETS__", json.dumps(assets)), ("__LETTERS__", json.dumps(letters)), ("__FONT__", font)):
    assert page.count(key) == 1, f"placeholder {key} missing from template.html"
    page = page.replace(key, value)

out = HERE.parent / "index.html"
out.write_text(page, encoding="utf-8")
print(f"wrote {out} ({len(page) // 1024} KB)")
