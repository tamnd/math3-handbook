"""N20, Chapter 1, fig:hcov-isodiametric. Six sets of diameter 1 with their areas.

The program checks the diameter and the area of each set, and that no area is larger than pi/4.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def regular(n, turn=90.0):
    """The regular polygon with n corners and diameter 1 around 0."""
    p = [(math.cos(math.radians(turn + 360 * k / n)), math.sin(math.radians(turn + 360 * k / n))) for k in range(n)]
    d = max(math.dist(a, b) for a in p for b in p)
    return [(x / d, y / d) for x, y in p]


def reuleaux(m=60):
    t = regular(3)
    out = []
    for k in range(3):
        a, b, o = t[k], t[(k + 1) % 3], t[(k + 2) % 3]     # the arc from a to b around o
        u = math.atan2(a[1] - o[1], a[0] - o[0])
        assert math.isclose(math.dist(a, o), 1) and math.isclose(math.dist(b, o), 1)
        out += [(o[0] + math.cos(u + math.pi / 3 * i / m), o[1] + math.sin(u + math.pi / 3 * i / m)) for i in range(m)]
    return out


def area(p):
    return sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1])) / 2


def width(p, w):
    s = [x * math.cos(w) + y * math.sin(w) for x, y in p]
    return max(s) - min(s)


DISC = [(math.cos(2 * math.pi * k / 360) / 2, math.sin(2 * math.pi * k / 360) / 2) for k in range(360)]
SETS = [("triangle", regular(3), math.sqrt(3) / 4, "0.4330"), ("square", regular(4, 45), 0.5, "0.5"),
        ("hexagon", regular(6, 0), 3 * math.sqrt(3) / 8, "0.6495"),
        ("pentagon", regular(5), 1.25 * math.sin(math.radians(72)) / (2 * math.sin(math.radians(72)) ** 2), "0.6572"),
        ("Reuleaux", reuleaux(), (math.pi - math.sqrt(3)) / 2, "0.7048"), ("disc", DISC, math.pi / 4, "0.7854")]
for NAME, P, SIZE, TEXT in SETS:
    assert math.isclose(max(math.dist(a, b) for a in P for b in P), 1, abs_tol=1e-9), NAME
    assert math.isclose(area(P), SIZE, abs_tol=2e-4) and SIZE <= math.pi / 4, NAME
    assert math.isclose(SIZE, float(TEXT), abs_tol=5e-5), NAME
assert all(math.isclose(width(SETS[4][1], w), 1, abs_tol=2e-4) for w in np.linspace(0, math.pi, 50))
assert 0.895 < SETS[4][2] / SETS[5][2] < 0.9

ALT = ("Six filled shapes in two rows, each with its area written inside: a triangle 0.4330, a square 0.5, a hexagon "
       "0.6495, a pentagon 0.6572, a triangle with round sides 0.7048 and a disc 0.7854.")


@figure("n20-hcov-isodiametric", size=(FULL * 0.9, 2.7), panels=6, cols=3, aspect="equal", alt=ALT)
def draw(*panels):
    for c, (name, p, _, text) in zip(panels, SETS):
        c.view(-0.62, 0.62, -0.56, 0.6)
        if name == "disc":
            c.circle((0, 0), 0.5, color="accent", width=1.2, fill=tint("accent", 0.85))
        else:
            c.path(p, color="accent", width=1.2, closed=True, fill=tint("accent", 0.85))
        c.label((0, 0), text, pos="center")
