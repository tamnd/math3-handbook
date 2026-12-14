"""S11, Chapter 9, fig:wor-opening. Three friends share 52 euros. Ben gets 4 euros more than Ana, and Cleo gets twice as much
as Ana. The bars are drawn to scale with Ana's share a = (52 - 4) / 4 = 12, and the program asserts that the three
shares add up to 52."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_wor import *

TOTAL, MORE = 52, 4
A = (TOTAL - MORE) // 4
S = 0.2


def tikz() -> str:
    assert A + (A + MORE) + 2 * A == TOTAL
    out = ""
    rows = [("Ana", [(A, "a", "x")]), ("Ben", [(A, "a", "x"), (MORE, "4", "n")]), ("Cleo", [(A, "a", "x"), (A, "a", "x")])]
    y = 0.0
    for name, segs in rows:
        c, _ = bar(0, y, segs, scale=S)
        out += c + rowlabel(0, y, name)
        y -= 0.9
    out += vspan(2 * A * S + 0.4, y + 0.9, 0.6, f"{TOTAL} \\text{{ euros}}")
    return out
