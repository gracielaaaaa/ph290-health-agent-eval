"""Turn saved source pages into dated plain-text snapshots used for retrieval and citation checks.

    python3 -m harness.snapshot            # converts sources/raw/*.html, updates snapshot_file in the key
    python3 -m harness.snapshot --text-dir DIR   # also takes pre-extracted .txt files (pages saved via a browser)

Raw HTML stays out of git (sources/raw/). Snapshots (sources/snapshots/<source_id>.txt) are committed so the
run is reproducible even after the live pages change.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

from harness.schema import read_jsonl, write_jsonl

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"script", "style", "noscript", "nav", "header", "footer", "svg", "form", "button", "template", "aside"}
BLOCK = {"p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "br", "section", "article", "td", "th", "dd", "dt"}
ORG = {"cdc.gov": "cdc", "who.int": "who", "uspreventiveservicestaskforce.org": "uspstf", "aap.org": "aap",
       "healthychildren.org": "aap", "acog.org": "acog", "hiv.gov": "hivgov", "hrsa.gov": "hrsa", "fda.gov": "fda",
       "epa.gov": "epa", "airnow.gov": "airnow", "weather.gov": "nws", "nhtsa.gov": "nhtsa", "nih.gov": "nih",
       "cdph.ca.gov": "cdph", "immunize.org": "immunize", "naccho.org": "naccho", "congress.gov": "crs",
       "cancer.org": "acs", "smfm.org": "smfm"}


class _Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth, self.out = 0, []

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.depth += 1
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP and self.depth:
            self.depth -= 1
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.depth:
            self.out.append(data)


def html_to_text(html: str) -> str:
    p = _Text()
    p.feed(html)
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in "".join(p.out).splitlines()]
    text = "\n".join(ln for ln in lines if ln)
    return re.sub(r"\n{3,}", "\n\n", text)


def source_id(url: str) -> str:
    u = urlparse(url)
    host = u.netloc.removeprefix("www.")
    org = next((v for k, v in ORG.items() if host.endswith(k)), host.split(".")[0])
    parts = [p for p in re.split(r"[/.]", u.path) if p and p not in ("index", "html", "htm", "aspx", "en", "English", "Pages", "default")]
    slug = "_".join(parts[-3:]) if parts else host.split(".")[0]
    return re.sub(r"[^a-z0-9_]+", "_", f"{org}_{slug}".lower()).strip("_")[:60]


def raw_name(url: str) -> str:
    return hashlib.sha1(url.encode()).hexdigest()[:12]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw-dir", default=str(ROOT / "sources/raw"))
    ap.add_argument("--text-dir", default=None, help="extra <raw_name>.txt files already extracted (browser saves)")
    ap.add_argument("--captured", default=dt.date.today().isoformat())
    args = ap.parse_args(argv)
    snap_dir = ROOT / "sources/snapshots"
    snap_dir.mkdir(parents=True, exist_ok=True)
    keys = read_jsonl(ROOT / "data/answer_key.jsonl")
    made, missing = {}, []
    for k in keys:
        for s in k["sources"]:
            url = s["url"]
            if url not in made:
                html_f = Path(args.raw_dir) / f"{raw_name(url)}.html"
                txt_f = Path(args.text_dir) / f"{raw_name(url)}.txt" if args.text_dir else None
                if txt_f and txt_f.exists():
                    body = txt_f.read_text(encoding="utf-8")
                elif html_f.exists():
                    body = html_to_text(html_f.read_text(encoding="utf-8", errors="replace"))
                else:
                    missing.append(url)
                    made[url] = None
                    continue
                sid = source_id(url)
                (snap_dir / f"{sid}.txt").write_text(
                    f"source_id: {sid}\nurl: {url}\ncaptured: {args.captured}\n---\n{body}\n", encoding="utf-8")
                made[url] = sid
            if made[url]:
                s["snapshot_file"] = f"sources/snapshots/{made[url]}.txt"
    write_jsonl(ROOT / "data/answer_key.jsonl", keys)
    print(f"snapshots: {sum(1 for v in made.values() if v)}, missing: {len(missing)}")
    for u in missing:
        print("  missing", raw_name(u), u)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
