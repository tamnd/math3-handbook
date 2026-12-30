"""G27, Chapter 2, fig:pcpt-stars. The star of a point and the star of a disc in a cover of the plane by discs.

The discs have radius r = 0.62 and centres on the triangular lattice of spacing 1. Since r > 1/sqrt(3) the discs cover
the plane, and since r < sqrt(3)/2 no point lies in four of them. The program checks both facts on a grid of sample
points, checks that the chosen point x lies in exactly three discs, and finds the discs that meet the chosen disc V
(the six neighbours, at distance 1 < 2r, and V itself). It draws the outer boundary of their union: the arcs of
each circle that lie in no other of these discs.
"""

import math

from mhb.figlib import FILL, FULL, figure, tint

R = 0.62
S3 = math.sqrt(3)
CENTRES = [(i + j / 2, j * S3 / 2) for j in range(-2, 7) for i in range(-4, 13)]
WIN = (0.0, 8.0, 0.0, 3.4)


def inside(p, c, r=R):
    return (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2 < r * r


SAMPLE = [(WIN[0] + 0.05 * a, WIN[2] + 0.05 * b) for a in range(161) for b in range(69)]
for p in SAMPLE:
    k = sum(inside(p, c) for c in CENTRES)
    assert 1 <= k <= 3, (p, k)

X = (3.0, S3 / 2 + S3 / 6)      # the centre of the lattice triangle (2.5, s), (3.5, s), (3, 2s), s = sqrt(3)/2
X_DISCS = [c for c in CENTRES if inside(X, c)]
assert len(X_DISCS) == 3

V = (6.0, 2 * S3 / 2)
STAR_V = [c for c in CENTRES if math.dist(c, V) < 2 * R]
assert len(STAR_V) == 7


def outer_arcs(discs, n=720):
    arcs = []
    for c in discs:
        cur = []
        for k in range(n + 1):
            t = 2 * math.pi * k / n
            p = (c[0] + R * math.cos(t), c[1] + R * math.sin(t))
            if any(inside(p, d) for d in discs if d != c):
                if len(cur) > 1:
                    arcs.append(cur)
                cur = []
            else:
                cur.append(p)
        if len(cur) > 1:
            arcs.append(cur)
    return arcs


ARCS = outer_arcs(STAR_V)
assert len(ARCS) >= 6

ALT = ("A part of the plane covered by many equal overlapping discs whose centres form a triangular pattern, drawn in "
       "thin grey circles. On the left a point x lies in three discs, and the union of these three discs is shaded. "
       "On the right one disc V is marked, and the outer boundary of the union of V and its six neighbouring discs, "
       "the discs that meet V, is drawn as a thick wavy closed curve.")


@figure("g27-pcpt-stars", size=(FULL * 0.85, 1.75), panels=1, alt=ALT)
def plot(c):
    for d in X_DISCS:
        c.circle(d, R, color=None, fill=tint("accent"), layer=FILL)
    for d in CENTRES:
        c.circle(d, R, color="muted", width=0.4)
    for arc in ARCS:
        c.curve(arc, color="accent", width=1.3)
    c.point(X, "x", pos="below", size="footnotesize", halo=True)
    c.label(V, "V", pos="center", size="footnotesize")
    c.view(*WIN)
