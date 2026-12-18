"""Phase 4: file type (mimetype) icons.

Plasma looks up the specific icon name first (application-x-tar); if our
theme lacks it, Breeze Dark has it and wins. So every Breeze mimetype name
is mapped here to one of a few dozen families, and the family icon gets
all of those names as aliases.
"""

import re
from pathlib import Path

# family -> (canonical icon name, glyph key; None = blank sheet)
FAMILIES = {
    "generic": ("unknown", None),
    "template": ("text-x-generic-template", "file-template"),
    "text": ("text-x-generic", "text-lines"),
    "document": ("x-office-document", "doc-lines"),
    "book": ("application-pdf", "book"),
    "spreadsheet": ("x-office-spreadsheet", "sheet-grid"),
    "presentation": ("x-office-presentation", "slide"),
    "drawing": ("x-office-drawing", "icons"),
    "image": ("image-x-generic", "pictures"),
    "vector": ("image-svg+xml", "bezier"),
    "audio": ("audio-x-generic", "music"),
    "video": ("video-x-generic", "videos"),
    "archive": ("application-x-archive", "zipper"),
    "package": ("package-x-generic", "cube"),
    "executable": ("application-x-executable", "gear"),
    "library": ("application-x-sharedlib", "puzzle"),
    "windows": ("application-x-ms-dos-executable", "windows-exe"),
    "script": ("text-x-script", "prompt"),
    "code": ("text-x-source", "code"),
    "web": ("text-html", "globe"),
    "data": ("application-json", "braces"),
    "config": ("text-x-config", "sliders"),
    "markdown": ("text-markdown", "markdown"),
    "diff": ("text-x-patch", "diff"),
    "font": ("font-x-generic", "font"),
    "disc": ("application-x-cd-image", "optical"),
    "disk": ("application-x-raw-disk-image", "harddisk"),
    "database": ("application-x-sqlite3", "database"),
    "key": ("application-pgp-keys", "key"),
    "calendar": ("x-office-calendar", "calendar"),
    "contact": ("x-office-address-book", "contact"),
    "mail": ("message-rfc822", "mail"),
    "torrent": ("application-x-bittorrent", "download"),
    "launcher": ("application-x-desktop", "apps-grid"),
    "palette": ("application-x-theme", "palette"),
    "model": ("model-x-generic", "cube"),
    "trash": ("application-x-trash", "trash"),
    "phone": ("application-vnd.android.package-archive", "phone"),
}

# first match wins; tested against the full icon name
RULES = [
    ("template", r"(template|zerosize|^none$)"),
    ("trash", r"x-trash"),
    ("phone", r"android"),
    ("markdown", r"markdown"),
    ("diff", r"(diff|patch)$"),
    ("torrent", r"(torrent|x-nzb|x-kgetlist)"),
    ("calendar", r"(x-office-calendar|text-calendar|vcalendar|text-ics|x-kplato)"),
    ("contact", r"(vcard|address-?book|x-vcf|x-office-contact)"),
    ("mail", r"(^message|^multipart|mbox|mail|rfc822|x-mimearchive|msoutlook)"),
    ("key", r"(pgp|gpg|x509|pkcs|pem$|cert|-key|keyring|keygroup|kwallet|keepass|ssh|x-java-keystore|^encrypted$)"),
    ("database", r"(sqlite|database|x-dbf|ms-?access|-base$|kexi|sql$)"),
    ("windows", r"(ms-dos-executable|msdownload|x-msi$|x-ms-shortcut|x-dosexec|x-msdos|x-wine)"),
    ("package", r"(\bdeb$|x-deb|x-rpm|rpm$|flatpak|snap|appimage|x-java-archive|jar$|x-xpinstall|x-ipk|"
                r"x-gem|x-kpackage|plasma|x-kde-plasmoid|x-arch-pkg|x-pkg|x-source-rpm|msix|appx|"
                r"x-qml-package|addon|libreoffice-extension|openofficeorg.extension|package)"),
    ("disc", r"(^x-content|cd-image|iso$|\biso|x-cue|x-toc|x-nrg|cdrom|dvd-image|bluray|x-cdrdao|x-gamecube|-disc|x-k3b|x-cda)"),
    ("disk", r"(raw-disk|vdi|vmdk|qcow|qemu-disk|vhd|virtualbox|x-vbox|apple-diskimage|x-img|disk-image)"),
    ("book", r"(pdf|epub|djvu|postscript|x-dvi|dvi$|mobipocket|fictionbook|x-cb[rtz7a]|comic|ebook|x-xps|oxps|x-chm|viewps)"),
    ("archive", r"(zip|tar$|-tar|7z|rar|bzip|gzip|x-xz|lzma|lzip|zstd|compress|archive|cpio|arj|lha|"
                r"x-ace|cab|x-ar$|lzh|zoo|stuffit|x-lz4|x-lrzip|x-brotli|squashfs|ms-wim)"),
    ("font", r"(^font-|-font|ttf|otf|woff|x-pcf|x-bdf|type1|x-font)"),
    ("palette", r"(theme|colorscheme|icc|gimp-palette|x-kde-colors|x-gpl$|color)"),
    ("launcher", r"(x-desktop|x-kde-.*desktop|desktop-entry)"),
    ("library", r"(sharedlib|x-object|x-sharedlib|x-archive-library|x-static|x-dll|x-core)"),
    ("executable", r"(executable|x-elf|x-mach|x-pie|x-wasm)"),
    ("model", r"(^model-|x-blender|stl$|x-3ds|x-obj$|gltf|x-fbx|x-collada|x-ply|godot-(project|scene))"),
    ("vector", r"(svg|vector|x-eps|x-wmf|x-emf|x-xfig|-ai$|illustrator|x-sk|x-tgif)"),
    ("video", r"(^video-|flash-video|shockwave-flash|mplayer2|x-kdenlive|realmedia|application-ogg)"),
    ("audio", r"(^audio-|playlist|mpegurl|x-scpls|x-xspf|audiobook|podcast|audacity-project)"),
    ("image", r"(^image-|x-krita|dicom|opendocument.image)"),
    ("spreadsheet", r"(spreadsheet|calc|gnumeric|ods$|-xls|\.xls|\.xlt|excel|csv|tsv|numbers|x-kspread|lotus|"
                    r"kmymoney|labplot)"),
    ("presentation", r"(presentation|impress|ppt|pps|\.pot|\.dps|powerpoint|x-kpresenter|keynote)"),
    ("drawing", r"(drawing|libreoffice-draw|xml.draw|-draw$|draw.template|opendocument.graphics|chart|visio|-dia$|"
                r"x-dia|flowchart|x-kivio|xmind|x-qet)"),
    ("document", r"(x-office-document|writer|msword|word|rtf|odt$|abiword|wordperfect|lyx|mswrite|formula|math|"
                 r"oasis-text|opendocument.text|libreoffice-text|x-kword|wps|x-tex|latex|bibtex|viewbib|texinfo|"
                 r"troff|man$|-document|scribus|onenote|infopath|publisher|^odf$|kvtml|application-sxw)"),
    ("web", r"(html|xhtml|x-mozilla|url$|uri-|x-mswinurl|x-netscape|webloc|x-marble|x-smb-)"),
    ("data", r"(json|xml|yaml|toml|x-xbel|rdf|x-ndjson|x-plist|x-protobuf|x-msgpack|x-gettext|po$|pot$|"
             r"xliff|x-qt-trans|x-translation|xsd|relaxng|x-rdata|x-root$)"),
    ("config", r"(config|conf$|x-ini|x-kconfig|x-cmakecache|x-dot-|editorconfig|x-gitignore|x-systemd|"
               r"makefile|dockerfile|x-meson|x-cmake|x-qmake|x-scons|x-ninja|x-gradle)"),
    ("script", r"(shellscript|x-sh$|x-csh$|x-zsh|x-fish|x-bat|powershell|x-script$|x-awk|x-sed|x-tcsh|"
               r"x-ksh|x-nushell|x-ms-bat|x-m4)"),
    ("text", r"(x-authors|x-copying|x-changelog|x-install|x-readme|x-credits|x-nfo|subrip|x-srt|srtrip|"
             r"microdvd|x-sami|x-sif)"),
    ("code", r"(src|source|c\+\+|chdr|csrc|java|python|rust|x-go$|golang|kotlin|scala|swift|haskell|csharp|"
             r"vala|qml|javascript|typescript|x-php|ruby|perl|lua|pascal|fortran|ada|ocaml|erlang|elixir|"
             r"clojure|lisp|scheme|dart|julia|x-r$|x-rsrc|matlab|objc|asm|vhdl|verilog|sql|css|scss|sass|"
             r"less|nix|x-zig|x-d$|x-dsrc|x-nim|x-crystal|x-groovy|x-coffee|x-elm|x-fsharp|x-gdscript|godot|"
             r"x-glsl|x-hlsl|x-cuda|x-opencl|x-tcl|x-prolog|x-cobol|x-basic|x-vb|x-idl|x-moc|x-qtcreator|"
             r"x-kdevelop|x-designer|x-uil|x-ui$|-ui$|x-ldif|x-opml|x-yacc|x-lex|x-bison|x-flex|x-kcsrc)"),
    ("text", r"(^text-|x-log|log$|readme)"),
]

# freedesktop generic-icon -> family, for names no rule matched
GENERIC = {
    "x-office-document": "document", "x-office-spreadsheet": "spreadsheet",
    "x-office-presentation": "presentation", "x-office-drawing": "drawing", "package-x-generic": "package",
    "application-x-executable": "executable", "text-x-generic": "text", "text-plain": "text",
    "image-x-generic": "image", "text-x-script": "script", "font-x-generic": "font",
    "video-x-generic": "video", "audio-x-generic": "audio", "text-html": "web", "media-optical": "disc",
    "emblem-mail": "mail", "text-x-generic-template": "template", "application-xml": "data",
    "application-x-addon": "package", "x-office-calendar": "calendar",
    "x-office-address-book": "contact", "media-floppy": "disk",
}

MIME_DIR = Path("/usr/share/mime")


def _mime_generic():
    """icon name -> generic icon, from the system mime database."""
    out = {}
    gi = MIME_DIR / "generic-icons"
    if gi.exists():
        for line in gi.read_text().splitlines():
            if ":" in line:
                mime, icon = line.split(":", 1)
                out[mime.replace("/", "-")] = icon
    return out


def family_of(name, generic=None):
    for fam, rx in RULES:
        if re.search(rx, name):
            return fam
    if generic and name in generic and generic[name] in GENERIC:
        return GENERIC[generic[name]]
    if name.startswith("application-"):
        return "generic"
    return "generic"


def mime_entries(taken, breeze_dir="/usr/share/icons/breeze-dark"):
    names = set()
    for f in Path(breeze_dir, "mimetypes").glob("*/*.svg"):
        n = f.stem
        if n.endswith("-rtl"):
            continue
        names.add(n.removesuffix("-symbolic"))
    generic = _mime_generic()
    names |= set(generic.values())
    names |= {canon for canon, _ in FAMILIES.values()}
    # Qt's <major>-x-generic fallbacks
    names |= {"application-x-generic", "x-content-x-generic", "multipart-x-generic", "inode-x-generic"}
    by_fam = {f: [] for f in FAMILIES}
    for n in sorted(names - set(taken)):
        if n in {c for c, _ in FAMILIES.values()}:
            fam = next(f for f, (c, _) in FAMILIES.items() if c == n)
        else:
            fam = family_of(n, generic)
        by_fam[fam].append(n)
    out = []
    for fam, ns in by_fam.items():
        canon, glyph = FAMILIES[fam]
        aliases = [n for n in ns if n != canon]
        out.append(("mimetypes", canon, glyph, "doc", aliases))
    return out
