#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Build the style, install it and turn it on. Safe to run more than once.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
conf=${XDG_CONFIG_HOME:-$HOME/.config}
target=${XDG_DATA_HOME:-$HOME/.local/share}/plasma/desktoptheme/terreverte-style
python3 generate.py
mkdir -p "$target"
cp -r style/. "$target/"
plasma-apply-desktoptheme terreverte-style

# App windows: they need Kvantum, a package of the system
base=${KVANTUM_DIR:-/usr/share/Kvantum}/KvMojave
if [[ -f $base/KvMojave.svg ]] && command -v kvantummanager >/dev/null; then
  python3 windows.py "$base" "$conf/Kvantum/TerreverteGlass"
  now=$(kreadconfig6 --file "$conf/Kvantum/kvantum.kvconfig" --group General --key theme)
  if [[ $now != TerreverteGlass ]]; then
    [[ -f $conf/Kvantum/kvantum.kvconfig ]] && cp "$conf/Kvantum/kvantum.kvconfig" "$conf/Kvantum/kvantum.kvconfig.before-terreverte"
    kwriteconfig6 --file "$conf/Kvantum/kvantum.kvconfig" --group General --key theme TerreverteGlass
  fi
  kwriteconfig6 --file kdeglobals --group KDE --key widgetStyle kvantum
  echo "App windows are glass from the next time you open each app."
else
  echo "App windows stay as they are: they need Kvantum. On Fedora: sudo dnf install kvantum, and run this again."
fi
echo "If you see no change: systemctl --user restart plasma-plasmashell"
