"""S11, Chapter 4, fig:sam-square-sum. For a = 3 and b = 2: (a) the square of side a + b has 25 small squares, cut
into a^2, two rectangles ab and b^2; (b) a^2 + b^2 has only 9 + 4 = 13. The counts are computed and checked here."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, B = 3, 2
S = 0.42


def block(x, y, w, h, fill):
    return (f"\\fill[{fill}] ({x:.2f},{y:.2f}) rectangle ({x + w * S:.2f},{y + h * S:.2f});\n"
            f"\\draw[ink, line width={CONSTR}pt, step={S}, shift={{({x:.2f},{y:.2f})}}] (0,0) grid ({w * S:.2f},{h * S:.2f});\n"
            f"\\draw[ink, line width={VECTOR}pt] ({x:.2f},{y:.2f}) rectangle ({x + w * S:.2f},{y + h * S:.2f});\n")


ALT = ("Left, (a), a plus b, squared, equals 25: a square of 5 rows of 5 small squares, cut into a tinted square "
       "of side a, 3 squares, a tinted square of side b, 2 squares, and two grey rectangles. Right, (b), a squared "
       "plus b squared equals 13: only the two tinted squares, with 9 and 4 small squares.")


@figure("s11-sam-square-sum", alt=ALT)
def tikz(_canvas) -> str:
    n = A + B
    assert n * n == A * A + B * B + 2 * A * B == 25 and A * A + B * B == 13
    p = block(0, 0, A, A, "accent!25") + block(A * S, A * S, B, B, "accent!25")
    p += block(A * S, 0, B, A, "muted!30") + block(0, A * S, A, B, "muted!30")
    p += span(0, A * S, -0.3, "a", above=False) + span(A * S, n * S, -0.3, "b", above=False)
    q = block(0, 0, A, A, "accent!25") + block(A * S + 0.4, 0, B, B, "accent!25")
    q += span(0, A * S, -0.3, "a", above=False) + span(A * S + 0.4, n * S + 0.4, -0.3, "b", above=False)
    return panels([(p, n * S, f"$(a + b)^2 = {n * n}$"), (q, n * S + 0.4, f"$a^2 + b^2 = {A * A + B * B}$")],
                  gap=1.5, ycap=-0.75)
