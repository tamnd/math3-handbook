"""S11, Chapter 4, fig:sam-shared. n = 4 squares of matches in a row. The n - 1 shared sides are in the accent; the
matches drawn are counted here and checked against 4n - (n - 1) = 3n + 1 = 13."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

N = 4
L = 1.4


def stick(x0, y0, x1, y1, col, w="2.6pt"):
    return f"\\draw[{col}, line width={w}, line cap=round, shorten <=2pt, shorten >=2pt] ({x0:.2f},{y0:.2f}) -- ({x1:.2f},{y1:.2f});\n"


ALT = ("A row of 4 squares made of matches. The 3 upright matches between two squares are in colour, each with "
       "times 2 under it. Below stands 4 times 4, minus the bracket 4 minus 1, equals 13.")


@figure("s11-sam-shared", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    count = 0
    for k in range(N):
        a = k * L
        out += stick(a, 0, a + L, 0, "ink") + stick(a, L, a + L, L, "ink")
        count += 2
    for k in range(N + 1):
        shared = 0 < k < N
        out += stick(k * L, 0, k * L, L, "accent" if shared else "ink")
        count += 1
    assert count == 4 * N - (N - 1) == 3 * N + 1
    for k in range(1, N):
        out += text(k * L, -0.4, "$\\times 2$", color="accent")
    out += text(N * L / 2, -1.1, f"$4 \\cdot {N} - ({N} - 1) = {4 * N - (N - 1)}$", size="\\large")
    return out
