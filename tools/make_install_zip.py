#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
# If a copy of the MPL was not distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/.
"""Build the X-Plane install zip that install.html offers.

Usage:  python3 tools/make_install_zip.py <output.zip>

The paths in the zip start at the X-Plane 12 folder, so unpacking it there puts every file in place.
The zip holds the same files as Scripts/ (TarmacView.lua and the TarmacView folder).
The zip is kept in the project as TarmacView_XPlane.zip, next to install.html. Run this again after every
change in Scripts/ (the bytes are the same on every build), and before every release."""
import os
import sys
import zipfile

SCRIPTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Scripts")
TARGET = "Resources/plugins/FlyWithLua/Scripts/"
SKIP = {"__pycache__"}


def main(out):
    files = []
    for root, dirs, names in os.walk(SCRIPTS):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith("."))
        for name in sorted(names):
            if not name.startswith(".") and not name.endswith(".pyc"):
                full = os.path.join(root, name)
                files.append((os.path.relpath(full, SCRIPTS).replace(os.sep, "/"), full))
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for rel, full in files:
            info = zipfile.ZipInfo(TARGET + rel, date_time=(2026, 1, 1, 0, 0, 0))   # same bytes on every build
            info.compress_type = zipfile.ZIP_DEFLATED
            with open(full, "rb") as fh:
                z.writestr(info, fh.read())
    print("%s: %d files" % (out, len(files)))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
