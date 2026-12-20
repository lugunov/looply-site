"""Refresh local CSS and image URLs before publishing the static site."""

import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSET = re.compile(
    r'((?:(?:href|src)="|content="https://looplynext\.com/))((?:assets/[^"?]+|[\w.-]+\.css))(?:\?v=[\w.-]+)?"'
)


def versioned_url(match):
    prefix, path = match.groups()
    version = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()[:12]
    return f'{prefix}{path}?v={version}"'


for page in ROOT.glob("*.html"):
    html = page.read_text(encoding="utf-8")
    updated = ASSET.sub(versioned_url, html)
    if html != updated:
        page.write_text(updated, encoding="utf-8")
