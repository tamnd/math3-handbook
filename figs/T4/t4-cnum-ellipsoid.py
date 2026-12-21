"""T4, Chapter 11, fig:cnum-ellipsoid.

The ellipsoid x^2 + 2y^2 + 8z^2 = 17 of Tunnell's first count for n = 17, with its semi-axes sqrt(17), sqrt(17/2)
and sqrt(17/8) along the coordinate axes. It is drawn by its outline and its three principal ellipses (the
sections by the coordinate planes), with the far halves dashed. Its 16 integer points are (+-3, +-2, 0) on the
ellipse z = 0, (+-3, 0, +-1) and (+-1, +-2, +-1). So A(17) = 16.

The method: the program finds the integer points by brute force. Under the camera, a point p of the surface faces
the eye when the normal (x, 2y, 8z) at p has a positive dot product with the direction e of the eye; those points
are drawn solid and the others dashed or hollow. The outline is the section by the plane through 0 orthogonal to
(e_1, 2e_2, 8e_3), where the normal is orthogonal to e.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 17
AX = np.array([1.0, 2.0, 8.0])
PTS = [(x, y, z) for x in range(-5, 6) for y in range(-3, 4) for z in range(-2, 3) if x * x + 2 * y * y + 8 * z * z == N]
assert len(PTS) == 16
assert sorted({tuple(abs(t) for t in p) for p in PTS}) == [(1, 2, 1), (3, 0, 1), (3, 2, 0)]
assert abs(math.sqrt(N) - 4.123) < 1e-3 and abs(math.sqrt(N / 2) - 2.915) < 1e-3 and abs(math.sqrt(N / 8) - 1.458) < 1e-3

AZ, EL = -62.0, 24.0
a, e = math.radians(AZ), math.radians(EL)
EYE = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def front(p):
    return float((AX * np.asarray(p, float)) @ EYE) > 0


def section(u, v, n=240):
    """The points of the ellipsoid in the plane spanned by the unit vectors u and v."""
    out = []
    for k in range(n + 1):
        t = 2 * math.pi * k / n
        d = math.cos(t) * u + math.sin(t) * v
        out.append(d * math.sqrt(N / float(AX @ (d * d))))
    return out


def runs(pts):
    """Split a closed curve of points into runs on the front and the back, each with its flag."""
    out, cur, flag = [], [pts[0]], front(pts[0])
    for p in pts[1:]:
        f = front(p)
        if f != flag:
            cur.append(p)
            out.append((flag, cur))
            cur, flag = [p], f
        else:
            cur.append(p)
    out.append((flag, cur))
    return out


E1, E2, E3 = np.eye(3)
nrm = AX * EYE
nrm /= np.linalg.norm(nrm)
U = np.cross(nrm, E3)
U /= np.linalg.norm(U)
V = np.cross(nrm, U)

ALT = ("A drawing in perspective of an ellipsoid, longest along the x-axis, shortest along the z-axis, with its "
       "outline and three ellipses where the coordinate planes cut it; the far halves of the ellipses are dashed. "
       "Sixteen dots mark its integer points: four on the equator z = 0 at (+-3, +-2, 0), and twelve above and below "
       "it at (+-3, 0, +-1) and (+-1, +-2, +-1). Dots on the far side are hollow.")


@figure("t4-cnum-ellipsoid", size=(4.2, 2.6), aspect="equal", view=(AZ, EL), alt=ALT)
def ellipsoid(c):
    c.curve(section(U, V), color="ink", width=1.0)
    for u, v, col in ((E1, E2, "series1"), (E1, E3, "series2"), (E2, E3, "series3")):
        for f, run in runs(section(u, v)):
            c.path(run, color=col, width=0.9 if f else 0.5, dash="solid" if f else "dashed")
    for p in PTS:
        f = front(p)
        c.point(p, color="ink", hollow=not f, r=1.8)
    c.label((3, 2, 0), "(3, 2, 0)", pos="above right", size="footnotesize")
    c.label((1, -2, 1), "(1, -2, 1)", pos="above", size="footnotesize")
