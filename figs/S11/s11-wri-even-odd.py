"""S11, Chapter 2, fig:wri-even-odd. An even number as n pairs of dots, 2n, and an odd number as n pairs and one more
dot, 2n + 1, for n = 5. The dots are drawn from N and the labels computed from it."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

N = 5
D = 0.5


def pairs(x, n, extra):
    out = ""
    for k in range(n):
        for r in range(2):
            out += f"\\filldraw[draw=ink, fill=accent!35, line width={VECTOR}pt] ({x + k * D:.2f},{r * D:.2f}) circle (0.17);\n"
    if extra:
        out += f"\\filldraw[draw=ink, fill=muted!60, line width={VECTOR}pt] ({x + n * D:.2f},0) circle (0.17);\n"
    return out


ALT = ("Left: 5 pairs of counters in two rows, marked 2n equals 10. Right: 5 pairs of counters and one more grey "
       "counter at the end of the lower row, marked 2n plus 1 equals 11.")


@figure("s11-wri-even-odd", alt=ALT)
def tikz(_canvas) -> str:
    assert 2 * N == 10 and 2 * N + 1 == 11
    out = pairs(0, N, False) + text((N - 1) * D / 2, -0.5, f"$2n = {2 * N}$")
    x = N * D + 1.2
    out += pairs(x, N, True) + text(x + N * D / 2, -0.5, f"$2n + 1 = {2 * N + 1}$")
    return out
