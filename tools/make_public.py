"""Copy the finished website into public/ for hosting (Vercel serves that folder).

    python tools/make_public.py      (npm run build runs this after build.py)

Only what the site needs is copied: the HTML pages, css/, js/, images/ and
the videos the pages or styles actually use. Build tools are not published.
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public"

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()

pages = sorted(ROOT.glob("*.html"))
for page in pages:
    shutil.copy2(page, OUT / page.name)

for folder in ("css", "js", "images"):
    shutil.copytree(ROOT / folder, OUT / folder)

# only the videos and posters that something links to
text = "".join(p.read_text(encoding="utf-8") for p in pages)
text += "".join(p.read_text(encoding="utf-8") for p in (ROOT / "css").glob("*.css"))
used = set(re.findall(r"video/([\w.-]+\.(?:mp4|jpg|png|webm))", text))
(OUT / "video").mkdir()
for name in sorted(used):
    src = ROOT / "video" / name
    if src.exists():
        shutil.copy2(src, OUT / "video" / name)
    else:
        print(f"warning: video/{name} is linked but missing")

for favicon in ("favicon.ico",):
    if (ROOT / favicon).exists():
        shutil.copy2(ROOT / favicon, OUT / favicon)

size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6
print(f"public/ ready: {len(pages)} pages, {len(used)} video files, {size:.1f} MB")
