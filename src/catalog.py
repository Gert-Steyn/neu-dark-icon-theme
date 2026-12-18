"""Which icon names the theme provides, and how each one is drawn.

Each entry: (context, name, glyph key, large style, aliases)

large style is how the icon looks at 32 px and up:
  folder   charcoal folder, glyph on the front panel
  tile     raised charcoal squircle, glyph on top
  plate    raised charcoal circle (session / power buttons)
  primary  gradient circle with a white glyph (the one "primary" icon)
  line     same line glyph as the small sizes (status icons, tray)
"""

import re
from pathlib import Path

ENTRIES = []


def add(ctx, name, glyph, style, *aliases):
    ENTRIES.append((ctx, name, glyph, style, list(aliases)))


# ---------------------------------------------------------------- places ---
add("places", "folder", None, "folder", "inode-directory", "stock_folder", "folder-grey", "folder-black",
    "folder-blue", "folder-brown", "folder-cyan", "folder-green", "folder-magenta", "folder-orange",
    "folder-red", "folder-violet", "folder-yellow", "folder-activities")
add("places", "folder-open", None, "folder")
add("places", "user-home", "home", "folder", "folder-home", "go-home-folder")
add("places", "user-desktop", "desktop", "folder", "folder-desktop", "desktop")
add("places", "folder-documents", "documents", "folder", "folder-text", "folder-txt", "document-multiple")
add("places", "folder-download", "download", "folder", "folder-downloads")
add("places", "folder-music", "music", "folder", "folder-sound", "library-music", "folder-podcast")
add("places", "folder-pictures", "pictures", "folder", "folder-images", "folder-image", "folder-picture",
    "folder-image-people", "folder-paint", "folder-drawing", "folder-design")
add("places", "folder-videos", "videos", "folder", "folder-video")
add("places", "folder-templates", "templates", "folder")
add("places", "folder-publicshare", "share", "folder", "folder-public")
add("places", "folder-recent", "recent", "folder")
add("places", "folder-network", "globe", "folder", "folder-remote")
add("places", "folder-root", "root", "folder")
add("places", "folder-cloud", "cloud", "folder", "folder-gdrive", "folder-dropbox", "folder-onedrive",
    "folder-owncloud")
add("places", "folder-development", "code", "folder", "folder-script", "folder-build", "folder-html",
    "folder_html", "folder-java")
add("places", "folder-git", "git", "folder")
add("places", "folder-important", "important", "folder", "folder-crash")
add("places", "folder-favorites", "star", "folder", "folder-bookmark")
add("places", "folder-locked", "lock", "folder", "folder-encrypted")
add("places", "folder-unlocked", "unlock", "folder", "folder-decrypted")
add("places", "folder-games", "gamepad", "folder")
add("places", "folder-notes", "notes", "folder", "folder-log")
add("places", "folder-mail", "mail", "folder")
add("places", "folder-tar", "archive", "folder", "folder-deb", "folder-rpm", "folder-appimage",
    "folder-flatpak", "folder-snap")
add("places", "folder-database", "database", "folder")
add("places", "user-trash", "trash", "tile", "folder-trash", "trashcan_empty")
add("places", "user-trash-full", "trash-full", "tile", "trashcan_full")
add("places", "network-workgroup", "globe", "tile", "network")
add("places", "network-server", "server", "tile", "server")
add("places", "network-server-database", "database", "tile", "server-database")
add("places", "favorites", "star", "tile", "bookmarks")
add("places", "user-identity", "user", "tile")
add("places", "start-here-kde", "launcher", "primary", "start-here-kde-plasma", "start-here", "kde")

# --------------------------------------------------------------- devices ---
add("devices", "computer", "computer", "tile", "video-display", "monitor", "computer-desktop")
add("devices", "computer-laptop", "laptop", "tile")
add("devices", "drive-harddisk", "harddisk", "tile", "drive", "drive-harddisk-root", "drive-partition",
    "drive-multidisk", "drive-multipartition", "drive-harddisk-encrypted", "harddrive")
add("devices", "drive-harddisk-solidstate", "ssd", "tile", "drive-harddisk-nvme")
add("devices", "drive-removable-media", "usb", "tile", "drive-removable-media-usb",
    "drive-removable-media-usb-pendrive", "media-removable")
add("devices", "drive-optical", "optical", "tile", "media-optical", "media-optical-audio", "media-optical-data",
    "media-optical-mixed-cd", "media-optical-recordable", "media-optical-video", "media-write-cd",
    "media-write-dvd")
add("devices", "media-flash", "sdcard", "tile", "media-flash-sd-mmc", "media-flash-memory-stick")
add("devices", "media-floppy", "floppy", "tile")
add("devices", "smartphone", "phone", "tile", "phone", "pda")
add("devices", "tablet", "tablet", "tile", "input-tablet")
add("devices", "printer", "printer", "tile", "cups", "cupsprinter", "printer-network")
add("devices", "scanner", "scanner", "tile")
add("devices", "input-keyboard", "keyboard", "tile", "input-keyboard-virtual")
add("devices", "input-mouse", "mouse", "tile")
add("devices", "input-gamepad", "gamepad", "tile", "input-gaming")
add("devices", "input-touchpad", "touchpad", "tile")
add("devices", "audio-headphones", "headphones", "tile", "audio-headset", "audio-headphones-bluetooth",
    "audio-headset-bluetooth")
add("devices", "audio-speakers", "speakers", "tile", "audio-speakers-bluetooth")
add("devices", "audio-card", "audiocard", "tile", "audio-card-bluetooth")
add("devices", "audio-input-microphone", "microphone", "tile")
add("devices", "camera-photo", "camera", "tile")
add("devices", "camera-video", "videocam", "tile")
add("devices", "camera-web", "webcam", "tile")
add("devices", "video-television", "tv", "tile", "tv")
add("devices", "network-wired", "network", "tile", "network-rj45-female", "nm-device-wired-device")
add("devices", "network-wireless", "wifi:4", "tile", "network-wireless-hotspot")
add("devices", "network-bluetooth", "bluetooth", "tile", "network-wireless-bluetooth", "bluetooth")
add("devices", "network-modem", "modem", "tile")
add("devices", "network-vpn", "vpn", "tile")

# ---------------------------------------------------------- apps (system) ---
add("apps", "preferences-system", "gear", "tile", "systemsettings", "org.kde.systemsettings", "configure")
add("apps", "system-file-manager", "files", "tile", "org.kde.dolphin", "dolphin", "file-manager")
add("apps", "utilities-terminal", "terminal", "tile", "org.kde.konsole", "konsole", "terminal")
add("apps", "utilities-system-monitor", "monitor", "tile", "org.kde.plasma-systemmonitor", "ksysguard",
    "plasma-systemmonitor", "org.kde.ksysguard")
add("apps", "plasmadiscover", "bag", "tile", "org.kde.discover", "system-software-install", "muondiscover")
add("apps", "hwinfo", "chip", "tile", "org.kde.kinfocenter", "kinfocenter", "preferences-system-hardware")
add("apps", "help-browser", "help", "tile", "khelpcenter", "org.kde.khelpcenter")
add("apps", "krunner", "search", "tile", "org.kde.krunner", "system-search-app")
add("apps", "partitionmanager", "pie", "tile", "org.kde.partitionmanager", "gparted", "filelight",
    "org.kde.filelight")
add("apps", "kwalletmanager", "wallet", "tile", "org.kde.kwalletmanager5", "org.kde.kwalletmanager",
    "kwalletmanager2", "kwallet")
add("apps", "spectacle", "screenshot", "tile", "org.kde.spectacle", "accessories-screenshot-tool",
    "applets-screenshooter")
add("apps", "kdeconnect", "kdeconnect", "tile", "org.kde.kdeconnect", "org.kde.kdeconnect.app",
    "kdeconnect-app")
add("apps", "klipper", "clipboard", "tile", "org.kde.klipper")
add("apps", "ark", "archive", "tile", "org.kde.ark", "utilities-file-archiver")

# ------------------------------------------------- actions (session/system) ---
add("actions", "system-shutdown", "power", "plate", "application-exit", "system-log-out-power")
add("actions", "system-reboot", "reboot", "plate", "system-restart", "view-refresh-reboot")
add("actions", "system-log-out", "logout", "plate")
add("actions", "system-lock-screen", "lock", "plate", "lock")
add("actions", "system-suspend", "suspend", "plate", "system-sleep")
add("actions", "system-suspend-hibernate", "hibernate", "plate", "system-hibernate")
add("actions", "system-switch-user", "users", "plate", "system-users")
add("actions", "system-search", "search", "line", "search", "edit-find")
add("status", "notifications", "bell", "line", "notification-inactive")
add("status", "notification-active", "bell-active", "line", "notification-new")
add("status", "notifications-disabled", "bell-off", "line", "notification-disabled")
add("status", "notification-empty", "bell", "line", "notification-progress-inactive")
add("status", "notification-progress-active", "bell-active", "line")
add("status", "speedometer", "speedometer", "line", "battery-profile-balanced")
add("status", "brightness-high", "sun", "line", "video-display-brightness", "input-keyboard-brightness",
    "brightness-auto", "display-brightness")
add("status", "brightness-low", "sun-low", "line")
add("status", "media-eject", "eject", "line", "device-notifier")
add("actions", "arrow-up", "chev-up", "line", "go-up-skip")
add("actions", "arrow-down", "chev-down", "line", "go-down-skip")
add("actions", "arrow-left", "chev-left", "line", "go-previous-skip")
add("actions", "arrow-right", "chev-right", "line", "go-next-skip")
add("actions", "arrow-up-double", "chev-up-2", "line")
add("actions", "arrow-down-double", "chev-down-2", "line")
add("actions", "arrow-left-double", "chev-left-2", "line")
add("actions", "arrow-right-double", "chev-right-2", "line")
add("actions", "go-up", "go-up", "line", "go-up-search")
add("actions", "go-down", "go-down", "line", "go-down-search")
add("actions", "go-next", "go-next", "line", "go-next-context", "go-next-use", "go-next-view", "go-next-view-page")
add("actions", "go-previous", "go-previous", "line", "go-previous-context", "go-previous-use", "go-previous-view",
    "go-previous-view-page")



# ------------------------------------------ phase 2: System Settings ---
# Module icons (KCM metadata), sidebar categories and Info Center pages.
P2 = [
    # appearance
    ("preferences-desktop-theme-global", "palette", "preferences-desktop-theme", "preferences-desktop-theme-applications-global"),
    ("preferences-desktop-color", "colors", "preferences-desktop-display-color", "color-management", "preferences-desktop-colors"),
    ("preferences-desktop-plasma-theme", "plasma-theme", "preferences-desktop-plasma", "plasma", "plasmashell"),
    ("preferences-desktop-theme-applications", "app-style", "preferences-gtk-config", "gtkconfig", "kde-gtk-config"),
    ("preferences-desktop-theme-windowdecorations", "window", "preferences-system-windows", "kwin", "wayland", "xorg"),
    ("preferences-desktop-icons", "icons"),
    ("preferences-desktop-cursors", "cursor"),
    ("preferences-desktop-font", "font"),
    ("preferences-desktop-font-installer", "font-install"),
    ("preferences-system-splash", "splash"),
    ("preferences-desktop-wallpaper", "wallpaper"),
    ("preferences-desktop-animations", "animations"),
    ("preferences-desktop-effects", "effects"),
    ("emblem-music", "music", "preferences-desktop-sound-theme"),
    # workspace
    ("preferences-desktop", "sliders", "preferences", "preferences-desktop-workspace"),
    ("preferences-desktop-activities", "activities"),
    ("preferences-desktop-virtual", "virtual"),
    ("preferences-desktop-notification-bell", "bell", "preferences-desktop-notification"),
    ("preferences-desktop-search", "search", "plasma-search", "kcm_plasmasearch"),
    ("preferences-desktop-baloo", "search-doc"),
    ("preferences-desktop-gestures-screenedges", "screenedges"),
    ("preferences-desktop-gestures-touch", "gestures"),
    ("preferences-system-login", "login"),
    ("preferences-system-session-services", "services", "preferences-system-services", "kded5", "kded"),
    ("system-run", "rocket", "preferences-system-startup", "kcm_autostart"),
    ("preferences-system-windows-actions", "window-actions", "preferences-system-windows-behavior",
     "preferences-system-windows-move"),
    ("preferences-system-tabbox", "tabbox", "preferences-desktop-navigation", "preferences-tabs"),
    ("preferences-web-browser-shortcuts", "web-shortcuts"),
    ("preferences-desktop-launch-feedback", "cursor"),
    ("preferences-desktop-screensaver", "screensaver"),
    ("preferences-desktop-menu-edit", "menu-edit", "kmenuedit"),
    ("preferences-desktop-emoticons", "emoticons", "face-smile"),
    ("preferences-desktop-text-to-speech", "speech"),
    # applications
    ("applications-all", "apps-grid", "applications-other", "preferences-desktop-applications"),
    ("preferences-desktop-default-applications", "default-apps"),
    ("preferences-desktop-filetype-association", "filetypes", "preferences-document"),
    ("preferences-plugin", "puzzle", "preferences-other-plugins"),
    ("preferences-other", "more"),
    # security & privacy
    ("preferences-security", "security", "preferences-security-apparmor", "preferences-system-privacy"),
    ("preferences-security-firewall", "firewall"),
    ("preferences-desktop-user-password", "screenlock"),
    ("preferences-desktop-feedback", "feedback"),
    ("preferences-desktop-cryptography", "key", "preferences-security-kerberos"),
    ("preferences-online-accounts", "accounts"),
    ("preferences-system-users", "users", "preferences-system-user-sudo"),
    ("preferences-desktop-user", "user-settings", "preferences-desktop-personal"),
    # region
    ("preferences-desktop-locale", "flag", "preferences-desktop-regional", "applications-education-language"),
    ("preferences-system-time", "recent", "preferences-system-recent-files"),
    ("tools-check-spelling", "spelling", "preferences-spellcheck"),
    ("lighttable", "daynight", "preferences-desktop-daynight"),
    # hardware
    ("preferences-desktop-peripherals", "plug", "preferences-devices-tree"),
    ("preferences-desktop-display", "computer", "preferences-desktop-monitor"),
    ("preferences-desktop-display-randr", "displays"),
    ("preferences-desktop-mouse", "mouse", "preferences-scroll"),
    ("preferences-desktop-touchpad", "touchpad"),
    ("preferences-desktop-keyboard", "keyboard", "preferences-desktop-keyboard-layout"),
    ("preferences-desktop-keyboard-shortcut", "shortcuts", "preferences-desktop-keyboard-shortcuts"),
    ("preferences-desktop-tablet", "pen-tablet"),
    ("preferences-desktop-touchscreen", "touchscreen"),
    ("preferences-desktop-gaming", "gamepad"),
    ("preferences-desktop-accessibility", "a11y", "kaccess", "preferences-desktop-accessibility-simple"),
    ("preferences-desktop-multimedia", "multimedia", "mediacontrol"),
    ("preferences-desktop-sound", "sound-theme"),
    ("preferences-system-bluetooth", "bluetooth-settings", "preferences-system-bluetooth-inactive"),
    ("preferences-desktop-thunderbolt", "bolt"),
    ("preferences-system-power-management", "power-mgmt", "preferences-system-power", "powermanagement"),
    ("preferences-system-disks", "disks", "preferences-system-backup-disks"),
    ("preferences-devices-printer", "printer"),
    ("preferences-devices-scanner", "scanner"),
    ("preferences-system-performance", "speedometer"),
    ("preferences-system-backup", "backup"),
    ("preferences-kde-connect", "kdeconnect"),
    # network
    ("preferences-system-network", "network-settings", "preferences-system-network-connection"),
    ("preferences-system-network-proxy", "proxy"),
    ("preferences-system-network-sharing", "share", "preferences-system-network-share",
     "preferences-system-network-share-windows"),
    ("preferences-system-network-vpn", "vpn"),
    ("preferences-system-network-ethernet", "network"),
    # info center
    ("preferences-devices-cpu", "chip", "cpu"),
    ("memory", "memory", "preferences-devices-memory"),
    ("network-card", "netcard"),
    ("battery", "battery:80", "preferences-devices-battery"),
    ("ktip", "bulb", "help-hint"),
]
for name, glyph, *aliases in P2:
    add("preferences", name, glyph, "tile", *aliases)


# ------------------------------------------- phase 3: toolbar actions ---
# Ranked by how many installed programs reference each name; line icons at
# every size, monochrome (a toolbar is a row of similar things).
P3 = [
    # edit
    ("list-add", "plus", "add", "gtk-add", "value-increase", "entry-new", "edit-add", "zoom-in-large"),
    ("list-remove", "minus", "remove", "gtk-remove", "value-decrease", "entry-delete"),
    ("edit-copy", "copy", "edit-copy-path", "edit-duplicate", "gtk-copy", "copy"),
    ("edit-cut", "cut", "gtk-cut"),
    ("edit-paste", "clipboard", "gtk-paste", "edit-paste-as"),
    ("edit-delete", "trash", "delete", "gtk-delete", "edit-delete-shred", "trash-empty", "edit-trash"),
    ("edit-delete-remove", "x", "window-close", "dialog-close", "tab-close-other", "gtk-close", "gtk-no",
     "edit-clear-locationbar-rtl", "remove-symbolic-x", "mark-close"),
    ("dialog-cancel", "none", "edit-none", "gtk-cancel", "action-unavailable"),
    ("dialog-ok", "check", "dialog-ok-apply", "gtk-ok", "gtk-yes", "checkmark", "gtk-apply", "object-select"),
    ("edit-rename", "rename", "edit-field"),
    ("document-edit", "pencil", "entry-edit", "edit-entry", "edit", "document-edit-sign", "edit-image"),
    ("edit-undo", "undo", "gtk-undo", "edit-undo-history"),
    ("edit-redo", "redo", "gtk-redo"),
    ("edit-clear", "eraser", "edit-clear-all", "edit-clear-history", "edit-clear-list", "edit-clear-locationbar",
     "edit-clear-locationbar-ltr"),
    ("edit-reset", "backup", "document-revert", "view-history", "document-open-recent-history"),
    ("edit-select-all", "select-all", "edit-select", "edit-select-invert", "edit-select-none"),
    ("edit-find-replace", "find-replace"),
    ("process-stop", "stop", "gtk-stop", "media-playback-stop-process"),
    ("application-menu", "menu", "open-menu", "open-menu-symbolic-alt", "hamburger-menu"),
    ("view-more", "dots-h", "view-more-horizontal", "overflow-menu-horizontal"),
    ("view-more-vertical", "dots-v", "overflow-menu", "overflow-menu-vertical"),
    # documents
    ("document-new", "doc-new", "gtk-new", "file-new", "window-new-document"),
    ("document-open", "folder-open", "gtk-open", "document-open-folder", "project-open", "fileopen"),
    ("document-open-recent", "recent"),
    ("document-open-remote", "globe", "internet-services", "network-server-remote"),
    ("document-save", "floppy", "gtk-save", "document-save-all", "filesave"),
    ("document-save-as", "save-as", "gtk-save-as", "document-save-as-template"),
    ("document-close", "doc-close"),
    ("document-properties", "doc-props", "gtk-properties", "help-about", "help-about-symbolic", "dialog-information-action"),
    ("document-export", "doc-export", "document-send-to"),
    ("document-import", "doc-import"),
    ("document-preview", "doc-preview", "document-print-preview", "gtk-print-preview"),
    ("document-print", "printer", "gtk-print", "printer-print"),
    ("document-send", "send", "mail-send", "document-send-rtl"),
    ("document-share", "share", "emblem-shared", "send-to"),
    ("folder-new", "folder-new", "folder-add"),
    ("bookmark-new", "bookmark-new", "bookmark-add", "bookmark-new-list"),
    ("bookmark-remove", "bookmark-remove", "bookmark-delete"),
    ("tag", "tag", "tag-symbolic-alt", "tags"),
    ("tag-new", "tag-new", "tag-add"),
    # view
    ("view-refresh", "sync", "reload", "gtk-refresh", "view-reload"),
    ("view-fullscreen", "fullscreen", "window-maximize", "zoom-fullscreen"),
    ("view-restore", "restore", "window-restore", "view-fullscreen-exit", "window-unmaximize"),
    ("view-list-tree", "list-tree", "view-group", "view-list-group"),
    ("view-list-icons", "list-icons", "view-grid", "view-app-grid"),
    ("view-list-details", "list-details", "view-list-compact"),
    ("view-list-text", "list-text", "view-list"),
    ("view-file-columns", "columns", "view-column", "view-split-left-right-3"),
    ("view-sidetree", "sidebar", "sidebar-show", "view-left-new"),
    ("sidebar-collapse-left", "sidebar-collapse", "view-left-close", "sidebar-collapse"),
    ("sidebar-expand-left", "sidebar-expand", "sidebar-expand"),
    ("sidebar-collapse-right", "sidebar-r-collapse", "view-right-close"),
    ("sidebar-expand-right", "sidebar-r-expand", "view-right-new"),
    ("view-split-left-right", "split-lr", "view-dual", "view-dual-symbolic-alt"),
    ("view-split-top-bottom", "split-tb"),
    ("view-sort", "sort", "view-sort-ascending", "view-sort-ascending-name"),
    ("view-sort-descending", "sort-desc", "view-sort-descending-name"),
    ("view-filter", "filter", "filter-symbolic-alt", "edit-filter"),
    ("view-visible", "eye", "view-preview", "visibility", "password-show-on", "object-visible"),
    ("view-hidden", "eye-off", "password-show-off", "visibility-hidden", "object-hidden"),
    ("zoom-in", "zoom-in", "gtk-zoom-in", "zoom-in-symbolic-alt"),
    ("zoom-out", "zoom-out", "gtk-zoom-out"),
    ("zoom-original", "zoom-original", "gtk-zoom-100", "zoom-1"),
    ("zoom-fit-best", "zoom-fit", "zoom-fit-page", "zoom-fit-width", "zoom-fit-height", "gtk-zoom-fit",
     "zoom-select"),
    # windows & tabs
    ("window-new", "window-new", "window-duplicate"),
    ("tab-new", "tab-new", "tab-new-background", "tab-duplicate"),
    ("tab-close", "tab-close"),
    ("tab-detach", "tab-detach", "window-detach"),
    ("window-pin", "pin", "pin", "emblem-pin"),
    ("window-unpin", "unpin", "unpin"),
    ("window-minimize", "chev-down", "go-down-minimize"),
    ("window-keep-above", "keep-above"),
    ("window-keep-below", "keep-below"),
    ("virtual-desktops", "virtual", "view-virtual-desktops"),
    ("swap-panels", "swap", "exchange-positions", "object-swap"),
    # navigation & misc
    ("go-home", "home", "gtk-home", "user-home-symbolic-alt"),
    ("go-jump", "jump", "go-jump-definition", "go-jump-locationbar"),
    ("go-first", "go-first", "go-first-view", "go-first-view-page", "media-skip-backward-first"),
    ("go-last", "go-last", "go-last-view", "go-last-view-page"),
    ("go-top", "go-top"),
    ("go-bottom", "go-bottom"),
    ("network-connect", "link", "insert-link", "edit-link", "link-symbolic-alt"),
    ("network-disconnect", "unlink", "remove-link", "edit-unlink"),
    ("object-locked", "lock", "lock-symbolic-alt", "document-encrypt", "document-encrypted"),
    ("object-unlocked", "unlock", "document-decrypt", "unlock"),
    ("settings-configure", "gear", "configure-toolbars", "document-properties-gear"),
    ("configure-shortcuts", "shortcuts", "input-keyboard-shortcut"),
    ("tools-report-bug", "bug", "debug-run", "tools-debug"),
    ("tools-wizard", "effects", "wizard"),
    ("system-upgrade", "update", "system-software-update-action"),
    ("help-contents", "help", "help-browser-symbolic-alt", "help-faq"),
    ("auto-type", "keyboard"),
    # media
    ("media-playback-start", "play-o", "media-play", "gtk-media-play-ltr", "media-playback-playing-action"),
    ("media-playback-pause", "pause-o", "media-pause", "gtk-media-pause"),
    ("media-playback-stop", "stopped", "media-stop", "gtk-media-stop"),
    ("media-skip-forward", "skip-fwd", "gtk-media-next-ltr", "media-next"),
    ("media-skip-backward", "skip-back", "gtk-media-previous-ltr", "media-previous"),
    ("media-seek-forward", "seek-fwd", "gtk-media-forward-ltr"),
    ("media-seek-backward", "seek-back", "gtk-media-rewind-ltr"),
    ("media-record", "record", "gtk-media-record"),
    ("media-playlist-repeat", "repeat", "media-repeat-all", "media-playlist-repeat-amarok"),
    ("media-playlist-repeat-song", "repeat-one", "media-repeat-single"),
    ("media-playlist-shuffle", "shuffle", "media-random-tracks-amarok", "randomize"),
    ("media-album-cover", "optical", "media-album-cover-manager-amarok"),
    ("player-volume", "volume:3"),
    ("player-volume-muted", "volume:0"),
    ("irc-voice", "microphone"),
    # formatting & drawing
    ("format-text-bold", "bold", "gtk-bold"),
    ("format-text-italic", "italic", "gtk-italic"),
    ("format-text-underline", "underline", "gtk-underline"),
    ("format-text-strikethrough", "strike", "gtk-strikethrough"),
    ("format-text-superscript", "superscript"),
    ("format-text-subscript", "subscript"),
    ("format-justify-left", "align-left", "gtk-justify-left"),
    ("format-justify-center", "align-center", "gtk-justify-center"),
    ("format-justify-right", "align-right", "gtk-justify-right"),
    ("format-justify-fill", "align-fill", "gtk-justify-fill"),
    ("format-indent-more", "indent-more", "gtk-indent-ltr"),
    ("format-indent-less", "indent-less", "gtk-unindent-ltr"),
    ("format-font-size-more", "font-bigger", "zoom-in-text"),
    ("format-font-size-less", "font-smaller", "zoom-out-text"),
    ("insert-text", "text", "draw-text", "format-text-symbol", "text-field"),
    ("character-set", "omega", "insert-special-character"),
    ("color-picker", "dropper", "color-picker-white", "color-picker-black", "color-picker-grey"),
    ("draw-highlight", "highlighter", "format-text-color-highlight"),
    ("draw-freehand", "freehand", "draw-path"),
    ("draw-brush", "brush", "draw-paintbrush"),
    ("draw-arrow", "arrow-diag", "draw-arrow-forward"),
    ("transform-move", "move", "transform-browse", "object-move"),
    ("transform-scale", "scale", "transform-resize"),
    ("transform-crop", "crop", "transform-crop-and-resize", "image-crop"),
    ("object-rotate-right", "rotate-right", "transform-rotate", "rotation-right"),
    ("object-rotate-left", "rotate-left", "rotation-left"),
    ("object-flip-horizontal", "flip-h", "transform-flip-horizontal"),
    ("object-flip-vertical", "flip-v", "transform-flip-vertical"),
    # code, vcs, archives, input
    ("code-block", "braces", "code-context", "code-typedef", "code-context-symbolic-alt", "dialog-scripts",
     "text-x-script-action"),
    ("code-class", "cube", "code-struct", "code-variable-class", "package", "package-x-generic-action"),
    ("code-function", "function", "code-method"),
    ("code-variable", "variable"),
    ("vcs-diff", "diff", "document-compare"),
    ("vcs-commit", "commit", "vcs-commit-cvs-cervisia"),
    ("run-build", "hammer", "run-build-configure", "run-build-install", "run-build-clean"),
    ("archive-extract", "archive-extract", "extract-archive"),
    ("archive-insert", "archive-insert", "archive-insert-directory", "archive-insert-file"),
    ("input-mouse-click-left", "mouse-left"),
    ("input-mouse-click-right", "mouse-right"),
    ("input-mouse-click-middle", "mouse-middle"),
]
for name, glyph, *aliases in P3:
    add("actions", name, glyph, "line", *aliases)

# ------------------------------------------- phase 5: third-party apps ---
# Our own drawings that read as each app; not copies of the logo artwork.
# Installed apps with no entry here still get their own icon on a tile
# (src/applogos.py).
A = [
    ("steam", "steam", "steam-native", "steam-runtime", "com.valvesoftware.Steam"),
    ("com.heroicgameslauncher.hgl", "heroic", "heroic-games-launcher"),
    ("net.lutris.Lutris", "lutris"),
    ("io.github.Faugus.faugus-launcher", "faugus", "faugus-launcher"),
    ("tuxblox", "roblox", "roblox-studio", "org.vinegarhq.Sober", "org.vinegarhq.Vinegar"),
    ("net.davidotek.pupgui2", "protonup", "protonup-qt"),
    ("wine", "wine", "protontricks", "com.github.Matoking.protontricks", "wine-winecfg", "winecfg"),
    ("winetricks", "winetricks"),
    ("io.github.benjamimgois.goverlay", "goverlay", "goverlay"),
    ("discord", "discord", "com.discordapp.Discord", "discord-canary", "vesktop", "dev.vencord.Vesktop"),
    ("spotify-launcher", "spotify", "spotify", "spotify-client", "com.spotify.Client"),
    ("com.google.Chrome", "chrome", "google-chrome", "google-chrome-stable", "chromium",
     "chromium-browser", "org.chromium.Chromium"),
    ("mpv", "mpv", "io.mpv.Mpv"),
    ("haruna", "haruna", "org.kde.haruna"),
    ("obsidian", "obsidian", "md.obsidian.Obsidian"),
    ("claude-desktop", "claude", "claude", "com.anthropic.claude"),
    ("rusty-downloader_1.1.0_amd64", "download-gear", "rusty-downloader"),
    ("ferriteflix_2.0.0_amd64", "ferriteflix", "ferriteflix"),
    ("Alacritty", "alacritty", "alacritty", "com.alacritty.Alacritty"),
    ("gvim", "vim", "vim", "org.vim.Vim"),
    ("micro", "micro"),
    ("kate", "kate", "org.kde.kate"),
    ("kwrite", "kwrite", "org.kde.kwrite"),
    ("org.gnome.Meld", "meld", "meld"),
    ("gwenview", "gwenview", "org.kde.gwenview"),
    ("accessories-calculator", "calculator", "org.kde.kcalc", "kcalc", "org.gnome.Calculator",
     "gnome-calculator"),
    ("assistant", "qt-assistant", "assistant6", "assistant-qt5"),
    ("designer", "qt-designer", "designer6", "designer-qt5", "QtProject-designer"),
    ("linguist", "qt-linguist", "linguist6", "linguist-qt5"),
    ("qdbusviewer", "qt-dbusviewer", "qdbusviewer6"),
    ("qv4l2", "qt-v4l2"),
    ("qvidcap", "qt-vidcap"),
    ("btop", "btop"),
    ("btrfs-assistant", "btrfs"),
    ("org.cachyos.hello", "cachyos", "cachyos-hello", "cachyos"),
    ("cachyos-pi", "cachyos-package"),
    ("org.cachyos.KernelManager", "kernel-manager"),
    ("org.cachyos.scx-manager", "scheduler", "scx-manager"),
    ("LimineSnapperSync", "snapshot-restore", "limine-snapper-sync"),
    ("shelly", "shell"),
    ("kvantum", "kvantum"),
    ("keepassxc", "keepass", "org.keepassxc.KeePassXC", "keepassxc-locked", "keepassxc-unlocked"),
    ("org.pulseaudio.pavucontrol", "volume-knob", "pavucontrol"),
    ("hwloc", "topology", "lstopo"),
    ("vkcube", "vkcube", "vkcubepp", "vulkan"),
    ("fizz_control-x86_64", "fizz", "fizz-control"),
    ("org.waywallen.waywallen", "wallpaper", "waywallen"),
]
for name, glyph, *aliases in A:
    add("apps", name, glyph, "tile", *[a for a in aliases if a != name])

# every name of the redrawn apps; the "App Logos" theme shows the app's own
# icon on a tile for each of these names instead
THIRD_PARTY = [name for name, _glyph, *aliases in A for name in [name, *aliases]]


# ---------------------------------------------------------------- status ---
# Status icons are mapped by rule from Breeze's own name list, so every
# variant the tray applets ask for (battery-070-charging-profile-balanced …)
# resolves to one of our glyphs.

WIFI_LEVEL = {0: 0, 20: 1, 25: 1, 40: 2, 50: 2, 60: 3, 75: 3, 80: 4, 100: 4}
WIFI_WORD = {"none": 0, "weak": 1, "ok": 2, "good": 3, "excellent": 4}
BARS_LEVEL = {0: 0, 20: 1, 40: 2, 60: 2, 80: 3, 100: 4}
VOL = {"muted": 0, "low": 1, "medium": 2, "high": 3}
BAT_WORD = {"empty": 0, "caution": 10, "low": 20, "good": 60, "full": 100}

STATUS_FIXED = {
    "audio-on": "volume:3", "audio-ready": "volume:2", "audio-off": "volume:0",
    "mic-on": "mic:2", "mic-ready": "mic:1", "mic-off": "mic:0",
    "battery-missing": "battery-missing",
    "battery-profile-performance": "gauge", "battery-profile-powersave": "leaf",
    "network-wireless-disconnected": "wifi:0:off", "network-wireless-off": "wifi:0:off",
    "network-wireless-acquiring": "wifi:2", "network-wireless-available": "wifi:4",
    "network-wireless-on": "wifi:4", "nm-no-connection": "wifi:0:off",
    "network-wired-activated": "wired:on",
    "network-wired-activated-limited": "wired:on", "network-wired-activated-locked": "wired:on",
    "network-wired-available": "wired:on", "nm-device-wired": "wired:on",
    "network-wired-disconnected": "wired:off", "network-wired-unavailable": "wired:off",
    "network-offline": "wired:off", "network-unavailable": "wired:off", "network-limited": "wired:on",
    "network-mobile-off": "bars:0:off", "network-mobile-available": "bars:4", "network-mobile-on": "bars:4",
    "network-bluetooth-activated": "bluetooth-on", "network-bluetooth-activated-locked": "bluetooth-on",
    "network-bluetooth": "bluetooth-line", "network-bluetooth-inactive": "bluetooth-off",
    "network-wireless-bluetooth": "bluetooth-line",
    "network-flightmode-on": "plane-on", "flightmode-on": "plane-on",
    "network-flightmode-off": "plane", "flightmode-off": "plane",
    "update-none": "check-circle", "update-low": "update", "update-medium": "update",
    "update-high": "update-high", "update-busy": "sync", "system-software-update": "update",
    "redshift-status-on": "moon-on", "redshift-status-off": "moon", "redshift-status-day": "sun",
    "dialog-information": "info", "dialog-warning": "warning", "dialog-error": "error",
    "dialog-question": "question", "dialog-positive": "check-circle", "dialog-password": "lock",
    "data-information": "info", "data-warning": "warning", "data-error": "error",
    "data-question": "question", "data-success": "check-circle",
    "state-information": "info", "state-warning": "warning", "state-error": "error", "state-ok": "check-circle",
    "state-sync": "sync", "state-pause": "pause", "state-offline": "offline", "state-download": "download",
    "task-complete": "check-circle", "script-error": "error",
    "media-playback-playing": "play", "media-playback-paused": "paused", "media-playback-stopped": "stopped",
    "security-high": "shield-high", "security-medium": "shield-medium", "security-low": "shield-low",
    "input-caps-on": "caps", "input-num-on": "numlock",
    "input-touchpad-on": "touchpad", "touchpad_enabled": "touchpad",
    "input-touchpad-off": "touchpad-off", "touchpad_disabled": "touchpad-off",
    "keyboard-layout": "keyboard", "input-keyboard-virtual-on": "keyboard",
    "input-keyboard-virtual-off": "keyboard",
    "kdeconnect-tray": "kdeconnect", "klipper-symbolic": "clipboard",
    "disk-quota": "harddisk", "disk-quota-low": "harddisk", "disk-quota-high": "harddisk",
    "disk-quota-critical": "harddisk",
    "temperature-cold": "thermo-cold", "temperature-normal": "thermo-normal", "temperature-warm": "thermo-warm",
    "user-online": "presence-online", "user-available": "presence-online",
    "user-away": "presence-away", "user-away-extended": "presence-away", "user-idle": "presence-away",
    "user-busy": "presence-busy", "user-offline": "presence-offline", "user-invisible": "presence-offline",
    "camera-on": "videocam", "camera-ready": "videocam", "camera-off": "camera-off", "video-off": "camera-off",
    "process-working-symbolic": "spinner", "image-missing": "image-missing",
    "starred": "star-filled", "non-starred": "star",
    "mail-unread": "mail-unread", "mail-unread-new": "mail-unread",
    "system-suspend-inhibited": "cup-on", "system-suspend-uninhibited": "cup",
    "cloudstatus": "cloud",
}


def status_glyph(name):
    if name in STATUS_FIXED:
        return STATUS_FIXED[name]
    m = re.fullmatch(r"battery-(\d{3})(-charging)?(-profile-\w+)?", name)
    if m:
        return f"battery:{int(m[1])}" + (":c" if m[2] else "")
    m = re.fullmatch(r"battery-(empty|caution|low|good|full)(-charging)?", name)
    if m:
        return f"battery:{BAT_WORD[m[1]]}" + (":c" if m[2] else "")
    m = re.fullmatch(r"audio-volume-(muted|low|medium|high)(-danger|-warning)?", name)
    if m:
        return f"volume:{VOL[m[1]]}"
    m = re.fullmatch(r"microphone-sensitivity-(muted|low|medium|high)", name)
    if m:
        return f"mic:{VOL[m[1]]}"
    m = re.fullmatch(r"network-wireless-(\d+)(-locked|-limited)?", name) or \
        re.fullmatch(r"network-wireless-connected-(\d+)", name) or re.fullmatch(r"nm-signal-(\d+)", name)
    if m:
        return f"wifi:{WIFI_LEVEL.get(int(m[1]), 2)}"
    m = re.fullmatch(r"network-wireless-signal-(\w+)", name)
    if m and m[1] in WIFI_WORD:
        return f"wifi:{WIFI_WORD[m[1]]}"
    m = re.fullmatch(r"weather-([a-z-]+?)(-day)?", name)
    if m:
        w = m[1]
        night = w.endswith("-night")
        w = w.removesuffix("-night").removesuffix("-wind")
        key = ("w-none" if w == "none-available" else
               "w-storm" if "storm" in w else
               "w-snow" if "snow" in w or "hail" in w or "freezing" in w else
               "w-showers" if "showers" in w or "rain" in w else
               "w-fog" if w in ("fog", "mist") else
               "w-overcast" if w in ("overcast", "many-clouds") else
               "w-few" if w == "few-clouds" else
               "w-clouds" if w == "clouds" else
               "w-clear" if w == "clear" else None)
        if key in ("w-clear", "w-few") and night:
            key += "-night"
        return key
    m = re.fullmatch(r"network-mobile-(\d+)(-.*)?", name)
    if m:
        return f"bars:{BARS_LEVEL.get(int(m[1]), 2)}"
    return None


def status_entries(breeze_dir="/usr/share/icons/breeze-dark"):
    """One entry per glyph key; every matching Breeze status name is an alias."""
    names = set()
    files = list(Path(breeze_dir, "status").glob("*/*.svg")) + list(Path(breeze_dir).glob("*/*/weather-*.svg"))
    for f in files:
        n = f.stem
        if n.endswith("-rtl") or "-symbolic-rtl" in n:
            continue
        names.add(n.removesuffix("-symbolic"))
    names |= set(STATUS_FIXED)
    # names the hand-written entries already define stay with them
    taken = {n for _, name, _, _, al in ENTRIES for n in [name] + al}
    names -= taken
    by_glyph = {}
    for n in sorted(names):
        g = status_glyph(n)
        if g:
            by_glyph.setdefault(g, []).append(n)
    out = []
    for g, ns in sorted(by_glyph.items()):
        out.append(("status", ns[0], g, "line", ns[1:]))
    return out


# glyphs only used by the status table
from glyphs import G  # noqa: E402

G["bluetooth-on"] = G["bluetooth"]
G["bluetooth-line"] = [("l", G["bluetooth"][0][1])]
