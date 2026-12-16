"""G2, Chapter 10, fig:hyb-types. The orbits of the three types of isometries.

Each panel draws the plane by central projection, x -> (x1/x3, x2/x3), into the open unit disc. Left: the orbits
of the rotations R_t about e3, circles about the centre. Middle: the orbits of the parabolic maps P_s, which fix the
ideal point (-1, 0, 1). Right: the orbits of the translations B_t along the line x2 = 0. The program computes each
orbit by applying the matrices to a starting point, and checks that each matrix keeps the Lorentz form.
"""

import numpy as np

from mhb.figlib import figure

J = np.diag([1.0, 1.0, -1.0])


def rot(t):
    return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])


def par(s):
    h = s * s / 2
    return np.array([[1 - h, -s, -h], [s, 1, s], [h, s, 1 + h]])


def boost(t):
    return np.array([[np.cosh(t), 0, np.sinh(t)], [0, 1, 0], [np.sinh(t), 0, np.cosh(t)]])


for m in (rot(0.7), par(0.7), boost(0.7)):
    assert np.allclose(m.T @ J @ m, J, atol=1e-12)
assert np.allclose(par(0.7) @ np.array([-1, 0, 1]), [-1, 0, 1])


def lift(u, v):
    return np.array([u, v, np.sqrt(1 + u * u + v * v)])


def klein(x):
    return (x[0] / x[2], x[1] / x[2])


def orbit(fam, x0, ts):
    return [klein(fam(t) @ x0) for t in ts]


ALT = ("Three discs side by side. In the left disc, circles around the centre: the paths of points under "
       "rotations. In the middle disc, ovals of several sizes all touch the boundary at its leftmost point: "
       "the paths under parabolic maps. In the right disc, a horizontal diameter and curves above and below it "
       "that all end at the leftmost and rightmost boundary points: the paths under translations.")


@figure("g2-hyb-types", size=(5.3, 1.9), panels=3, alt=ALT)
def types(a, b, c):
    for k in (a, b, c):
        k.circle((0, 0), 1.0, color="ink", width=0.8)
    for r in (0.5, 1.0, 1.6, 2.4):
        a.curve(orbit(rot, lift(np.sinh(r), 0), np.linspace(0, 2 * np.pi, 145)), color="accent", width=0.9)
    a.point((0, 0))
    for r in (-0.6, 0.0, 0.8, 1.6):
        x0 = lift(np.sinh(r), 0)
        b.curve(orbit(par, x0, np.concatenate([-np.geomspace(60, 0.01, 120), [0], np.geomspace(0.01, 60, 120)])),
                color="accent", width=0.9)
    b.point((-1, 0), hollow=True)
    for y in (-1.5, -0.7, 0.0, 0.7, 1.5):
        x0 = lift(0, np.sinh(y))
        c.curve(orbit(boost, x0, np.linspace(-9, 9, 181)), color="ink" if y == 0 else "accent", width=0.9)
    c.point((-1, 0), hollow=True)
    c.point((1, 0), hollow=True)
    a.label((0, -1.0), "elliptic", pos="below", math=False)
    b.label((0, -1.0), "parabolic", pos="below", math=False)
    c.label((0, -1.0), "hyperbolic", pos="below", math=False)
