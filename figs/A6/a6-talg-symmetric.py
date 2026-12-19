"""A6, Chapter 8, fig:talg-symmetric. The monomials of S(R^2) = R[x, y] and the classes of T^2 in S^2.

(a) The lattice points (a, b) with a + b <= 4 stand for x^a y^b. Dashed diagonals join the points of each degree k;
the diagonal k = 3 is in the accent colour, with its four monomials labelled. (b) The four words xx, xy, yx and yy
on the left, with arrows to the three monomials x^2, xy and y^2 of S^2 on the right; the arrows from xy and yx meet.
The program counts the points on each diagonal against k + 1 and the classes against binomial(3, 2).
"""

from math import comb

from mhb.figlib import FULL, figure

PTS = [(a, b) for a in range(5) for b in range(5) if a + b <= 4]
assert all(sum(1 for p in PTS if sum(p) == k) == k + 1 for k in range(5))
CLASSES = {"xx": "x^2", "xy": "xy", "yx": "xy", "yy": "y^2"}
assert len(set(CLASSES.values())) == comb(2 + 2 - 1, 2) == 3

ALT = ("Two panels. Left: the lattice points with a plus b at most 4 in the quarter plane, with axes for the powers "
       "of x and of y. Dashed diagonals join the points of equal degree. The diagonal of degree 3 is in the accent "
       "colour, with the labels x cubed, x squared y, x y squared and y cubed. Right: the words xx, xy, yx and yy in "
       "a column, with arrows to x squared, xy and y squared. The arrows from xy and yx both end at xy.")


def mono(a, b):
    def p(v, e):
        return "" if e == 0 else v if e == 1 else f"{v}^{e}"
    return p("x", a) + p("y", b) or "1"


@figure("a6-talg-symmetric", size=(FULL, 2.4), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def symmetric(a, b):
    a.arrow((-0.2, 0), (4.7, 0), color="muted", width=0.5)
    a.arrow((0, -0.2), (0, 4.7), color="muted", width=0.5)
    a.label((4.7, 0), "a", pos="below", size="scriptsize", color="muted")
    a.label((0, 4.7), "b", pos="left", size="scriptsize", color="muted")
    for k in range(1, 5):
        a.segment((k, 0), (0, k), color="accent" if k == 3 else "light", dash="dashed", width=0.6)
    for p in PTS:
        a.point(p, color="accent" if sum(p) == 3 else "ink", r=1.8)
    for p in PTS:
        if sum(p) == 3:
            a.label(p, mono(*p), pos="above right", size="scriptsize", color="accent")
    a.label((0, 0), "1", pos="below left", size="scriptsize")

    for i, w in enumerate(["xx", "xy", "yx", "yy"]):
        y = 3 - i
        b.label((0, y), w, pos="center", size="footnotesize")
        j = ["x^2", "xy", "y^2"].index(CLASSES[w])
        hot = w in ("xy", "yx")
        b.arrow((0.35, y), (2.05, 3 - 1.5 * j), color="accent" if hot else "muted", width=0.6)
    for j, m in enumerate(["x^2", "xy", "y^2"]):
        b.label((2.4, 3 - 1.5 * j), m, pos="center", size="footnotesize", color="accent" if m == "xy" else "ink")
    b.label((0, 3.8), "T^2", pos="center", size="footnotesize", color="muted")
    b.label((2.4, 3.8), "S^2", pos="center", size="footnotesize", color="muted")
