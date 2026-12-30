#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
# If a copy of the MPL was not distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/.
"""Make docs/TarmacView_Infographic.png, the small donate button docs/TarmacView_donate.png and Scripts/TarmacView/TarmacView_Guide.pdf.

Usage:  python3 tools/make_docs.py [TarmacXP folder]          (default: ../TarmacXP next to this project)
Needs:  Google Chrome (or set CHROME to a Chrome/Chromium program), an internet connection (the Inter font) and  pip install markdown

Sources: Documentation/infographic.html, Documentation/TarmacView_MANUAL.md and the brand project TarmacXP.
The version number on the cover comes from Scripts/TarmacView/modules/tarmacview_core.lua."""
import base64
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

import markdown

from brand_icons import HERE, ICONS

DOC = os.path.join(HERE, "Documentation")
PICS = os.path.join(HERE, "docs")
EXTRA = {"pilot": "TarmacPilot/icon/TarmacPilot_icon.svg", "view": "TarmacView/icon/TarmacView_icon.svg", "sync": "TarmacSync/icon/TarmacSync_icon.svg"}
WORDMARK = "TarmacView/logo/TarmacView_wordmark_dark.svg"
CHROME = next((c for c in (os.environ.get("CHROME"), shutil.which("google-chrome"), shutil.which("chrome"), shutil.which("chromium"),
                           r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                           "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome") if c and os.path.isfile(c)), None)


def uri(path):
    with open(path, "rb") as fh:
        return "data:image/%s;base64," % ("jpeg" if path.endswith(".jpg") else "svg+xml") + base64.b64encode(fh.read()).decode()


def version():
    with open(os.path.join(HERE, "Scripts", "TarmacView", "modules", "tarmacview_core.lua"), encoding="utf-8") as fh:
        return re.search(r'local VERSION = "([^"]+)"', fh.read()).group(1)


def prepare(md):
    """GitHub shows the manual as it is; Python-Markdown wants a blank line before a list and 4 spaces for a nested one."""
    out, fence = [], False
    for line in md.split("\n"):
        if line.startswith("```"):
            fence = not fence
        if not fence:
            m = re.match(r"^( *)(?=(?:[-*] |\d+\. |> ))", line)
            if m and m.group(1):
                line = m.group(1) * 2 + line[len(m.group(1)):]
            is_item = re.match(r"^ *(?:[-*] |\d+\. )", line)
            if is_item and out and out[-1].strip() and not re.match(r"^ *(?:[-*] |\d+\. |> )", out[-1]) and not out[-1].startswith("|"):
                out.append("")
            if is_item and out and re.match(r"^ *(?:[-*] |\d+\. )", out[-1]) and len(out[-1]) - len(out[-1].lstrip()) > len(line) - len(line.lstrip()):
                out.append("")
            if re.match(r"^ *> ", line) and out and out[-1].strip() and not re.match(r"^ *> ", out[-1]):
                out.append("")
            if line.strip() and not re.match(r"^ *> ", line) and out and re.match(r"^ *> ", out[-1]):
                out.append("")
        out.append(line)
    return "\n".join(out)


def finished(args):
    """Chrome can return before the file is written: wait until it is there and no longer grows."""
    target = next((a.split("=", 1)[1] for a in args if a.startswith(("--screenshot=", "--print-to-pdf="))), None)
    size, end = -1, time.time() + 60
    while target and time.time() < end:
        now = os.path.getsize(target) if os.path.isfile(target) else 0
        if now and now == size:
            return
        size = now
        time.sleep(0.5)
    if target:
        raise SystemExit("Chrome did not make " + target)


def chrome(html, *args):
    """Render html from inside Documentation, so its relative links work."""
    if not CHROME:
        raise SystemExit("Chrome not found: install Google Chrome or set CHROME to its program.")
    page = os.path.join(DOC, "_page.html")
    with open(page, "w", encoding="utf-8") as fh:
        fh.write(html)
    try:
        for a in args:
            if a.startswith(("--screenshot=", "--print-to-pdf=")) and os.path.isfile(a.split("=", 1)[1]):
                os.remove(a.split("=", 1)[1])
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars", "--user-data-dir=" + profile, "--virtual-time-budget=8000",
                            *args, "file:///" + page.replace(os.sep, "/").lstrip("/")], check=True, capture_output=True, timeout=120)
            finished(args)
    finally:
        os.remove(page)


CSS = """@page{size:A4;margin:18mm 16mm} @page full{margin:0} @page wide{size:A4 landscape;margin:0}
*{box-sizing:border-box} body{font:10.5pt/1.5 Inter,sans-serif;color:#16243F;margin:0;-webkit-print-color-adjust:exact}
.cover,.info{page:full;break-after:page;width:210mm;height:296.5mm;background:linear-gradient(#16243F,#0A0F1C);display:flex;align-items:center;justify-content:center;overflow:hidden}
.cover{flex-direction:column;gap:14mm;color:#EDFAFF;text-align:center} .cover .photo{width:170mm;border-radius:4mm} .cover h2{border:0;color:#FFB323;letter-spacing:.35em;font-size:13pt;margin:0;padding:0;text-transform:uppercase} .cover p{color:#B3BCBD;margin:0}
.info{page:wide;width:297mm;height:209.5mm} .info img{max-width:289mm;max-height:200mm}
h1{font-size:23pt;font-weight:800;font-style:italic;border-bottom:3px solid #FFB323;padding-bottom:8px} h2{font-size:15pt;border-left:5px solid #1E8CFF;padding-left:9px;margin:22px 0 10px;break-after:avoid}
h3{break-after:avoid}
td code{white-space:nowrap} code{font-size:9pt;background:#E9EFF5;border-radius:4px;padding:1px 4px;overflow-wrap:anywhere} pre{background:#16243F;color:#EDFAFF;border-radius:8px;padding:10px 14px} pre code{background:none;color:inherit}
table{width:100%;border-collapse:collapse;margin:10px 0} th{background:#16243F;color:#EDFAFF;text-align:left} th,td{padding:6px 8px;border-bottom:1px solid #D6DEE6;vertical-align:top} tr{break-inside:avoid}
a{color:#0F5FD6} blockquote{margin:12px 0;padding:8px 14px;border-left:4px solid #FFB323;background:#E9EFF5} hr{border:0;border-top:1px solid #D6DEE6} footer{margin-top:26px;border-top:1px solid #D6DEE6;padding-top:8px;font-size:9pt;color:#4A5568}
.contents{break-after:page} .contents-title{margin-top:0} .contents .toc ul{list-style:none;margin:0;padding:0} .contents .toc ul ul{margin:2px 0 6px 22px}
.contents .toc li{margin:5px 0} .contents .toc>ul>li>a{font-weight:700;font-size:11.5pt} .contents .toc a{text-decoration:none;color:#0F5FD6}
img.shot{width:100%;border-radius:6px;border:1px solid #D6DEE6;margin:6px 0}"""


DONATE = ("<!DOCTYPE html><html><head><meta charset=\"utf-8\"><link rel=\"stylesheet\" href=\"https://fonts.googleapis.com/css2?family=Inter:wght@700&display=block\"><style>"
          "html,body{margin:0;background:transparent}"
          "div{box-sizing:border-box;width:220px;height:56px;border-radius:28px;border:2px solid #2C4170;background:linear-gradient(#16243F,#0A0F1C);"
          "display:flex;align-items:center;justify-content:center;gap:10px;color:#EDFAFF;font:700 17px Inter,sans-serif}"
          "i{color:#FFB323;font-style:normal;font-size:20px}</style></head><body><div><i>&#9829;</i>Donate with PayPal</div></body></html>")


def main(brand):
    chrome(DONATE, "--window-size=220,56", "--force-device-scale-factor=2", "--default-background-color=00000000",
           "--screenshot=" + os.path.join(PICS, "TarmacView_donate.png"))
    with open(os.path.join(DOC, "infographic.html"), encoding="utf-8") as fh:
        page = fh.read()
    icons = dict(ICONS, **EXTRA)
    page = re.sub(r"\{\{icon:(\w+)\}\}", lambda m: uri(os.path.join(brand, icons[m.group(1)])) if m.group(1) in icons else m.group(0), page)
    page = page.replace("{{wordmark}}", uri(os.path.join(brand, WORDMARK)))
    chrome(page, "--window-size=1680,1160", "--force-device-scale-factor=2", "--screenshot=" + os.path.join(PICS, "TarmacView_Infographic.png"))

    for source, target, title in (("TarmacView_MANUAL.md", "TarmacView_Guide.pdf", "User manual"),
                                  ("TarmacView_INSTALL.md", "TarmacView_Install_Guide.pdf", "Installation and settings")):
        with open(os.path.join(DOC, source), encoding="utf-8") as fh:
            md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"], extension_configs={"toc": {"toc_depth": "2-3"}}, tab_length=3)
            body = md.convert(prepare(fh.read()))
        contents = '<div class="contents"><h2 class="contents-title">Contents</h2>' + md.toc + "</div>"
        cover = ('<div class="cover"><img class="photo" src="%s"><h2>%s</h2><p>Version %s · for X-Plane 12 with FlyWithLua NG</p></div>'
                 % (uri(os.path.join(brand, "TarmacView", "banner", "TarmacView_thumbnail.jpg")), title, version()))
        chrome('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>TarmacView for X-Plane 12 — ' + title + '</title>'
               '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,400;0,600;0,700;0,800;1,400;1,800&display=block"><style>' + CSS + "</style></head><body>"
               + cover + ('<div class="info"><img src="../docs/TarmacView_Infographic.png"></div>' if source == "TarmacView_MANUAL.md" else "")
               + contents + body + "<footer>TarmacView · part of TarmacXP · github.com/vPilotMcWillem/TarmacView</footer></body></html>",
               "--no-pdf-header-footer", "--generate-pdf-document-outline", "--print-to-pdf=" + os.path.join(HERE, "Scripts", "TarmacView", target))
    print("infographic and guide made")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "TarmacXP"))
