"""ReadMatrixPro: read XML tables into clean Python matrices."""

from .matrix import Matrix, MatrixError
from .reader import read_matrix

__all__ = ["Matrix", "MatrixError", "read_matrix"]
__version__ = "0.1.0"
