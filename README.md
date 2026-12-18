# Neu Dark: KDE icon theme

A dark neumorphic icon theme: charcoal surfaces lit from above, with a magenta → violet → blue gradient for the parts that matter.

- **16 / 22 / 24 px**: line icons that follow the Plasma colour scheme (`ColorScheme-Text`). Places, devices and apps stay monochrome at these sizes. Status icons use the gradient only for levels and active states (battery charge, signal strength, volume, Bluetooth connected, night light on).
- **32 px and up**: raised charcoal tiles (apps, devices), folders with a glowing gradient tab and glyph (special folders only), round plates for session actions, and one gradient "primary" circle for the launcher.
- Any name the theme doesn't cover falls back to Breeze Dark (`Inherits=breeze-dark,breeze,hicolor`).

## Layout

| path | what |
|---|---|
| `src/glyphs.py` | every glyph, drawn on a 24×24 grid as `(role, svg)` pairs |
| `src/catalog.py` | icon names → glyph + large style + aliases; status names mapped by rule from Breeze's list |
| `build.py` | writes `NeuDark/` (SVGs, alias symlinks, size/HiDPI dir links, `index.theme`) |
| `preview.py` | contact sheet rendered with QtSvg, the renderer Plasma uses → `preview/` |

## Install

The theme folder `NeuDark/` is generated, not committed. It needs Python 3. Breeze Dark must be installed: the build reads its status-icon names, and the theme falls back to it.

```bash
git clone https://github.com/Gert-Steyn/neu-dark-icon-theme.git
cd neu-dark-icon-theme
python3 build.py
ln -sfn "$PWD/NeuDark" ~/.local/share/icons/NeuDark
/usr/lib/plasma-changeicons NeuDark   # or System Settings → Colors & Themes → Icons
```

After a rebuild, restart the panel to pick up changes: `systemctl --user restart plasma-plasmashell`.

`python3 preview.py` renders `preview/sheet.png` (needs PySide6).

![Preview](preview/sheet.png)

## Adding icons

1. Draw the glyph in `src/glyphs.py`. Use role `l` for the main lines and `a` for the accent, plus `d` (dim), `f` / `af` (fills) and `cut` (knock-out) where needed.
2. Add a line in `src/catalog.py`: `add(context, name, glyph, style, *aliases)`.
3. Run `build.py` and check the preview.

Use only plain SVG: no filters or masks. QtSvg drops them, so shadows and glows are stacked translucent copies.

## Roadmap

1. ✅ System: places, devices, system apps, session actions, tray status
2. System Settings categories (`preferences-*`)
3. Toolbar actions (`edit-*`, `document-*`, `go-*`, `view-*`, …)
4. Mimetypes
5. Common third-party apps
