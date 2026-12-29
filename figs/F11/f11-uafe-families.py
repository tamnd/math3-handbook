"""F11, Chapter 4, fig:uafe-families. A map Fin(5) -> Fin(3) and its family of fibers.

On the left the map f = (0, 0, 1, 2, 2) is drawn as arrows from a column of five points to a column of three. On
the right the points of Fin(3) lie on a line, and over each point a stands the column of the x with f(x) = a. The
two arrows in the middle are the two directions: to the family of fibers, and back by the total space with its
projection. Each point and its fiber have one color. The program checks the fibers against f, that the fiber sizes
add up to 5, and that the total space of the columns, read back, gives f.
"""

import numpy as np

from mhb.figlib import figure

W, H = 5.0, 2.5
FMAP = (0, 0, 1, 2, 2)
FIB = {a: [x for x in range(5) if FMAP[x] == a] for a in range(3)}
assert [len(FIB[a]) for a in range(3)] == [2, 1, 2] and sum(len(v) for v in FIB.values()) == 5
TOTAL = [(a, x) for a in range(3) for x in FIB[a]]
assert sorted(x for _, x in TOTAL) == list(range(5)) and all(FMAP[x] == a for a, x in TOTAL)
COLOR = {0: "series1", 1: "series2", 2: "series3"}
SRC = {x: np.array([0.45, 2.1 - 0.4 * x]) for x in range(5)}
TGT = {a: np.array([1.55, 1.7 - 0.4 * a]) for a in range(3)}
XB = {a: 3.35 + 0.6 * a for a in range(3)}
BASE = 0.5
UP = {x: np.array([XB[a], BASE + 0.5 + 0.4 * FIB[a].index(x)]) for a, x in TOTAL}
ALT = ("Left: a column of five points 0 to 4, labeled Fin 5, with arrows to a column of three points 0 to 2, "
       "labeled Fin 3. The points 0 and 1 go to 0, the point 2 goes to 1, and the points 3 and 4 go to 2. "
       "Middle: an arrow to the right labeled fibers and an arrow to the left labeled Sigma, pr 1, for the total "
       "space and the first projection. Right: the three points 0, 1 and 2 on a line, labeled Fin 3. "
       "Above 0 stands a column with the points 0 and 1, above 1 a column with the point 2, and above 2 a "
       "column with the points 3 and 4. Each point of Fin 3 and the points over it share one color.")


@figure("f11-uafe-families", size=(W, H), alt=ALT)
def families(c):
    c.view(0, W, 0, H)
    c.label((0.45, 2.42), r"\mathrm{Fin}(5)", pos="center", size="footnotesize")
    c.label((1.55, 2.42), r"\mathrm{Fin}(3)", pos="center", size="footnotesize")
    for x in range(5):
        a = FMAP[x]
        p, q = SRC[x], TGT[a]
        d = (q - p) / np.hypot(*(q - p))
        c.arrow(p + 0.09 * d, q - 0.1 * d, color=COLOR[a], width=0.7)
        c.point(p, str(x), pos="left", size="scriptsize")
    for a in range(3):
        c.point(TGT[a], str(a), pos="right", size="scriptsize", color=COLOR[a], lcolor="ink")
    c.label((1.0, 0.25), "f", pos="center", size="footnotesize")
    c.arrow((2.15, 1.45), (2.85, 1.45), color="ink", width=0.7)
    c.text((2.5, 1.45), "fibers", pos="above", size="scriptsize")
    c.arrow((2.85, 1.05), (2.15, 1.05), color="ink", width=0.7)
    c.label((2.5, 1.05), r"\Sigma,\ \mathrm{pr}_1", pos="below", size="scriptsize")
    c.segment((3.1, BASE), (4.8, BASE), color="ink", width=0.8)
    c.label((4.1, 0.15), r"\mathrm{Fin}(3)", pos="center", size="footnotesize")
    for a in range(3):
        c.segment((XB[a], BASE + 0.3), (XB[a], 1.8), color="light", width=3.0)
        c.point((XB[a], BASE), str(a), pos="below left", size="scriptsize", color=COLOR[a], lcolor="ink")
    for a, x in TOTAL:
        c.point(UP[x], str(x), pos="right", size="scriptsize", color=COLOR[a], lcolor="ink")
