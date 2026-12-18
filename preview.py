#!/usr/bin/env python3
"""Render a contact sheet of the built theme with Qt's own SVG renderer
(the same one Plasma uses), so what you see here is what KDE will draw.

    python3 preview.py [--theme NeuDark] [--out preview/sheet.png] [--bg #292c31]
    python3 preview.py --theme NeuDark-Logos --only apps --out preview/apps-local.png
"""

import argparse
import os
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtCore import QRectF, Qt  # noqa: E402
from PySide6.QtGui import QColor, QFont, QGuiApplication, QImage, QPainter  # noqa: E402
from PySide6.QtSvg import QSvgRenderer  # noqa: E402

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

SECTIONS = [("places", "Places"), ("devices", "Devices"), ("apps", "Apps"), ("preferences", "System Settings"),
            ("actions", "Session & actions"), ("status", "Status (tray)"),
            ("mimetypes", "File types")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme", default=str(ROOT / "NeuDark"))
    ap.add_argument("--out", default=str(ROOT / "preview" / "sheet.png"))
    ap.add_argument("--bg", default="#292c31")
    ap.add_argument("--only", help="comma separated contexts")
    ap.add_argument("--max", type=int, default=0, help="max icons per section (0 = all)")
    ap.add_argument("--app-logos", action="store_true",
                    help="include the locally wrapped third-party app logos (keep that image out of git)")
    a = ap.parse_args()
    app = QGuiApplication(sys.argv)  # noqa: F841
    theme = Path(a.theme)

    rows = []
    want = set(a.only.split(",")) if a.only else None
    for ctx, title in SECTIONS:
        if want and ctx not in want:
            continue
        names = [n for c, n, *_ in build.entries(app_logos=a.app_logos) if c == ctx]
        if a.max:
            names = names[: a.max]
        rows.append((ctx, title, names))

    S = 2  # render at 2x
    cell_w, cell_h, cols, pad = 132, 132, 10, 28
    height = pad
    for _, _, names in rows:
        height += 44 + ((len(names) + cols - 1) // cols) * cell_h + 16
    width = pad * 2 + cols * cell_w
    img = QImage(width * S, height * S, QImage.Format_ARGB32)
    img.fill(QColor(a.bg))
    p = QPainter(img)
    p.scale(S, S)
    p.setRenderHint(QPainter.Antialiasing)
    light = QColor(a.bg).lightness() > 128
    fg, muted = (QColor("#1b1d21"), QColor("#5d636c")) if light else (QColor("#f4f5f7"), QColor("#9097a1"))
    y = pad
    for ctx, title, names in rows:
        f = QFont("Montserrat", 13)
        f.setWeight(QFont.DemiBold)
        p.setFont(f)
        p.setPen(fg)
        p.drawText(pad, y + 22, title.upper())
        y += 44
        for i, n in enumerate(names):
            x = pad + (i % cols) * cell_w
            yy = y + (i // cols) * cell_h
            for size, sub, ox, oy in ((64, "64", 34, 6), (22, "22", 6, 6), (16, "16", 10, 40)):
                path = theme / ctx / sub / f"{n}.svg"
                if not path.exists():  # a variant theme inherits the rest from NeuDark
                    path = ROOT / "NeuDark" / ctx / sub / f"{n}.svg"
                r = QSvgRenderer(str(path))
                if not r.isValid():
                    print("invalid", path)
                    continue
                r.render(p, QRectF(x + ox, yy + oy, size, size))
            fl = QFont("Montserrat", 7)
            p.setFont(fl)
            p.setPen(muted)
            p.drawText(QRectF(x, yy + 78, cell_w - 6, 40), Qt.AlignHCenter | Qt.TextWordWrap, n)
        y += ((len(names) + cols - 1) // cols) * cell_h + 16
    p.end()
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    img.save(a.out)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
