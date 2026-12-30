#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Go back to the default style and delete this one.
set -euo pipefail
kvantum=${XDG_CONFIG_HOME:-$HOME/.config}/Kvantum
plasma-apply-desktoptheme default
themes=${XDG_DATA_HOME:-$HOME/.local/share}/plasma/desktoptheme
# The others are old names of this theme
rm -rf "$themes/terreverte-style" "$themes/arvv-style" "$themes/arvv-estilo"
if [[ $(kreadconfig6 --file "$kvantum/kvantum.kvconfig" --group General --key theme) == TerreverteGlass ]]; then
  kwriteconfig6 --file kdeglobals --group KDE --key widgetStyle Breeze
  if [[ -f $kvantum/kvantum.kvconfig.before-terreverte ]]; then
    mv "$kvantum/kvantum.kvconfig.before-terreverte" "$kvantum/kvantum.kvconfig"
  else
    rm -f "$kvantum/kvantum.kvconfig"
  fi
fi
rm -rf "$kvantum/TerreverteGlass"
