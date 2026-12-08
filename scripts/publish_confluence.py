"""Publish approved Markdown documents to Confluence Cloud.

This is intentionally a small, one-way publisher: GitHub is the source of truth
and Confluence is the published copy.
"""

from __future__ import annotations

import argparse
import base64
import os
from pathlib import Path

import frontmatter
import markdown
import requests
from dotenv import load_dotenv

load_dotenv()


def required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def confluence_headers() -> dict[str, str]:
    credentials = f"{required('CONFLUENCE_EMAIL')}:{required('CONFLUENCE_API_TOKEN')}"
    encoded = base64.b64encode(credentials.encode()).decode()
    return {
        "Authorization": f"Basic {encoded}",
        "Accept": "application/json",
        "Content-Type": "application/json",
    }


def render_page(path: Path) -> tuple[dict, str]:
    document = frontmatter.load(path)
    metadata = dict(document.metadata)
    html = markdown.markdown(
        document.content,
        extensions=["tables", "fenced_code", "toc"],
    )
    return metadata, html


def publish(path: Path, dry_run: bool = False) -> None:
    metadata, html = render_page(path)
    if metadata.get("status") != "approved":
        print(f"SKIP {path}: status is not approved")
        return

    title = metadata.get("title", path.stem)
    payload = {
        "type": "page",
        "title": title,
        "space": {"key": required("CONFLUENCE_SPACE_KEY")},
        "ancestors": [{"id": required("CONFLUENCE_PARENT_PAGE_ID")}],
        "body": {"storage": {"value": html, "representation": "storage"}},
    }

    if dry_run:
        print(f"DRY-RUN {path} -> {title}")
        return

    response = requests.post(
        f"{required('CONFLUENCE_BASE_URL').rstrip('/')}/wiki/rest/api/content",
        headers=confluence_headers(),
        json=payload,
        timeout=30,
    )
    response.raise_for_status()
    print(f"PUBLISHED {path} -> {title}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--path", default="docs")
    args = parser.parse_args()

    for path in sorted(Path(args.path).rglob("*.md")):
        publish(path, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
