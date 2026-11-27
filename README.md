# ReadMatrixPro

[![CI](https://github.com/t-r-q/ReadMatrixPro/actions/workflows/ci.yml/badge.svg)](https://github.com/t-r-q/ReadMatrixPro/actions)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Read XML tables into clean Python matrices, with CSV and JSON export.
Pure standard library, no required dependencies.

## Why

XML exports (from databases, lab instruments, legacy systems) often hold
tabular data, but turning them into rows and columns usually means writing the
same parsing code again. ReadMatrixPro does it in one call.

## Install

```bash
pip install readmatrixpro            # when published to PyPI
pip install "readmatrixpro[safe]"    # adds defusedxml for untrusted input
# or from source:
pip install git+https://github.com/t-r-q/ReadMatrixPro.git
```

## Example

```xml
<data>
  <item><id>1</id><name>Ada</name><score>9.5</score></item>
  <item><id>2</id><name>Bo</name><score>7</score></item>
</data>
```

```python
from readmatrixpro import read_matrix

m = read_matrix("examples/sample.xml")
m.headers          # ['id', 'name', 'score']
m.rows             # [[1, 'Ada', 9.5], [2, 'Bo', 7]]
m.column("name")   # ['Ada', 'Bo']
m.transpose().rows # [[1, 2], ['Ada', 'Bo'], [9.5, 7]]
print(m.to_csv())
```

Command line:

```bash
readmatrixpro examples/sample.xml --format json
```

## Features

- Rows are the children of the root element (or elements matching `--row-tag`)
- Column headers detected from cell tags
- Automatic int/float conversion (`convert=False` to disable)
- Strict row-length checking (`strict=False` to allow ragged rows)
- Export to CSV and JSON, transpose, column access

## Security

Parsing untrusted XML with the standard library can be unsafe. Install the
`safe` extra to use `defusedxml` automatically.

## Development

```bash
pip install -e ".[dev,safe]"
pytest
ruff check .
```

## License

MIT, see [LICENSE](LICENSE).
