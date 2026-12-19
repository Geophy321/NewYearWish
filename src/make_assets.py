"""Step 1: cut the pieces the animation needs out of the HydroResearch logo GIF.

Reads  assets/hydroresearch_logo.gif  (the animated email-signature logo, 420x179 px)
Writes assets/word.png    the "HydroResearch" letters as a white mask (recoloured in the browser)
       assets/drop.png    the drop icon, navy
       assets/pond.png    the pond lines, in their own colours
       assets/assets.json the three PNGs as base64, plus the x-range of each of the 13 letters
Everything is enlarged 2x, because the animation draws on an 840 px wide canvas.

Needs: pip install pillow numpy
"""
import base64, io, json, pathlib
import numpy as np
from PIL import Image, ImageSequence

HERE = pathlib.Path(__file__).parent / "assets"
logo = next(ImageSequence.Iterator(Image.open(HERE / "hydroresearch_logo.gif"))).convert("RGB")  # first frame
a = np.asarray(logo).astype(np.float32)


def cut(box, color):
    """Crop box (x0, y0, x1, y1); alpha = how dark each pixel is, so the white background disappears."""
    x0, y0, x1, y1 = box
    c = a[y0:y1, x0:x1]
    out = np.zeros(c.shape[:2] + (4,), np.uint8)
    out[..., :3] = color
    out[..., 3] = np.clip((255 - c.min(axis=2)) * 1.15, 0, 255).astype(np.uint8)
    img = Image.fromarray(out, "RGBA")
    return img.resize((img.width * 2, img.height * 2), Image.LANCZOS)


word = cut((0, 0, 350, 100), (255, 255, 255))   # letters, left part of the logo
drop = cut((355, 0, 420, 90), (22, 28, 48))     # drop icon, top right

# pond: keep its real colours; alpha from how far each pixel is from white
c = a[128:179, :]
p = np.zeros(c.shape[:2] + (4,), np.uint8)
p[..., :3] = c.astype(np.uint8)
p[..., 3] = np.clip((255 - c.min(axis=2)) * 2.2, 0, 255).astype(np.uint8)
pond = Image.fromarray(p, "RGBA").resize((840, 102), Image.LANCZOS)

# letter positions: columns that contain dark pixels, grouped into runs (one run per letter)
cols = (255 - a[:100, :350].min(axis=2) > 60).any(axis=0)
letters, start = [], None
for x, dark in enumerate(cols):
    if dark and start is None:
        start = x
    if not dark and start is not None:
        letters.append([start, x - 1]); start = None
assert len(letters) == 13, f"expected 13 letters in 'HydroResearch', found {len(letters)}"


def b64(img):
    buf = io.BytesIO(); img.save(buf, "PNG"); return base64.b64encode(buf.getvalue()).decode()


for name, img in (("word", word), ("drop", drop), ("pond", pond)):
    img.save(HERE / f"{name}.png")
json.dump({"word": b64(word), "drop": b64(drop), "pond": b64(pond), "letters": letters},
          open(HERE / "assets.json", "w"))
print("wrote word.png, drop.png, pond.png and assets.json;", len(letters), "letters")
