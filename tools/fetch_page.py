"""Copy the live Resident Hooks page from sharable.link into site/index.html.

The sharable.link host serves the page with a Permissions-Policy that turns the
microphone off, so this copy lives on GitHub Pages where "Listen for tempo" works.
The small script sharable.link appends before </body> is removed.
"""
import json, os, pathlib, re, sys, urllib.request

SRC = "https://p5069198b3537d774ca7c6118.pages.sharablelink.com/gh3l3hsd"

req = urllib.request.Request(SRC, headers={"User-Agent": "resident-hook-sync"})
html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
html = re.sub(r"<script>\(function\(\)\{\nif\(window\.top===window\.self\)return;[\s\S]*?</script>", "", html)
if "window.Hooks=" not in html:
    sys.exit("The fetched page does not look like Resident Hooks; not publishing it.")
# The shared YouTube search key comes from the repo secret YT_KEY at deploy time,
# so it never sits in this repository. The page uses it only when a device has
# no key of its own in Setup.
key = os.environ.get("YT_KEY", "").strip()
if key:
    if not re.fullmatch(r"[A-Za-z0-9_-]{20,60}", key):
        sys.exit("YT_KEY does not look like a YouTube API key; not publishing.")
    tag = "<script>window.HOOKS_HOUSE_KEY=" + json.dumps(key) + "</script>"
    html, n = re.subn(r"<head[^>]*>", lambda m: m.group(0) + tag, html, count=1, flags=re.I)
    if not n:
        sys.exit("No <head> tag to put the search key in; not publishing.")
    print("Shared search key built in.")
else:
    print("No YT_KEY secret, so the page has no shared search key.")
out = pathlib.Path("site")
out.mkdir(exist_ok=True)
(out / "index.html").write_text(html, encoding="utf-8")
(out / ".nojekyll").write_text("")
print("index.html:", len(html), "characters")
