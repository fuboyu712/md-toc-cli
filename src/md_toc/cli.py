"""Command-line interface for ``md-toc``."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .core import generate_toc, insert_toc


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="md-toc",
        description="为 Markdown 文件生成或修改 GitHub 风格的目录。",
    )
    parser.add_argument("file", help="Markdown 文件路径")
    parser.add_argument(
        "--min-level", type=int, default=2, choices=range(1, 7), help="最小标题层级 (默认 2)"
    )
    parser.add_argument(
        "--max-level", type=int, default=4, choices=range(1, 7), help="最大标题层级 (默认 4)"
    )
    parser.add_argument("-w", "--write", action="store_true", help="原地写回文件")
    parser.add_argument(
        "--check",
        action="store_true",
        help="仅检查目录是否最新，过期时返回退出码 1",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    path = Path(args.file)
    text = path.read_text(encoding="utf-8")
    toc = generate_toc(text, min_level=args.min_level, max_level=args.max_level)
    updated = insert_toc(text, toc, min_level=args.min_level, max_level=args.max_level)

    if args.check:
        if updated == text:
            print("TOC is up to date.")
            return 0
        print("TOC is out of date; run with --write to update it.", file=sys.stderr)
        return 1

    if args.write:
        path.write_text(updated, encoding="utf-8")
        print(f"Updated TOC in {path}")
    else:
        sys.stdout.write(updated)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
