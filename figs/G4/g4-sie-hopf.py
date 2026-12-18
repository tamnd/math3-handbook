"""G4, Chapter 3, fig:sie-hopf.

Two panels. (a) The sphere S^2 with the north pole, the south pole and six points of the circle of latitude 30
degrees north. (b) The fibres of the Hopf map H(z1, z2) = (2 z1 conj(z2), |z1|^2 - |z2|^2) over these points, circles
in S^3 projected to R^3 by the stereographic projection (x1, x2, x3) / (1 - x4) with z1 = x1 + i x2 and
z2 = x3 + i x4. The fibre over the north pole is the unit circle of the (x1, x2)-plane, the fibre over the south pole
is the x3-axis (with the point at infinity), and the fibres over the circle of latitude lie on a torus about the unit
circle. Each two of the fibres link once.

The program checks that H is constant on each sampled fibre and that the Gauss linking integral of two fibres over
the circle of latitude, and of one of them with the unit circle, is +-1.
"""

import math

import numpy as np

from g4kit import Scene, grid, hopf, hopf_fibre, hopf_point, linking, sphere
from mhb.figlib import FULL, figure

LAT = math.radians(30)
QS = [sphere(a + 0.35, LAT) for a in np.linspace(0, 2 * math.pi, 6, endpoint=False)]
NP, SP = np.array([0.0, 0.0, 1.0]), np.array([0.0, 0.0, -1.0])
for q in QS + [NP, SP]:
    z1, z2 = hopf_point(q)
    for t in np.linspace(0, 6, 7):
        e = np.exp(1j * t)
        assert np.allclose(hopf(e * z1, e * z2), q)
FIB = [hopf_fibre(q, n=301) for q in QS]
NORTH = hopf_fibre(NP, n=301)
assert np.allclose(NORTH[:, 2], 0) and np.allclose(np.linalg.norm(NORTH, axis=1), 1)
assert abs(abs(linking(FIB[0], FIB[3])) - 1) < 1e-3
assert abs(abs(linking(FIB[0], NORTH)) - 1) < 1e-3
COL = ["series3", "series4"]
S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Two panels. On the left, a sphere with dots at the north pole, the south pole and six points on a circle "
       "of latitude. On the right, six linked circles lying on a torus around a horizontal unit circle, with a "
       "vertical line through the middle of the unit circle.")


@figure("g4-sie-hopf", size=(FULL, 2.6), panels=2, ratios=(1, 1.5), view=(-60, 32), share=False, alt=ALT)
def hopf_fig(a, b):
    s = Scene(a)
    s.surface(S, color="muted", edge="muted", width=0.05, k=(0.75, 0.92), opacity=0.5)
    s.curve([sphere(t, LAT) for t in np.linspace(0, 2 * math.pi, 121)], color="muted", width=0.5)
    for i, q in enumerate(QS):
        s.dot(q * 1.01, r=0.045, color=COL[i % 2])
    s.dot(NP * 1.01, r=0.05, color="series1")
    s.dot(SP * 1.01, r=0.05, color="series2")
    s.draw()
    a.label(NP, "N", pos="above", color="series1", size="footnotesize", gap=7)
    a.label(SP, "S", pos="below", color="series2", size="footnotesize", gap=7)
    s = Scene(b)
    for i, f in enumerate(FIB):
        s.curve(f, color=COL[i % 2], width=0.8)
    s.curve(NORTH, color="series1", width=1.2, bias=0.05)
    s.curve([np.array([0, 0, -1.9]), np.array([0, 0, 1.9])], color="series2", width=1.2, bias=0.05)
    s.draw()
