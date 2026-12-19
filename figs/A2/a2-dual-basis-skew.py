"""A2, Chapter 3, fig:dual-basis-skew. A skew basis of the plane and the level lines of its dual basis.

b1 = (2, 1) and b2 = (1, 1). The dual basis is phi1(x, y) = x - y and phi2(x, y) = -x + 2y, the rows of the inverse of
the matrix with columns b1 and b2. The level lines of phi1 are parallel to b2, since phi1(b2) = 0, and b1 runs from the
line phi1 = 0 to the line phi1 = 1. The same holds for phi2 with the roles exchanged. The program checks
phi_i(b_j) = delta_ij.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

B = np.array([[2.0, 1.0], [1.0, 1.0]]).T     # columns b1, b2
PHI = np.linalg.inv(B)                        # rows phi1, phi2
assert np.allclose(PHI, [[1, -1], [-1, 2]])
assert np.allclose(PHI @ B, np.eye(2))
b1, b2 = B[:, 0], B[:, 1]
R = 2.4


def level(phi, k):
    """The part of the line phi . p = k inside the square |x|, |y| <= R."""
    d = np.array([-phi[1], phi[0]])           # direction of the level lines
    p0 = k * phi / (phi @ phi)
    ts = np.linspace(-8, 8, 4001)
    pts = p0 + ts[:, None] * d
    keep = (np.abs(pts[:, 0]) <= R) & (np.abs(pts[:, 1]) <= R)
    return pts[keep]


ALT = ("Two panels. In each, the vectors b1 = (2, 1) and b2 = (1, 1) are drawn from the origin. Panel (a) draws the "
       "level lines of phi1 = x - y, parallel to b2; b2 lies on the line 0 and b1 ends on the line 1. Panel (b) draws "
       "the level lines of phi2 = -x + 2y, parallel to b1; b1 lies on the line 0 and b2 ends on the line 1.")


def panel(c, phi, col, name, ks, on, off):
    c.axes(-R, R, -R, R, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="")
    # The level line 0 runs through the origin into the lower left, so the 0 goes above left of it.
    c.label((0, 0), "0", pos="above left", size="footnotesize", gap=2.6)
    for k in ks:
        pts = level(phi, k)
        if len(pts) > 1:
            c.path(pts, color=col if k in (0, 1) else "light", width=style.CTRL)
            if k in (0, 1):
                # A line that ends at the left edge has its label below right of the end, clear of the line;
                # the grey level lines run close to that label, so it gets a halo.
                left = pts[-1][0] < 0
                c.label(pts[-1], f"{name} = {k}", pos="below right" if left else "right", color=col,
                        size="footnotesize", halo=left)
    c.arrow((0, 0), b1, color="ink", width=style.CURVE, label="b_1", pos=on)
    c.arrow((0, 0), b2, color="ink", width=style.CURVE, label="b_2", pos=off)


@figure("a2-dual-basis-skew", size=(FULL, 2.3), panels=2, alt=ALT)
def skew(a, b):
    panel(a, PHI[0], "series1", r"\varphi_1", range(-3, 4), "below right", "above left")
    a.caption = r"$\varphi_1 = x - y$"
    panel(b, PHI[1], "series2", r"\varphi_2", range(-4, 5), "below right", "above left")
    b.caption = r"$\varphi_2 = -x + 2y$"
