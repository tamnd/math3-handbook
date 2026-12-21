"""N7, Chapter 6, fig:refl-uniform-convex. The slice where x_1 > 1 - delta of the unit disc and of the unit square.

For delta = 0.1 the slice of the disc is a cap; its diameter in the Euclidean norm is the chord at x_1 = 0.9, of the
length 2 sqrt(1 - 0.81), about 0.87. The slice of the square is the strip [0.9, 1] x [-1, 1], and its diameter in
the norm ||.||_inf is 2. The program checks both diameters on points of the two slices.
"""

import math

from mhb.figlib import FULL, figure

D = 0.1
H = 1 - D
N = 400
ARC = [(math.cos(t), math.sin(t)) for t in (math.acos(H) * (2 * i / N - 1) for i in range(N + 1))]
CAP = ARC + [ARC[0]]
chord = 2 * math.sqrt(1 - H * H)
assert abs(chord - 0.87) < 5e-3
diam = max(math.dist(p, q) for p in ARC[::10] for q in ARC[::10])
assert abs(diam - chord) < 1e-9
STRIP = [(H, -1), (1, -1), (1, 1), (H, 1)]
assert max(max(abs(p[0] - q[0]), abs(p[1] - q[1])) for p in STRIP for q in STRIP) == 2

ALT = ("Two panels. Left: the unit disc with a thin shaded cap at its right side, cut off by a dashed vertical "
       "line at x_1 = 0.9; the cap is short. Right: the unit square with a thin shaded strip along its right side, "
       "cut off by a dashed vertical line at x_1 = 0.9; the strip runs the full height of the square.")


def panel(c, ball, part, caption):
    c.view(-1.3, 1.45, -1.3, 1.3)
    c.path([(-1.25, 0), (1.4, 0)], color="muted", width=0.4)
    c.path([(0, -1.25), (0, 1.25)], color="muted", width=0.4)
    c.region(ball, color="series1", k=0.88, edge="series1", width=0.9)
    c.region(part, color="series2", k=0.5, edge="series2", width=0.7)
    c.segment((H, -1.25), (H, 1.25), color="muted", width=0.6, dash="dashed")
    c.label((H, -1.25), "x_1 = 0.9", pos="left", size="scriptsize")
    c.caption = caption


@figure("n7-refl-uniform-convex", size=(FULL, 2.1), panels=2, share=True, aspect="equal", alt=ALT)
def uniform_convex(left, right):
    disc = [(math.cos(2 * math.pi * i / 360), math.sin(2 * math.pi * i / 360)) for i in range(360)]
    panel(left, disc, CAP, r"$\lVert \cdot \rVert_2$: a cap")
    panel(right, [(1, -1), (1, 1), (-1, 1), (-1, -1)], STRIP, r"$\lVert \cdot \rVert_\infty$: a strip")
