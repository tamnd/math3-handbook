"""N10, Chapter 9, fig:hors-construction. The horseshoe in three steps. (a) The square S with V0, the middle strip M
and V1. (b) Stretched by 3 across and shrunk by 3 up, to the rectangle [0, 3] x [0, 1/3]. (c) Folded and laid back
across S: this is f(S) of def:hors-horseshoe, with V0 on H0, M on the bend and V1 on H1, upside down. The corners
a = (0, 0) and b = (1, 0) of S are followed through the steps.

The program checks that the stretch followed by the fold is f: on V0 the fold is the identity, on V1 it is
(X, Y) -> (3 - X, 1 - Y) applied to (X, Y) = (3x, y/3), and on M it bends the piece [1, 2] x [0, 1/3] onto the half
ring; and that f(a) = a and f(b) = (0, 1).
"""

from n10hors import hmap

from mhb.figlib import FULL, figure, style


def stretch(p):
    return (3 * p[0], p[1] / 3)


for i in range(31):
    for j in range(11):
        p = (i / 30, j / 10)
        X, Y = stretch(p)
        q = hmap(p)
        if p[0] <= 1 / 3:
            assert abs(q[0] - X) < 1e-12 and abs(q[1] - Y) < 1e-12
        elif p[0] >= 2 / 3:
            assert abs(q[0] - (3 - X)) < 1e-12 and abs(q[1] - (1 - Y)) < 1e-12
        else:
            assert q[0] >= 1 - 1e-12
assert hmap((0, 0)) == (0, 0) and max(abs(hmap((1, 0))[0]), abs(hmap((1, 0))[1] - 1)) < 1e-12


def piece(x0, x1, f, n=40):
    pts = [(x0 + (x1 - x0) * t / n, 0) for t in range(n + 1)] + [(x1, t / n) for t in range(1, n + 1)]
    pts += [(x1 - (x1 - x0) * t / n, 1) for t in range(1, n + 1)] + [(x0, 1 - t / n) for t in range(1, n)]
    return [f(p) for p in pts]


PARTS = [(0, 1 / 3, "series1", 0.6), (1 / 3, 2 / 3, "muted", 0.8), (2 / 3, 1, "series2", 0.6)]
NAMES = ["V_0", "M", "V_1"]

ALT = ("Three panels. Left: a square cut into three vertical strips in three shades, with the corners a at the "
       "bottom left and b at the bottom right. Middle: a long flat rectangle, three times as wide and a third as "
       "high, in the same three shades, with a at its left end and b at its right end. Right: the rectangle bent "
       "into a horseshoe lying across the square: the first shade along the bottom third, the middle shade in a "
       "half ring to the right of the square, the last shade along the top third; b is now at the top left.")


@figure("n10-hors-construction", size=(FULL, 1.75), panels=3, share=False, ratios=(1, 1.55, 1.25), alt=ALT)
def construction(a, b, c):
    for cv, f, view in ((a, lambda p: p, (-0.15, 1.15)), (b, stretch, (-0.15, 3.15)), (c, hmap, (-0.15, 1.6))):
        cv.view(view[0], view[1], -0.2, 1.1)
        for (x0, x1, col, k), name in zip(PARTS, NAMES):
            cv.region(piece(x0, x1, f), color=col, k=k, edge="ink", width=style.CONSTR)
        cv.point(f((0, 0)), "a", pos="below left", r=1.3, size="footnotesize")
        cv.point(f((1, 0)), "b", pos="above left" if cv is c else "below right", r=1.3, size="footnotesize")
    for (x0, x1, col, k), name in zip(PARTS, NAMES):
        a.label(((x0 + x1) / 2, 0.5), name, pos="center", size="footnotesize")
        b.label((3 * (x0 + x1) / 2, 0.55), name, pos="center", size="footnotesize")
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR, dash="dashed", closed=True)
    a.caption = "the square $S$"
    b.caption = "stretch"
    c.caption = "fold and lay back"
