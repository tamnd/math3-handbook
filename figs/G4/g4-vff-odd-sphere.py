"""G4, Chapter 5, fig:vff-odd-sphere.

Two panels. (a) The circle S^1 with the field (-y, x), the case n = 0 of the field on S^{2n+1}. (b) The field
X(x1, x2, x3, x4) = (-x2, x1, -x4, x3) on S^3, which is multiplication by i on C^2, after the stereographic
projection (x1, x2, x3) / (1 - x4) to R^3. Its integral curves are the circles e^{it}(z1, z2), the fibres of the Hopf
map of Chapter 3; the panel shows the curves through five points of S^3, with arrows of the projected field on them.

The program checks that X(p) is a unit vector orthogonal to p at each drawn point, that the integral curve
e^{it}(z1, z2) has the velocity X at t = 0 (by a central difference), and that the drawn arrow is the image of X(p)
under the differential of the projection, again by a central difference.
"""

import math

import numpy as np

from g4kit import Scene, hopf_point, sphere, stereo_s3
from mhb.figlib import FULL, figure


def X(x):
    return np.array([-x[1], x[0], -x[3], x[2]])


def real4(z1, z2):
    return np.array([z1.real, z1.imag, z2.real, z2.imag])


def proj(x):
    return np.array([x[0], x[1], x[2]]) / (1 - x[3])


QS = [np.array([0.0, 0.0, 1.0])] + [sphere(a, math.radians(20)) for a in (0.3, 1.9, 3.5, 5.1)]
BASE = [hopf_point(q) for q in QS]
H = 1e-6
ARROWS = []
for z1, z2 in BASE:
    for t in np.linspace(0, 2 * math.pi, 7, endpoint=False):
        e = np.exp(1j * t)
        p = real4(e * z1, e * z2)
        v = X(p)
        assert abs(np.linalg.norm(p) - 1) < 1e-12 and abs(p @ v) < 1e-12 and abs(np.linalg.norm(v) - 1) < 1e-12
        vel = (real4(np.exp(1j * (t + H)) * z1, np.exp(1j * (t + H)) * z2)
               - real4(np.exp(1j * (t - H)) * z1, np.exp(1j * (t - H)) * z2)) / (2 * H)
        assert np.linalg.norm(vel - v) < 1e-8
        dv = (proj(p + H * v) - proj(p - H * v)) / (2 * H)
        assert np.allclose(proj(p), stereo_s3(e * z1, e * z2))
        ARROWS.append((proj(p), dv))
CURVES = [[stereo_s3(np.exp(1j * t) * z1, np.exp(1j * t) * z2) for t in np.linspace(0, 2 * math.pi, 241)]
          for z1, z2 in BASE]
COL = ["series1", "series3", "series4", "series3", "series4"]
ALT = ("Two panels. On the left, a circle with arrows that go around it counterclockwise. On the right, five "
       "closed curves in space that loop through each other, a flat circle in the middle and four tilted loops "
       "around it, each carrying arrows along its direction.")


@figure("g4-vff-odd-sphere", size=(FULL, 2.5), panels=2, ratios=(1, 1.7), view=(-60, 30), share=False, alt=ALT)
def odd_sphere(a, b):
    a.circle((0, 0), 1, color="ink", width=0.8)
    for t in np.linspace(0, 2 * math.pi, 12, endpoint=False):
        p = np.array([math.cos(t), math.sin(t)])
        a.arrow(p, p + 0.4 * np.array([-p[1], p[0]]), color="series1", width=0.8)
    a.label((0, 0), "S^1", pos="center")
    s = Scene(b)
    for k, c in enumerate(CURVES):
        s.curve(c, color=COL[k], width=0.9 if k == 0 else 0.7)
    for k, (p, v) in enumerate(ARROWS):
        n = np.linalg.norm(v)
        s.arrow(p, p + 0.25 * v / max(n, 1.0), color="ink", width=0.6, bias=0.08)
    s.draw()
