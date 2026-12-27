"""S11, Chapter 1, fig:let-powers. 2n^2 and (2n)^2 are different. For n = 3: (a) 2n^2 is two squares of 3 by 3, 18 small squares;
(b) (2n)^2 is one square of 6 by 6, 36 small squares. The counts are computed from the grids."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

N = 3
S = 0.32


def sq(x, y, n, fill):
    return (f"\\fill[{fill}] ({x:.2f},{y:.2f}) rectangle ({x + n * S:.2f},{y + n * S:.2f});\n"
            f"\\draw[muted, line width={CONSTR}pt, step={S}, shift={{({x:.2f},{y:.2f})}}] (0,0) grid ({n * S:.2f},{n * S:.2f});\n"
            f"\\draw[ink, line width={VECTOR}pt] ({x:.2f},{y:.2f}) rectangle ({x + n * S:.2f},{y + n * S:.2f});\n")


ALT = ("Left, (a): two squares of 3 rows of 3 small squares, with 2 n squared equals 2 times 3 squared equals 18. "
       "Right, (b): one square of 6 rows of 6 small squares, with 2n, squared, equals 6 squared equals 36.")


@figure("s11-let-powers", alt=ALT)
def tikz(_canvas) -> str:
    a, b = 2 * N * N, (2 * N) ** 2
    assert (a, b) == (18, 36)
    left = sq(0, 0, N, "accent!18") + sq(N * S + 0.25, 0, N, "accent!18")
    right = sq(0, 0, 2 * N, "accent!18")
    return panels([(left, 2 * N * S + 0.25, f"$2n^2 = 2 \\cdot {N}^2 = {a}$"),
                   (right, 2 * N * S, f"$(2n)^2 = {2 * N}^2 = {b}$")], gap=1.4, ycap=-0.15)
