#!/usr/bin/env python3
"""Build the offline KiroTux XFCE Premium slideshow shipped in usr/share/kiro-xfce/kirotux-xfce-premium/."""

import html
import json
import shutil
import sys
from pathlib import Path

from PIL import Image

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "usr/share/kiro-xfce/kirotux-xfce-premium"
# the private app's source tree: only its look names, descriptions and preview pictures are read, never its code
APP = Path.home() / "KIROTUX/kirotux-xfce-premium/usr/share/kirotux-xfce-premium"
# the tab screenshots: 1920x1080, Kiro look, app maximized, named NN-<page>.png in sidebar order
TABS = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Insync/Kiro/Kiro-HQ/Kirotux/xfce-premium-tabs"
KOFI = "https://ko-fi.com/s/fa65c1dbc5"
TAB_WIDTH, LOOK_WIDTH, QUALITY = 1600, 800, 76

TAB_TEXT = {
    "welcome": ("Welcome", "Pick a look, a wallpaper and light or dark, all from the first page."),
    "themes": ("Themes", ("50 ready-made looks. One click sets the theme, window borders, icons, cursor, "
                          "wallpaper, panel and dock together.")),
    "seasons": ("Seasons", "140 seasonal looks: winter, Valentine, carnival, spring, summer, autumn and Halloween."),
    "look": ("Look", "Or set the theme, icons, cursor, font, light or dark and the window borders one by one."),
    "panel": ("Panel & dock", ("One bar on top, a bar at the bottom, a small bar, or a Plank dock with hundreds of "
                               "dock themes.")),
    "windows": ("Windows", "Title bar buttons left or right, shadows, see-through windows and snapping to the edges."),
    "wallpaper": ("Wallpaper", ("Kiro Atelier paintings, the KiroTux and Kiro wallpapers, Variety, or a folder of "
                                "your own pictures.")),
    "keys": ("Keys", "Every keyboard shortcut in one list: search it and change any key."),
    "update": ("Update & News", "See the waiting updates, install them with one button and read the Kiro news."),
    "status": ("Status", "Your desktop and the tools the app uses, at a glance."),
}
SEASONS = [("winter", "Winter"), ("valentine", "Valentine"), ("carnival", "Carnival"), ("spring", "Spring"),
           ("summer", "Summer"), ("autumn", "Autumn"), ("halloween", "Halloween")]


def _save(src, dest, width):
    with Image.open(src) as im:
        im = im.convert("RGB")
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        im.save(dest, "JPEG", quality=QUALITY, optimize=True, progressive=True)


def _looks():
    sys.path.insert(0, str(APP))
    import kxp_themes

    return kxp_themes.BUILTIN, kxp_themes.SEASONAL


def main():
    tabs = sorted(TABS.glob("[0-9][0-9]-*.png"))
    if [t.stem.split("-", 1)[1] for t in tabs] != list(TAB_TEXT):
        sys.exit(f"expected the {len(TAB_TEXT)} tab screenshots in sidebar order in {TABS}")
    builtin, seasonal = _looks()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True)

    slides = []
    for shot in tabs:
        page = shot.stem.split("-", 1)[1]
        _save(shot, OUT / f"img/tab-{page}.jpg", TAB_WIDTH)
        title, text = TAB_TEXT[page]
        slides.append({"img": f"img/tab-{page}.jpg", "group": "The app", "title": title, "text": text})
    groups = [("Ready-made looks", builtin)]
    groups += [(f"{name} looks", [lk for lk in seasonal if lk["season"] == key]) for key, name in SEASONS]
    for group, looks in groups:
        for look in looks:
            src = APP / f"previews/{look['key']}.jpg"
            if not src.exists():
                sys.exit(f"no preview for {look['key']}")
            _save(src, OUT / f"img/{look['key']}.jpg", LOOK_WIDTH)
            slides.append({"img": f"img/{look['key']}.jpg", "group": group, "title": look["name"],
                           "text": look["desc"]})

    page = (REPO / "tools/premium-page.html").read_text()
    # </ inside a script block would end it early
    data = json.dumps(slides, ensure_ascii=False).replace("</", "<\\/")
    page = page.replace("@@SLIDES@@", data).replace("@@KOFI@@", html.escape(KOFI))
    page = page.replace("@@LOOKS@@", str(len(builtin) + len(seasonal)))
    (OUT / "index.html").write_text(page)
    total = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file())
    print(f"{OUT}: {len(slides)} slides, {total / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
