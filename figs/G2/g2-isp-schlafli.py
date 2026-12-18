"""G2, Chapter 3, fig:isp-schlafli.

The q faces at one vertex of {p, q}, unfolded into the plane, for the five Platonic solids and for {6, 3}. An angle of
a regular p-gon is (1 - 2/p) pi, so the faces leave the gap 2 pi - q (1 - 2/p) pi. The gap is positive exactly when
(p - 2)(q - 2) < 4, and closing it folds the faces into a corner; for {6, 3} it is 0 and the hexagons lie flat.

The method: the program builds each regular p-gon from its vertex O by unit steps that turn by 2 pi/p, checks that
the walk closes and that its angle at O is (1 - 2/p) pi, and checks the gaps 180, 120, 60, 90, 36 and 0 degrees
together with the inequality.
"""

import math

import numpy as np

from mhb.figlib import figure

CASES = [(3, 3), (3, 4), (3, 5), (4, 3), (5, 3), (6, 3)]
GAPS = [180, 120, 60, 90, 36, 0]
SIDE = {3: 1.0, 4: 0.85, 5: 0.7, 6: 0.6}                    # the side of the p-gon, to give the fans similar sizes


def d(t):
    return np.array([math.cos(t), math.sin(t)])


def polygon(p, phi):
    """The regular p-gon with unit sides, a vertex at 0, and its angle at 0 from the direction phi counterclockwise."""
    pts = [np.zeros(2)]
    for k in range(p - 1):
        pts.append(pts[-1] + d(phi + 2 * math.pi * k / p))
    return np.array(pts)


def fan(p, q):
    a = math.pi - 2 * math.pi / p
    gap = 2 * math.pi - q * a
    t0 = -math.pi / 2 + gap / 2
    return [polygon(p, t0 + k * a) for k in range(q)], t0, a, gap


for (p, q), g in zip(CASES, GAPS):
    P, t0, a, gap = fan(p, q)
    for k, poly in enumerate(P):
        assert np.allclose(poly[-1] + d(t0 + k * a + 2 * math.pi * (p - 1) / p), 0)       # the walk closes at 0
        assert np.allclose(poly[-1] / np.linalg.norm(poly[-1]), d(t0 + (k + 1) * a))      # the angle at 0 is a
    assert abs(math.degrees(gap) - g) < 1e-9
    assert (gap > 1e-9) == ((p - 2) * (q - 2) < 4)

ALT = ("Six small drawings of regular polygons around one point, labelled {3,3}, {3,4}, {3,5}, {4,3}, {5,3} and "
       "{6,3}. Three, four or five triangles, three squares and three pentagons leave an open gap below the point, "
       "marked with its angle; three hexagons fill the full turn and leave no gap.")


@figure("g2-isp-schlafli", size=(5.35, 1.5), panels=6, share=True, alt=ALT)
def schlafli(*cs):
    for c, (p, q), g in zip(cs, CASES, GAPS):
        P, t0, a, gap = fan(p, q)
        for poly in P:
            c.region(SIDE[p] * poly, color="series1", k=0.75, edge="ink", width=0.6)
        if g:
            c.angle((0, 0), d(t0 + q * a), d(t0 + 2 * math.pi), r=8, color="series2")
            c.label((0, -0.68 if g >= 90 else -1.12), r"%d^\circ" % g, pos="center", color="series2")
        c.point((0, 0), r=1.3)
        c.label((0, -1.85), r"\{%d, %d\}" % (p, q), pos="center")
