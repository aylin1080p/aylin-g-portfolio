#!/usr/bin/env python3

from __future__ import annotations

import hashlib
import mimetypes
import os
import posixpath
import re
import sys
from pathlib import Path
from typing import Iterable
from urllib.parse import urljoin, urlparse, urlunparse
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET


BASE_URL = "https://www.joseocando.com"
ROOT = Path(__file__).resolve().parent.parent
ASSET_ROOT = ROOT / "assets" / "external"
USER_AGENT = "Mozilla/5.0 (compatible; CodexMirror/1.0)"

TEXT_EXTENSIONS = {
    ".css",
    ".js",
    ".json",
    ".map",
    ".txt",
    ".xml",
}
ASSET_EXTENSIONS = {
    ".css",
    ".js",
    ".mjs",
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".webp",
    ".svg",
    ".ico",
    ".woff",
    ".woff2",
    ".ttf",
    ".otf",
    ".eot",
    ".mp4",
    ".webm",
    ".mov",
    ".avif",
    ".pdf",
    ".json",
    ".map",
    ".txt",
}
HTML_URL_TOKEN_RE = re.compile(r"""https?://[^\s"'<>]+|//[^\s"'<>]+|/[A-Za-z0-9][^\s"'<>]*""")
CSS_URL_RE = re.compile(r"url\((['\"]?)(.+?)\1\)")


downloaded: dict[str, str] = {}


def fetch_bytes(url: str) -> tuple[bytes, str]:
    request = Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urlopen(request) as response:
            content_type = response.headers.get("Content-Type", "")
            return response.read(), content_type
    except Exception:
        print(f"failed fetch: {url}", file=sys.stderr)
        raise


def fetch_text(url: str) -> str:
    data, content_type = fetch_bytes(url)
    charset = "utf-8"
    if "charset=" in content_type:
        charset = content_type.split("charset=", 1)[1].split(";", 1)[0].strip()
    try:
        return data.decode(charset)
    except (LookupError, UnicodeDecodeError):
        return data.decode("utf-8", errors="replace")


def normalize_url(raw_url: str, base: str) -> str:
    if raw_url.startswith("//"):
        return "https:" + raw_url
    return urljoin(base, raw_url)


def is_same_site_page(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.netloc == urlparse(BASE_URL).netloc and asset_extension(parsed.path) == ""


def asset_extension(path: str) -> str:
    return Path(path).suffix.lower()


def clean_url(url: str) -> str:
    parsed = urlparse(url)
    return urlunparse((parsed.scheme, parsed.netloc, parsed.path, "", parsed.query, ""))


def local_asset_path(url: str, content_type: str = "") -> tuple[Path, str]:
    parsed = urlparse(url)
    relative = parsed.path.lstrip("/") or "index"
    if parsed.path.endswith("/"):
        relative = posixpath.join(relative, "index")
    suffix = asset_extension(relative)
    if not suffix and content_type:
        guessed = mimetypes.guess_extension(content_type.split(";", 1)[0].strip()) or ""
        suffix = guessed
    if not suffix:
        suffix = ".bin"
    if not relative.endswith(suffix):
        relative = relative + suffix
    if parsed.query:
        digest = hashlib.sha1(parsed.query.encode("utf-8")).hexdigest()[:10]
        stem, ext = os.path.splitext(relative)
        relative = f"{stem}__{digest}{ext}"
    rel_path = Path(parsed.netloc) / Path(relative)
    disk_path = ASSET_ROOT / rel_path
    web_path = "/" + rel_path.as_posix()
    return disk_path, "/assets/external" + web_path


def should_download_asset(url: str) -> bool:
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        return False
    if is_same_site_page(url):
        return False
    ext = asset_extension(parsed.path)
    if ext in ASSET_EXTENSIONS:
        return True
    return parsed.netloc in {
        "cdn.prod.website-files.com",
        "cdn.jsdelivr.net",
        "d3e54v103j8qbb.cloudfront.net",
    }


def replace_urls_in_text(text: str, base: str, css_mode: bool = False) -> tuple[str, set[str]]:
    found_assets: set[str] = set()

    if css_mode:
        pattern = CSS_URL_RE
    else:
        pattern = HTML_URL_TOKEN_RE

    def replacement(match: re.Match[str]) -> str:
        raw = match.group(2) if css_mode else match.group(0)
        normalized = normalize_url(raw, base)

        if is_same_site_page(normalized):
            parsed = urlparse(normalized)
            local = parsed.path or "/"
            if parsed.query:
                local = f"{local}?{parsed.query}"
            if css_mode:
                return f"url({match.group(1)}{local}{match.group(1)})"
            return local

        if should_download_asset(normalized):
            found_assets.add(clean_url(normalized))
            local_path = downloaded.get(clean_url(normalized))
            if local_path is None:
                local_path = "__PENDING__" + clean_url(normalized)
            if css_mode:
                return f"url({match.group(1)}{local_path}{match.group(1)})"
            return local_path

        return match.group(0)

    return pattern.sub(replacement, text), found_assets


def download_asset(url: str) -> str:
    key = clean_url(url)
    if key in downloaded:
        return downloaded[key]

    data, content_type = fetch_bytes(url)
    disk_path, web_path = local_asset_path(key, content_type)
    disk_path.parent.mkdir(parents=True, exist_ok=True)
    disk_path.write_bytes(data)
    downloaded[key] = web_path

    ext = disk_path.suffix.lower()
    if ext == ".css":
        text = data.decode("utf-8", errors="replace")
        updated, discovered = replace_urls_in_text(text, key, css_mode=True)
        for asset_url in sorted(discovered):
            download_asset(asset_url)
        for asset_url in sorted(discovered, key=len, reverse=True):
            updated = updated.replace("__PENDING__" + asset_url, downloaded[asset_url])
        disk_path.write_text(updated, encoding="utf-8")

    return web_path


def page_output_path(url: str) -> Path:
    parsed = urlparse(url)
    path = parsed.path.strip("/")
    if not path:
        return ROOT / "index.html"
    return ROOT / path / "index.html"


def parse_sitemap(xml_text: str) -> list[str]:
    root = ET.fromstring(xml_text)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [loc.text.strip() for loc in root.findall("s:url/s:loc", ns) if loc.text]


def main() -> int:
    ROOT.mkdir(parents=True, exist_ok=True)
    ASSET_ROOT.mkdir(parents=True, exist_ok=True)

    sitemap = fetch_text(urljoin(BASE_URL, "/sitemap.xml"))
    pages = parse_sitemap(sitemap)

    for page_url in pages:
        html = fetch_text(page_url)
        updated_html, discovered = replace_urls_in_text(html, page_url, css_mode=False)

        for asset_url in sorted(discovered):
            download_asset(asset_url)

        for asset_url in sorted(discovered, key=len, reverse=True):
            updated_html = updated_html.replace("__PENDING__" + asset_url, downloaded[asset_url])

        output_path = page_output_path(page_url)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(updated_html, encoding="utf-8")
        print(f"saved {output_path.relative_to(ROOT)}", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
