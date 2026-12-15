#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
# If a copy of the MPL was not distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/.
"""Make the two readme files that SkunkCrafts Updater shows, from the one README.md.

Usage:  python3 tools/make_readmes.py

Writes Scripts/TarmacView/README.md (no pictures, no links into the repository) and
Scripts/TarmacView/readme.txt (the same as plain text). Edit README.md, never these two."""
import os
import re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "Scripts", "TarmacView")
LICENSE = "## License\n\nTarmacView is licensed under the Mozilla Public License, version 2.0 (https://www.mozilla.org/MPL/2.0/). The license text is in the file LICENSE in this folder.\n"


def updater_markdown(text):
    text = text.split("## Documentation")[0].rstrip() + "\n\n" + LICENSE
    out = []
    for line in text.split("\n"):
        if line.startswith("![") or line.startswith("[![") or line.startswith("<a href") or line.startswith("| ![") or line.startswith("| Turning left"):
            continue
        if line.startswith("|---|---|---|") and out and out[-1].strip() == "":
            continue
        out.append(line)
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text).lstrip("\n")
    return text


def plain(text):
    out, in_code = [], False
    for line in text.split("\n"):
        if line.startswith("```"):
            in_code = not in_code
            out.append("")
            continue
        if in_code:
            out.append(line)
            continue
        if line.startswith("# "):
            out.append(line[2:].upper())
            continue
        if line.startswith("## "):
            out.append(line[3:].upper())
            continue
        if re.match(r"^\|[-| ]+\|$", line):
            continue
        if line.startswith("|"):
            line = "  " + "  -  ".join(c.strip() for c in line.strip("|").split("|"))
        line = re.sub(r"^(\s*)> ", r"\1", line)
        line = re.sub(r"\*\*(.+?)\*\*", r"\1", line)
        line = re.sub(r"`([^`]*)`", r"\1", line)
        line = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 (\2)", line)
        out.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out))


def main():
    with open(os.path.join(HERE, "README.md"), encoding="utf-8") as fh:
        text = fh.read().replace("\r\n", "\n")
    md = updater_markdown(text)
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8", newline="") as fh:
        fh.write(md)
    with open(os.path.join(OUT, "readme.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(plain(md))
    print("readme files made")


if __name__ == "__main__":
    main()
