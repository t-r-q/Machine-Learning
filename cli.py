"""Command-line interface: ``readmatrixpro data.xml --format json``."""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .matrix import MatrixError
from .reader import read_matrix


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="readmatrixpro", description="Convert an XML table to CSV or JSON."
    )
    parser.add_argument("file", help="path to the XML file")
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    parser.add_argument("--row-tag", help="only treat elements with this tag as rows")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args(argv)

    try:
        matrix = read_matrix(args.file, row_tag=args.row_tag)
    except (MatrixError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    sys.stdout.write(matrix.to_csv() if args.format == "csv" else matrix.to_json() + "\n")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
