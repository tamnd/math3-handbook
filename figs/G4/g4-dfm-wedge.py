"""G4, Chapter 8, fig:dfm-wedge.

Two panels. (a) The vectors u = (2, 0.5) and v = (0.5, 1.5) of the plane and their parallelogram. The value
(dx ∧ dy)(u, v) = 2 * 1.5 - 0.5 * 0.5 = 2.75 is its area with a sign: + since the turn from u to v is
counterclockwise. (b) The vectors u = (1.6, 0.3, 0.8) and v = (0.4, 1.2, 1.0) of R^3, their parallelogram, and its
shadow in the (x, y)-plane, the parallelogram of (1.6, 0.3) and (0.4, 1.2). The value (dx ∧ dy)(u, v) = 1.8 is the
signed area of the shadow, while the parallelogram itself has the area |u x v|.

The program checks the two values as determinants, the sign change when u and v swap, and that the area of the
parallelogram in space is |u x v| = sqrt(1.8^2 + (dy ∧ dz)^2 + (dz ∧ dx)^2).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import BACK, tint

U2, V2 = np.array([2.0, 0.5]), np.array([0.5, 1.5])
A2 = float(np.linalg.det(np.array([U2, V2]).T))
assert abs(A2 - 2.75) < 1e-12
assert abs(np.linalg.det(np.array([V2, U2]).T) + 2.75) < 1e-12
U3, V3 = np.array([1.6, 0.3, 0.8]), np.array([0.4, 1.2, 1.0])
XY = U3[0] * V3[1] - U3[1] * V3[0]
YZ = U3[1] * V3[2] - U3[2] * V3[1]
ZX = U3[2] * V3[0] - U3[0] * V3[2]
assert abs(XY - 1.8) < 1e-12
assert np.allclose(np.cross(U3, V3), [YZ, ZX, XY])
AREA = float(np.linalg.norm(np.cross(U3, V3)))
assert abs(AREA - math.sqrt(XY ** 2 + YZ ** 2 + ZX ** 2)) < 1e-12
ALT = ("Two panels. On the left, two arrows from the origin of the plane span a shaded parallelogram, with a "
       "curved arrow that turns counterclockwise from the first arrow to the second. On the right, two arrows in "
       "space span a tilted parallelogram, and its shadow on the floor plane is a second shaded parallelogram.")


@figure("g4-dfm-wedge", size=(FULL, 2.3), panels=2, ratios=(1, 1.15), view=(-50, 24), share=False, alt=ALT)
def wedge(a, b):
    a.axes(-0.3, 2.7, -0.3, 2.1, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="")
    O = np.zeros(2)
    a.path([O, U2, U2 + V2, V2], color=None, closed=True, fill=tint("series1", 0.8), layer=BACK)
    a.arrow(O, U2, color="series1", width=1.0)
    a.arrow(O, V2, color="series2", width=1.0)
    a.label(U2, "u", pos="below", gap=3.0, color="series1", size="footnotesize")
    a.label(V2, "v", pos="left", gap=3.0, color="series2", size="footnotesize")
    t0, t1 = math.atan2(U2[1], U2[0]), math.atan2(V2[1], V2[0])
    a.path([(0.6 * math.cos(t), 0.6 * math.sin(t)) for t in np.linspace(t0 + 0.08, t1 - 0.08, 20)], color="ink",
           width=0.6, arrow="->")
    a.label((1.25, 1.0), r"+2.75", size="footnotesize")
    O3 = np.zeros(3)
    b.segment3(O3, (2.2, 0, 0), color="muted")
    b.segment3(O3, (0, 1.9, 0), color="muted")
    b.segment3(O3, (0, 0, 1.6), color="muted")
    b.label((2.2, 0, 0), "x", pos="below left", gap=2.0, size="footnotesize")
    b.label((0, 1.9, 0), "y", pos="right", gap=2.0, size="footnotesize")
    b.label((0, 0, 1.6), "z", pos="above", gap=2.0, size="footnotesize")
    sh = [O3, U3 * [1, 1, 0], (U3 + V3) * [1, 1, 0], V3 * [1, 1, 0]]
    b.path(sh, color="series3", width=0.6, closed=True, fill=tint("series3", 0.75), layer=BACK)
    b.path([O3, U3, U3 + V3, V3], color="series1", width=0.6, closed=True, fill=tint("series1", 0.7), opacity=0.8)
    for w in (U3, V3, U3 + V3):
        b.segment3(w, w * [1, 1, 0], color="muted", dash="dashed", width=0.4)
    b.arrow(O3, U3, color="series1", width=1.0)
    b.arrow(O3, V3, color="series2", width=1.0)
    b.label(U3, "u", pos="right", gap=3.0, color="series1", size="footnotesize")
    b.label(V3, "v", pos="above left", gap=3.0, color="series2", size="footnotesize")
    b.label((U3 + V3) * [0.5, 0.5, 0], r"1.8", size="footnotesize", halo=True)
