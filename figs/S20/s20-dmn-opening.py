"""S20, Chapter 8, fig:dmn-opening (index.md).

Eleven dominoes of width W and height H stand at x = 0.75 i. Domino i turns clockwise about its bottom right
corner by the angle t[i]. The first five fall: domino 5 leans on the standing domino 6, and each domino i < 5
leans on domino i + 1, so that its top right corner lies on the left face of the next domino. The angles are found
by bisection. An arrow on the left pushes the first domino. Fallen dominoes are dark, standing ones light.
"""
import math

from mhb.figlib import FULL, figure

W, H, STEP, N, FALL = 0.22, 1.3, 0.75, 11, 5
X = [STEP * i for i in range(N)]


def corners(i, t):
    """The four corners of domino i turned by t radians clockwise about (X[i] + W, 0)."""
    px = X[i] + W
    out = []
    for dx, dy in ((-W, 0), (0, 0), (0, H), (-W, H)):
        out.append((px + dx * math.cos(t) + dy * math.sin(t), -dx * math.sin(t) + dy * math.cos(t)))
    return out


def side(i, t, j, s):
    """The cross product that says on which side of the left face of domino j (turned by s) the top right corner
    of domino i (turned by t) lies."""
    a, d = corners(j, s)[0], (math.sin(s), math.cos(s))
    c = corners(i, t)[2]
    return d[0] * (c[1] - a[1]) - d[1] * (c[0] - a[0])


def lean(i, j, s):
    lo, hi = 0.0, math.pi / 2 - 1e-6
    assert side(i, lo, j, s) * side(i, hi, j, s) < 0
    for _ in range(60):
        mid = (lo + hi) / 2
        if side(i, lo, j, s) * side(i, mid, j, s) <= 0:
            hi = mid
        else:
            lo = mid
    return lo


T = [0.0] * N
for i in range(FALL - 1, -1, -1):
    T[i] = lean(i, i + 1, T[i + 1])
assert all(abs(side(i, T[i], i + 1, T[i + 1])) < 1e-9 for i in range(FALL))
assert all(T[i] > T[i + 1] for i in range(FALL - 1)) and 0 < T[FALL - 1] < math.pi / 4


@figure("s20-dmn-opening", size=(FULL, 1.5), alt="A row of eleven dominoes on a table. An arrow pushes the first domino. The first five dominoes lean on each other, each one on the next, and the fifth leans on the sixth. The other six dominoes still stand.")
def opening(c):
    for i in range(N):
        c.region(corners(i, T[i]), color="accent", k=0.35 if T[i] > 0 else 0.85, edge="ink")
    c.segment((-0.6, 0), (X[-1] + 0.6, 0), color="muted")
    c.arrow((-0.6, 1.0), (-0.05, 1.0), color="ink")
    c.text((-0.35, 1.0), "push", pos="above", size="footnotesize")
