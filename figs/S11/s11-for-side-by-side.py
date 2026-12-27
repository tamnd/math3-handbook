"""S11, Chapter 11, fig:for-side-by-side. Solving 15 = 5w and changing the subject of A = lw, step by step in two
columns. The numbers are those of the rectangle with l = 5 and A = 15; the program checks that w = A / l = 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

L, A = 5, 15


ALT = ("A table with the columns numbers and letters and four steps. (a) start: 15 equals 5w, and A equals lw. (b) "
       "divide both sides: 15 over 5 equals 5w over 5, and A over l equals lw over l. (c) cancel: 3 equals w, and "
       "A over l equals w. (d) turn round, tinted: w equals 3, and w equals A over l.")


@figure("s11-for-side-by-side", alt=ALT)
def tikz(_canvas) -> str:
    assert A % L == 0 and A // L == 3
    rows = [["", "{numbers}", "{letters}"],
            ["{(a) start}", f"{A} = {L}w", "A = lw"],
            [f"{{(b) $\\div$ both sides}}", f"\\frac{{{A}}}{{{L}}} = \\frac{{{L}w}}{{{L}}}", "\\frac{A}{l} = \\frac{lw}{l}"],
            ["{(c) cancel}", f"{A // L} = w", "\\frac{A}{l} = w"],
            ["{(d) turn round}", f"w = {A // L}", "w = \\frac{A}{l}"]]
    return table(0, 0, rows, [3.0, 2.6, 2.6], rowh=0.85, shade={(4, 1), (4, 2)})
