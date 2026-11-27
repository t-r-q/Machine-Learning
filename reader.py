"""Parse XML documents into :class:`Matrix` objects."""

from __future__ import annotations

import os
from typing import IO, Any
from xml.etree import ElementTree as StdET

try:  # safer parsing if defusedxml is installed
    from defusedxml import ElementTree as ET  # type: ignore[import-not-found]
except ImportError:  # pragma: no cover
    ET = StdET

from .matrix import Matrix, MatrixError


def _convert(text: str | None) -> Any:
    """Turn cell text into int, float, or str. Empty cells become None."""
    if text is None:
        return None
    text = text.strip()
    if not text:
        return None
    for cast in (int, float):
        try:
            return cast(text)
        except ValueError:
            pass
    return text


def _load_root(source: str | os.PathLike[str] | IO[bytes] | IO[str]) -> StdET.Element:
    if isinstance(source, str) and source.lstrip().startswith("<"):
        return ET.fromstring(source)
    return ET.parse(source).getroot()


def read_matrix(
    source: str | os.PathLike[str] | IO[bytes] | IO[str],
    *,
    row_tag: str | None = None,
    convert: bool = True,
    strict: bool = True,
) -> Matrix:
    """Read an XML table into a :class:`Matrix`.

    Each child of the root element (or each element named ``row_tag``) is a
    row; each child element of a row is a cell. If every cell tag in the
    first row is unique, those tags become the column headers.

    Args:
        source: a file path, an open file, or an XML string.
        row_tag: only treat elements with this tag as rows.
        convert: convert cell text to int/float where possible.
        strict: raise :class:`MatrixError` if rows have different lengths.
    """
    try:
        root = _load_root(source)
    except StdET.ParseError as exc:
        raise MatrixError(f"Invalid XML: {exc}") from exc

    row_elems = [e for e in root if row_tag is None or e.tag == row_tag]
    if not row_elems:
        raise MatrixError("No rows found in the XML document.")

    rows: list[list[Any]] = []
    for elem in row_elems:
        cells = list(elem) or [elem]
        rows.append([_convert(c.text) if convert else c.text for c in cells])

    if strict and len({len(r) for r in rows}) > 1:
        raise MatrixError("Rows have different numbers of cells.")

    first_tags = [c.tag for c in list(row_elems[0])]
    headers = first_tags if first_tags and len(set(first_tags)) == len(first_tags) else None
    return Matrix(rows=rows, headers=headers)
