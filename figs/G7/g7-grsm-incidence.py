"""G7, Chapter 10, fig:grsm-incidence. The pairs of a point and a line through it, with the two projections.

The program counts the pairs over F_2: 15 points with 7 lines through each, and 35 lines with 3 points on each. It also
checks the two sums of dimensions.
"""

from itertools import product

from mhb.figlib import FULL, figure, style

V = [v for v in product((0, 1), repeat=4) if any(v)]
LINES = {frozenset((v, w, tuple((a + b) % 2 for a, b in zip(v, w)))) for v in V for w in V if v != w}
assert (len(V), len(LINES)) == (15, 35)
assert all(sum(v in l for l in LINES) == 7 for v in V) and all(len(l) == 3 for l in LINES)
assert 15 * 7 == 35 * 3
TOP, LEFT, RIGHT, F1, F2 = 5, 3, 4, 2, 1
assert LEFT + F1 == TOP == RIGHT + F2

ALT = ("A diagram with three boxes. The upper box holds the pairs of a point x and a line L through it, with the number 5. "
       "An arrow goes down to the left to the box of the space of points, with the number 3, and its fibre is the set of "
       "lines through x, with the number 2. An arrow goes down to the right to the box of the lines, with the number 4, "
       "and its fibre is the line L, with the number 1.")


@figure("g7-grsm-incidence", size=(FULL * 0.86, 2.1), alt=ALT)
def incidence(cv):
    def box(x, y, w, tex, n):
        h = 0.42
        cv.region([(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)], color="accent", k=0.85, edge="muted",
                  width=style.CONSTR)
        cv.label((x - 0.32, y), tex, pos="center")
        cv.label((x + w - 0.32, y), str(n), pos="center", color="accent")

    box(0, 3, 2.15, r"\{ (x, L) : x \in L \}", TOP)
    box(-3.6, 0, 1.15, r"\mathbb{P}^3", LEFT)
    box(3.6, 0, 1.55, r"\mathrm{Gr}(2, 4)", RIGHT)
    cv.arrow((-0.9, 2.5), (-3.1, 0.5), color="ink", width=style.VECTOR)
    cv.arrow((0.9, 2.5), (3.1, 0.5), color="ink", width=style.VECTOR)
    cv.label((-2.35, 1.72), r"\{ L : x \in L \}", pos="left")
    cv.label((-2.35, 1.22), str(F1), pos="left", color="accent", gap=24)
    cv.label((2.35, 1.72), r"\{ x : x \in L \}", pos="right")
    cv.label((2.35, 1.22), str(F2), pos="right", color="accent", gap=24)
    cv.view(-5.3, 5.5, -0.6, 3.6)
