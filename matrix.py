"""A small, dependency-free matrix container."""

from __future__ import annotations

import csv
import io
import json
from collections.abc import Iterator
from dataclasses import dataclass, field
from typing import Any


class MatrixError(ValueError):
    """Raised when XML data cannot be turned into a valid matrix."""


@dataclass
class Matrix:
    """Rows of values with optional column headers."""

    rows: list[list[Any]] = field(default_factory=list)
    headers: list[str] | None = None

    @property
    def shape(self) -> tuple[int, int]:
        return (len(self.rows), len(self.rows[0]) if self.rows else 0)

    def __iter__(self) -> Iterator[list[Any]]:
        return iter(self.rows)

    def __len__(self) -> int:
        return len(self.rows)

    def column(self, key: str | int) -> list[Any]:
        """Return one column by header name or index."""
        if isinstance(key, str):
            if not self.headers or key not in self.headers:
                raise KeyError(f"Unknown column: {key!r}")
            key = self.headers.index(key)
        return [row[key] for row in self.rows]

    def transpose(self) -> Matrix:
        """Return a new matrix with rows and columns swapped (headers dropped)."""
        return Matrix(rows=[list(col) for col in zip(*self.rows)])

    def to_csv(self) -> str:
        buf = io.StringIO()
        writer = csv.writer(buf, lineterminator="\n")
        if self.headers:
            writer.writerow(self.headers)
        writer.writerows(["" if v is None else v for v in row] for row in self.rows)
        return buf.getvalue()

    def to_json(self, indent: int | None = 2) -> str:
        if self.headers:
            data: Any = [dict(zip(self.headers, row)) for row in self.rows]
        else:
            data = self.rows
        return json.dumps(data, indent=indent)
