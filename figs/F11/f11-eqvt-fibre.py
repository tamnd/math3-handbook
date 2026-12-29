"""F11, Chapter 3, fig:eqvt-fibre. The map f : Fin(4) -> Fin(3) with the values 0, 2, 0, 0 and its fibers.

The bottom row holds the points 0, 1, 2 of Fin(3). Above each point b a box holds the fiber, the points x with
f(x) = b, stacked from the bottom with a small sideways shift, so that the arrows from x down to b miss the other
points. The program computes the fibers from the values, checks the sizes 3, 0, 1 of the caption, and checks that
each arrow ends below its start, ends at its image, and keeps at least 0.08 from every other point. It also
checks that no arrow crosses the box of a label of another point.
"""

import numpy as np

from mhb.figlib import figure

W, H = 4.0, 2.6
F = [0, 2, 0, 0]
FIB = [[x for x in range(4) if F[x] == b] for b in range(3)]
assert [len(s) for s in FIB] == [3, 0, 1] and FIB[0] == [0, 2, 3] and FIB[2] == [1]
assert sum(len(s) for s in FIB) == len(F)
BX = [1.4, 2.4, 3.4]
BASE = 0.35
LEVELS = [1.15, 1.6, 2.05]
SHIFT = [-0.14, 0.0, 0.14]
POS = {x: np.array([BX[b] + SHIFT[k], LEVELS[k]]) for b in range(3) for k, x in enumerate(FIB[b])}
TIP = {x: np.array([BX[F[x]], BASE + 0.1]) for x in range(4)}


def seg_dist(p, a, b):
    t = np.clip(np.dot(p - a, b - a) / np.dot(b - a, b - a), 0, 1)
    return np.linalg.norm(p - (a + t * (b - a)))


for x in range(4):
    assert POS[x][1] > TIP[x][1] and np.isclose(TIP[x][0], BX[F[x]])
    for y in range(4):
        if y != x:
            assert seg_dist(POS[y], POS[x], TIP[x]) > 0.08, (x, y)
SIDE = {x: "right" if SHIFT[FIB[F[x]].index(x)] > 0 else "left" for x in range(4)}


def label_box(x):
    """A generous box for the one-digit label of x, beside the point on the side SIDE[x]."""
    px, py = POS[x]
    lo, hi = (px + 0.03, px + 0.17) if SIDE[x] == "right" else (px - 0.17, px - 0.03)
    return lo, hi, py - 0.07, py + 0.07


for x in range(4):
    lo, hi, bot, top = label_box(x)
    for y in range(4):
        if y != x:
            for t in np.linspace(0, 1, 401):
                q = POS[y] + t * (TIP[y] - POS[y])
                assert not (lo <= q[0] <= hi and bot <= q[1] <= top), ("label", x, "arrow", y)
            assert not (lo - 0.04 <= POS[y][0] <= hi + 0.04 and bot - 0.04 <= POS[y][1] <= top + 0.04), (x, y)
ALT = ("Three points 0, 1, 2 in a row at the bottom. Above 0 a box holds three points named 0, 2 and 3, above 1 "
       "an empty box, and above 2 a box holds one point named 1. An arrow goes from each point in a box down to the "
       "point below its box.")


@figure("f11-eqvt-fibre", size=(W, H), alt=ALT)
def fibre(c):
    c.view(0, W, 0, H)
    for b in range(3):
        c.rounded_rect(BX[b] - 0.35, 0.9, BX[b] + 0.35, 2.3, 0.08, color="muted", width=0.5)
        c.point((BX[b], BASE), str(b), pos="below", color="series2")
    for x in range(4):
        c.path([POS[x] + (TIP[x] - POS[x]) * 0.06, TIP[x]], color="series1", width=0.6, arrow="->")
        c.point(POS[x], str(x), pos=SIDE[x], size="footnotesize")
    c.label((0.85, BASE), r"\mathrm{Fin}(3)", pos="left", size="footnotesize")
    c.label((0.85, 1.6), r"\mathrm{Fin}(4)", pos="left", size="footnotesize")
