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

## Make your own video

```
pip install playwright && playwright install chromium   # plus ffmpeg on your computer
python export_animation.py hydroresearch_christmas.html --scale 2
```

or open the notebook and run the cells from top to bottom.

The greeting uses the Great Vibes font (SIL Open Font License 1.1), embedded in the page.
