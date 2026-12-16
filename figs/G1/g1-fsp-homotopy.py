"""G1, Chapter 12, fig:fsp-homotopy. A homotopy between two loops in the plane, drawn as five frames.

H(s, t) = ((1 - t) + 0.7 t) cos s, ((1 - t) + 0.4 t) sin s) for t = 0, 1/4, 1/2, 3/4, 1. The loop H_0 is the unit
circle and H_1 is an ellipse with half axes 0.7 and 0.4. Each frame also marks the image of the point s = 0.
The program checks that the frames shrink and that H_0 and H_1 are the circle and the ellipse.
"""

import math

from mhb.figlib import FULL, figure

TS = [0, 0.25, 0.5, 0.75, 1]
LAB = ["0", "1/4", "1/2", "3/4", "1"]
GAP = 2.6


def H(s, t):
    return ((1 - t) + 0.7 * t) * math.cos(s), ((1 - t) + 0.4 * t) * math.sin(s)


assert all(abs(math.hypot(*H(s / 10, 0)) - 1) < 1e-12 for s in range(63))
assert H(0, 1) == (0.7, 0.0) and abs(H(math.pi / 2, 1)[1] - 0.4) < 1e-12
assert all(H(math.pi / 2, a)[1] > H(math.pi / 2, b)[1] for a, b in zip(TS, TS[1:]))
ALT = ("Five frames in a row, labelled t = 0, 1/4, 1/2, 3/4 and 1. The first frame is a circle, and the loops "
       "flatten step by step into a smaller ellipse in the last frame. A dot on the right of each loop marks the "
       "image of one point of the circle.")


@figure("g1-fsp-homotopy", size=(FULL * 0.9, 1.25), aspect="equal", alt=ALT)
def homotopy(c):
    for k, (t, lab) in enumerate(zip(TS, LAB)):
        ox = GAP * k
        pts = [(ox + H(2 * math.pi * j / 96, t)[0], H(2 * math.pi * j / 96, t)[1]) for j in range(96)]
        c.path(pts, color="accent" if 0 < t < 1 else "ink", width=1.0, closed=True)
        c.point((ox + H(0, t)[0], 0), r=1.5, color="ink")
        c.label((ox, -1.15), f"t = {lab}", pos="center", size="scriptsize")
    c.label((0, 0), "f", pos="center", size="scriptsize")
    c.label((GAP * 4, 0), "g", pos="center", size="scriptsize")
    c.view(-1.2, GAP * 4 + 1.2, -1.45, 1.1)
