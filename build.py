#!/usr/bin/env python3
"""Build the Neu Dark KDE icon themes into ./NeuDark and ./NeuDark-Logos.

    python3 build.py            # build both themes
    python3 build.py --large-scheme grad-accent   # try the other tile colouring

Small sizes (16/22/24) are monochrome line icons that follow the Plasma
colour scheme; status icons keep gradient accents for levels and active
states. Sizes 32 and up use raised charcoal tiles, folders and plates with
gradient glyphs. Only plain SVG features QtSvg renders are used (no
filters): shadows and glows are stacked translucent copies.
"""

import argparse
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from glyphs import resolve  # noqa: E402
import catalog  # noqa: E402
import mimes  # noqa: E402
import applogos  # noqa: E402

APP_LOGOS = True

THEME_DIR = "NeuDark"
THEME_NAME = "Neu Dark"
LOGOS_DIR = "NeuDark-Logos"
LOGOS_NAME = "Neu Dark (App Logos)"
COMMENT = "Dark neumorphic icons: charcoal surfaces, magenta to blue gradient accents"

PINK, VIOLET, BLUE = "#dc5cff", "#8b52ff", "#2a6bff"
TEXT, BG = "#f4f5f7", "#292c31"

CONTEXTS = {"places": "Places", "devices": "Devices", "status": "Status",
            "apps": "Applications", "actions": "Actions",
            "preferences": "Applications", "mimetypes": "MimeTypes"}
# contexts whose small icons keep gradient accents
SMALL_ACCENT = {"status"}

SMALL_SW = {16: 2.1, 22: 1.8}
LARGE_REAL = 64
SMALL_LINKS = {24: 22}
LARGE_LINKS = [32, 48, 96, 128, 256]
SCALED = [16, 22, 24, 32]


def grad_stops(op=1.0):
    o = f' stop-opacity="{op}"' if op != 1.0 else ""
    return (f'<stop offset="0" stop-color="{PINK}"{o}/><stop offset=".5" stop-color="{VIOLET}"{o}/>'
            f'<stop offset="1" stop-color="{BLUE}"{o}/>')


def with_attrs(markup, attrs):
    """Insert attributes into the first tag of a one-element fragment."""
    return re.sub(r"^<(\w+)", lambda m: f"<{m[1]} {attrs}", markup, count=1)


# ------------------------------------------------------------------ small ---
def small_svg(elems, px, sw, accent=True, primary=False):
    out = []
    if primary:
        out.append(f'<circle cx="12" cy="12" r="11" style="fill:url(#g);stroke:none"/>')
        out.append('<g transform="translate(12 12) scale(.62) translate(-12 -12)">')
        for role, m in elems:
            if role in ("af", "f"):
                out.append(with_attrs(m, f'style="fill:{TEXT};stroke:none"'))
            elif role != "cut":
                op = ";stroke-opacity:.45" if role == "d" else ""
                out.append(with_attrs(m, f'style="fill:none;stroke:{TEXT};stroke-width:{sw * 1.35}{op}"'))
        out.append("</g>")
    else:
        for role, m in elems:
            if role == "l" or (role == "a" and not accent):
                s = 'class="ColorScheme-Text" style="fill:none;stroke:currentColor"'
            elif role == "a":
                s = 'style="fill:none;stroke:url(#g)"'
            elif role == "d":
                s = 'class="ColorScheme-Text" style="fill:none;stroke:currentColor;stroke-opacity:.3"'
            elif role == "f" or (role == "af" and not accent):
                s = 'class="ColorScheme-Text" style="fill:currentColor;stroke:none"'
            elif role == "af":
                s = 'style="fill:url(#g);stroke:none"'
            elif role == "cut":
                s = (f'class="ColorScheme-Background" style="fill:currentColor;stroke:currentColor;'
                     f'stroke-width:{sw + 1.8}"')
            else:
                raise ValueError(role)
            out.append(with_attrs(m, s))
    body = "\n  ".join(out)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{px}" height="{px}" viewBox="0 0 24 24">
 <defs>
  <style id="current-color-scheme" type="text/css">.ColorScheme-Text {{ color:{TEXT}; }} .ColorScheme-Background {{ color:{BG}; }}</style>
  <linearGradient id="g" gradientUnits="userSpaceOnUse" x1="18" y1="5" x2="6" y2="19">{grad_stops()}</linearGradient>
 </defs>
 <g stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">
  {body}
 </g>
</svg>
'''


# ------------------------------------------------------------------ large ---
SURF_TOP, SURF_BTM = "#3c4048", "#26292e"
CUT = "#2e3136"


def shadows(shape, dy=1.6, layers=6, spread=1.1, op=0.055, contact=0.45):
    """Soft drop shadow: stacked, translucent, growing copies of a shape."""
    out = [with_attrs(shape, f'transform="translate(0 {dy})" style="fill:#000;fill-opacity:{contact};stroke:none"')]
    for i in range(1, layers + 1):
        s = i * spread
        out.append(with_attrs(shape, f'transform="translate(0 {dy + s * 0.9:.2f})" '
                                     f'style="fill:#000;fill-opacity:{op};stroke:#000;stroke-opacity:{op};'
                                     f'stroke-width:{2 * s:.2f};stroke-linejoin:round"'))
    return out


def raised(shape, y0, y1, ids):
    """Shadow + charcoal surface + top rim highlight for one shape."""
    out = shadows(shape)
    out.append(with_attrs(shape, f'style="fill:url(#{ids}s);stroke:none"'))
    out.append(with_attrs(shape, f'style="fill:none;stroke:url(#{ids}r);stroke-width:1"'))
    defs = (f'<linearGradient id="{ids}s" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}">'
            f'<stop offset="0" stop-color="{SURF_TOP}"/><stop offset="1" stop-color="{SURF_BTM}"/></linearGradient>'
            f'<linearGradient id="{ids}r" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}">'
            f'<stop offset="0" stop-color="#fff" stop-opacity=".2"/>'
            f'<stop offset=".35" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    return out, defs


def glyph_group(elems, cx, cy, scale, sw, scheme, white=False):
    """Glyph on a charcoal surface, with a soft violet glow under gradient parts."""
    roles = {r for r, _ in elems}
    single = not ({"l", "f"} & roles) or not ({"a", "af"} & roles)

    def paint(role):
        if white:
            return {"l": "w", "a": "w", "f": "wf", "af": "wf", "d": "dim", "cut": "cut"}[role]
        if role in ("d", "cut"):
            return {"d": "dim", "cut": "cut"}[role]
        main = role in ("l", "f")
        if single or (scheme == "grad-main") == main:
            return "gf" if role in ("f", "af") else "g"
        return "wf" if role in ("f", "af") else "w"

    glow, top = [], []
    for role, m in elems:
        p = paint(role)
        if p in ("g", "gf") and not white:
            for extra, op in ((5.5, 0.09), (2.6, 0.2)):
                fill = f"fill:{VIOLET};fill-opacity:{op}" if p == "gf" else "fill:none"
                glow.append(with_attrs(m, f'style="{fill};stroke:{VIOLET};stroke-opacity:{op};'
                                          f'stroke-width:{sw + extra}"'))
        style = {
            "g": "fill:none;stroke:url(#gg)",
            "gf": "fill:url(#gg);stroke:none",
            "w": f"fill:none;stroke:{TEXT}",
            "wf": f"fill:{TEXT};stroke:none",
            "dim": f"fill:none;stroke:{TEXT};stroke-opacity:{.4 if white else .2}",
            "cut": f"fill:{CUT};stroke:{CUT};stroke-width:{sw + 1.8}",
        }[p]
        top.append(with_attrs(m, f'style="{style}"'))
    return (f'<g transform="translate({cx} {cy}) scale({scale}) translate(-12 -12)" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">\n   '
            + "\n   ".join(glow + top) + "\n  </g>")


FOLDER_BACK = '<path d="M7 15a4 4 0 0 1 4-4h11.2a3 3 0 0 1 2.2 1l2.6 3H53a4 4 0 0 1 4 4v26H7z"/>'
FOLDER_FRONT = '<rect x="6" y="21" width="52" height="35" rx="7.5"/>'
FOLDER_FRONT_OPEN = ('<path d="M12.8 25h43.4a3 3 0 0 1 2.9 3.7l-5.6 23.6a4 4 0 0 1-3.9 3.1H7.8'
                     'a3 3 0 0 1-2.9-3.7l4-23.6A4 4 0 0 1 12.8 25z"/>')


def large_svg(elems, style, scheme, name):
    defs = [f'<linearGradient id="gg" gradientUnits="userSpaceOnUse" x1="18" y1="5" x2="6" y2="19">'
            f'{grad_stops()}</linearGradient>']
    body = []
    if style == "tile":
        shape = '<rect x="8" y="6" width="48" height="48" rx="14"/>'
        parts, d = raised(shape, 6, 54, "t")
        body += parts
        defs.append(d)
        body.append(glyph_group(elems, 32, 30, 1.3, 1.9, scheme))
    elif style == "plate":
        shape = '<circle cx="32" cy="30" r="24"/>'
        parts, d = raised(shape, 6, 54, "t")
        body += parts
        defs.append(d)
        body.append(glyph_group(elems, 32, 30, 1.3, 1.9, scheme))
    elif style == "primary":
        defs.append(f'<linearGradient id="pg" gradientUnits="userSpaceOnUse" x1="52" y1="8" x2="12" y2="52">'
                    f'{grad_stops()}</linearGradient>'
                    f'<linearGradient id="pr" gradientUnits="userSpaceOnUse" x1="0" y1="6" x2="0" y2="54">'
                    f'<stop offset="0" stop-color="#fff" stop-opacity=".45"/>'
                    f'<stop offset=".4" stop-color="#fff" stop-opacity="0"/></linearGradient>')
        for r, dy, op in ((30, 6, 0.06), (28, 5, 0.08), (26.5, 4, 0.12), (25, 3, 0.18)):
            body.append(f'<circle cx="32" cy="{30 + dy}" r="{r}" style="fill:{VIOLET};fill-opacity:{op}"/>')
        body.append('<circle cx="32" cy="30" r="24" style="fill:url(#pg)"/>')
        body.append('<circle cx="32" cy="30" r="23.5" style="fill:none;stroke:url(#pr);stroke-width:1"/>')
        body.append(glyph_group(elems, 32, 30, 1.25, 2.0, scheme, white=True))
    elif style == "doc":
        sheet = '<path d="M17 5h21l12 12v35a5 5 0 0 1-5 5H17a5 5 0 0 1-5-5V10a5 5 0 0 1 5-5z"/>'
        parts, d = raised(sheet, 5, 57, "d")
        body += parts
        defs.append(d)
        defs.append('<linearGradient id="fold" gradientUnits="userSpaceOnUse" x1="38" y1="5" x2="48" y2="15">'
                    '<stop offset="0" stop-color="#4b5058"/><stop offset="1" stop-color="#33363c"/></linearGradient>')
        body.append('<path d="M38 5v8a4 4 0 0 0 4 4h8" style="fill:#000;fill-opacity:.25;stroke:none" '
                    'transform="translate(-.6 1.2)"/>')
        body.append('<path d="M38 5v8a4 4 0 0 0 4 4h8z" style="fill:url(#fold);stroke:none"/>')
        if elems:
            body.append(glyph_group(elems, 31, 36, 0.95, 2.1, "grad-accent"))
    elif style == "folder":
        special = bool(elems)
        defs.append('<linearGradient id="fb" gradientUnits="userSpaceOnUse" x1="0" y1="11" x2="0" y2="45">'
                    '<stop offset="0" stop-color="#3a3e45"/><stop offset="1" stop-color="#202226"/></linearGradient>'
                    '<linearGradient id="fbr" gradientUnits="userSpaceOnUse" x1="0" y1="11" x2="0" y2="20">'
                    '<stop offset="0" stop-color="#fff" stop-opacity=".22"/>'
                    '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
        body += shadows(FOLDER_BACK, dy=1.0, layers=3, op=0.05, contact=0.3)
        body.append(with_attrs(FOLDER_BACK, 'style="fill:url(#fb)"'))
        body.append(with_attrs(FOLDER_BACK, 'style="fill:none;stroke:url(#fbr);stroke-width:1"'))
        if special:
            body.append(f'<rect x="11" y="13" width="10" height="2.4" rx="1.2" '
                        f'style="fill:{VIOLET};fill-opacity:.25;stroke:{VIOLET};stroke-opacity:.25;stroke-width:2.4"/>')
            body.append('<rect x="11" y="13" width="10" height="2.4" rx="1.2" style="fill:url(#tab)"/>')
            defs.append(f'<linearGradient id="tab" gradientUnits="userSpaceOnUse" x1="21" y1="0" x2="11" y2="0">'
                        f'{grad_stops()}</linearGradient>')
        else:
            body.append('<rect x="11" y="13" width="10" height="2.4" rx="1.2" style="fill:#15171a"/>')
            body.append('<path d="M12.2 15.9h7.6" style="stroke:#fff;stroke-opacity:.07;stroke-width:.8;'
                        'stroke-linecap:round"/>')
        front = FOLDER_FRONT_OPEN if name == "folder-open" else FOLDER_FRONT
        parts, d = raised(front, 21, 56, "f")
        body += parts
        defs.append(d)
        if special:
            body.append(glyph_group(elems, 32, 39, 0.9, 2.3, scheme))
    else:
        raise ValueError(style)
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">\n <defs>\n  '
            + "\n  ".join(defs) + "\n </defs>\n " + "\n ".join(body) + "\n</svg>\n")


# ------------------------------------------------------------------ build ---
def entries(app_logos=None):
    base = catalog.ENTRIES + catalog.status_entries()
    taken = {n for _, name, _, _, al in base for n in [name] + al}
    base = base + mimes.mime_entries(taken)
    if APP_LOGOS if app_logos is None else app_logos:
        taken = {n for _, name, _, _, al in base for n in [name] + al}
        base = base + applogos.entries(taken)
    return base


# ------------------------------------------------------------ app logos ---
def logo_small_svg(uri, px):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{px}" height="{px}" viewBox="0 0 24 24">\n'
            f' <image x="1" y="1" width="22" height="22" xlink:href="{uri}"/>\n</svg>\n')


def logo_tile_svg(uri):
    shape = '<rect x="8" y="6" width="48" height="48" rx="14"/>'
    parts, d = raised(shape, 6, 54, "t")
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            'width="64" height="64" viewBox="0 0 64 64">\n <defs>\n  ' + d + '\n </defs>\n '
            + "\n ".join(parts)
            + f'\n <image x="16.5" y="14.5" width="31" height="31" xlink:href="{uri}"/>\n</svg>\n')


def write_svg(path, svg):
    if path.is_symlink() or path.exists():
        raise SystemExit(f"refusing to overwrite {path}")
    path.write_text(svg)


def write_link(dirpath, alias, target):
    p = dirpath / f"{alias}.svg"
    if p.exists() or p.is_symlink():
        return False
    p.symlink_to(target)
    return True


def write_logo(out, ctx, name, src):
    """The app's own icon: alone at 16/22 px, on a raised tile at 32 px and up."""
    small_uri, large_uri = applogos.png_data_uri(src, 44), applogos.png_data_uri(src, 128)
    if not (small_uri and large_uri):
        return False
    for px in SMALL_SW:
        d = out / ctx / str(px)
        d.mkdir(parents=True, exist_ok=True)
        write_svg(d / f"{name}.svg", logo_small_svg(small_uri, px))
    d64 = out / ctx / str(LARGE_REAL)
    d64.mkdir(parents=True, exist_ok=True)
    write_svg(d64 / f"{name}.svg", logo_tile_svg(large_uri))
    return True


def build_logos(out):
    """The "App Logos" theme: only app icons, and Neu Dark for everything else.

    For each redrawn third-party app it shows the app's own icon on a tile.
    Names with no icon file on this computer fall through to Neu Dark.
    """
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    n = 0
    for name in dict.fromkeys(catalog.THIRD_PARTY):
        src = applogos.find_icon(name)
        if src and write_logo(out, "apps", name, src):
            n += 1
    link_sizes(out)
    write_index(out, LOGOS_NAME, f"{COMMENT}. Applications use their own icons on tiles.",
                f"{THEME_DIR},breeze-dark,breeze,hicolor")
    return n


def build(out, scheme):
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    count = {"icons": 0, "aliases": 0}
    seen = set()
    for ctx, name, gkey, style, aliases in entries():
        if name in seen:
            raise SystemExit(f"duplicate icon name: {name} ({ctx}) is already an icon or alias")
        if style == "logo":
            if write_logo(out, ctx, name, Path(gkey.removeprefix("logo:"))):
                count["logos"] = count.get("logos", 0) + 1
                seen.add(name)
            continue  # no -symbolic aliases: the app's own symbolic icon still applies
        if gkey:
            elems = resolve(gkey)
        elif style == "doc":
            elems = resolve("file")
        else:
            elems = resolve("folder" if name == "folder" else "folder-open")
        accent = ctx in SMALL_ACCENT
        primary = style == "primary"
        for px, sw in SMALL_SW.items():
            d = out / ctx / str(px)
            d.mkdir(parents=True, exist_ok=True)
            write_svg(d / f"{name}.svg", small_svg(elems, px, sw, accent, primary))
        d64 = out / ctx / str(LARGE_REAL)
        d64.mkdir(parents=True, exist_ok=True)
        if style == "line":
            svg = small_svg(elems, 64, 1.8, accent, primary)
        else:
            svg = large_svg(elems if gkey else [], style, scheme, name)
        write_svg(d64 / f"{name}.svg", svg)
        count["icons"] += 1
        seen.add(name)

        names = [name] + [a for a in aliases if a not in seen]
        seen.update(names)
        for px in list(SMALL_SW) + [LARGE_REAL]:
            d = out / ctx / str(px)
            for a in names[1:]:
                count["aliases"] += write_link(d, a, f"{name}.svg")
            for n in names:
                # -symbolic always resolves to the monochrome line design
                target = f"{n}.svg" if px != LARGE_REAL else f"../22/{n}.svg"
                count["aliases"] += write_link(d, f"{n}-symbolic", target)

    link_sizes(out)
    write_index(out)
    return count


def link_sizes(out):
    """Size directories that reuse another one, and HiDPI scale directories."""
    for ctx in CONTEXTS:
        base = out / ctx
        if not base.exists():
            continue
        for px, src in SMALL_LINKS.items():
            (base / str(px)).symlink_to(str(src))
        for px in LARGE_LINKS:
            (base / str(px)).symlink_to(str(LARGE_REAL))
        for px in SCALED:
            for sc in (2, 3):
                (base / f"{px}@{sc}x").symlink_to(str(px))


def write_index(out, name=THEME_NAME, comment=COMMENT, inherits="breeze-dark,breeze,hicolor"):
    dirs, scaled, sections = [], [], []
    sizes = sorted(set(SMALL_SW) | set(SMALL_LINKS) | {LARGE_REAL} | set(LARGE_LINKS))
    for ctx, ctxname in CONTEXTS.items():
        if not (out / ctx).exists():
            continue
        for px in sizes:
            dirs.append(f"{ctx}/{px}")
            sections.append(f"[{ctx}/{px}]\nSize={px}\nContext={ctxname}\nType=Fixed\n")
        for px in SCALED:
            for sc in (2, 3):
                scaled.append(f"{ctx}/{px}@{sc}x")
                sections.append(f"[{ctx}/{px}@{sc}x]\nSize={px}\nScale={sc}\nContext={ctxname}\nType=Fixed\n")
    head = f"""[Icon Theme]
Name={name}
Comment={comment}
Inherits={inherits}
Example=folder
FollowsColorScheme=true
DisplayDepth=32

DesktopDefault=48
DesktopSizes=16,22,32,48,64,128,256
ToolbarDefault=22
ToolbarSizes=16,22,32,48
MainToolbarDefault=22
MainToolbarSizes=16,22,32,48
SmallDefault=16
SmallSizes=16,22,32,48
PanelDefault=48
PanelSizes=16,22,32,48,64,128,256
DialogDefault=32
DialogSizes=16,22,32,48,64,128,256

KDE-Extensions=.svg

Directories={",".join(dirs)}
ScaledDirectories={",".join(scaled)}

"""
    (out / "index.theme").write_text(head + "\n".join(sections))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / THEME_DIR))
    ap.add_argument("--logos-out", default=str(ROOT / LOGOS_DIR))
    ap.add_argument("--no-app-logos", action="store_true",
                    help="do not put any app's own icon on a tile, and skip the App Logos theme")
    ap.add_argument("--large-scheme", default="grad-main", choices=["grad-main", "grad-accent"],
                    help="on tiles, paint the main lines (grad-main) or only the accents (grad-accent) "
                         "with the gradient; the rest is white")
    a = ap.parse_args()
    APP_LOGOS = not a.no_app_logos
    c = build(Path(a.out), a.large_scheme)
    print(f"built {c['icons']} icons + {c.get('logos', 0)} app logos + {c['aliases']} aliases into {a.out}")
    if APP_LOGOS:
        n = build_logos(Path(a.logos_out))
        print(f"built {n} app logo icons into {a.logos_out}")
