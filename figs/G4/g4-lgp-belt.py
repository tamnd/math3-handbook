"""G4, Chapter 12, fig:lgp-belt.

The belt trick. A belt of height 3 and half-width 0.35 runs up the z-axis, and its cross-section at the height 3t,
for t in [0, 1], is the segment of the direction M(t) e_1 through (0, 0, 3t), for a path M of rotations. The two
sides of the belt are drawn in two colours, so that a twist shows. (a) Two belts, with M(t) = R(e_3, 2 pi t) and
M(t) = R(e_3, 4 pi t). (b) Three stages u = 1/3, 2/3 and 1 of the homotopy of prop:lgp-loop part 2 applied to the
4 pi belt: M(t) = R(sigma^{-1}(G(t, u))), where sigma(a + bi + cj + dk) = (a, c, d)/(1 - b) is the stereographic
chart from i, G(t, u) = (1 - u) sigma(q(4 pi t)) + u sigma(1) is the straight-line homotopy in R^3, and
q(s) = cos(s/2) + sin(s/2) k. At u = 1 the belt is flat.

The program checks that sigma(q(s)) = (cos(s/2), 0, sin(s/2)), that sigma^{-1} inverts sigma, that R(q(s)) is the
rotation R(e_3, s), so that the stage u = 0 is the 4 pi belt, that each stage begins and ends at I, and that the
stage u = 1 is I at each height.
"""

import math

import numpy as np

from g4kit import Scene, rotation
from mhb.figlib import FULL, Camera, figure


def qmul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return np.array([a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g,
                     a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e])


def rot_of(q):
    qc = q * np.array([1, -1, -1, -1])
    cols = []
    for j in range(3):
        e = np.zeros(4)
        e[j + 1] = 1
        cols.append(qmul(qmul(q, e), qc)[1:])
    return np.array(cols).T


def sigma(q):
    return np.array([q[0], q[2], q[3]]) / (1 - q[1])


def sigma_inv(x):
    s = x @ x
    return np.array([2 * x[0], s - 1, 2 * x[1], 2 * x[2]]) / (s + 1)


def lift(s):
    return np.array([math.cos(s / 2), 0.0, 0.0, math.sin(s / 2)])


def stage(t, u):
    """The rotation at the height t of the stage u of the homotopy."""
    G = (1 - u) * sigma(lift(4 * math.pi * t)) + u * sigma(lift(0.0))
    return rot_of(sigma_inv(G))


for s in (0.3, 2.0, 5.0, 11.0):
    assert np.allclose(sigma(lift(s)), (math.cos(s / 2), 0.0, math.sin(s / 2)))
    assert np.allclose(sigma_inv(sigma(lift(s))), lift(s))
    assert np.allclose(rot_of(lift(s)), rotation((0, 0, 1), s), atol=1e-12)
for u in (0.0, 1 / 3, 2 / 3, 1.0):
    assert np.allclose(stage(0.0, u), np.eye(3)) and np.allclose(stage(1.0, u), np.eye(3), atol=1e-12)
for t in np.linspace(0, 1, 9):
    assert np.allclose(stage(t, 0.0), rotation((0, 0, 1), 4 * math.pi * t), atol=1e-12)
    assert np.allclose(stage(t, 1.0), np.eye(3))
H, W, NT = 3.0, 0.35, 72
ALT = ("Two panels of vertical ribbons, each ribbon fixed at the bottom and at the top, with its two faces in two "
       "colours. On the left, one ribbon twisted once and one twisted twice about its own line. On the right, "
       "three ribbons: the twice-twisted ribbon swings out and loosens in stages until the last ribbon is flat.")


def belt(s, M, x0):
    """The belt with the cross-sections M(t) e_1, centred on the line x = x0, y = 0."""
    ts = np.linspace(0, 1, NT + 1)
    P = np.array([[np.array([x0, 0.0, H * t]) + w * M(t)[:, 0] for w in (-W, W)] for t in ts])
    eye = s.cam.eye

    def side(i, j):
        n = np.cross(P[i + 1, j] - P[i, j], P[i, j + 1] - P[i, j])
        return "series1" if n @ eye > 0 else "series2"

    s.surface(P, edge=None, width=0.0, k=(0.25, 0.6), colors=side)
    for z in (0.0, H):
        s.curve([(x0 - 1.4 * W, 0.0, z), (x0 + 1.4 * W, 0.0, z)], color="ink", width=1.2, bias=0.5)


CAM = Camera(-75, 12)


@figure("g4-lgp-belt", size=(FULL, 2.4), panels=2, ratios=(2, 3), share=True, alt=ALT)
def belts(a, b):
    a.camera = CAM
    s = Scene(a)
    belt(s, lambda t: rotation((0, 0, 1), 2 * math.pi * t), -0.6)
    belt(s, lambda t: rotation((0, 0, 1), 4 * math.pi * t), 0.6)
    s.draw()
    a.label((-0.6, 0.0, H), r"2\pi", pos="above", size="footnotesize")
    a.label((0.6, 0.0, H), r"4\pi", pos="above", size="footnotesize")
    b.camera = CAM
    s = Scene(b)
    for k, u in enumerate((1 / 3, 2 / 3, 1.0)):
        belt(s, lambda t, u=u: stage(t, u), 1.2 * (k - 1))
    s.draw()
    for k, name in enumerate(("u = 1/3", "u = 2/3", "u = 1")):
        b.label((1.2 * (k - 1), 0.0, H), name, pos="above", size="footnotesize")
