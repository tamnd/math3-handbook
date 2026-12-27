"""S11, Chapter 1, fig:let-matches. Squares made of matches in a row. One square takes 4 matches, and each new square adds 3 (drawn in
the accent). The count of each panel is computed from the matches drawn and checked against 3n + 1."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

L = 0.6


def stick(x0, y0, x1, y1, new):
    col = "accent" if new else "ink"
    return f"\\draw[{col}, line width=2.4pt, line cap=round, shorten <=1.5pt, shorten >=1.5pt] ({x0:.2f},{y0:.2f}) -- ({x1:.2f},{y1:.2f});\n"


def row(n):
    out, count = "", 0
    for k in range(n):
        a = k * L
        new = k == n - 1 and n > 1
        if k == 0:
            out += stick(a, 0, a, L, False)
            count += 1
        out += stick(a, 0, a + L, 0, new) + stick(a, L, a + L, L, new) + stick(a + L, 0, a + L, L, new)
        count += 3
    assert count == 3 * n + 1
    return out, count


ALT = ("Rows of squares made of matches. (a): 1 square, 4 matches. (b): 2 squares, 7 matches. (c): 3 squares, 10 "
       "matches. (d): 4 squares, 13 matches. In (b), (c) and (d) the last square of the row has 3 matches in "
       "colour.")


@figure("s11-let-matches", alt=ALT)
def tikz(_canvas) -> str:
    items = []
    for n in range(1, 5):
        code, c = row(n)
        items.append((code, n * L, f"$n = {n}$: ${c}$"))
    return panels(items, gap=1.3, ycap=-0.15)
