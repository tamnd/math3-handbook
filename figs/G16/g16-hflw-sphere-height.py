"""G16, Chapter 3, fig:hflw-sphere-height. The flow of H = 2 pi h on the unit sphere for the time 1/8.

The sphere is seen from 25 degrees above the equator. The field of H is 2 pi e_3 x u, so the flow turns the sphere
counterclockwise, seen from the north pole, by the angle 2 pi t. The program asserts this by Runge-Kutta steps, and it
asserts omega(X, v) = dH(v) for the area form at the drawn points.
"""

import math

import numpy as np

from mhb.figlib import figure, style

EL = math.radians(25)
VIEW = np.array([math.cos(EL), 0.0, math.sin(EL)])
TH0 = -0.95
TH1 = TH0 + 2 * math.pi / 8
HEIGHTS = (-0.5, -0.25, 0.0, 0.25, 0.5, 0.75)


def space(th, h):
    r = np.sqrt(1 - np.asarray(h, float) ** 2)
    return np.array([r * np.cos(th), r * np.sin(th), h + 0 * r + 0 * np.asarray(th)])


def flat(p):
    return np.array([p[1], -math.sin(EL) * p[0] + math.cos(EL) * p[2]]).T


def X(u):
    return 2 * math.pi * np.cross([0, 0, 1], u)


for h in HEIGHTS:
    u = space(TH0, h)
    assert VIEW @ u > 0 and VIEW @ space(TH1, h) > 0
    for v in (np.cross(u, [1, 0, 0]), np.cross(u, [0, 1, 0]), np.cross(u, [0, 0, 1])):
        assert math.isclose(u @ np.cross(X(u), v), 2 * math.pi * v[2], abs_tol=1e-12)
    w, n = u, 200
    for _ in range(n):
        d = 1 / (8 * n)
        k1 = X(w)
        k2 = X(w + d * k1 / 2)
        k3 = X(w + d * k2 / 2)
        w = w + d * (k1 + 2 * k2 + 2 * k3 + X(w + d * k3)) / 6
    assert np.allclose(w, space(TH1, h), atol=1e-9)

ALT = ("A sphere with horizontal circles. Six blue dots lie on one meridian on the left side. From each of them an "
       "arrow runs to the right along its circle to an orange dot on a second meridian. The north pole is marked with "
       "a black dot and labeled N.")


def runs(p):
    keep = VIEW @ p > 0
    out, run = [], []
    for k, q in zip(keep, flat(p)):
        if k:
            run.append(q)
        elif run:
            out.append(run)
            run = []
    return [r for r in out + [run] if len(r) > 1]


@figure("g16-hflw-sphere-height", size=(3.0, 2.5), alt=ALT)
def height(c):
    T, H = np.linspace(-math.pi, math.pi, 361), np.linspace(-1, 1, 361)
    for h in HEIGHTS + (-0.75,):
        for run in runs(space(T, 0 * T + h)):
            c.path(run, color="muted", width=style.GRID)
    for th, col in ((TH0, "series1"), (TH1, "series2")):
        for run in runs(space(0 * H + th, H)):
            c.path(run, color=col, width=0.9)
    c.circle((0, 0), 1, color="ink", width=style.VECTOR)
    for h in HEIGHTS:
        s = np.linspace(TH0, TH1 - 0.05 / math.sqrt(1 - h * h), 40)
        c.path(flat(space(s, 0 * s + h)), color="ink", width=1.0, arrow="->")
        c.point(flat(space(TH0, h)), color="series1", r=2.0)
        c.point(flat(space(TH1, h)), color="series2", r=2.0)
    c.point(flat(np.array([0.0, 0.0, 1.0])), "N", pos="right", size="footnotesize")
