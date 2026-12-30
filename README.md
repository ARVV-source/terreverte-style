<h1 align="center">Terreverte Style</h1>

<p align="center">Dark glass for KDE Plasma 6: blur, rounded corners and an edge that catches the light.</p>

<p align="center">
  <img alt="KDE Plasma 6" src="https://img.shields.io/badge/KDE_Plasma-6-8f9f5c?style=flat-square&logo=kde&logoColor=white">
  <a href="LICENSE"><img alt="License: GPL-3.0" src="https://img.shields.io/badge/license-GPL--3.0-8f9f5c?style=flat-square"></a>
</p>

<p align="center">
  <img src="screenshots/compare.png" width="800" alt="The same menu and windows with Breeze and with Terreverte Style">
</p>

It changes two things:

- **Plasma:** the bar, the dock, menus, tooltips and the widget background. It uses the system colors.
- **App windows** (Dolphin, Okular and other Qt Widgets apps), if you have [Kvantum](https://github.com/tsujan/Kvantum): blurred glass with flat controls. These colors are fixed: graphite and olive. The title bar and the toolbar stay solid, so the text is easy to read.

System Settings and other Kirigami apps get the controls, on a solid background. Firefox, VS Code and other apps that draw their own window do not change.

<p align="center">
  <img src="screenshots/desktop.jpg" width="800" alt="A whole desktop with the style: bar, dock, widgets, a file manager and a terminal">
</p>

## Usage

    git clone https://github.com/ARVV-source/terreverte-style
    cd terreverte-style
    sudo dnf install kvantum   # optional, for the app windows
    ./install.sh       # build, install and turn it on
    ./uninstall.sh     # go back to the default style

The style has no text of its own, so there is nothing to translate.

## Settings

Roundness, transparency, margins, shadow and the light of the edge are numbers at the top of `generate.py`; `SEE_THROUGH` and the colors of the windows, at the top of `windows.py`. Change them and run `./install.sh`.

If an app looks wrong with glass, add its name to `SOLID` in `windows.py`.

## Credits

Some small pieces of the window theme (arrows, shadows) come from KvMojave, by Tsu Jan, included in Kvantum (GPL-3.0-or-later). It is read from your system when you install.

## More from Terreverte

Small pieces for a calm KDE desktop. Each one works on its own.

| | |
|---|---|
| [Top Bar](https://github.com/ARVV-source/terreverte-top-bar) | active app, clock and system monitor |
| [Dock](https://github.com/ARVV-source/terreverte-dock) | a short dock with a wave |
| [Launcher](https://github.com/ARVV-source/terreverte-launcher) | full-screen app menu |
| [Clock](https://github.com/ARVV-source/terreverte-widget-clock) | big clock and date |
| [Music](https://github.com/ARVV-source/terreverte-widget-music) | what is playing |
| [Resources](https://github.com/ARVV-source/terreverte-widget-resources) | CPU, RAM, GPU and disk in rings |
| [Battery](https://github.com/ARVV-source/terreverte-widget-battery) | charge, time and health |
| [Notes](https://github.com/ARVV-source/terreverte-widget-notes) | quick notes |
| [Comics](https://github.com/ARVV-source/terreverte-widget-comics) | a random comic panel |
| [World Loading](https://github.com/ARVV-source/terreverte-world-splash) | login splash with chunks |

License: GPL-3.0-or-later
