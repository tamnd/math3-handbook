"""G12, Chapter 11, fig:ncss-bruhat.

The six cells of the flags in R^3, drawn in an affine part of the projective plane.

For each picture the program builds a matrix whose first two columns span the drawn point and line, and finds its
cell from the ranks of the corners on the lower left.
"""

import numpy as np

from mhb.figlib import FULL, figure

P0, D0 = np.array([0.0, 0.0]), np.array([1.0, 0.18])
# the point (x, y) of the page is the class of (1, s, t) with (x, y) = s D0 + t E, so p0 = e1 and L0 is t = 0
E = np.array([0.0, 1.0])
ON, OFF = 0.9 * D0, np.array([0.55, 0.75])
CELLS = (("123", 0, P0, D0), ("213", 1, ON, D0), ("132", 1, P0, np.array([1.0, 1.1])),
         ("231", 2, ON, np.array([-0.55, 1.0])), ("312", 2, OFF, OFF), ("321", 3, OFF, np.array([1.0, -0.55])))


def lift(v, w):
    s, t = np.linalg.solve(np.stack([D0, E], axis=1), v)
    return np.array([w, s, t])


def cell(g):
    """w with g in B w B: the ranks of the rows i..3 and columns 1..j."""
    r = lambda i, j: np.linalg.matrix_rank(g[i:, :j], tol=1e-9) if i < 3 and j > 0 else 0
    return "".join(str(next(i + 1 for i in range(3) if r(i, j) - r(i + 1, j) - r(i, j - 1) + r(i + 1, j - 1) == 1))
                   for j in (1, 2, 3))


for name, dim, p, d in CELLS:
    a, b = lift(p, 1.0), lift(d, 0.0)
    g = np.stack([a, b, np.cross(a, b)], axis=1)
    assert cell(g) == name and sum(name[i] > name[j] for i in range(3) for j in range(i + 1, 3)) == dim
ALT = ("Six small pictures, each with a black point on a black line and a colored point on a colored line. They agree in "
       "the first picture. Then only the lines agree, or only the points. In the next two pictures one of the two points "
       "lies on the other line. In the last picture neither point lies on the other line.")
XR, YR = (-1.0, 1.9), (-0.75, 1.35)


def clip(p, d):
    """The part of the line p + t d in the frame."""
    lo, hi = -99.0, 99.0
    for x, v, (u, w) in zip(p, d, (XR, YR)):
        if abs(v) > 1e-12:
            s, t = sorted(((u - x) / v, (w - x) / v))
            lo, hi = max(lo, s), min(hi, t)
    return [tuple(p + lo * d), tuple(p + hi * d)]


@figure("g12-ncss-bruhat", size=(FULL, 3.2), panels=6, cols=3, alt=ALT)
def picture(*cs):
    for c, (name, dim, p, d) in zip(cs, CELLS):
        same_l = abs(np.cross(np.append(d, 0), np.append(D0, 0))[2]) < 1e-12 and name != "132"
        same_p = np.allclose(p, P0)
        c.path([(XR[0], YR[0]), (XR[1], YR[0]), (XR[1], YR[1]), (XR[0], YR[1])], closed=True, color="muted", width=0.4)
        c.path(clip(p, d), color="accent", width=4.0 if same_l else 1.3, layer=1)
        c.path(clip(P0, D0), color="ink", width=1.0, layer=2)
        c.point(tuple(p), color="accent", r=4.2 if same_p else 3.2)
        c.point(tuple(P0), color="ink", r=2.2)
        c.caption = f"${name}$, dimension ${dim}$"
