"""Builds the site: wraps each page body in src/ with the shared head, top bar and footer.
Run: python3 src/build.py   (needs: pip install markdown minify-html rjsmin rcssmin)
Readable sources live in src/; the published pages, assets/style.css and assets/site.js are minified copies."""
import pathlib, re, markdown, sys, minify_html, rjsmin, rcssmin
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from rename import rename  # engine docs still say VnEngine; show the new name
DOCS = pathlib.Path("/mnt/project-files/vn-engine/docs")  # engine docs are the source of truth
root = pathlib.Path(__file__).resolve().parent.parent
pages = {"index": "CVNEngine+: a visual novel engine", "download": "Download CVNEngine+", "plugins": "Plugins for CVNEngine+", "docs": "CVNEngine+ documentation"}
nav = [("download", "Download"), ("plugins", "Plugins"), ("docs", "Docs"), ("download#changes", "What's new")]
head = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="CVNEngine+ is a free desktop engine for making visual novels, in the style of Ren'Py, with inventory, shops, maps and plugins built in.">
<link rel="icon" href="assets/img/brand/favicon.ico" sizes="48x48">
<link rel="icon" href="assets/img/brand/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/brand/apple-touch-icon.png">
<link rel="stylesheet" href="assets/style.css">
<script>try{{if(/theme=light/.test(location.search)||localStorage.getItem('vn-theme')==='light')document.documentElement.classList.add('light')}}catch(e){{}}
try{{var f=/intro=1/.test(location.search);if(f||(!localStorage.getItem('cvn-intro-seen')&&!matchMedia('(prefers-reduced-motion: reduce)').matches))document.documentElement.classList.add('intro')}}catch(e){{}}</script>
</head>
<body>
{intro}
<header class="top"><div class="wrap">
  <a class="brand" href="index.html" aria-label="CVNEngine+"><img id="navMark" src="assets/img/brand/mark.svg" alt=""><span id="navText"><img class="dark-only" src="assets/img/brand/cvnengine-text-for-dark-bg.svg" alt="CVNEngine+"><img class="light-only" src="assets/img/brand/cvnengine-text-for-light-bg.svg" alt=""></span></a>
  <nav class="nav">{links}</nav>
  <button class="theme" type="button">Light mode</button>
</div></header>
"""
foot = """
<footer><div class="wrap">
  <span>&copy; 2026 Covex. All rights reserved. &nbsp;&middot;&nbsp; CVNEngine+ 0.1.4 is free to use, and the games you make with it are yours.</span>
  <nav><a href="download.html">Download</a><a href="plugins.html">Plugins</a><a href="updates/feed.json">Update feed</a></nav>
</div></footer>
<script src="assets/site.js"></script>
</body>
</html>
"""
# First-visit intro: the logo reveal video, then a copy of its last frame built from real elements
# (positions in the video's 1920x1080 frame, see the branding INTRO-HANDOFF notes) that flies into the top bar.
INTRO = """<div id="intro" aria-hidden="true">
<video playsinline preload="auto"><source src="assets/video/intro.webm" type="video/webm"><source src="assets/video/intro.mp4" type="video/mp4"></video>
<div class="lockup"><img class="lock-mark" src="assets/img/brand/mark.svg" alt=""><img class="lock-name" src="assets/img/brand/cvnengine-text-for-dark-bg.svg" alt=""><span class="lock-sub">COVEX VISUAL NOVEL ENGINE</span></div>
<button class="intro-sound" type="button" hidden>Sound on</button></div>"""

def docs_page():
    parts = [("scripting", "Writing scripts", "SCRIPTING.md"), ("renpy-features", "Screens, images and more", "RENPY-FEATURES.md"), ("plugins", "Plugins", "PLUGINS.md"),
             ("store-and-updates", "The plugin store and updates", "PLUGINS-AND-UPDATES.md")]
    toc = "".join(f'<a href="#{i}">{t}</a>' for i, t, _ in parts)
    out = []
    for i, t, f in parts:
        md = (DOCS / f).read_text()
        md = rename(re.sub(r"^# .*\n", "", md, count=1))
        md = re.sub(r"^## ", "### ", md, flags=re.M)
        md = re.sub(r" \(Phase \d\)", "", md)
        html = markdown.markdown(md, extensions=["fenced_code", "tables"])
        html = re.sub(r'<pre><code[^>]*>', '<pre class="script"><code>', html)
        out.append(f'<section id="{i}" class="doc"><h2>{t}</h2>{html}</section>')
    return f"""<main><div class="wrap page-head"><h1>Documentation</h1><p>The same guides that ship with the engine.</p></div>
<div class="wrap docs"><nav class="toc">{toc}<a href="download.html">Download</a></nav><div>{"<hr class=rule>".join(out)}</div></div></main>"""

for name, title in pages.items():
    links = "".join(f'<a href="{h.split("#")[0]}.html{"#"+h.split("#")[1] if "#" in h else ""}"{" class=on" if h == name else ""}>{t}</a>' for h, t in nav)
    body = docs_page() if name == "docs" else (root / "src" / f"{name}.html").read_text()
    if "{{RELEASE_NOTES}}" in body:   # the newest release's notes, from src/release-notes.md
        md = re.sub(r"^# (.*?)(?: \(earlier\))?\n+Released (.*?)\.(.*)\n", r'### \1 <span class="faint small">&nbsp;\2</span>\n', (root / "src" / "release-notes.md").read_text(), flags=re.M)
        md = re.sub(r"^## ", "#### ", md, flags=re.M)
        body = body.replace("{{RELEASE_NOTES}}", markdown.markdown(md))
    html = head.format(title=title, links=links, intro=INTRO) + body + foot
    html = minify_html.minify(html, minify_js=True, minify_css=True, keep_closing_tags=True, keep_html_and_head_opening_tags=True)
    (root / f"{name}.html").write_text(html)
    print("built", name)

# Styles and script: minified from src/
(root / "assets" / "style.css").write_text(rcssmin.cssmin((root / "src" / "style.css").read_text()))
(root / "assets" / "site.js").write_text(rjsmin.jsmin((root / "src" / "site.js").read_text()))
print("built assets")
