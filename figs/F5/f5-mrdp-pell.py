"""F5, Chapter 13, fig:mrdp-pell. The hyperbola x^2 - 3 y^2 = 1 and its solutions (1, 0), (2, 1), (7, 4), (26, 15).

The points are (x_n(2), y_n(2)) for n <= 3 from pell. The program checks that each lies on the hyperbola and that
the map (x, y) -> (2x + 3y, x + 2y), multiplication of x + y sqrt(3) by the unit 2 + sqrt(3), sends each point to
the next. The arrows show that map.
"""
import math

from f5mrdp import pell

from mhb.figlib import FULL, figure, tint

X, Y = pell(2, 3)
PTS = list(zip(X, Y))
assert PTS == [(1, 0), (2, 1), (7, 4), (26, 15)]
assert all(x * x - 3 * y * y == 1 for x, y in PTS)
assert all((2 * x + 3 * y, x + 2 * y) == q for (x, y), q in zip(PTS, PTS[1:]))

ALT = ("The upper branch of the hyperbola x squared minus 3 y squared = 1 for x from 1 to 27, rising almost "
       "straight. Four dots on it at (1, 0), (2, 1), (7, 4) and (26, 15), joined by arrows from each to the next, "
       "labelled times 2 + root 3.")


def bow(p, q, k=0.15, n=20):
    """Points of an arc from p to q that bulges to the lower right of the chord, by k times its length."""
    (x, y), (u, v) = p, q
    mx, my = (x + u) / 2 + k * (v - y), (y + v) / 2 - k * (u - x)
    return [((1 - t) ** 2 * x + 2 * t * (1 - t) * mx + t * t * u, (1 - t) ** 2 * y + 2 * t * (1 - t) * my + t * t * v)
            for t in (i / n for i in range(n + 1))]


@figure("f5-mrdp-pell", size=(FULL, 3.0), alt=ALT)
def pell_fig(c):
    c.axes(0, 28, 0, 16, xlabel="x", ylabel="y", xticks=(7, 26), yticks=(4, 15))
    c.curve([(math.sqrt(1 + 3 * (t / 10) ** 2), t / 10) for t in range(0, 161)])
    for (x, y), (u, v) in zip(PTS, PTS[1:]):
        c.path(bow((x, y), (u, v)), color=tint("ink", 0.3), width=0.5, arrow="->")
    c.label(bow(PTS[2], PTS[3])[10], r"\times (2 + \sqrt{3})", pos="below right", size="scriptsize")
    for (x, y), pos in zip(PTS, ("below right", -25, "below right", "below right")):
        c.point((x, y), f"({x}, {y})", pos=pos, size="scriptsize")
    c.label((10, 12), r"x^2 - 3y^2 = 1", pos="left", size="footnotesize", color="accent")
