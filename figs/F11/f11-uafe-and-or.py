"""F11, Chapter 4, fig:uafe-and-or. The table of "and" renamed by the exchange is the table of "or".

Each table is a column of four entries (b, b') -> v. An arrow goes from the entry (b, b') -> v of "and" to the
entry (exch b, exch b') -> exch v, and the program checks that this entry is in the table of "or". It also checks
that the unit 1 of "and" goes to the unit 0 of "or".
"""

import numpy as np

from f11uafe import shorten
from mhb.figlib import figure

W, H = 4.2, 2.3


def exch(b):
    return 1 - b


AND = {(b, d): b * d for b in (0, 1) for d in (0, 1)}
OR = {(b, d): max(b, d) for b in (0, 1) for d in (0, 1)}
RENAMED = {(exch(b), exch(d)): exch(v) for (b, d), v in AND.items()}
assert RENAMED == OR
assert all(AND[(1, d)] == d and AND[(d, 1)] == d for d in (0, 1)) and exch(1) == 0
assert all(OR[(0, d)] == d and OR[(d, 0)] == d for d in (0, 1))
KEYS = [(0, 0), (0, 1), (1, 0), (1, 1)]
XL, XR = 0.85, 3.35
Y = {k: 1.8 - 0.36 * i for i, k in enumerate(KEYS)}
COLOR = dict(zip(KEYS, ["series1", "series2", "series3", "series4"]))
ALT = ("Two columns of four entries. The left column, headed and, lists (0, 0) to 0, (0, 1) to 0, (1, 0) to 0 and "
       "(1, 1) to 1. The right column, headed or, lists (0, 0) to 0, (0, 1) to 1, (1, 0) to 1 and (1, 1) to 1. Four "
       "arrows in four colors go from left to right: the first entry to the last, the second to the third, "
       "the third to the second and the last to the first. Below the columns are the monoids "
       "(2, and, 1) and (2, or, 0), joined by an arrow labeled exch.")


def entry(k, v):
    return f"({k[0]}, {k[1]}) \\mapsto {v}"


@figure("f11-uafe-and-or", size=(W, H), alt=ALT)
def and_or(c):
    c.view(0, W, 0, H)
    c.label((XL, 2.15), r"\mathrm{and}", pos="center", size="footnotesize")
    c.label((XR, 2.15), r"\mathrm{or}", pos="center", size="footnotesize")
    for k in KEYS:
        c.label((XL, Y[k]), entry(k, AND[k]), pos="center", size="footnotesize")
        c.label((XR, Y[k]), entry(k, OR[k]), pos="center", size="footnotesize")
    for k in KEYS:
        j = (exch(k[0]), exch(k[1]))
        p, q = shorten((XL + 0.45, Y[k]), (XR - 0.45, Y[j]), 0.0)
        c.arrow(p, q, color=COLOR[k], width=0.7)
    c.label((XL, 0.22), r"(\mathbf{2}, \mathrm{and}, 1_{\mathbf{2}})", pos="center", size="footnotesize")
    c.label((XR, 0.22), r"(\mathbf{2}, \mathrm{or}, 0_{\mathbf{2}})", pos="center", size="footnotesize")
    c.label(((XL + XR) / 2, 0.22), r"\mathrm{exch}", pos="above", color="series1", size="scriptsize")
    c.arrow((XL + 0.75, 0.22), (XR - 0.75, 0.22), color="series1", width=0.7)
