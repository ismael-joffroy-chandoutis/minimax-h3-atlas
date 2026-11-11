#!/usr/bin/env python3
"""Check every quote of data/families.json against the page it was copied from.

Usage: python3 scripts/check_quotes.py [--cache DIR] [--web]

Hugging Face pages are downloaded at the revision recorded in the data file, so the
check runs against the exact version that was read. With --web, the other pages
(papers, documentation, code repositories) are downloaded at their current address;
they are not pinned, and some are rendered by scripts, so a miss there means
"look by hand", not "wrong". For a GitHub repository or a file page, the markdown
or plain-text source is read as well: quotes from those pages are copied from it.

A quote passes as `exact` when it is found after collapsing whitespace, and as
`loose` when it is found only after also dropping markdown emphasis marks and
replacing typographic quotes and dashes. Exit code 1 if a Hugging Face quote is
not found at all.
"""
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "data", "families.json"), encoding="utf-8"))
CACHE = sys.argv[sys.argv.index("--cache") + 1] if "--cache" in sys.argv else None
WEB = "--web" in sys.argv
UA = {"User-Agent": "Mozilla/5.0 (compatible; quote-check)"}


def ws(t):
    return re.sub(r"\s+", " ", t).strip()


def loose(t):
    t = t.replace("\\", "")
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("–", "-"), ("—", "-"), (" ", " ")):
        t = t.replace(a, b)
    return ws(re.sub(r"[*_`]", "", t)).lower()


def get(url, name):
    path = os.path.join(CACHE, name) if CACHE else None
    if path and os.path.exists(path):
        return open(path, encoding="utf-8", errors="replace").read()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            text = r.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, TimeoutError) as e:
        return "ERROR " + str(e)
    if path:
        os.makedirs(CACHE, exist_ok=True)
        open(path, "w", encoding="utf-8").write(text)
    return text


def raw_address(url):
    """Markdown or plain-text source behind a rendered page, when there is one."""
    m = re.match(r"https://huggingface\.co/(.+)/blob/(.+)$", url)
    if m:
        return [f"https://huggingface.co/{m.group(1)}/raw/{m.group(2)}"]
    m = re.match(r"https://github\.com/([^/]+/[^/]+)/blob/(.+)$", url)
    if m:
        return [f"https://raw.githubusercontent.com/{m.group(1)}/{m.group(2)}"]
    m = re.match(r"https://github\.com/([^/]+/[^/]+)/?$", url)
    if m:
        return [f"https://raw.githubusercontent.com/{m.group(1)}/HEAD/README.md"]
    return []


def grade(quote, text):
    if ws(quote) in ws(text):
        return "exact"
    if loose(quote) in loose(text):
        return "loose"
    return "missing"


count = {"exact": 0, "loose": 0, "missing": 0, "unreadable": 0}
web = {"exact": 0, "loose": 0, "missing": 0, "unreadable": 0}
failed = []
for fam in DATA["families"]:
    for p in fam["pages"]:
        if p["kind"] == "hugging-face-model":
            if not p.get("card_read"):
                continue
            quotes = [(k, v) for k, v in (p.get("quotes") or {}).items()]
            quotes += [("relation", r["quote"]) for r in p.get("relations") or [] if r.get("quote")]
            for n in p.get("notes") or []:
                quotes += [("note", q) for q in re.findall(r'"([^"]{12,})"', n)]
            if not quotes:
                continue
            rev = p.get("revision") or "main"
            text = get(f"https://huggingface.co/{p['id']}/raw/{rev}/README.md", p["id"].replace("/", "__") + ".md")
            for k, quote in quotes:
                g = "unreadable" if text.startswith("ERROR ") else grade(quote, text)
                count[g] += 1
                if g in ("missing", "unreadable"):
                    failed.append((p["id"], k, quote[:90], text[:60] if g == "unreadable" else ""))
        elif WEB:
            texts = []
            for url in [p["url"]] + raw_address(p["url"]):
                text = get(url, re.sub(r"[^A-Za-z0-9]+", "_", url)[:120] + ".txt")
                texts += [text, html.unescape(re.sub(r"<[^>]+>", " ", text)), html.unescape(re.sub(r"<[^>]+>", "", text))]
            for x in p.get("quotes_list") or []:
                grades = ["unreadable" if t.startswith("ERROR ") else grade(x["quote"], t) for t in texts]
                g = next((k for k in ("exact", "loose", "missing") if k in grades), "unreadable")
                web[g] += 1
                if g in ("missing", "unreadable"):
                    print("by hand:", p["url"], "|", x["quote"][:80])

print("Hugging Face pages, pinned revisions:", count)
if WEB:
    print("Other pages, current version:", web)
for f in failed:
    print("NOT FOUND", f)
sys.exit(1 if count["missing"] or count["unreadable"] else 0)
