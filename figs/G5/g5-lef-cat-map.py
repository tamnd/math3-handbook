"""G5, Chapter 12, fig:lef-cat-map. The cat map cuts the image of the square and puts the pieces back.

(a) The unit square (dashed) and its image under A = [[2, 1], [1, 1]], the parallelogram with the corners 0, (2, 1),
(3, 2), (1, 1), on the light grid of the integer lines. (b) The parallelogram is clipped to each unit square
[i, i + 1] x [j, j + 1] by the Sutherland-Hodgman algorithm, and each piece is moved by (-i, -j) into the unit
square, in the same colour as in (a). The program checks that the pieces have the total area det A = 1, that they
fill the unit square once (each of 4000 random points lies in exactly one piece), and that there are at most five.
"""

import numpy as np

from mhb.figlib import FULL, figure


def cr(u, v):
    return u[0] * v[1] - u[1] * v[0]

A = np.array([[2, 1], [1, 1]])
assert round(np.linalg.det(A)) == 1
PAR = [A @ np.array(c, float) for c in ((0, 0), (1, 0), (1, 1), (0, 1))]
assert np.allclose(PAR, [(0, 0), (2, 1), (3, 2), (1, 1)])


def clip(poly, a, b, c):
    """The part of the polygon where a x + b y <= c."""
    out = []
    for k in range(len(poly)):
        p, q = poly[k], poly[(k + 1) % len(poly)]
        fp, fq = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if fp <= 0:
            out.append(p)
        if fp * fq < 0:
            out.append(p + fp / (fp - fq) * (q - p))
    return out


def area(poly):
    return 0.5 * sum(poly[k][0] * poly[(k + 1) % len(poly)][1] - poly[(k + 1) % len(poly)][0] * poly[k][1]
                     for k in range(len(poly)))


PIECES = []
for i in range(3):
    for j in range(2):
        poly = PAR
        for a, b, c in ((1, 0, i + 1), (-1, 0, -i), (0, 1, j + 1), (0, -1, -j)):
            poly = clip(poly, a, b, c) if poly else poly
        if len(poly) >= 3 and area(poly) > 1e-9:
            PIECES.append(((i, j), poly))
assert len(PIECES) <= 5
assert abs(sum(area(p) for _, p in PIECES) - 1) < 1e-12


def contains(poly, x):
    return all(cr(poly[(k + 1) % len(poly)] - poly[k], x - poly[k]) >= -1e-12 for k in range(len(poly)))


rng = np.random.default_rng(1)
for x in rng.uniform(0, 1, (4000, 2)):
    hits = sum(contains([p - np.array(ij, float) for p in poly], x) for ij, poly in PIECES)
    assert hits == 1

COL = [f"series{k + 1}" for k in range(len(PIECES))]
ALT = ("Two pictures. Left: the unit square, dashed, and the long parallelogram with corners zero, two one, three "
       "two and one one, cut by the integer grid into coloured pieces. Right: the same pieces moved back into the "
       "unit square, which they fill exactly once.")


@figure("g5-lef-cat-map", size=(FULL * 0.95, 2.0), panels=2, ratios=(3.4, 1.4), alt=ALT)
def plot(a, b):
    a.grid(-0.2, 3.2, -0.2, 2.2, color="light")
    for (ij, poly), col in zip(PIECES, COL):
        a.region(poly, color=col, k=0.7, edge=col, width=0.6)
    a.polygon(PAR, color="ink", width=1.0)
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8, dash="dashed")
    for p, lab, ps in (((0, 0), "0", "below left"), ((2, 1), "(2, 1)", "right"), ((3, 2), "(3, 2)", "above"),
                       ((1, 1), "(1, 1)", "above left")):
        a.point(p, r=1.7)
        a.label(p, lab, pos=ps, size="footnotesize")
    a.view(-0.4, 3.6, -0.35, 2.35)

    for (ij, poly), col in zip(PIECES, COL):
        moved = [p - np.array(ij, float) for p in poly]
        b.region(moved, color=col, k=0.7, edge=col, width=0.6)
    b.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=1.0)
    b.label((0, 0), "0", pos="below left", size="footnotesize")
    b.label((1, 1), "(1, 1)", pos="above", size="footnotesize")
    b.view(-0.2, 1.2, -0.35, 2.35)
