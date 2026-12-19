"""Export the HydroResearch Christmas animation (index.html) to an MP4 video and a GIF.

Every frame is drawn by the page itself at an exact time, so the result is smooth and
identical to the preview, independent of how fast the computer is.

Needs:  pip install playwright && playwright install chromium,  and ffmpeg on the PATH.
Usage:  python export_animation.py [index.html] [--fps 30] [--scale 2] [--gif-width 840]
Output: hydroresearch_christmas.mp4 (scale x 840 px wide) and hydroresearch_christmas.gif
"""
import argparse, base64, os, pathlib, shutil, subprocess, tempfile
from playwright.sync_api import sync_playwright

LOOP_SECONDS = 15  # length of one loop in the page


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page", nargs="?", default="index.html")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--scale", type=int, default=2, help="2 = 1680x716 px, 3 = 2520x1074 px")
    ap.add_argument("--gif-width", type=int, default=840)
    ap.add_argument("--gif-fps", type=int, default=20)
    ap.add_argument("--out", default="hydroresearch_christmas")
    a = ap.parse_args()
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg not found: install it first")

    frames = pathlib.Path(tempfile.mkdtemp(prefix="xmas_frames_"))
    n = LOOP_SECONDS * a.fps
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1000, "height": 800}, device_scale_factor=a.scale)
        page.goto(pathlib.Path(a.page).resolve().as_uri())
        page.wait_for_function("document.fonts.status === 'loaded'")
        page.wait_for_timeout(500)  # let the page finish its first draw
        for i in range(n):
            t = i / a.fps
            # moving the time slider pauses playback and draws the frame at exactly t
            data = page.evaluate(
                """t => { const r = document.getElementById('t'); r.value = t;
                          r.dispatchEvent(new Event('input'));
                          return document.getElementById('c').toDataURL('image/jpeg', 0.95); }""", t)
            (frames / f"f{i:04d}.jpg").write_bytes(base64.b64decode(data.split(",", 1)[1]))
            if i % a.fps == 0:
                print(f"  frame {i}/{n}")
        browser.close()

    mp4, gif = f"{a.out}.mp4", f"{a.out}.gif"
    src = ["-framerate", str(a.fps), "-i", str(frames / "f%04d.jpg")]
    subprocess.run(["ffmpeg", "-y", "-v", "error", *src, "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", mp4], check=True)
    pal = f"fps={a.gif_fps},scale={a.gif_width}:-1:flags=lanczos"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *src, "-vf",
                    f"{pal},split[s0][s1];[s0]palettegen=max_colors=256:stats_mode=diff[p];"
                    f"[s1][p]paletteuse=dither=sierra2_4a:diff_mode=rectangle", "-loop", "0", gif], check=True)
    shutil.rmtree(frames)
    for f in (mp4, gif):
        print(f"saved {f}  ({os.path.getsize(f) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
