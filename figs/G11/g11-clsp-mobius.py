"""G11, Chapter 1, fig:clsp-mobius. The Moebius band as the line bundle over the circle with the fibre L(z) over z.

(a) For z = (cos t, sin t) the fibre L(z) is the line of the vectors s (cos(t/2) z + sin(t/2) e3) through the point z of the circle
of radius 1 in space. The program draws the core circle, the boundary curve of the points with s = W, and sixteen fibres. It checks
that the direction u(t) of the fibre changes its sign after one turn, so that the line closes up and the boundary is one curve.
(b) In the plane, the line L(z_j) for z_j = exp(2 pi i j / 8) is the line through 0 at the angle pi j / 8.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

TAU = 2 * math.pi
CAM = Camera(-62, 24)
W = 0.38                      # the half length of a drawn fibre
E3 = np.array([0.0, 0.0, 1.0])


def z(t):
    return np.array([math.cos(t), math.sin(t), 0.0])


def u(t):
    return math.cos(t / 2) * z(t) + math.sin(t / 2) * E3


def band(t, s):
    return z(t) + s * u(t)


for t in np.linspace(0, TAU, 37):
    assert np.allclose(u(t + TAU), -u(t))                           # the direction turns over
    assert abs(np.linalg.norm(u(t)) - 1) < 1e-12
    assert abs(np.dot(u(t), np.array([-math.sin(t), math.cos(t), 0.0]))) < 1e-12   # normal to the circle
    assert np.allclose(band(t + TAU, W), band(t, -W))               # so the boundary is one closed curve
NF = 16
FIB = [TAU * j / NF for j in range(NF)]
NL = 8
ANG = [math.pi * j / NL for j in range(NL)]                         # the line L(z_j) in the plane
for j in range(NL):
    t = TAU * j / NL
    d = np.array([math.cos(t / 2), math.sin(t / 2)])
    assert np.allclose(d, [math.cos(ANG[j]), math.sin(ANG[j])])
assert np.allclose([math.cos(TAU / 2), math.sin(TAU / 2)], [-1, 0])  # after one turn the line is the same line

ALT = ("Two panels. On the left, a Moebius band in space, drawn by its middle circle, its edge and sixteen short segments, one fibre "
       "through each of sixteen points of the circle. The segments tilt more and more as the point goes round, and after one turn the "
       "segment is upside down. On the right, a circle with eight points numbered 0 to 7, and eight lines through the centre, numbered "
       "to match. The line of point j makes the angle j times 22.5 degrees with the horizontal line.")


def curve3(ax, pts, color, width, back_dash=True):
    """A curve in space, drawn dashed where it lies behind the plane of the picture through 0."""
    dep = CAM.depth(pts)
    front = dep >= 0
    for i in range(len(pts) - 1):
        ax.segment3(pts[i], pts[i + 1], color=color, width=width,
                    dash="solid" if (front[i] and front[i + 1]) or not back_dash else "dashed")


@figure("g11-clsp-mobius", size=(FULL, 2.3), panels=2, ratios=(1.35, 1.0), view=(-62, 24), alt=ALT)
def mobius(a, b):
    a.camera = CAM
    ts = np.linspace(0, TAU, 121)
    curve3(a, np.array([z(t) for t in ts]), "series1", 1.3)
    edge = np.array([band(t, W) for t in np.linspace(0, 2 * TAU, 241)])
    a.path(edge, color="series2", width=1.0)
    for t in FIB:
        a.segment3(band(t, -W), band(t, W), color="muted", width=0.8)
    a.point(z(0), color="series1")
    a.label(band(0, W), "L(z)", pos="right", gap=4)
    a.label(z(0), "z", pos="below right", color="series1", gap=4)
    # at the back of the circle, in the gap between two fibres, nearer the circle than the edge (a search of the
    # projected picture gave about 4 pt to the nearest line)
    a.label(z(math.radians(130)), "S^1", pos=60, color="series1", gap=5)
    b.circle((0, 0), 1.0, color="series1", width=1.1)
    for j in range(NL):
        c, s = math.cos(ANG[j]), math.sin(ANG[j])
        b.segment((-0.72 * c, -0.72 * s), (0.72 * c, 0.72 * s), color="series2", width=0.8)
        b.label((0.80 * c, 0.80 * s), str(j), pos="center", color="series2", size="footnotesize")
        t = TAU * j / NL
        b.point((math.cos(t), math.sin(t)), color="series1")
        b.label((math.cos(t), math.sin(t)), f"z_{j}", pos=math.degrees(t), color="series1", gap=4)
