"""A11, Chapter 2, fig:lnag-orbit-closure. The nilpotent cone of sl_2, drawn over the real numbers.

A matrix X = (a, b; c, -a) of sl_2 is nilpotent exactly when X^2 = (a^2 + bc) 1 = 0. With b = u + v and c = u - v the
equation a^2 + bc = 0 reads v^2 = a^2 + u^2, a cone with the vertex 0 and the axis v. The program checks X^2 = 0 at
points of the cone, that e = (0, 1; 0, 0) lies on it at (a, u, v) = (0, 1/2, 1/2), and that h = (1, 0; 0, -1) does not.
"""

import math

from mhb.figlib import FILL, FULL, Camera, figure, tint


def matrix(a, u, v):
    return ((a, u + v), (u - v, -a))


def square(x):
    return tuple(tuple(sum(x[i][k] * x[k][j] for k in range(2)) for j in range(2)) for i in range(2))


for k in range(12):
    s = 2 * math.pi * k / 12
    for r in (0.3, 1.0, 1.7):
        for sign in (1, -1):
            sq = square(matrix(r * math.cos(s), r * math.sin(s), sign * r))
            assert all(math.isclose(sq[i][j], 0.0, abs_tol=1e-12) for i in range(2) for j in range(2))
assert matrix(0.0, 0.5, 0.5) == ((0.0, 1.0), (0.0, 0.0))
assert square(((1, 0), (0, -1))) != ((0, 0), (0, 0))

ALT = ("A double cone with its vertex at the centre, drawn in space: the nilpotent matrices of sl_2. Each half is "
       "lightly shaded, with a coloured rim; the back half of the lower rim is dashed. The vertex is a black dot "
       "labelled with the set containing 0, a closed orbit. A dot on the upper rim is labelled e, with a thin line "
       "from it to the vertex. The text below says that the orbit of e is the cone without its vertex.")

H = 1.0
VIEW = (-60, 18)
CAM = Camera(*VIEW)


def rim(v):
    return [(abs(v) * math.cos(s), abs(v) * math.sin(s), v) for s in [2 * math.pi * k / 96 for k in range(97)]]


def hull(pts):
    """The convex hull of points of the page, in the order of the boundary (the monotone chain)."""
    pts = sorted(set(pts))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def page(p):
    x, y = CAM.project(p)
    return (round(float(x), 9), round(float(y), 9))


VERTEX = page((0.0, 0.0, 0.0))
SHADOW = {v: hull([VERTEX] + [page(p) for p in rim(v)]) for v in (H, -H)}
assert all(VERTEX in s for s in SHADOW.values())   # the vertex is a corner of the outline of each half


@figure("a11-lnag-orbit-closure", size=(FULL * 0.55, 2.4), alt=ALT, view=VIEW)
def orbit_closure(c):
    for v in (H, -H):
        c.polygon(SHADOW[v], fill=tint("accent", 0.85), color=None, layer=FILL)
        s = SHADOW[v]
        i = s.index(VERTEX)
        for q in (s[i - 1], s[(i + 1) % len(s)]):
            c.segment(VERTEX, q, color="accent", width=1.0)
    c.curve(rim(H), width=1.2)
    low = rim(-H)
    centre = CAM.depth((0.0, 0.0, -H))
    for p, q in zip(low, low[1:]):
        front = CAM.depth(p) >= centre
        c.curve([p, q], width=1.2 if front else 0.6, dash="solid" if front else "dashed")
    e = (0.0, H / 2, H / 2)
    c.segment3(e, (0.0, 0.0, 0.0), color="muted", width=0.6)
    c.point((0.0, 0.0, 0.0), r=2.2)
    c.label((0.0, 0.0, 0.0), r"\{0\}", pos="right", gap=5, halo=True)
    c.point(e, r=1.8)
    c.label(e, "e", pos="above", gap=4)
    c.label((0.0, 0.0, -1.45 * H), r"\text{orbit of } e = \text{cone} \setminus \{0\}", pos="center",
            size="footnotesize")
