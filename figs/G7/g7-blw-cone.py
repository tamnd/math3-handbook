"""G7, Chapter 9, fig:blw-cone. The real cone xz = y^2 and its blow-up at the vertex.

The lines of the cone are spanned by (1 + cos a, sin a, 1 - cos a). The program checks this. The cone is drawn in the
coordinates (x - z)/2, y, (x + z)/2, where it is a round cone. The point s times the vector of the angle a becomes the point
with the angle a and the height s of a cylinder, so the lines become disjoint and the points with s = 0 form a circle.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

N = 48
ANG = np.linspace(0, 2 * np.pi, N + 1)
for a in ANG:
    for s in (-1.0, 0.0, 0.3, 1.0):
        x, y, z = s * (1 + np.cos(a)), s * np.sin(a), s * (1 - np.cos(a))
        assert abs(x * z - y * y) < 1e-12
        assert np.allclose(((x - z) / 2, y, (x + z) / 2), (s * np.cos(a), s * np.sin(a), s))

cone_pt = lambda a, s: np.array([s * np.cos(a), s * np.sin(a), s])
tube_pt = lambda a, s: np.array([np.cos(a), np.sin(a), s])

ALT = ("Left: a double cone with straight lines that all pass through the marked vertex. Right: a round tube with vertical "
       "lines that do not meet. A thick circle around the middle of the tube meets each of the lines in one point.")


@figure("g7-blw-cone", size=(FULL, 2.5), panels=2, view=(-65, 20), alt=ALT)
def cone(l, r):
    for cv, pt in ((l, cone_pt), (r, tube_pt)):
        for i, (a, b) in enumerate(zip(ANG, ANG[1:])):
            for s in (1, -1):
                cv.polygon3([pt(a, 0), pt(a, s), pt(b, s), pt(b, 0)][0 if cv is r else 1:], fill="series1", k=0.75,
                            opacity=0.75, edge=None)
                cv.segment3(pt(a, s), pt(b, s), color="series1", width=0.8)
                if i % 4 == 0:
                    cv.segment3(pt(a, 0), pt(a, s), color="series1", width=0.6)
            if cv is r:
                cv.segment3(pt(a, 0), pt(b, 0), color="series2", width=2.0)
    l.point((0, 0, 0), color="ink", r=2.2)
    r.label(tube_pt(np.radians(25), 0), "E", pos="right", color="series2", gap=4)
    l.caption = "$X$"
    r.caption = "$\\widetilde{X}$"
