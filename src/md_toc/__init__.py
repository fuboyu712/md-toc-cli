"""Zero-dependency Markdown table-of-contents generator."""

__version__ = "0.1.0"

from .core import Heading, generate_toc, insert_toc, parse_headings, slugify

__all__ = [
    "Heading",
    "generate_toc",
    "insert_toc",
    "parse_headings",
    "slugify",
]
