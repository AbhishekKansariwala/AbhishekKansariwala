"""Render the repo's social preview (1280x640 PNG) from a frozen frame of the hero.

GitHub has no API for the social preview, so upload the PNG by hand:
Settings -> General -> Social preview.
Usage: python scripts/social_preview.py [seconds]   (frame time, default 4.0)
"""
import subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
MONO = "'JetBrains Mono','Cascadia Mono',Consolas,monospace"
W, H = 1280, 640
REPOS = ["Sarthi", "Sauda", "Nazar", "Kosh", "Samvad", "Prahari", "Rekha"]


def page(t):
    hero = (ROOT / "assets" / "hero.svg").read_text(encoding="utf-8")
    # hero is 1200x480; scale it to the full 640 height and crop the sides, which hides its rounded corners
    hero = hero.replace("<svg ", '<svg id="hero" style="position:absolute;left:-160px;top:0;width:1600px;height:640px" ', 1)
    names = '<span class="dot">·</span>'.join(REPOS)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#030304}}
.repos{{position:absolute;left:0;right:0;bottom:56px;text-align:center;font:15px {MONO};color:#6B6862;letter-spacing:.4px}}
.dot{{margin:0 14px;color:#3A3832}}
</style></head><body>{hero}<div class="repos">{names}</div>
<script>const s=document.getElementById('hero');s.pauseAnimations();s.setCurrentTime({t});</script>
</body></html>"""


if __name__ == "__main__":
    t = float(sys.argv[1]) if len(sys.argv) > 1 else 4.0
    out = ROOT / "previews" / "social-preview.png"
    out.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        html = Path(tmp) / "social.html"
        html.write_text(page(t), encoding="utf-8")
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={Path(tmp) / 'p'}",
                        f"--window-size={W},{H}", "--virtual-time-budget=500", f"--screenshot={out}", html.as_uri()],
                       capture_output=True, timeout=60)
    print("->", out)
