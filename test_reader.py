import pytest

from readmatrixpro import Matrix, MatrixError, read_matrix
from readmatrixpro.cli import main

XML = """<data>
  <item><id>1</id><name>Ada</name><score>9.5</score></item>
  <item><id>2</id><name>Bo</name><score></score></item>
</data>"""


def test_reads_rows_and_headers():
    m = read_matrix(XML)
    assert m.headers == ["id", "name", "score"]
    assert m.rows == [[1, "Ada", 9.5], [2, "Bo", None]]
    assert m.shape == (2, 3)


def test_column_by_name_and_index():
    m = read_matrix(XML)
    assert m.column("name") == ["Ada", "Bo"]
    assert m.column(0) == [1, 2]
    with pytest.raises(KeyError):
        m.column("missing")


def test_no_conversion():
    m = read_matrix(XML, convert=False)
    assert m.rows[0][0] == "1"


def test_row_tag_filter():
    xml = "<d><meta>x</meta><row><a>1</a></row><row><a>2</a></row></d>"
    assert read_matrix(xml, row_tag="row").rows == [[1], [2]]


def test_ragged_rows_raise_in_strict_mode():
    xml = "<d><r><a>1</a><b>2</b></r><r><a>3</a></r></d>"
    with pytest.raises(MatrixError):
        read_matrix(xml)
    assert len(read_matrix(xml, strict=False)) == 2


def test_invalid_xml_raises():
    with pytest.raises(MatrixError):
        read_matrix("<d><r></d>")


def test_empty_document_raises():
    with pytest.raises(MatrixError):
        read_matrix("<d></d>")


def test_transpose_and_exports():
    m = Matrix(rows=[[1, 2], [3, 4]], headers=["a", "b"])
    assert m.transpose().rows == [[1, 3], [2, 4]]
    assert m.to_csv() == "a,b\n1,2\n3,4\n"
    assert '"a": 1' in m.to_json()


def test_cli_converts_file(tmp_path, capsys):
    f = tmp_path / "t.xml"
    f.write_text(XML, encoding="utf-8")
    assert main([str(f), "--format", "csv"]) == 0
    assert capsys.readouterr().out.startswith("id,name,score")


def test_cli_reports_errors(tmp_path, capsys):
    f = tmp_path / "bad.xml"
    f.write_text("<d><r></d>", encoding="utf-8")
    assert main([str(f)]) == 1
    assert "error:" in capsys.readouterr().err
