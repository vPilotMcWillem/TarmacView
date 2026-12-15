#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
# If a copy of the MPL was not distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/.
"""Put the Tarmac brand icons into install.html and into the TarmacView settings window.

Usage:  python3 tools/brand_icons.py [TarmacXP folder]        (default: ../TarmacXP next to this project)

The icons are never drawn here: they are copied from the brand project TarmacXP
(<product>/icon and <product>/features). Run this again after an icon has changed there."""
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# icons in install.html and the infographic (svg)
ICONS = {
    "view": "TarmacView/icon/TarmacView_icon.svg",
    "flywithlua": "TarmacSync/features/sync_browser_extension.svg",
    "aircraft": "TarmacView/features/view_any_aircraft.svg",
    "controls": "TarmacView/features/view_any_controls.svg",
    "turn": "TarmacView/features/view_look_into_turn.svg",
    "runway": "TarmacView/features/view_straight_on_runway.svg",
    "head": "TarmacView/features/view_head_tracking.svg",
}
# pictures in the X-Plane settings window (png, 64 px): file in Scripts/TarmacView/icons <- file in TarmacXP
WINDOW = {
    "TarmacView_icon_64.png": "TarmacView/icon/TarmacView_icon_64.png",
    "view_any_aircraft_64.png": "TarmacView/features/view_any_aircraft_64.png",
    "view_look_into_turn_64.png": "TarmacView/features/view_look_into_turn_64.png",
    "view_straight_on_runway_64.png": "TarmacView/features/view_straight_on_runway_64.png",
    "view_any_controls_64.png": "TarmacView/features/view_any_controls_64.png",
    "view_head_tracking_64.png": "TarmacView/features/view_head_tracking_64.png",
}
BANNER = ("TarmacView/banner/TarmacView_banner.png", os.path.join("docs", "tarmacview_banner.png"))   # the README banner
WINDOW_DIR = os.path.join(HERE, "Scripts", "TarmacView", "icons")


def edit(name, change):
    path = os.path.join(HERE, name)
    with open(path, encoding="utf-8", newline="") as fh:
        raw = fh.read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(change(raw.replace("\r\n", "\n")).replace("\n", nl))


def main(brand):
    svg = {}
    for key, rel in ICONS.items():
        with open(os.path.join(brand, rel), encoding="utf-8") as fh:
            svg[key] = fh.read().strip()

    def page(text):
        count = iter(range(1, 1000))

        def one(m):                                 # every copy gets its own ids
            key, prefix = m.group(1), "i%d-" % next(count)
            s = svg[key].replace('id="', 'id="' + prefix).replace("url(#", "url(#" + prefix)
            s = re.sub(r"\s*\n\s*", "", s).replace("<svg ", '<svg aria-hidden="true" ', 1)
            return "<!-- icon:%s -->%s<!-- /icon -->" % (key, s)
        return re.sub(r"<!-- icon:(\w+) -->.*?<!-- /icon -->", one, text, flags=re.S)

    edit("install.html", page)
    os.makedirs(WINDOW_DIR, exist_ok=True)
    for name, rel in WINDOW.items():
        shutil.copyfile(os.path.join(brand, rel), os.path.join(WINDOW_DIR, name))
    shutil.copyfile(os.path.join(brand, BANNER[0]), os.path.join(HERE, BANNER[1]))
    print("icons:", ", ".join(ICONS), "| window:", len(WINDOW), "pictures")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "TarmacXP"))
