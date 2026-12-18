"""Phase 5: third-party app icons as "logo on a tile".

At build time, find every installed application whose icon the theme does
not draw itself, look up that app's own icon file, and wrap it:

  32 px and up   the logo on a raised charcoal Neu Dark tile
  16 / 22 px     the logo alone

The logo is rasterised and embedded as a PNG data URI, because QtSvg
cannot nest one SVG document in another. The result is written only into
the generated, git-ignored NeuDark/ folder: no logo files are part of the
repository.
"""

import base64
import configparser
import os
import re
from pathlib import Path

HOME = Path.home()
DESKTOP_DIRS = [
    Path("/usr/share/applications"),
    HOME / ".local/share/applications",
    Path("/var/lib/flatpak/exports/share/applications"),
    HOME / ".local/share/flatpak/exports/share/applications",
]
ICON_ROOTS = [
    HOME / ".local/share/icons",
    HOME / ".local/share/flatpak/exports/share/icons",
    Path("/var/lib/flatpak/exports/share/icons"),
    Path("/usr/share/icons"),
]
ICON_THEMES = ["hicolor", "breeze", "breeze-dark"]
PIXMAPS = [Path("/usr/share/pixmaps")]


def installed_apps():
    """(icon name, app name) for every visible application launcher."""
    seen = {}
    for d in DESKTOP_DIRS:
        for f in sorted(d.glob("*.desktop")):
            c = configparser.ConfigParser(interpolation=None, strict=False)
            try:
                c.read(f, encoding="utf-8")
            except (configparser.Error, UnicodeDecodeError):
                continue
            if "Desktop Entry" not in c:
                continue
            e = c["Desktop Entry"]
            if e.get("Type") != "Application" or e.get("NoDisplay", "false").lower() == "true":
                continue
            icon = e.get("Icon", "").strip()
            if icon and not icon.startswith("/"):
                seen.setdefault(icon, e.get("Name", icon))
    return seen


def _size_of(path):
    for part in reversed(path.parts):
        m = re.fullmatch(r"(\d+)x\d+(@\d)?|(\d+)", part)
        if m:
            return int(m[1] or m[3])
    return 0


def _best_in(bases, name):
    best, best_score = None, -1
    for base in bases:
        if not base.is_dir():
            continue
        for ext in ("svg", "png"):
            for p in base.glob(f"**/{name}.{ext}"):
                if "symbolic" in str(p):
                    continue
                score = 100000 if ext == "svg" else _size_of(p)
                if score > best_score:
                    best, best_score = p, score
    return best


def find_icon(name):
    """The app's own icon file: hicolor first, then pixmaps, then Breeze.

    In each place a scalable SVG wins over PNGs, then the largest PNG wins.
    """
    found = _best_in([r / "hicolor" for r in ICON_ROOTS], name)
    if found:
        return found
    for d in PIXMAPS:
        for ext in ("svg", "png"):
            p = d / f"{name}.{ext}"
            if p.exists():
                return p
    return _best_in([r / th for r in ICON_ROOTS for th in ICON_THEMES if th != "hicolor"], name)


_app = None


def _qt():
    global _app
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    from PySide6.QtGui import QGuiApplication
    if QGuiApplication.instance() is None:
        _app = QGuiApplication([])


def png_data_uri(path, px):
    """Rasterise an icon file to a square PNG and return it as a data URI."""
    _qt()
    from PySide6.QtCore import QBuffer, QByteArray, QIODevice, QRectF, Qt
    from PySide6.QtGui import QImage, QPainter
    from PySide6.QtSvg import QSvgRenderer
    img = QImage(px, px, QImage.Format_ARGB32_Premultiplied)
    img.fill(Qt.transparent)
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    p.setRenderHint(QPainter.SmoothPixmapTransform)
    if path.suffix == ".svg":
        r = QSvgRenderer(str(path))
        if not r.isValid():
            p.end()
            return None
        vb = r.viewBoxF()
        w, h = (vb.width(), vb.height()) if vb.width() > 0 else (1, 1)
        s = px / max(w, h)
        r.render(p, QRectF((px - w * s) / 2, (px - h * s) / 2, w * s, h * s))
    else:
        src = QImage(str(path))
        if src.isNull():
            p.end()
            return None
        src = src.scaled(px, px, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        p.drawImage((px - src.width()) // 2, (px - src.height()) // 2, src)
    p.end()
    ba = QByteArray()
    buf = QBuffer(ba)
    buf.open(QIODevice.WriteOnly)
    img.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(bytes(ba)).decode()


def entries(taken):
    """Catalog entries for every installed app icon the theme does not draw."""
    out = []
    for icon, _app_name in sorted(installed_apps().items()):
        if icon in taken:
            continue
        src = find_icon(icon)
        if src:
            out.append(("apps", icon, f"logo:{src}", "logo", []))
    return out
