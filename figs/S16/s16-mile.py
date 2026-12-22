"""S16, the milestone check: fig:s16-mile-figures.

(a) The quadrilateral ABCD of question 2, with AB = AD and CB = CD, and the diagonal AC.
(b) The trapezoid ABCD of question 12, with AB parallel to DC, and the diagonals that meet at O.

Method: the points are chosen symmetric about AC in (a), and check() tests the equal lengths; in (b) O is the
meeting point of the diagonals, found with intersect_lines, and check() tests that it lies inside both diagonals.
"""
import math

from mhb.figlib import figure
from mhb.figlib.geom import A, intersect_lines


def check(what, ok):
    if not ok:
        raise ValueError(what)


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


ALT = ("(a) question 2: a kite shape, A at the left, B at the top, C at the right, D at the bottom; one tick on AB "
       "and AD, two on CB and CD; dashed diagonal AC. (b) question 12: a trapezoid, long side AB at the bottom, "
       "short side DC at the top, diagonals crossing at O.")


@figure("s16-mile-figures", size=(3.2, 1.45), panels=2, alt=ALT)
def figures(a, b):
    P = {"A": (0.0, 0.0), "B": (1.0, 1.0), "C": (3.0, 0.0), "D": (1.0, -1.0)}
    check("AB = AD", abs(dist(P["A"], P["B"]) - dist(P["A"], P["D"])) < 1e-9)
    check("CB = CD", abs(dist(P["C"], P["B"]) - dist(P["C"], P["D"])) < 1e-9)
    a.polygon([P[k] for k in "ABCD"])
    a.path([P["A"], P["C"]], dash="dashed")
    a.equal_marks(P["A"], P["B"], 1)
    a.equal_marks(P["A"], P["D"], 1)
    a.equal_marks(P["C"], P["B"], 2)
    a.equal_marks(P["C"], P["D"], 2)
    for k, pos in zip("ABCD", ("left", "above", "right", "below")):
        a.point(P[k], k, pos=pos)
    a.caption = "question 2"

    Q = {"A": (0.0, 0.0), "B": (3.0, 0.0), "C": (2.2, 1.3), "D": (0.6, 1.3)}
    O = intersect_lines(A(Q["A"]), A(Q["C"]) - A(Q["A"]), A(Q["B"]), A(Q["D"]) - A(Q["B"]))
    check("O inside AC", 0 < O[0] < Q["C"][0] and 0 < O[1] < Q["C"][1])
    b.polygon([Q[k] for k in "ABCD"])
    b.path([Q["A"], Q["C"]])
    b.path([Q["B"], Q["D"]])
    for k, pos in zip("ABCD", ("below left", "below right", "above right", "above left")):
        b.point(Q[k], k, pos=pos)
    b.point(O, "O", pos="below")
    b.caption = "question 12"
