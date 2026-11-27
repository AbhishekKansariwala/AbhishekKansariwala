"""Scrub each SMIL hero frame-by-frame in headless Edge and encode an MP4."""
import subprocess, sys, shutil, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
FPS = float(sys.argv[2]) if len(sys.argv) > 2 else 20
DUR = float(__import__("os").environ.get("DUR", 12))
W, H, HEAD = 1200, 480, 64

HEROES = {
    "horizon": ("hero.svg", "Dark cinematic"),
    "code": ("hero-code.svg", "Option 1 · Animated code editor"),
    "figma": ("hero-figma.svg", "Option 2 · Figma canvas"),
}


def page(svg_text, label):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;background:#0D1117;}}
h1{{margin:0;height:{HEAD}px;line-height:{HEAD}px;padding-left:28px;font:600 22px 'Segoe UI',sans-serif;color:#E6EDF3}}
h1 span{{color:#34D399}}
</style></head><body><h1><span>●</span> {label}</h1>{svg_text}
<script>
const s=document.querySelector('svg');s.pauseAnimations();
s.setCurrentTime(parseFloat(decodeURIComponent(location.hash.slice(1)))||0);
</script></body></html>"""


def shot(args):
    html, t, out, prof = args
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={prof}",
                    f"--window-size={W},{H + HEAD + 160}", "--virtual-time-budget=300", f"--screenshot={out}",
                    html.as_uri() + f"#{t:.4f}"], capture_output=True, timeout=60)
    return out.exists()


def render(key, outdir):
    svg, label = HEROES[key]
    work = Path(tempfile.mkdtemp(prefix=f"hero-{key}-", dir=outdir))
    html = work / "frame.html"
    html.write_text(page((ROOT / "assets" / svg).read_text(encoding="utf-8"), label), encoding="utf-8")
    n = int(DUR * FPS)
    profs = [work / f"prof{i}" for i in range(8)]
    jobs = [(html, i / FPS, work / f"f{i:04d}.png", profs[i % 8]) for i in range(n)]
    with ThreadPoolExecutor(8) as ex:
        ok = sum(ex.map(shot, jobs))
    print(key, f"{ok}/{n} frames")
    mp4 = outdir / f"hero-{key}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(work / "f%04d.png"),
                    "-vf", f"crop={W}:{H + HEAD}:0:0", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-r", "30", str(mp4)], check=True)
    for p in profs:
        shutil.rmtree(p, ignore_errors=True)
    return mp4, work


if __name__ == "__main__":
    outdir = Path(sys.argv[1])
    outdir.mkdir(parents=True, exist_ok=True)
    keys = sys.argv[3:] or list(HEROES)
    mp4s = [render(k, outdir)[0] for k in keys]
    if len(mp4s) == 2:
        lst = outdir / "list.txt"
        lst.write_text("".join(f"file '{m.as_posix()}'\n" for m in mp4s))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                        "-c", "copy", str(outdir / "hero-options.mp4")], check=True)
        print("combined ->", outdir / "hero-options.mp4")
