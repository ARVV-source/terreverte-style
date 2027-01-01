#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 ARVV-source
# SPDX-License-Identifier: GPL-3.0-or-later
"""Draws TerreverteGlass, the Kvantum theme for app windows: blurred glass, flat controls, olive for what is chosen.
Buttons, fields, lists, menus and so on are drawn here. The rest (arrows, shadows, small signs) is KvMojave,
a theme that comes with Kvantum (Tsu Jan, GPL-3.0-or-later), in these colors.
Usage: windows.py FOLDER_OF_KVMOJAVE TARGET_FOLDER"""
import colorsys
import re
import sys
from pathlib import Path

SEE_THROUGH = 22  # percent: 0 is solid
MENU_SEE_THROUGH = 4
ACCENT, INK, TEXT, QUIET = "#8f9f5c", "#12140d", "#f1efe2", "#bec4b0"
CHOSEN = "#66733f"  # selected rows: darker than the accent, so the light text reads well on it
BACK, PANEL, OLIVE_TEXT = "#1c1d1a", "#242521", "#b4c47f"
MENU = "#161714"  # menus and tooltips: nearly black, like the popups of Plasma

# name: (radius, {state: (fill, opacity, outline, outline opacity)})
LIGHT = TEXT
FRAMES = {
    "button": (6, {"normal": (LIGHT, .08, LIGHT, .07), "focused": (LIGHT, .14, LIGHT, .10), "pressed": (LIGHT, .20, LIGHT, .10),
                   "toggled": (ACCENT, 1, ACCENT, 1), "toggled-inactive": (ACCENT, .75, ACCENT, 0)}),
    "tbutton": (6, {"normal": (LIGHT, 0, LIGHT, 0), "focused": (LIGHT, .10, LIGHT, 0), "pressed": (LIGHT, .16, LIGHT, 0),
                    "toggled": (LIGHT, .15, LIGHT, 0), "toggled-inactive": (LIGHT, .10, LIGHT, 0)}),
    "tab": (6, {"normal": (LIGHT, 0, LIGHT, 0), "focused": (LIGHT, .07, LIGHT, 0), "toggled": (LIGHT, .15, LIGHT, .06),
                "toggled-inactive": (LIGHT, .10, LIGHT, 0)}),
    "le": (6, {"normal": ("#000000", .24, LIGHT, .10), "focused": ("#000000", .30, ACCENT, 1)}),
    "lineedit": (6, {"normal": ("#000000", .24, LIGHT, .10), "focused": ("#000000", .30, ACCENT, 1)}),
    "tlineedit": (6, {"normal": ("#000000", .24, LIGHT, .10), "focused": ("#000000", .30, ACCENT, 1)}),
    "itemview": (5, {"focused": (LIGHT, .08, LIGHT, 0), "pressed": (CHOSEN, 1, CHOSEN, 0), "toggled": (CHOSEN, 1, CHOSEN, 0)}),
    "menuitem": (8, {"normal": (ACCENT, 1, ACCENT, 0)}),
    "menu": (14, {"normal": (MENU, 1, LIGHT, .09)}),
    "tooltip": (9, {"normal": (MENU, .96, LIGHT, .09)}),
    "menubar": (1, {"normal": (BACK, 1, LIGHT, 0)}),
    "common": (6, {"normal": (LIGHT, 0, LIGHT, .09)}),
    "group": (8, {"normal": (LIGHT, .05, LIGHT, 0)}),
    "tframe": (8, {"normal": (LIGHT, .05, LIGHT, 0)}),
    "dock": (1, {"normal": (LIGHT, 0, LIGHT, 0), "focused": (LIGHT, 0, LIGHT, 0)}),
    "focus": (6, {"": (LIGHT, 0, ACCENT, 1)}),
    "button-focus": (6, {"": (LIGHT, 0, ACCENT, .9)}),
    "progress": (3, {"normal": (LIGHT, .18, LIGHT, 0)}),
    "progress-pattern": (3, {"normal": (ACCENT, 1, ACCENT, 0), "normal-inactive": (ACCENT, 1, ACCENT, 0), "disabled": (LIGHT, .25, LIGHT, 0)}),
    "slider": (3, {"normal": (LIGHT, .18, LIGHT, 0), "toggled": (ACCENT, 1, ACCENT, 0), "toggled-inactive": (ACCENT, 1, ACCENT, 0)}),
    "scrollbarslider": (4, {"normal": (LIGHT, .22, LIGHT, 0), "focused": (LIGHT, .36, LIGHT, 0), "pressed": (LIGHT, .46, LIGHT, 0)}),
}
MIDDLE = 12  # size of the part that stretches


def piece(id_, x, y, inner, rotation=0, w=0, h=0):
    turn = f" rotate({rotation} {w / 2} {h / 2})" if rotation else ""
    return f'<g id="{id_}"><g transform="translate({x} {y}){turn}">{inner}</g></g>'


def frame(name, r, state, look, x, y):
    fill, op, edge, edge_op = look
    m, prefix = MIDDLE, f"{name}-{state}" if state else name

    def paint(d):
        return f'<path fill="{fill}" fill-opacity="{op}" d="{d}"/>'

    def line(d):
        return f'<path fill="{edge}" fill-opacity="{edge_op}" d="{d}"/>' if edge_op and r > 1 else ""
    corner = paint(f"M0 {r}A{r} {r} 0 0 1 {r} 0V{r}Z") + (line(f"M0 {r}A{r} {r} 0 0 1 {r} 0V1A{r - 1} {r - 1} 0 0 0 1 {r}Z") if r > 1 else "")
    top = paint(f"M0 0H{m}V{r}H0Z") + line(f"M0 0H{m}V1H0Z")
    left = paint(f"M0 0H{r}V{m}H0Z") + line(f"M0 0H1V{m}H0Z")
    a, b, c = 0, r + 3, r + m + 6
    parts = [
        piece(prefix + "-topleft", x + a, y + a, corner), piece(prefix + "-topright", x + c, y + a, corner, 90, r, r),
        piece(prefix + "-bottomright", x + c, y + c, corner, 180, r, r), piece(prefix + "-bottomleft", x + a, y + c, corner, 270, r, r),
        piece(prefix + "-top", x + b, y + a, top), piece(prefix + "-bottom", x + b, y + c, top, 180, m, r),
        piece(prefix + "-left", x + a, y + b, left), piece(prefix + "-right", x + c, y + b, left, 180, r, m),
    ]
    if state:
        parts.append(piece(prefix, x + b, y + b, paint(f"M0 0H{m}V{m}H0Z")))
    return "".join(parts)


def box(id_, x, y, round_, state):
    """Check boxes and radio buttons, 18 x 18"""
    shape = '<circle cx="9" cy="9" r="{r}" {s}/>' if round_ else '<rect x="{e}" y="{e}" width="{w}" height="{w}" rx="4.5" {s}/>'
    on = state != "off" and state != "hover"
    look = f'fill="{ACCENT}"' if on else f'fill="#000" fill-opacity=".22" stroke="{ACCENT if state == "hover" else LIGHT}" stroke-opacity="{1 if state == "hover" else .38}"'
    body = shape.format(r=8 if on else 7.5, e=1 if on else 1.5, w=16 if on else 15, s=look)
    sign = {"on": f'<circle cx="9" cy="9" r="3" fill="{INK}"/>' if round_ else f'<path d="M5.2 9.3 8 12l5-6" fill="none" stroke="{INK}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
            "some": f'<path d="M5.5 9h7" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'}.get(state, "")
    return piece(id_, x, y, '<rect width="18" height="18" fill="#000" fill-opacity="0"/>' + body + sign)


def drawing():
    parts, x, y = [], 600, 0
    for name, (r, states) in FRAMES.items():
        x = 600
        for state, look in states.items():
            parts.append(frame(name, r, state, look, x, y))
            x += 60
        y += 60
    for state in ("normal", "normal-inactive"):
        for name in ("window", "dialog"):
            parts.append(piece(f"{name}-{state}", x, y, f'<path fill="{BACK}" d="M0 0H30V30H0Z"/>'))
            x += 40
    y += 40
    x = 600
    for prefix in ("", "item-", "menu-"):
        for kind, round_ in (("checkbox", False), ("radio", True)):
            for state, look in {"normal": "off", "focused": "hover", "checked-normal": "on", "checked-focused": "on", "checked-normal-inactive": "on",
                                "tristate-normal": "some", "tristate-focused": "some", "tristate-normal-inactive": "some"}.items():
                if round_ and "tristate" in state:
                    continue
                parts.append(box(f"{prefix}{kind}-{state}", x, y, round_, look))
                x += 30
    x, y = 600, y + 40
    for state, shade in {"normal": TEXT, "focused": "#ffffff", "pressed": "#ffffff", "disabled": "#8a8b80"}.items():
        parts.append(piece(f"slidercursor-{state}", x, y, f'<circle cx="9" cy="9" r="8.5" fill="#000" fill-opacity=".25"/><circle cx="9" cy="8.6" r="7.6" fill="{shade}"/>'))
        x += 30
    for state, op in {"normal": 0, "focused": .08, "pressed": .14, "toggled": .14}.items():
        parts.append(piece(f"header-{state}", x, y, f'<path fill="{LIGHT}" fill-opacity="{op}" d="M0 0H12V12H0Z"/>'))
        x += 30
    parts.append(piece("button-default-indicator", x, y, '<path fill="#000" fill-opacity="0" d="M0 0H12V12H0Z"/>'))
    x += 30
    for state in ("pressed", "toggled"):
        parts.append(piece(f"menubaritem-{state}", x, y, f'<path fill="{LIGHT}" fill-opacity=".14" d="M0 0H12V12H0Z"/>'))
        x += 30
    return "\n".join(parts)


HEXA = re.compile(r"#[0-9a-fA-F]{6}\b")


def recolor(match):
    old = match.group(0).lower()
    r, g, b = (int(old[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if s < .13 or l < .03:  # grays, with a trace of olive
        return TEXT if l > .93 else "#%02x%02x%02x" % tuple(round(255 * min(1, l * k)) for k in (1, 1.01, .94))
    if .5 < h < .78:  # blues
        return "#%02x%02x%02x" % tuple(round(255 * c) for c in colorsys.hls_to_rgb(74 / 360, l, .27))
    return old


def svg(base):
    new = drawing()
    mine = set(re.findall(r'id="([^"]+)"', new))
    # The old pieces stay under another name: some of the ones that are kept are copies of them
    base = re.sub(r'id="([^"]+)"', lambda m: f'id="base-{m[1]}"' if m[1] in mine else m[0], HEXA.sub(recolor, base))
    base = re.sub(r'href="#([^"]+)"', lambda m: f'href="#base-{m[1]}"' if m[1] in mine else m[0], base)
    # Without these, Kvantum would stretch the old round shapes over the new ones
    base = re.sub(r'(id="|href="#)(expand-|button-separator)', r'\1base-\2', base)
    return base.replace("</svg>", new + "\n</svg>")


# Video, drawing and office apps paint their own window: glass gives them black or see-through areas
SOLID = "kaffeine,kmplayer,kdenlive,vlc,smplayer,avidemux3_qt5,kamoso,dragon,digikam,krita,obs,mpv,QtCreator,VirtualBox,VirtualBoxVM,soffice.bin,lyx"
GENERAL = {
    "opaque": SOLID,
    "author": "ARVV-source, partly from KvMojave by Tsu Jan", "comment": "Olive glass for Terreverte",
    "x11drag": "menubar_and_primary_toolbar", "reduce_window_opacity": SEE_THROUGH, "reduce_menu_opacity": MENU_SEE_THROUGH, "group_toolbar_buttons": "false",
    "center_toolbar_handle": "true", "scroll_width": 8, "slider_width": 6, "check_size": 18, "progressbar_thickness": 6,
    "spread_menuitems": "false", "menu_shadow_depth": 7, "layout_spacing": 4, "toolbar_interior_spacing": 4, "spread_progressbar": "true",
    "transparent_dolphin_view": "true", "no_selection_tint": "true",
    "window.color": BACK, "inactive.window.color": BACK, "base.color": "#17181559", "inactive.base.color": "#17181559",
    "alt.base.color": "#22231f59", "inactive.alt.base.color": "#22231f59", "button.color": "#2f302b", "highlight.color": CHOSEN,
    "inactive.highlight.color": "#565f38", "highlight.text.color": TEXT, "inactive.highlight.text.color": TEXT, "tooltip.base.color": MENU,
    "text.color": TEXT, "inactive.text.color": TEXT, "link.color": OLIVE_TEXT, "link.visited.color": "#b59a78",
}
SECTIONS = {  # frame: the size of the corners, the same as the radius above
    "PanelButtonCommand": {"frame": 6, "focusRect": "false", "focusFrame": "true", "text.shadow": "false", "frame.expansion": 0, "text.toggle.color": INK, "text.toggle.inactive.color": INK,
                           "text.margin.top": 1, "text.margin.bottom": 1, "text.margin.left": 3, "text.margin.right": 3},
    "ToolbarButton": {"text.press.color": TEXT, "text.toggle.color": TEXT, "text.toggle.inactive.color": TEXT},
    "Dock": {"frame": 1}, "LineEdit": {"frame": 5, "frame.expandedElement": None, "interior.expandedElement": None},
    "Tab": {"interior.element": "tab", "frame.element": "tab", "text.toggle.color": TEXT, "text.toggle.inactive.color": TEXT, "text.bold": "false", "focusFrame": "false"},
    "TabFrame": {"frame": 6}, "HeaderSection": {"frame": "false", "interior.element": "header", "text.toggle.color": TEXT},
    "Toolbar": {"frame.top": 0, "frame.bottom": 1, "frame.left": 0, "frame.right": 0}, "GenericFrame": {"frame": 3},
    "ItemView": {"frame": 5, "text.press.color": TEXT, "text.toggle.color": TEXT, "text.toggle.inactive.color": TEXT, "text.margin.left": 1, "text.margin.right": 1},
    "ScrollbarSlider": {"frame": 4}, "MenuItem": {"frame": 8, "text.focus.color": INK, "text.margin.top": 0, "text.margin.bottom": 0, "text.margin.left": 2, "text.margin.right": 2},
    "Menu": {"frame": 10}, "GroupBox": {"frame": 7}, "ToolTip": {"frame": 8}, "Slider": {"frame": 3, "focusFrame": "false"}, "Progressbar": {"frame": 3}, "ProgressbarContents": {"frame": 3},
    "MenuBar": {"frame": 0}, "IndicatorSpinBox": {"frame": 5},
}


def config(base):
    out, section, done = [], "", set()

    def missing():
        return [f"{k}={v}" for k, v in wanted(section).items() if v is not None and k not in done]

    def wanted(name):
        if name in ("%General", "GeneralColors", "Hacks"):
            return {}
        w = dict(SECTIONS.get(name, {}))
        if isinstance(w.get("frame"), int):
            size = w.pop("frame")
            w = {**{f"frame.{side}": size for side in ("top", "bottom", "left", "right")}, **w}
        return w
    for raw in base.splitlines():
        line = raw.strip()
        if line.startswith("["):
            out += missing() + [""]
            section, done = line[1:-1], set()
            out.append(line)
            continue
        key, eq, value = line.partition("=")
        if not eq:
            continue
        values = GENERAL if section in ("%General", "GeneralColors", "Hacks") else wanted(section)
        if key in values:
            done.add(key)
            if values[key] is not None:
                out.append(f"{key}={values[key]}")
            continue
        if "color" in key:
            value = {"white": TEXT, "black": INK, "#fafafa": TEXT, "#fdfdfd": TEXT, "#f5f5f5": TEXT, "#e1e1e1": QUIET, "#ebebeb": QUIET,
                     "#9bccff": OLIVE_TEXT, "#191919": INK, "#141414": INK}.get(value.lower(), value)
        out.append(f"{key}={value}")
    return "\n".join(out + missing()).strip() + "\n"


if __name__ == "__main__":
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    target.mkdir(parents=True, exist_ok=True)
    (target / "TerreverteGlass.svg").write_text(svg((source / "KvMojave.svg").read_text()))
    (target / "TerreverteGlass.kvconfig").write_text(config((source / "KvMojave.kvconfig").read_text()))
    print("Done:", target)
