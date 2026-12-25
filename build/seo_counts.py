"""Write the current wave count and date into the static parts of index.html and sitemap.xml.

Run after each change to data/incidents.json:  python3 build/seo_counts.py
Search engines and link previews read the static HTML, not what the page's script fills in.
"""
import json, os, re, datetime, zoneinfo
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = json.load(open(os.path.join(ROOT, "data", "incidents.json"), encoding="utf-8"))
n = sum(1 for i in rows if i.get("id") and i.get("org") and i.get("status") != "withdrawn" and i.get("wave") == "au-dec-2026")
today = datetime.datetime.now(zoneinfo.ZoneInfo("Australia/Adelaide")).date().isoformat()

def sub(text, pattern, repl, expect):
    new, k = re.subn(pattern, repl, text)
    assert k == expect, (pattern, k)
    return new

p = os.path.join(ROOT, "index.html")
s = open(p, encoding="utf-8").read()
s = sub(s, r"tracks the \d+ cyber attacks reported in Australia", f"tracks the {n} cyber attacks reported in Australia", 4)
s = sub(s, r'"The \d+ cyber attacks reported in Australia', f'"The {n} cyber attacks reported in Australia', 1)
s = sub(s, r'"dateModified": "\d{4}-\d\d-\d\d"', f'"dateModified": "{today}"', 1)
s = sub(s, r'<span id="ledeN">\d+</span>', f'<span id="ledeN">{n}</span>', 1)
open(p, "w", encoding="utf-8").write(s)

p = os.path.join(ROOT, "sitemap.xml")
s = open(p, encoding="utf-8").read()
s = sub(s, r"<lastmod>[^<]*</lastmod>", f"<lastmod>{today}</lastmod>", 1)
open(p, "w", encoding="utf-8").write(s)
print(f"{n} incidents, {today}")
