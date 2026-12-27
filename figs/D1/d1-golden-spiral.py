"""D1, Chapter 6, fig:rec-spiral. Squares with the Fibonacci numbers 1, 1, 2, 3, 5, 8, 13 as sides, and a quarter
circle in each square.

The squares go around in turn: each new square sits on a long side of the rectangle of the squares before it, on
the right, on top, on the left and below. The quarter circles join into a spiral. The method: the program places the
squares one by one (and turns the picture a quarter turn at the end), checks that each new square fits a whole side of the rectangle so far, that the rectangle after
k squares is F_k by F_{k+1}, and that each quarter circle starts where the one before it ends.
"""

import math

from mhb.figlib import WIDE, figure, style, tint

F = [1, 1, 2, 3, 5, 8, 13]
DIRS = ["down", "right", "up", "left"]
SQUARES = []
ARCS = []
box = None
for k, s in enumerate(F):
    d = DIRS[k % 4]
    if box is None:
        a, b = 0, 0
    else:
        x0, y0, x1, y1 = box
        if d == "right":
            assert y1 - y0 == s
            a, b = x1, y0
        elif d == "up":
            assert x1 - x0 == s
            a, b = x0, y1
        elif d == "left":
            assert y1 - y0 == s
            a, b = x0 - s, y0
        else:
            assert x1 - x0 == s
            a, b = x0, y0 - s
    SQUARES.append((a, b, s))
    box = (a, b, a + s, b + s) if box is None else (min(box[0], a), min(box[1], b), max(box[2], a + s),
                                                    max(box[3], b + s))
    w, h = box[2] - box[0], box[3] - box[1]
    if k >= 1:
        assert sorted((w, h)) == [F[k], F[k] + F[k - 1]]
    centre, a0 = {"right": ((a, b + s), 270), "up": ((a, b), 0), "left": ((a + s, b), 90),
                  "down": ((a + s, b + s), 180)}[d]
    ARCS.append((centre, s, a0))


def end(arc, t):
    (cx, cy), r, a0 = arc
    return (cx + r * math.cos(math.radians(a0 + 90 * t)), cy + r * math.sin(math.radians(a0 + 90 * t)))


for p, q in zip(ARCS, ARCS[1:]):
    assert all(abs(u - v) < 1e-9 for u, v in zip(end(p, 1), end(q, 0)))
assert (box[2] - box[0], box[3] - box[1]) == (13, 21)

ALT = ("A rectangle of 21 by 13 cut into squares with sides 1, 1, 2, 3, 5, 8 and 13. Each square from side 2 on is "
       "labelled with its side. A spiral of quarter circles, one in each square, winds out from the smallest squares "
       "in the middle.")


def turn(p):
    """A quarter turn clockwise, so that the rectangle lies on its long side."""
    return (p[1], -p[0])


@figure("d1-golden-spiral", size=(WIDE, 2.6), aspect="equal", alt=ALT)
def spiral(c):
    for k, (a, b, s) in enumerate(SQUARES):
        c.polygon([turn(p) for p in [(a, b), (a + s, b), (a + s, b + s), (a, b + s)]], color="muted",
                  width=style.CTRL, fill=tint("accent", 0.93 - 0.02 * k))
        if s >= 2:
            c.label(turn((a + s / 2, b + s / 2)), str(s), pos="center", size="footnotesize" if s < 5 else "")
    for (centre, r, a0) in ARCS:
        c.arc(turn(centre), r, a0 - 90, a0, color="accent", width=style.CURVE)
