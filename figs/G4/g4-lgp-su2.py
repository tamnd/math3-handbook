"""G4, Chapter 12, fig:lgp-su2.

The double cover rho from S^3 to SO(3). (a) The great circle q(theta) = cos(theta/2) + sin(theta/2) k of S^3 in the
stereographic projection from -i, which sends a + bi + cj + dk to (a, c, d)/(1 + b). The circle has b = 0, so its
image is the unit circle in the plane of 1 and k, drawn on the faint unit sphere, the image of the points with
b = 0. Three pairs q, -q, for theta = 1, 2.3 and 4.2, are marked, each pair in one colour; both points of a pair
map to the same rotation R(e_3, theta). (b) The squaring map on a circle: the point of angle theta/2 on the inner
circle, the lift q, against the point of angle theta on the outer circle, the rotation rho(q), for theta = k pi/3,
k = 0, ..., 6, joined by thin spirals
(the radius from 0.55 to 1 while the angle runs from theta/2 to theta), which do not cross. As theta runs once around the outer circle, the inner point runs halfway, from
1 to -1.

The program checks, with the product of quaternions, that rho(q) for q = q(theta) is the rotation R(e_3, theta) of the
kit, that rho(-q) = rho(q), and that the image of q(theta) under the projection is (cos(theta/2), 0, sin(theta/2)).
"""

import math

import numpy as np

from g4kit import Scene, grid, rotation, sphere
from mhb.figlib import FULL, figure


def qmul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return np.array([a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g,
                     a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e])


def rot_of(q):
    """The matrix of v -> q v q* on the pure quaternions."""
    qc = q * np.array([1, -1, -1, -1])
    cols = []
    for j in range(3):
        e = np.zeros(4)
        e[j + 1] = 1
        cols.append(qmul(qmul(q, e), qc)[1:])
    return np.array(cols).T


def lift(t):
    return np.array([math.cos(t / 2), 0.0, 0.0, math.sin(t / 2)])


def stereo(q):
    """The projection from -i: (a, c, d)/(1 + b)."""
    return np.array([q[0], q[2], q[3]]) / (1 + q[1])


for t in (0.4, 1.0, 2.3, 4.2, 5.9):
    q = lift(t)
    assert np.allclose(rot_of(q), rotation((0, 0, 1), t), atol=1e-12)
    assert np.allclose(rot_of(-q), rot_of(q), atol=1e-12)
    assert np.allclose(stereo(q), (math.cos(t / 2), 0.0, math.sin(t / 2)))
THETAS = (1.0, 2.3, 4.2)
SPH = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 24, 12)
ALT = ("Two panels. On the left, a faint sphere with a circle drawn around it through its top and bottom, and three "
       "pairs of opposite points on the circle, each pair in its own colour. On the right, two circles with one "
       "centre: six points on the outer circle, evenly spaced all the way around, are joined by seven thin spiral "
       "arcs to seven points on the inner circle that cover only its upper half; the rightmost outer point is joined "
       "to two of them, 1 and -1.")


@figure("g4-lgp-su2", size=(FULL, 2.4), panels=2, view=(-30, 20), share=False, alt=ALT)
def su2(a, b):
    s = Scene(a)
    s.surface(SPH, color="muted", edge="light", width=0.1, k=(0.88, 0.97), opacity=0.55)
    s.curve([stereo(lift(t)) * 1.01 for t in np.linspace(0, 4 * math.pi, 145)], color="ink", width=0.8,
            bias=0.05)
    for t, col in zip(THETAS, ("series1", "series2", "series3")):
        s.dot(stereo(lift(t)) * 1.01, r=0.035, color=col, bias=0.2)
        s.dot(stereo(-lift(t)) * 1.01, r=0.035, color=col, bias=0.2)
    s.dot(stereo(lift(math.pi)) * 1.01, r=0.025, color="ink", bias=0.2)
    s.draw()
    a.label(stereo(lift(0.0)), "1", pos="right", size="footnotesize")
    a.label(stereo(lift(2 * math.pi)), "-1", pos="left", size="footnotesize")
    a.label(stereo(lift(math.pi)), "k", pos="above", size="footnotesize")
    a.label(stereo(lift(THETAS[0])), "q", pos="above right", color="series1", size="footnotesize")
    a.label(stereo(-lift(THETAS[0])), "-q", pos="below left", color="series1", size="footnotesize")
    b.circle((0, 0), 1.0, color="series2", width=0.8)
    b.circle((0, 0), 0.55, color="series1", width=0.8)
    for k in range(7):
        t = k * math.pi / 3
        outer = np.array([math.cos(t), math.sin(t)])
        inner = 0.55 * np.array([math.cos(t / 2), math.sin(t / 2)])
        spiral = [(0.55 + 0.45 * u) * np.array([math.cos(t / 2 * (1 + u)), math.sin(t / 2 * (1 + u))])
                  for u in np.linspace(0, 1, 40)]
        b.path(spiral, color="muted", width=0.4)
        b.point(outer, r=1.3, color="series2")
        b.point(inner, r=1.3, color="series1")
    b.label((0.55, 0), "1", pos="below left", color="series1", size="footnotesize")
    b.label((-0.55, 0), "-1", pos="below right", color="series1", size="footnotesize")
    b.label((math.cos(0.5), math.sin(0.5)), r"\rho(q)", pos="right", color="series2", size="footnotesize")
    b.label(0.55 * np.array([math.cos(0.25), math.sin(0.25)]), "q", pos="left", color="series1", size="footnotesize")
