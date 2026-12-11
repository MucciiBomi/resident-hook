"""Copy the live Resident Hooks page from sharable.link into site/index.html.

The sharable.link host serves the page with a Permissions-Policy that turns the
microphone off, so this copy lives on GitHub Pages where "Listen for tempo" works.
The small script sharable.link appends before </body> is removed.
"""
import pathlib, re, sys, urllib.request

SRC = "https://p5069198b3537d774ca7c6118.pages.sharablelink.com/gh3l3hsd"

req = urllib.request.Request(SRC, headers={"User-Agent": "resident-hook-sync"})
html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
html = re.sub(r"<script>\(function\(\)\{\nif\(window\.top===window\.self\)return;[\s\S]*?</script>", "", html)
if "window.Hooks=" not in html:
    sys.exit("The fetched page does not look like Resident Hooks; not publishing it.")
out = pathlib.Path("site")
out.mkdir(exist_ok=True)
(out / "index.html").write_text(html, encoding="utf-8")
(out / ".nojekyll").write_text("")
print("index.html:", len(html), "characters")
