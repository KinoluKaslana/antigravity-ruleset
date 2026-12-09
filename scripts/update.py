#!/usr/bin/env python3
"""Generate antigravity.yaml from MetaCubeX geosite + curated.txt."""
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = [
    "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/google-gemini.yaml",
    "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/google-deepmind.yaml",
    "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/google.yaml",
    "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-ai-!cn.yaml",
]
KEYWORDS = ("antigravity", "aicode", "cloudcode", "jetski", "generativelanguage")


def fetch(url: str) -> list[str]:
    req = urllib.request.Request(url, headers={"User-Agent": "antigravity-ruleset/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        text = r.read().decode("utf-8", "replace")
    out = []
    for line in text.splitlines():
        m = re.match(r'\s*-\s*["\']?([^"\']+?)["\']?\s*$', line)
        if m:
            out.append(m.group(1).strip())
    return out


def main() -> None:
    entries = set()
    for url in SOURCES:
        try:
            for item in fetch(url):
                if any(k in item.lower() for k in KEYWORDS):
                    entries.add(item)
        except Exception as e:
            print(f"warn: {url}: {e}")
    for line in (ROOT / "curated.txt").read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            entries.add(line)
    payload = sorted(entries)
    out = ["payload:"] + [f'  - "{e}"' for e in payload] + [""]
    (ROOT / "antigravity.yaml").write_text("\n".join(out))
    print(f"wrote {len(payload)} entries")


if __name__ == "__main__":
    main()
