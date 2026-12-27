"""S11, Chapter 2, fig:wri-square-plus. (n + 1)^2 against n^2 + 1 for n = 3: a square of side 4 with 16 unit squares,
and a square of side 3 with 1 more unit square, 10 in all. The labels are computed from N."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

N = 3
S = 0.4


def sq(x, n, fill):
    return (f"\\fill[{fill}] ({x:.2f},0) rectangle ({x + n * S:.2f},{n * S:.2f});\n"
            f"\\draw[ink, line width={CONSTR}pt, step={S}, shift={{({x:.2f},0)}}] (0,0) grid ({n * S:.2f},{n * S:.2f});\n"
            f"\\draw[ink, line width={VECTOR}pt] ({x:.2f},0) rectangle ({x + n * S:.2f},{n * S:.2f});\n")


ALT = ("Left: a square of 4 rows of 4 small squares, marked n plus 1, squared, equals 4 squared equals 16. Right: "
       "a square of 3 rows of 3 small squares and one more grey square beside it, marked n squared plus 1 equals 3 "
       "squared plus 1 equals 10.")


@figure("s11-wri-square-plus", alt=ALT)
def tikz(_canvas) -> str:
    assert (N + 1) ** 2 == 16 and N * N + 1 == 10
    out = sq(0, N + 1, "accent!15")
    out += text((N + 1) * S / 2, -0.35, f"$(n + 1)^2 = {N + 1}^2 = {(N + 1) ** 2}$")
    x = (N + 1) * S + 1.6
    out += sq(x, N, "accent!15") + sq(x + N * S + 0.25, 1, "muted!40")
    out += text(x + (N * S + 0.25 + S) / 2, -0.35, f"$n^2 + 1 = {N}^2 + 1 = {N * N + 1}$")
    return out
