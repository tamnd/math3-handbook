"""N6, Chapter 2, fig:salg-boxes. An open set of the plane as a union of dyadic squares.

The open disc of radius 1 about the origin. A dyadic square of side 2^-k is [i 2^-k, (i+1) 2^-k) x [j 2^-k,
(j+1) 2^-k). The figure draws, for k = 1, ..., 6, the dyadic squares of side 2^-k whose closure lies in the disc
and that lie in no larger such square. Every point of the disc lies in one of them for k large enough, so the disc
is a countable union of disjoint dyadic squares. Darker squares are larger.

The program checks that the chosen squares are disjoint and lie in the disc, and that their total area grows
toward pi.
"""

import math

from mhb.figlib import FILL, figure, tint

K = 6


def inside(i, j, k):
    """The closed square of side 2^-k at (i, j) lies in the open unit disc."""
    s = 2.0 ** -k
    far = max(abs(i * s), abs((i + 1) * s)), max(abs(j * s), abs((j + 1) * s))
    return far[0] ** 2 + far[1] ** 2 < 1


def chosen():
    out = []
    for k in range(1, K + 1):
        n = 2 ** k
        for i in range(-n, n):
            for j in range(-n, n):
                if inside(i, j, k) and not inside(i // 2, j // 2, k - 1):
                    out.append((i, j, k))
    return out


SQ = chosen()
AREA = [sum(4.0 ** -kk for (_, _, kk) in SQ if kk <= k) for k in range(1, K + 1)]
assert all(a <= b for a, b in zip(AREA, AREA[1:])) and AREA[-1] < math.pi
assert AREA[-1] > 0.85 * math.pi
ALT = ("The unit disc filled by squares on a grid: four large squares in the middle, smaller squares around them, "
       "and still smaller ones near the circle, which the squares approach but never reach.")


@figure("n6-salg-boxes", size=(2.4, 2.4), aspect="equal", alt=ALT)
def boxes(c):
    for i, j, k in SQ:
        s = 2.0 ** -k
        x, y = i * s, j * s
        c.region([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="accent", k=0.25 + 0.12 * k,
                 edge="white", width=0.3)
    c.circle((0, 0), 1.0, color="ink", width=0.8, dash="dashed")
