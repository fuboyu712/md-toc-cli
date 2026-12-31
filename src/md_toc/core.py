"""Core parsing and rendering logic for Markdown tables of contents."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")

TOC_START = "<!-- TOC START -->"
TOC_END = "<!-- TOC END -->"


@dataclass(frozen=True)
class Heading:
    """A Markdown heading with its generated GitHub-style anchor."""

    level: int
    title: str
    slug: str


def _clean_title(raw: str) -> str:
    """Remove common inline Markdown formatting from a heading title."""
    title = LINK_RE.sub(r"\1", raw.strip())
    title = re.sub(r"[`*_~]", "", title)
    return title.strip()


def slugify(title: str) -> str:
    """Convert a heading title into a GitHub-flavored Markdown anchor slug."""
    text = _clean_title(title).lower()
    chars: list[str] = []
    for ch in text:
        if ch.isspace():
            chars.append("-")
        elif unicodedata.category(ch).startswith(("P", "L", "N")) or ch == "-":
            # Keep letters (including CJK), digits and hyphens; drop punctuation.
            if unicodedata.category(ch).startswith("P"):
                continue
            chars.append(ch)
    slug = re.sub(r"-{2,}", "-", "".join(chars)).strip("-")
    return slug or "section"


def parse_headings(
    markdown: str, min_level: int = 2, max_level: int = 4
) -> list[Heading]:
    """Extract headings within ``[min_level, max_level]``, ignoring code fences."""
    if min_level < 1 or max_level > 6 or min_level > max_level:
        raise ValueError("要求 1 <= min_level <= max_level <= 6")

    seen: dict[str, int] = {}
    headings: list[Heading] = []
    fence_char: str | None = None
    fence_len = 0

    for line in markdown.splitlines():
        fence = FENCE_RE.match(line)
        if fence:
            marker = fence.group(1)
            if fence_char is None:
                fence_char, fence_len = marker[0], len(marker)
                continue
            if marker[0] == fence_char and len(marker) >= fence_len:
                fence_char, fence_len = None, 0
            continue

        if fence_char is not None:
            continue

        match = HEADING_RE.match(line)
        if not match:
            continue

        level = len(match.group(1))
        if not (min_level <= level <= max_level):
            continue

        title = _clean_title(match.group(2))
        base = slugify(title)
        count = seen.get(base, 0)
        seen[base] = count + 1
        slug = base if count == 0 else f"{base}-{count}"
        headings.append(Heading(level=level, title=title, slug=slug))

    return headings


def generate_toc(
    markdown: str, min_level: int = 2, max_level: int = 4, indent: str = "  "
) -> str:
    """Return a TOC block delimited by ``TOC_START`` and ``TOC_END``."""
    headings = parse_headings(markdown, min_level=min_level, max_level=max_level)
    lines = [
        f"{indent * (heading.level - min_level)}- [{heading.title}](#{heading.slug})"
        for heading in headings
    ]
    return "\n".join([TOC_START, *lines, TOC_END])


def insert_toc(
    markdown: str,
    toc: str,
    min_level: int = 2,
    max_level: int = 4,
) -> str:
    """Update an existing TOC block or insert one after YAML front matter."""
    if TOC_START in markdown and TOC_END in markdown:
        start = markdown.index(TOC_START)
        end = markdown.index(TOC_END, start) + len(TOC_END)
        return markdown[:start] + toc + markdown[end:]

    insert_at = 0
    if markdown.startswith("---\n"):
        closing = markdown.find("\n---", 4)
        if closing != -1:
            insert_at = closing + 4
            while insert_at < len(markdown) and markdown[insert_at] == "\n":
                insert_at += 1

    prefix = markdown[:insert_at].rstrip("\n")
    suffix = markdown[insert_at:].lstrip("\n")
    chunks = [part for part in (prefix, toc, suffix) if part]
    return "\n\n".join(chunks) + "\n"
