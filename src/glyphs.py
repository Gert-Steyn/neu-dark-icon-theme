"""Glyph library for the Neu Dark icon theme.

Every glyph is drawn on a 24x24 grid as a list of (role, markup) pairs.
The build script decides how each role is painted, per size and context:

  l    line      main stroke             small: text colour   large: gradient
  a    accent    the part that "means"   small: gradient*     large: white
  d    dim       unlit / inactive part   small: text @ 30%    large: white @ 18%
  f    fill      solid text-colour dot   small: text colour   large: gradient
  af   accent fill (solid gradient)      small: gradient*     large: gradient
  cut  knock-out stroke in the background colour, drawn under a part that
       overlaps another (e.g. the bolt on a charging battery)

* in contexts drawn monochrome at small sizes (places, devices, apps,
  actions) accents are painted in the text colour too; only status icons
  and a few "active" icons keep the gradient when small. See build.py.
"""

import math


def P(d):
    return f'<path d="{d}"/>'


def C(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'


def R(x, y, w, h, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'


def E(cx, cy, rx, ry):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>'


def dot(x, y):
    return P(f"M{x} {y}v.01")


def _f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def gear_path(cx=12, cy=12, teeth=8, r_out=9.2, r_in=7.0, tooth=10, root=17):
    """Gear outline as one closed path (angles in degrees)."""
    pts = []
    step = 360 / teeth
    for i in range(teeth):
        a = i * step - 90
        for ang, r in ((a - root, r_in), (a - tooth, r_out), (a + tooth, r_out), (a + root, r_in)):
            t = math.radians(ang)
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    d = "M" + " L".join(f"{_f(x)} {_f(y)}" for x, y in pts) + "Z"
    return d


# ---------------------------------------------------------------- shapes ---
FOLDER = "M3.5 7a2 2 0 0 1 2-2h3.6a1.5 1.5 0 0 1 1.1.45L11.8 7H18.5a2 2 0 0 1 2 2v8.5a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2z"
SHIELD = "M12 3.5l7 2.7v5.3c0 4.2-2.9 7.6-7 9-4.1-1.4-7-4.8-7-9V6.2z"
STAR = "M12 3.8l2.5 5.1 5.6.8-4.1 3.9 1 5.6-5-2.6-5 2.6 1-5.6-4.1-3.9 5.6-.8z"
BELL = "M6.5 16.5V11a5.5 5.5 0 0 1 11 0v5.5l1.5 2h-14z"
SPEAKER = "M4 9.5h3.2L11.5 6v12l-4.3-3.5H4z"
MIC = R(9, 3, 6, 11, 3)
MOON = "M19 14.6A7.6 7.6 0 0 1 9.4 5a7.6 7.6 0 1 0 9.6 9.6z"
PLANE = ("M12 3.5c.8 0 1.4.7 1.4 1.5v5.2l6.8 4v1.9l-6.8-2v4l1.9 1.4v1.6L12 20.2l-3.3.9v-1.6l1.9-1.4v-4"
         "l-6.8 2v-1.9l6.8-4V5c0-.8.6-1.5 1.4-1.5z")
LOCK_BODY = R(5, 10.5, 14, 10, 2.5)
TRASH_LID = "M4 7h16M9.5 7V5.2a1.2 1.2 0 0 1 1.2-1.2h2.6a1.2 1.2 0 0 1 1.2 1.2V7"
TRASH_CAN = "M6 7l1 12.2A2 2 0 0 0 9 21h6a2 2 0 0 0 2-1.8L18 7"
CUP = "M5 9h11v4.5a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5z"

G = {}

# ---------------------------------------------------------------- places ---
G["folder"] = [("l", P(FOLDER)), ("a", P("M3.5 10h17"))]
G["folder-open"] = [
    ("l", P("M3.5 17V6.5a2 2 0 0 1 2-2h3.6l2 2H17a2 2 0 0 1 2 2v1.3")),
    ("a", P("M3.6 17.6l2.5-6.4A2 2 0 0 1 8 9.8h12a1 1 0 0 1 .9 1.4l-2.6 6.5a2.5 2.5 0 0 1-2.3 1.6H5a1.5 1.5 0 0 1-1.4-1.7z")),
]
G["home"] = [("l", P("M4 11.5L12 5l8 6.5")), ("l", P("M6.5 10v9.5h11V10")), ("a", P("M10.3 19.5v-5h3.4v5"))]
G["desktop"] = [("l", R(3, 4, 18, 12.5, 2.5)), ("a", P("M12 16.5V20M8 20h8"))]
G["documents"] = [("l", P("M6 3.5h8l4 4v13H6z")), ("l", P("M14 3.5v4h4")), ("a", P("M9 12h6M9 15.5h6"))]
G["download"] = [("a", P("M12 4v10.5M7.8 10.5L12 14.5l4.2-4")), ("l", P("M4.5 15v2.5a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V15"))]
G["upload"] = [("a", P("M12 15V4.5M7.8 8.5L12 4.5l4.2 4")), ("l", P("M4.5 15v2.5a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V15"))]
G["music"] = [("l", P("M9 17.5V6l10-2v11.5")), ("a", C(6.5, 17.5, 2.5)), ("a", C(16.5, 15.5, 2.5))]
G["pictures"] = [("l", R(3.5, 4.5, 17, 15, 2.5)), ("a", P("M4.5 17l4.5-4.5 4 4 2.5-2.5 4 4")), ("a", C(15.5, 9, 1.5))]
G["videos"] = [("l", R(3.5, 5, 17, 14, 2.5)), ("af", P("M10 9v6l5-3z"))]
G["templates"] = [("l", R(4, 4, 16, 16, 2.5)), ("l", P("M4 9h16")), ("a", P("M9.5 9v11"))]
G["share"] = [("l", C(17.5, 5.5, 2.5)), ("l", C(6.5, 12, 2.5)), ("l", C(17.5, 18.5, 2.5)),
              ("a", P("M8.7 10.8l6.6-4M8.7 13.2l6.6 4"))]
G["recent"] = [("l", C(12, 12, 8.5)), ("a", P("M12 7.5V12l3 2"))]
G["globe"] = [("l", C(12, 12, 8.5)), ("l", P("M3.5 12h17")),
              ("a", P("M12 3.5c2.4 2.5 3.5 5.3 3.5 8.5s-1.1 6-3.5 8.5c-2.4-2.5-3.5-5.3-3.5-8.5s1.1-6 3.5-8.5z"))]
G["root"] = [("l", P(SHIELD)), ("a", C(12, 10.5, 2)), ("a", P("M12 12.5V16"))]
G["cloud"] = [("l", P("M7 18.5a4.5 4.5 0 0 1-.7-8.9 6 6 0 0 1 11.5 1.4 3.8 3.8 0 0 1-.3 7.5z")),
              ("a", P("M12 16v-4.5M10 13.3l2-2 2 2"))]
G["code"] = [("l", P("M8.5 7l-5 5 5 5M15.5 7l5 5-5 5")), ("a", P("M13.5 5l-3 14"))]
G["git"] = [("l", C(6.5, 5.5, 2)), ("l", C(6.5, 18.5, 2)), ("l", C(17.5, 8, 2)), ("l", P("M6.5 7.5v9")),
            ("a", P("M17.5 10v1a3 3 0 0 1-3 3h-5a3 3 0 0 0-3 2.5"))]
G["important"] = [("l", C(12, 12, 8.5)), ("a", P("M12 7.5V13")), ("a", dot(12, 16.5))]
G["star"] = [("a", P(STAR))]
G["star-filled"] = [("af", P(STAR))]
G["bookmark"] = [("l", P("M6.5 3.5h11v17L12 16l-5.5 4.5z")), ("a", P("M9.5 8h5"))]
G["lock"] = [("l", LOCK_BODY), ("l", P("M8 10.5V8a4 4 0 0 1 8 0v2.5")), ("a", P("M12 14.5v2"))]
G["unlock"] = [("l", LOCK_BODY), ("l", P("M8 10.5V8a4 4 0 0 1 7.7-1.6")), ("a", P("M12 14.5v2"))]
G["gamepad"] = [("l", P("M7.5 7h9a4.5 4.5 0 0 1 4.4 5.4l-.8 3.9a2.8 2.8 0 0 1-4.9 1.2L13.6 15h-3.2l-1.6 2.5a2.8 2.8 0 0 1-4.9-1.2l-.8-3.9A4.5 4.5 0 0 1 7.5 7z")),
                ("a", P("M8.2 9.8v3.4M6.5 11.5h3.4")), ("a", dot(15.3, 12.3)), ("a", dot(17.3, 10.4))]
G["notes"] = [("l", P("M5 6h14M5 10h14M5 14h9")), ("a", P("M5 18h6"))]
G["mail"] = [("l", R(3.5, 5.5, 17, 13, 2.5)), ("a", P("M4.5 7.5l7.5 5.5 7.5-5.5"))]
G["mail-unread"] = G["mail"] + [("cut", C(19, 6, 2.6)), ("af", C(19, 6, 2.6))]
G["archive"] = [("l", R(3.5, 4.5, 17, 4.5, 1.5)), ("l", P("M5 9v8.5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V9")), ("a", P("M10 13h4"))]
G["trash"] = [("l", P(TRASH_LID)), ("l", P(TRASH_CAN))]
G["trash-full"] = [("l", P(TRASH_LID)), ("l", P(TRASH_CAN)), ("a", P("M10 11v6M14 11v6"))]
G["server"] = [("l", R(4, 4, 16, 7, 2)), ("l", R(4, 13, 16, 7, 2)), ("a", dot(7.8, 7.5)), ("a", dot(7.8, 16.5)),
               ("d", P("M11.5 7.5h5M11.5 16.5h5"))]
G["database"] = [("l", E(12, 6, 7, 2.5)), ("l", P("M5 6v12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5V6")),
                 ("a", P("M5 12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5"))]
G["user"] = [("l", C(12, 8, 4)), ("a", P("M4.5 20c.8-3.6 3.8-6 7.5-6s6.7 2.4 7.5 6"))]
G["users"] = [("l", C(9, 8, 3.5)), ("l", P("M3 19.5c.6-3 3-5 6-5s5.4 2 6 5")),
              ("a", C(17, 9.5, 2.5)), ("a", P("M17 14.5c2.1 0 3.6 1.4 4.2 3.5"))]
G["launcher"] = [("af", R(5, 5, 6, 6, 1.8)), ("af", R(13, 5, 6, 6, 1.8)), ("af", R(5, 13, 6, 6, 1.8)), ("l", C(16, 16, 3))]

# --------------------------------------------------------------- devices ---
G["computer"] = [("l", R(3, 4, 18, 12.5, 2.5)), ("a", P("M12 16.5V20M8 20h8"))]
G["laptop"] = [("l", R(5, 5, 14, 10.5, 2)), ("a", P("M2.5 19h19"))]
G["harddisk"] = [("l", R(3.5, 6, 17, 12, 2.5)), ("l", P("M3.5 12.5h17")), ("d", P("M7 15.3h4")), ("a", dot(16.5, 15.3))]
G["ssd"] = [("l", R(3.5, 5.5, 17, 13, 2.5)), ("a", R(7, 9, 4, 6, 1)), ("a", R(13, 9, 4, 6, 1))]
G["usb"] = [("l", R(8, 9, 8, 12, 2)), ("l", P("M9.5 9V3.5h5V9")), ("a", P("M11 5.8v.8M13 5.8v.8")), ("a", P("M12 13v4"))]
G["optical"] = [("l", C(12, 12, 8.5)), ("a", C(12, 12, 2.5)), ("d", P("M12 5.8a6.2 6.2 0 0 1 6.2 6.2"))]
G["sdcard"] = [("l", P("M8 3.5h7.5l3 3V19a1.5 1.5 0 0 1-1.5 1.5H7A1.5 1.5 0 0 1 5.5 19V6z")),
               ("a", P("M9 4v3.5M11.5 4v3.5M14 4v3.5"))]
G["floppy"] = [("l", P("M5 6a2 2 0 0 1 2-2h9l3 3v11a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2z")), ("a", P("M8.5 4v4h6V4")),
               ("l", P("M8 20v-5.5h8V20"))]
G["phone"] = [("l", R(7, 3, 10, 18, 2.5)), ("a", P("M11 17.5h2"))]
G["tablet"] = [("l", R(4.5, 3, 15, 18, 2.5)), ("a", P("M11 17.5h2"))]
G["printer"] = [("l", P("M7 9V4h10v5")),
                ("l", P("M7 17H5a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2")),
                ("a", R(7, 14, 10, 6, 1)), ("a", dot(17.5, 12))]
G["keyboard"] = [("l", R(2.5, 6, 19, 12, 2.5)),
                 ("d", P("M6 9.5h.01M9 9.5h.01M12 9.5h.01M15 9.5h.01M18 9.5h.01M6 12.5h.01M18 12.5h.01")),
                 ("a", P("M8.5 14.8h7"))]
G["mouse"] = [("l", R(6.5, 3, 11, 18, 5.5)), ("a", P("M12 7v3"))]
G["touchpad"] = [("l", R(3.5, 4.5, 17, 15, 2.5)), ("l", P("M3.5 15h17")), ("a", P("M12 15v4.5"))]
G["headphones"] = [("l", P("M4 15v-3a8 8 0 0 1 16 0v3")), ("a", R(3.5, 14, 4, 6.5, 1.8)), ("a", R(16.5, 14, 4, 6.5, 1.8))]
G["speakers"] = [("l", R(6, 3, 12, 18, 2.5)), ("a", C(12, 14, 3)), ("l", dot(12, 7.5))]
G["audiocard"] = [("l", R(3, 5.5, 18, 11.5, 2)), ("l", P("M6.5 17v3M9.5 17v3M12.5 17v3")), ("a", C(15.5, 11.2, 2.2)),
                  ("d", P("M6.5 9h4M6.5 12.5h4"))]
G["microphone"] = [("a", MIC), ("l", P("M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"))]
G["camera"] = [("l", P("M4 8.5a2 2 0 0 1 2-2h2l1.5-2h5l1.5 2h2a2 2 0 0 1 2 2V18a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z")),
               ("a", C(12, 13, 3.5))]
G["videocam"] = [("l", R(3, 6.5, 13, 11, 2.5)), ("a", P("M16 10.5l5-3v9l-5-3"))]
G["webcam"] = [("l", C(12, 10, 6.5)), ("a", C(12, 10, 2.5)), ("l", P("M8 20h8M12 16.5V20"))]
G["tv"] = [("l", R(3, 6, 18, 13, 2.5)), ("a", P("M8.5 2.5L12 6l3.5-3.5"))]
G["network"] = [("l", R(9, 3, 6, 5, 1.5)), ("l", R(3, 16, 6, 5, 1.5)), ("l", R(15, 16, 6, 5, 1.5)),
                ("a", P("M12 8v4M6 16v-2a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v2"))]
G["bluetooth"] = [("a", P("M7 7.5l10 9-5 4.5V3l5 4.5-10 9"))]
G["modem"] = [("l", R(3, 13, 18, 7, 2)), ("a", P("M7 16.5h.01M10 16.5h.01")), ("l", P("M17 13V5")),
              ("d", P("M14.5 6.5a3.5 3.5 0 0 1 5 0"))]
G["vpn"] = [("l", P(SHIELD)), ("a", P("M9.3 12.2l2 2 3.5-3.6"))]
G["scanner"] = [("l", R(3, 11, 18, 8.5, 2)), ("l", P("M5 11L18 4.5")), ("a", P("M6.5 15h5")), ("a", dot(17, 15))]

# ---------------------------------------------------------------- status ---
G["bell"] = [("l", P(BELL)), ("l", P("M10 20.5a2 2 0 0 0 4 0"))]
G["bell-active"] = G["bell"] + [("cut", C(18, 5.5, 2.8)), ("af", C(18, 5.5, 2.8))]
G["bell-off"] = G["bell"] + [("cut", P("M4 4l16 16")), ("l", P("M4 4l16 16"))]
G["check-circle"] = [("a", C(12, 12, 8.5)), ("l", P("M8.4 12.3l2.5 2.5 4.7-5"))]
G["update"] = [("a", C(12, 12, 8.5)), ("l", P("M12 16V8M8.5 11.5L12 8l3.5 3.5"))]
G["update-high"] = [("af", C(12, 12, 9.2)), ("cut", P("M12 16V8M8.5 11.5L12 8l3.5 3.5"))]
G["sync"] = [("l", P("M19 12a7 7 0 0 1-12.3 4.6M5 12a7 7 0 0 1 12.3-4.6")),
             ("a", P("M17.6 3.8v3.8h-3.8M6.4 20.2v-3.8h3.8"))]
G["moon"] = [("l", P(MOON))]
G["moon-on"] = [("af", P(MOON))]
G["sun"] = [("a", C(12, 12, 4)),
            ("l", P("M12 2.8v1.7M12 19.5v1.7M2.8 12h1.7M19.5 12h1.7M5.5 5.5l1.2 1.2M17.3 17.3l1.2 1.2M5.5 18.5l1.2-1.2M17.3 6.7l1.2-1.2"))]
G["info"] = [("a", C(12, 12, 8.5)), ("l", P("M12 11v5.5")), ("l", dot(12, 7.8))]
G["warning"] = [("a", P("M10.3 4.8a2 2 0 0 1 3.4 0l7.1 12.4a2 2 0 0 1-1.7 3H4.9a2 2 0 0 1-1.7-3z")),
                ("l", P("M12 9.5v4.5")), ("l", dot(12, 17))]
G["error"] = [("a", C(12, 12, 8.5)), ("l", P("M9 9l6 6M15 9l-6 6"))]
G["question"] = [("a", C(12, 12, 8.5)),
                 ("l", P("M9.6 9.6a2.5 2.5 0 1 1 3.6 2.2c-.7.4-1.2.9-1.2 1.7v.3")), ("l", dot(12, 16.8))]
G["pause"] = [("a", C(12, 12, 8.5)), ("l", P("M10 9v6M14 9v6"))]
G["offline"] = [("d", C(12, 12, 8.5)), ("l", P("M8.5 12h7"))]
G["play"] = [("af", P("M8 5.5v13l10.5-6.5z"))]
G["paused"] = [("af", R(6.5, 5.5, 4, 13, 1.3)), ("af", R(13.5, 5.5, 4, 13, 1.3))]
G["stopped"] = [("l", R(6, 6, 12, 12, 2.5))]
G["shield-high"] = [("a", P(SHIELD)), ("l", P("M9.3 12.2l2 2 3.5-3.6"))]
G["shield-medium"] = [("a", P(SHIELD)), ("l", P("M12 8.5v4")), ("l", dot(12, 15.5))]
G["shield-low"] = [("l", P(SHIELD)), ("l", P("M9.5 9.5l5 5M14.5 9.5l-5 5"))]
G["caps"] = [("a", P("M12 4l7 7h-3.8v4H8.8v-4H5z")), ("l", P("M8.8 19h6.4"))]
G["numlock"] = [("l", R(4.5, 4.5, 15, 15, 3)), ("a", P("M10.5 9l2-1.5V16.5"))]
G["touchpad-off"] = G["touchpad"] + [("cut", P("M4 4l16 16")), ("l", P("M4 4l16 16"))]
G["clipboard"] = [("l", P("M9 4.5H7a2 2 0 0 0-2 2V19a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V6.5a2 2 0 0 0-2-2h-2")),
                  ("l", R(9, 3, 6, 3.5, 1.2)), ("a", P("M9 11h6M9 14.5h4"))]
G["eject"] = [("af", P("M12 4.5l7 8H5z")), ("l", P("M5.5 17.5h13"))]
G["thermo-cold"] = [("l", P("M10 14.5V5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z")), ("a", P("M12 14v3"))]
G["thermo-normal"] = [("l", P("M10 14.5V5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z")), ("a", P("M12 10v7"))]
G["thermo-warm"] = [("l", P("M10 14.5V5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z")), ("a", P("M12 6v11"))]
G["presence-online"] = [("af", C(12, 12, 7))]
G["presence-away"] = [("a", C(12, 12, 7.5)), ("l", P("M12 8v4l2.5 1.5"))]
G["presence-busy"] = [("a", C(12, 12, 7.5)), ("l", P("M8.5 12h7"))]
G["presence-offline"] = [("d", C(12, 12, 7.5))]
G["camera-off"] = G["videocam"] + [("cut", P("M3.5 3.5l17 17")), ("l", P("M3.5 3.5l17 17"))]
G["spinner"] = [("d", C(12, 12, 8)), ("a", P("M12 4a8 8 0 0 1 8 8"))]
G["image-missing"] = [("l", R(3.5, 4.5, 17, 15, 2.5)), ("d", P("M4.5 17l4.5-4.5 4 4 2.5-2.5 4 4")),
                      ("l", P("M9.5 7.5l5 5M14.5 7.5l-5 5"))]
G["cup"] = [("l", P(CUP)), ("l", P("M16 10.5h1.3a2.5 2.5 0 0 1 0 5H16")), ("l", P("M8 3.5v2.5M11.5 3.5v2.5"))]
G["cup-on"] = [("af", P(CUP)), ("l", P("M16 10.5h1.3a2.5 2.5 0 0 1 0 5H16")), ("a", P("M8 3.5v2.5M11.5 3.5v2.5"))]
G["plane"] = [("l", P(PLANE))]
G["plane-on"] = [("af", P(PLANE))]
G["bluetooth-off"] = [("d", P("M7 7.5l10 9-5 4.5V3l5 4.5-10 9")), ("l", P("M4 4l16 16"))]
G["gauge"] = [("l", P("M4.5 17.5a8 8 0 1 1 15 0")), ("a", P("M12 14.5l4-5")), ("f", C(12, 14.5, 1.6))]
G["balance"] = [("l", P("M12 4v15.5M8 19.5h8M5 7h14")),
                ("a", P("M5 7l-2.5 6a2.5 2.5 0 0 0 5 0zM19 7l-2.5 6a2.5 2.5 0 0 0 5 0z"))]
G["leaf"] = [("l", P("M5 19c0-8 5-14 15-14 0 10-6 15-14 15z")), ("a", P("M5 19l8-8"))]
G["kdeconnect"] = [("l", R(4.5, 3, 9, 18, 2.2)), ("l", P("M8 17.5h2")),
                   ("a", P("M17 9a4 4 0 0 1 0 6M19.5 6.5a7.5 7.5 0 0 1 0 11"))]

# --------------------------------------------------------------- session ---
G["power"] = [("l", P("M7 6.6a7.5 7.5 0 1 0 10 0")), ("a", P("M12 3.5v8"))]
G["reboot"] = [("l", P("M19.5 12a7.5 7.5 0 1 1-2.2-5.3")), ("a", P("M19.7 4v4.7H15"))]
G["logout"] = [("l", P("M10 4.5H6.5a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2H10")), ("a", P("M10 12h10M16.5 8.5L20 12l-3.5 3.5"))]
G["suspend"] = [("l", P(MOON)), ("a", P("M15 4.5h3.5L15 8.5h3.5"))]
G["hibernate"] = [("l", P("M12 3v18M4.2 7.5l15.6 9M4.2 16.5l15.6-9")),
                  ("a", P("M9.5 4.5L12 7l2.5-2.5M9.5 19.5L12 17l2.5 2.5"))]

# ------------------------------------------------------------------ apps ---
G["gear"] = [("l", P(gear_path())), ("a", C(12, 12, 3))]
G["files"] = G["folder-open"]
G["terminal"] = [("l", R(3, 4.5, 18, 15, 2.5)), ("a", P("M7 9.5l3 2.5-3 2.5")), ("l", P("M12.5 15h4.5"))]
G["monitor"] = [("l", R(3, 4.5, 18, 15, 2.5)), ("a", P("M6 13h2.8l1.9-4 3 7.5 1.9-3.5H18"))]
G["bag"] = [("l", P("M5 8h14l-1 11.4a2 2 0 0 1-2 1.6H8a2 2 0 0 1-2-1.6z")), ("a", P("M9 10.5V7a3 3 0 0 1 6 0v3.5"))]
G["chip"] = [("l", R(6, 6, 12, 12, 2)), ("a", R(9.5, 9.5, 5, 5, 1)),
             ("d", P("M9.5 3v3M14.5 3v3M9.5 18v3M14.5 18v3M3 9.5h3M3 14.5h3M18 9.5h3M18 14.5h3"))]
G["help"] = [("l", C(12, 12, 8.5)),
             ("a", P("M9.6 9.6a2.5 2.5 0 1 1 3.6 2.2c-.7.4-1.2.9-1.2 1.7v.3")), ("a", dot(12, 16.8))]
G["search"] = [("l", C(10.5, 10.5, 6.5)), ("a", P("M15.5 15.5L20 20"))]
G["pie"] = [("l", P("M20.5 12A8.5 8.5 0 1 1 12 3.5")), ("a", P("M12 3.5A8.5 8.5 0 0 1 20.5 12H12z"))]
G["wallet"] = [("l", R(3.5, 6.5, 17, 13, 2.5)), ("l", P("M6.5 6.5l8-3 1.2 3")),
               ("a", P("M20.5 11h-3.5a2 2 0 0 0 0 4h3.5")), ("a", dot(17, 13))]
G["screenshot"] = [("l", P("M4 8.5V6a2 2 0 0 1 2-2h2.5M15.5 4H18a2 2 0 0 1 2 2v2.5M20 15.5V18a2 2 0 0 1-2 2h-2.5M8.5 20H6a2 2 0 0 1-2-2v-2.5")),
                   ("a", C(12, 12, 3.5))]


# ------------------------------------------------------ parametric glyphs ---
def battery(level, charging=False):
    g = [("l", R(2.5, 7, 17, 10, 2.5)), ("l", P("M21.5 10.5v3"))]
    w = round(12 * level / 100, 2)
    if level == 0:
        pass
    elif w > 0:
        g.append(("af", R(5, 9.5, max(w, 1.6), 5, 1)))
    if charging:
        bolt = "M12.6 6.2L9.4 12.2h4L10.8 17.8"
        g += [("cut", P(bolt)), ("l", P(bolt))]
    elif level <= 10:
        g += [("l", P("M11 9.6v2.6")), ("l", dot(11, 14.6))]
    return g


def battery_missing():
    return [("d", R(2.5, 7, 17, 10, 2.5)), ("d", P("M21.5 10.5v3")), ("l", P("M8.5 9.5l5 5M13.5 9.5l-5 5"))]


def wifi(level, off=False):
    """level 0..4 → lit parts: dot, then three arcs."""
    parts = [P("M12 18.5h.01"), P("M9.3 15.6a3.8 3.8 0 0 1 5.4 0"),
             P("M6.4 12.6a8 8 0 0 1 11.2 0"), P("M3.5 9.6a12.2 12.2 0 0 1 17 0")]
    g = [("a" if i < level else "d", p) for i, p in enumerate(parts)]
    if off:
        g += [("cut", P("M4 4l16 16")), ("l", P("M4 4l16 16"))]
    return g


def bars(level, off=False):
    parts = [P("M5 19v-2.5"), P("M9.7 19v-5.5"), P("M14.3 19v-8.5"), P("M19 19V7.5")]
    g = [("a" if i < level else "d", p) for i, p in enumerate(parts)]
    if off:
        g += [("cut", P("M4 4l16 16")), ("l", P("M4 4l16 16"))]
    return g


def volume(level):
    """level 0 = muted, 1..3 waves."""
    g = [("l", P(SPEAKER))]
    if level == 0:
        g.append(("l", P("M15.5 9.5l5 5M20.5 9.5l-5 5")))
        return g
    waves = [P("M14.5 10a3 3 0 0 1 0 4"), P("M16.8 7.8a6.2 6.2 0 0 1 0 8.4"), P("M19.1 5.6a9.4 9.4 0 0 1 0 12.8")]
    g += [("a" if i < level else "d", w) for i, w in enumerate(waves)]
    return g


def mic(level):
    g = [("l", MIC), ("l", P("M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"))]
    if level == 0:
        g += [("cut", P("M4 4l16 16")), ("l", P("M4 4l16 16"))]
        return g
    h = {1: 2.2, 2: 4.4, 3: 6.6}[level]
    g.append(("af", R(10.9, 12.2 - h, 2.2, h, 1.1)))
    return g


def wired(state):
    g = [(r if state != "off" else ("d" if r == "a" else r), m) for r, m in G["network"]]
    if state == "off":
        g += [("cut", P("M4 4l16 16")), ("l", P("M4 4l16 16"))]
    return g


def resolve(key):
    """Return the element list for a glyph key; parametric keys use ':'."""
    if key in G:
        return G[key]
    name, *args = key.split(":")
    if name == "battery":
        return battery(int(args[0]), len(args) > 1 and args[1] == "c")
    if name == "battery-missing":
        return battery_missing()
    if name == "wifi":
        return wifi(int(args[0]), len(args) > 1 and args[1] == "off")
    if name == "bars":
        return bars(int(args[0]), len(args) > 1 and args[1] == "off")
    if name == "volume":
        return volume(int(args[0]))
    if name == "mic":
        return mic(int(args[0]))
    if name == "wired":
        return wired(args[0])
    raise KeyError(key)


# ------------------------------------------------- tray round 2 additions ---
G["speedometer"] = [("l", P("M4.5 17.5a8 8 0 1 1 15 0")), ("a", P("M12 14.5V8.5")), ("f", C(12, 14.5, 1.6))]
G["sun-low"] = [("a", C(12, 12, 3.2)),
                ("d", P("M12 5.5v.8M12 17.7v.8M5.5 12h.8M17.7 12h.8M7.4 7.4l.6.6M16 16l.6.6M7.4 16.6l.6-.6M16 8l.6-.6"))]

# chevrons and arrows (tray expander, popup navigation)
G["chev-up"] = [("l", P("M6 15l6-6 6 6"))]
G["chev-down"] = [("l", P("M6 9l6 6 6-6"))]
G["chev-left"] = [("l", P("M15 6l-6 6 6 6"))]
G["chev-right"] = [("l", P("M9 6l6 6-6 6"))]
G["chev-up-2"] = [("l", P("M6 12.5l6-6 6 6M6 18l6-6 6 6"))]
G["chev-down-2"] = [("l", P("M6 6l6 6 6-6M6 11.5l6 6 6-6"))]
G["chev-left-2"] = [("l", P("M12.5 6l-6 6 6 6M18 6l-6 6 6 6"))]
G["chev-right-2"] = [("l", P("M6 6l6 6-6 6M11.5 6l6 6-6 6"))]
G["go-up"] = [("l", P("M12 19V5M6 11l6-6 6 6"))]
G["go-down"] = [("l", P("M12 5v14M6 13l6 6 6-6"))]
G["go-next"] = [("l", P("M5 12h14M13 6l6 6-6 6"))]
G["go-previous"] = [("l", P("M19 12H5M11 6l-6 6 6 6"))]

# weather
CLOUD_BIG = "M7 18.5a4.5 4.5 0 0 1-.7-8.9 6 6 0 0 1 11.5 1.4 3.8 3.8 0 0 1-.3 7.5z"
CLOUD = "M7 16a4 4 0 0 1-.6-8 5.5 5.5 0 0 1 10.6 1.4 3.3 3.3 0 0 1-.5 6.6z"
CLOUD_SMALL = "M7 20a3.4 3.4 0 0 1-.5-6.8 4.6 4.6 0 0 1 8.9 1.2 2.8 2.8 0 0 1-.4 5.6z"
SUN_SMALL = [("a", C(15.5, 8.5, 3)),
             ("l", P("M15.5 3v1.2M21 8.5h-1.2M19.4 4.6l-.85.85M11.6 4.6l.85.85M19.4 12.4l-.85-.85"))]
MOON_SMALL = [("a", P("M20 11.3A4.8 4.8 0 0 1 14 5.3a4.8 4.8 0 1 0 6 6z"))]
G["w-clear"] = G["sun"]
G["w-clear-night"] = [("a", P(MOON))]
G["w-few"] = SUN_SMALL + [("cut", P(CLOUD_SMALL)), ("l", P(CLOUD_SMALL))]
G["w-few-night"] = MOON_SMALL + [("cut", P(CLOUD_SMALL)), ("l", P(CLOUD_SMALL))]
G["w-clouds"] = [("l", P(CLOUD_BIG))]
G["w-overcast"] = [("d", P("M10 8.5a5 5 0 0 1 9 1.5 3 3 0 0 1 .5 5.8")), ("l", P(CLOUD_SMALL))]
G["w-showers"] = [("l", P(CLOUD)), ("a", P("M8.5 18.8l-1 2.2M12.5 18.8l-1 2.2M16.5 18.8l-1 2.2"))]
G["w-snow"] = [("l", P(CLOUD)), ("a", P("M8 19.5h.01M12 20.5h.01M16 19.5h.01"))]
G["w-storm"] = [("l", P(CLOUD)), ("a", P("M12.8 14.5l-2.3 3.5h3l-2.3 3.5"))]
G["w-fog"] = [("l", P("M4 8h16M4 16h16")), ("a", P("M6 12h12")), ("d", P("M8 20h8"))]
G["w-none"] = [("d", P(CLOUD_BIG)), ("l", P("M10.3 11.2a1.9 1.9 0 1 1 2.6 1.8c-.5.2-.9.6-.9 1.2")), ("l", dot(12, 16.6))]
