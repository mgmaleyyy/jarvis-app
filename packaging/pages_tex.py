"""Copy the NASA textures (fetched by fetch_tex.py) into docs/tex at web-friendly sizes."""
import os
from PIL import Image
ROOT = os.path.join(os.path.dirname(__file__), "..")
SRC, OUT = os.path.join(ROOT, "home", "tex"), os.path.join(ROOT, "docs", "tex")
os.makedirs(OUT, exist_ok=True)
for k, size, q in (("day", (2048, 1024), 84), ("night", (2048, 1024), 80), ("clouds", (2048, 1024), 78)):
    im = Image.open(os.path.join(SRC, k + ".jpg"))
    im.resize(size, Image.LANCZOS).save(os.path.join(OUT, k + ".jpg"), "JPEG", quality=q, optimize=True, progressive=True)
    print(k, os.path.getsize(os.path.join(OUT, k + ".jpg")))
