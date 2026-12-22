#!/usr/bin/env python3
"""Fetch licensed photos and fonts at deploy time.

The GitHub repository holds text only. This script downloads the
Wikimedia Commons photos (credits in README.md and /transparencia/)
and the Fraunces/Inter variable fonts, then writes the WebP sizes
and woff2 files the site expects under assets/.
"""
import io
import re
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
FONTS = ROOT / "assets" / "fonts"
UA = {"User-Agent": "PortoSecretoSite/1.0 (github.com/jfpd3/porto-secreto)"}

PHOTOS = {
    "hero-ribeira": "Ponte_de_Dom_Lu%C3%ADs_I_and_Ribeira,_Porto_(54795128175).jpg",
    "cruzeiro-6-pontes": "Boats_and_buildings_along_the_Douro_River,_Porto_(38250082391).jpg",
    "tour-douro": "Terraced_vineyards_in_the_douro_valley.jpg",
    "livraria-lello": "Interior_view_of_Livraria_Lello_03.jpg",
    "porto-2-dias": "View_of_Porto_Cathedral_from_Cl%C3%A9rigos_Tower,_20250605_1725_9971.jpg",
    "free-tour": "Azulejos_in_S%C3%A3o_Bento_train_station_01.jpg",
}

FONT_CSS = {
    "fraunces": "https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500..700&display=swap",
    "inter": "https://fonts.googleapis.com/css2?family=Inter:wght@400..800&display=swap",
}
BROWSER_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
)


def get(url, ua=UA):
    req = urllib.request.Request(url, headers=ua)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def fetch_photos():
    IMG.mkdir(parents=True, exist_ok=True)
    for name, filename in PHOTOS.items():
        url = f"https://commons.wikimedia.org/wiki/Special:FilePath/{filename}?width=1920"
        data = get(url)
        img = Image.open(io.BytesIO(data)).convert("RGB")
        for width, suffix in ((1600, ""), (900, "-900"), (600, "-600")):
            out = img.copy()
            if out.width > width:
                out = out.resize(
                    (width, round(out.height * width / out.width)),
                    Image.LANCZOS,
                )
            out.save(IMG / f"{name}{suffix}.webp", "WEBP", quality=80)
        print("photo", name, img.size)


def fetch_fonts():
    FONTS.mkdir(parents=True, exist_ok=True)
    for family, css_url in FONT_CSS.items():
        css = get(css_url, {"User-Agent": BROWSER_UA}).decode()
        # Blocks are preceded by a /* subset */ comment.
        for subset, block in re.findall(r"/\* (\S+) \*/\s*@font-face \{([^}]+)\}", css):
            if subset not in ("latin", "latin-ext"):
                continue
            match = re.search(r"url\((https://[^)]+\.woff2)\)", block)
            if not match:
                continue
            data = get(match.group(1))
            target = FONTS / f"{family}-{subset}.woff2"
            target.write_bytes(data)
            print("font", target.name, len(data))


if __name__ == "__main__":
    fetch_photos()
    fetch_fonts()
