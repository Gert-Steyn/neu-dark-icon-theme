# Neu Dark: KDE icon theme

Neu Dark is a dark neumorphic icon theme for KDE Plasma. The icons have charcoal surfaces with light from above. A magenta, violet and blue gradient shows the important parts.

## Description

The icon design changes with the icon size:

- **16 px to 24 px:** The icons are line icons. They use the text color of the Plasma color scheme (`ColorScheme-Text`). Places, devices and applications have one color at these sizes. Status icons use the gradient only for levels and active states. Examples are battery charge, signal strength and volume.
- **32 px and larger:** Applications and devices are on raised charcoal tiles. Special folders have a gradient tab and a gradient symbol. Session actions are on round plates. The application launcher is a gradient circle.

- **Applications from other developers:** The theme has its own line drawings for 47 applications, for example Steam, Discord, Spotify, Chrome and Obsidian. These drawings use the style of the theme. They are not copies of the logos. For other applications on your computer, the build script puts the icon of the application on a raised charcoal tile. The repository does not contain these icons. The build script makes them on your computer only.

## Two themes

The build script makes two themes. Select one of them in **System Settings > Colors & Themes > Icons**.

| Theme | Folder | Applications from other developers |
|---|---|---|
| Neu Dark | `NeuDark/` | Neu Dark line drawings on raised charcoal tiles. |
| Neu Dark (App Logos) | `NeuDark-Logos/` | The original icon of each application on a raised charcoal tile. |

Neu Dark (App Logos) contains only application icons. All other icons come from Neu Dark. Thus, you must install the two themes.

If the theme does not contain an icon, KDE Plasma uses the Breeze Dark icon (`Inherits=breeze-dark,breeze,hicolor`).

## Files

| File | Contents |
|---|---|
| `src/glyphs.py` | The glyphs. Each glyph is on a 24 × 24 grid as a list of `(role, svg)` pairs. |
| `src/catalog.py` | The icon names. Each name has a glyph, a large style and aliases. Rules find the status icon names in the Breeze name list. |
| `src/applogos.py` | Finds the applications on your computer that do not have a Neu Dark drawing. The build script puts the icon of each of these applications on a tile. |
| `src/mimes.py` | The file type rules. Each rule sorts Breeze file type names into one family. Each family has one icon. |
| `build.py` | The build script. It writes the SVG files, the alias links, the size folders and `index.theme` into `NeuDark/`. |
| `preview.py` | The preview script. It makes a contact sheet in `preview/`. It uses QtSvg, which is the same renderer as KDE Plasma. |

## Install the theme

Before you start, make sure that these items are on your computer:

- Python 3
- The Breeze Dark icon theme. The build script reads the status icon names from Breeze Dark.

NOTE: The repository does not contain the theme folders `NeuDark/` and `NeuDark-Logos/`. The build script makes these folders.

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

4. Make links to the two theme folders in your local icon folder:

   ```bash
   ln -sfn "$PWD/NeuDark" ~/.local/share/icons/NeuDark
   ```

   ```bash
   ln -sfn "$PWD/NeuDark-Logos" ~/.local/share/icons/NeuDark-Logos
   ```

5. Apply one of the themes. For the Neu Dark drawings, use this command:

   ```bash
   /usr/lib/plasma-changeicons NeuDark
   ```

   For the original application icons on tiles, use this command:

   ```bash
   /usr/lib/plasma-changeicons NeuDark-Logos
   ```

   You can also apply a theme in **System Settings > Colors & Themes > Icons**.

## Update the theme after a change

Do these steps after you change the source files. Also do these steps after you install a new application. If the theme does not have a drawing for the application, the build script puts its icon on a tile.

1. Build the theme again:

   ```bash
   python3 build.py
   ```

2. Restart the Plasma panel:

   ```bash
   systemctl --user restart plasma-plasmashell
   ```

NOTE: To keep the original icons of applications that do not have a Neu Dark drawing, build the theme with `python3 build.py --no-app-logos`. This option does not make the Neu Dark (App Logos) theme.

## Make a preview

NOTE: The preview script uses PySide6. Make sure that PySide6 is on your computer.

1. Run the preview script:

   ```bash
   python3 preview.py
   ```

2. Open `preview/sheet.png`.

The preview does not show the application icons on tiles. To show the Neu Dark (App Logos) icons, run `python3 preview.py --theme NeuDark-Logos --only apps --out preview/apps-local.png`.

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
5. Icons for applications from other developers. The theme has its own drawings for 47 applications. The build script puts the icon of each other application on a raised charcoal tile. This phase is complete.

## Trademarks

All application names, logos and trademarks are the property of their owners. The Neu Dark icons for these applications are new drawings in the style of the theme. They show which application an icon opens. They do not show that the owners support this theme.
