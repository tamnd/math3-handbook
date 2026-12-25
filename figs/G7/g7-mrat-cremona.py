"""G7, Chapter 3, fig:mrat-cremona. Three lines and their images under [x : y : z] -> [yz : xz : xy].

A point [x : y : z] with x + y + z = 1 is drawn at xA + yB + zC in a triangle ABC. The lines are 2x + 2y + 5z = 0 and its two
rotations. For each line the program checks with integers that the image points lie on the conic ayz + bxz + cxy = 0,
that the conic passes through the three corners, and that it has no point with x + y + z = 0, so it is an ellipse.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure, style

LINES = [(2, 2, 5), (5, 2, 2), (2, 5, 2)]
kappa = lambda p: (p[1] * p[2], p[0] * p[2], p[0] * p[1])
for a, b, c in LINES:
    conic = lambda x, y, z: a * y * z + b * x * z + c * x * y
    for s, t in itertools.product(range(-4, 5), repeat=2):
        p = (s * c, t * c, -(a * s + b * t))
        assert a * p[0] + b * p[1] + c * p[2] == 0 and conic(*kappa(p)) == 0
    assert all(conic(*e) == 0 for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
    assert a * a + b * b + c * c < 2 * (a * b + b * c + c * a)
MEET = [tuple(int(v) for v in np.cross(l, m)) for l, m in itertools.combinations(LINES, 2)]
CORNERS = np.array([(-1.0, -0.6), (1.0, -0.6), (0.0, 1.1)])


def draw(p):
    p = np.asarray(p, float)
    return tuple(p @ CORNERS / p.sum())


ALT = ("Two panels with the same triangle. Left: three straight lines outside the triangle, each parallel to one side. "
       "They meet in three points. Right: three ellipses, each through the three corners of the triangle. Any "
       "two of them meet in one more point, which is marked.")
COL = ["series1", "series2", "series3"]


@figure("g7-mrat-cremona", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def cremona(l, r):
    for cv in (l, r):
        cv.polygon([tuple(p) for p in CORNERS], color="ink", width=0.5)
        cv.points([tuple(p) for p in CORNERS], color="ink")
    for (a, b, c), col in zip(LINES, COL):
        ends = [np.array(m, float) for m in MEET if a * m[0] + b * m[1] + c * m[2] == 0]
        p, q = (np.array(draw(e)) for e in ends)
        l.segment(tuple(p - 0.12 * (q - p)), tuple(q + 0.12 * (q - p)), color=col, width=style.CURVE)
        e0, e1 = (e / e.sum() for e in ends)
        pts = []
        for th in np.linspace(0, np.pi, 241):                    # all points of the line, the one at infinity as well
            v = np.cos(th) * e0 + np.sin(th) * e1
            pts.append(draw(kappa(v)))
        r.curve(pts, color=col, width=style.CURVE)
    l.points([draw(m) for m in MEET], color="ink", hollow=True)
    r.points([draw(kappa(m)) for m in MEET], color="ink", hollow=True)
