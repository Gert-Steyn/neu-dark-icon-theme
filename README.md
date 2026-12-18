# Neu Dark: KDE icon theme

Neu Dark is a dark neumorphic icon theme for KDE Plasma. The icons have charcoal surfaces with light from above. A magenta, violet and blue gradient shows the important parts.

## Description

The icon design changes with the icon size:

- **16 px to 24 px:** The icons are line icons. They use the text color of the Plasma color scheme (`ColorScheme-Text`). Places, devices and applications have one color at these sizes. Status icons use the gradient only for levels and active states. Examples are battery charge, signal strength and volume.
- **32 px and larger:** Applications and devices are on raised charcoal tiles. Special folders have a gradient tab and a gradient symbol. Session actions are on round plates. The application launcher is a gradient circle.

- **Applications from other developers:** The build script finds the applications on your computer. It puts the icon of each application on a raised charcoal tile. At 16 px and 22 px, the icon has no tile. The repository does not contain these icons. The build script makes them on your computer only.

If the theme does not contain an icon, KDE Plasma uses the Breeze Dark icon (`Inherits=breeze-dark,breeze,hicolor`).

## Files

| File | Contents |
|---|---|
| `src/glyphs.py` | The glyphs. Each glyph is on a 24 × 24 grid as a list of `(role, svg)` pairs. |
| `src/catalog.py` | The icon names. Each name has a glyph, a large style and aliases. Rules find the status icon names in the Breeze name list. |
| `src/applogos.py` | Finds the applications on your computer and their icons. The build script puts each icon on a tile. |
| `src/mimes.py` | The file type rules. Each rule sorts Breeze file type names into one family. Each family has one icon. |
| `build.py` | The build script. It writes the SVG files, the alias links, the size folders and `index.theme` into `NeuDark/`. |
| `preview.py` | The preview script. It makes a contact sheet in `preview/`. It uses QtSvg, which is the same renderer as KDE Plasma. |

## Install the theme

Before you start, make sure that these items are on your computer:

- Python 3
- The Breeze Dark icon theme. The build script reads the status icon names from Breeze Dark.

NOTE: The repository does not contain the theme folder `NeuDark/`. The build script makes this folder.

1. Clone the repository:

   ```bash
   git clone https://github.com/Gert-Steyn/neu-dark-icon-theme.git
   ```

2. Go to the repository folder:

   ```bash
   cd neu-dark-icon-theme
   ```

3. Build the theme:

   ```bash
   python3 build.py
   ```

4. Make a link to the theme folder in your local icon folder:

   ```bash
   ln -sfn "$PWD/NeuDark" ~/.local/share/icons/NeuDark
   ```

5. Apply the theme:

   ```bash
   /usr/lib/plasma-changeicons NeuDark
   ```

   You can also apply the theme in **System Settings > Colors & Themes > Icons**.

## Update the theme after a change

Do these steps after you change the source files. Also do these steps after you install a new application, to put its icon on a tile.

1. Build the theme again:

   ```bash
   python3 build.py
   ```

2. Restart the Plasma panel:

   ```bash
   systemctl --user restart plasma-plasmashell
   ```

NOTE: To keep the original icons of applications from other developers, build the theme with `python3 build.py --no-app-logos`.

## Make a preview

NOTE: The preview script uses PySide6. Make sure that PySide6 is on your computer.

1. Run the preview script:

   ```bash
   python3 preview.py
   ```

2. Open `preview/sheet.png`.

The preview does not show the application icons from other developers. To show them, run `python3 preview.py --app-logos --out preview/apps-local.png`.

CAUTION: Do not add `preview/apps-local.png` to the repository. It contains the logos of other companies.

![Preview of the Neu Dark icons](preview/sheet.png)

## Add an icon

CAUTION: Use only plain SVG. Do not use filters or masks. QtSvg does not show filters or masks. If you use them, the icons are incorrect in KDE Plasma.

NOTE: The theme does not use filters for shadows and glows. It uses layers of translucent copies.

1. Draw the glyph in `src/glyphs.py`. Use these roles:
   - `l`: the main lines
   - `a`: the accent
   - `d`: the dim parts
   - `f` and `af`: the fills
   - `cut`: the knock-out lines
2. Add a line to `src/catalog.py`:

   ```python
   add(context, name, glyph, style, *aliases)
   ```

3. Build the theme:

   ```bash
   python3 build.py
   ```

4. Make a preview and examine the new icon.

## Plan

The work has these phases:

1. System icons: places, devices, system applications, session actions and tray status. This phase is complete.
2. System Settings icons: modules, categories and Info Center pages (`preferences-*`). This phase is complete.
3. Toolbar action icons (`edit-*`, `document-*`, `view-*`, `media-*`, `format-*`). The set contains the names that two or more installed programs use. This phase is complete.
4. File type icons (`mimetypes`). Rules sort each file type into one of 38 families. All 1112 file types in the MIME database use a Neu Dark icon. This phase is complete.
5. Icons for applications from other developers. The build script puts the original icon of each installed application on a raised charcoal tile. This phase is complete.
