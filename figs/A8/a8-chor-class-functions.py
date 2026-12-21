"""A8, Chapter 3, fig:chor-class-functions. The irreducible characters of S_3 as an orthonormal basis of R^3.

A class function of S_3 is a vector of three values, on the classes of 1, (1 2) and (1 2 3), with sizes 1, 3, 2.
Scaling the value on the class C by sqrt(|C|/6) turns the inner product of characters into the dot product. The
program checks that the three scaled characters are orthonormal and that their rounded coordinates are the ones in
the caption.
"""

import math

from mhb.figlib import FULL, figure

SIZES = [1, 3, 2]
TABLE = [[1, 1, 1], [1, -1, 1], [2, 0, -1]]
VEC = [[v * math.sqrt(s / 6) for v, s in zip(row, SIZES)] for row in TABLE]
for i in range(3):
    for j in range(3):
        dot = sum(a * b for a, b in zip(VEC[i], VEC[j]))
        assert abs(dot - (1 if i == j else 0)) < 1e-12
ROUNDED = [[round(x, 3) for x in v] for v in VEC]
assert ROUNDED == [[0.408, 0.707, 0.577], [0.408, -0.707, 0.577], [0.816, 0.0, -0.577]]

ALT = ("Three axes in space for the classes of 1, (1 2) and (1 2 3). Three arrows from the origin in three colors, "
       "labeled 1, sgn and chi, end at (0.408, 0.707, 0.577), (0.408, minus 0.707, 0.577) and (0.816, 0, minus "
       "0.577). The arrows have length 1 and are pairwise perpendicular.")

NAMES = ["1", r"\operatorname{sgn}", r"\chi"]
COLS = ["series1", "series2", "series3"]


@figure("a8-chor-class-functions", size=(0.8 * FULL, 2.6), view=(30, 20), alt=ALT)
def class_functions(c):
    c.axes3(length=1.15, labels=(r"C_1", r"C_{(1\ 2)}", r"C_{(1\ 2\ 3)}"), color="muted")
    for v, name, col in zip(VEC, NAMES, COLS):
        c.arrow3((0, 0, 0), tuple(v), color=col, width=1.0)
        c.label(tuple(1.1 * x for x in v), name, pos="center", color=col, size="footnotesize")
        c.segment3(tuple(v), (v[0], v[1], 0.0), color="light", width=0.4, dash="dashed")
