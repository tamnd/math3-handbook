"""G7, Chapter 3, fig:mrat-punctured. The sets D(x), D(y) and their union, the plane without the origin.

The program checks on a grid that the union of D(x) and D(y) misses only the origin.
"""

import itertools

from mhb.figlib import FULL, figure, tint

GRID = list(itertools.product(range(-3, 4), repeat=2))
assert [p for p in GRID if not (p[0] != 0 or p[1] != 0)] == [(0, 0)]

ALT = ("Three shaded squares. In the first one the vertical axis is cut out: this is D(x), with the functions g/x^m. In the "
       "second one the horizontal axis is cut out: this is D(y), with the functions h/y^n. In the third one only "
       "the origin is missing, drawn as a hollow dot: this is U, where the functions are polynomials.")
L = 1.3


@figure("g7-mrat-punctured", size=(FULL, 1.95), panels=3, alt=ALT)
def punctured(a, b, c):
    for cv, name, f in ((a, "D(x)", r"g/x^m"), (b, "D(y)", r"h/y^n"), (c, r"U = D(x) \cup D(y)", r"k[x, y]")):
        cv.polygon([(-L, -L), (L, -L), (L, L), (-L, L)], fill=tint("accent", 0.8), color=tint("accent", 0.8), width=0.1)
        cv.label((0, L), name, pos="above", size="footnotesize", gap=3)
        cv.label((0, -L), f, pos="below", size="footnotesize", gap=3)
    for cv, p, q in ((a, (0, -L), (0, L)), (b, (-L, 0), (L, 0))):
        cv.segment(p, q, color="white", width=2.6)
        cv.segment(p, q, color="ink", width=0.6, dash="dashed")
    a.segment((-L, 0), (L, 0), color="muted", width=0.5)
    b.segment((0, -L), (0, L), color="muted", width=0.5)
    c.segment((-L, 0), (L, 0), color="muted", width=0.5)
    c.segment((0, -L), (0, L), color="muted", width=0.5)
    c.point((0, 0), color="ink", hollow=True, r=2.4)
