# NewYearWish

An animated Christmas and New Year greeting: a water drop falls into a pond, a glowing Christmas tree
rises from the water, night falls with northern lights, a moon and the office building, and
"Merry Christmas & Happy New Year" appears.

![Christmas greeting](hydroresearch_christmas.gif)

## Files

| File | What it is |
|---|---|
| `index.html` | The animation as a web page (open it in any browser; also served by GitHub Pages) |
| `hydroresearch_christmas.mp4` | High-resolution video, 1680×716, 30 fps, 15 s loop |
| `hydroresearch_christmas.gif` | Looping GIF, 840 px wide |
| `hydroresearch_christmas_export.ipynb` | Jupyter Notebook that renders the page to MP4 and GIF (change the greeting there) |
| `export_animation.py` | The same export as a plain Python script |
| `hydroresearch_christmas.html` | Copy of the page, used by the notebook and script |

## How it's built (`src/`)

The animation is drawn live on an HTML canvas with plain JavaScript; there is no video editing.

| File | What it does |
|---|---|
| `src/template.html` | **The animation code**: timeline (drop falls, tree rises, night falls, greeting), the particle Christmas tree with its spiral lights and star, northern lights, moon, office building, snow, lake reflection. Three placeholders are filled in by `build.py`. |
| `src/make_assets.py` | Step 1: cuts the letters, drop and pond out of the logo GIF (`src/assets/hydroresearch_logo.gif`) and finds the position of each letter |
| `src/build.py` | Step 2: puts the template, the logo pieces and the font together into one self-contained `index.html` |
| `src/assets/` | The logo GIF, the Great Vibes font, and the generated pieces |

To change the animation, edit `src/template.html`, then rebuild:

```
cd src
pip install pillow numpy
python make_assets.py     # only needed if the logo changes
python build.py           # writes ../index.html
```

Times in the timeline are in seconds within the 15-second loop, for example `seg(t,2.9,5.4)` means "from 2.9 s to 5.4 s".

## Make your own video

```
pip install playwright && playwright install chromium   # plus ffmpeg on your computer
python export_animation.py hydroresearch_christmas.html --scale 2
```

or open the notebook and run the cells from top to bottom.

The greeting uses the Great Vibes font (SIL Open Font License 1.1), embedded in the page.
