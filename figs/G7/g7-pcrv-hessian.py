"""G7, Chapter 6, fig:pcrv-hessian. A cubic x^3 + y^3 + z^3 + 3 m xyz with m = 0.7, its Hessian and the three real flexes.

The affine part is x - z = 1 with the coordinates u = x - 2y + z and v = x + y + z. In it the real flexes [0 : 1 : -1],
[1 : 0 : -1] and [1 : -1 : 0] are the points (-3, 0), (0, 0) and (3, 0). The change of x and z gives a symmetry
(u, v) -> (-u, -v), so on each line through (0, 0) the equation is r (A r^2 + B) = 0.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

M = 0.7
STRETCH = 1.6  # the vertical scale of the picture


def form(a, b, x, y, z):
    return a * (x**3 + y**3 + z**3) + b * x * y * z


def space(u, v):
    y = (v - u) / 3
    return (v - y + 1) / 2, y, (v - y - 1) / 2


def hessian(x, y, z):
    m = 3 * M
    return np.linalg.det([[6 * x, m * z, m * y], [m * z, 6 * y, m * x], [m * y, m * x, 6 * z]])


CUBIC = (1, 3 * M)
HESSE = (-54 * M**2, 54 * (4 + M**3))
rng = np.random.default_rng(6)
for p in rng.normal(size=(20, 3)):
    assert np.isclose(hessian(*p), form(*HESSE, *p))
for u, flex in ((-3, (0, 1, -1)), (0, (1, 0, -1)), (3, (1, -1, 0))):
    assert np.allclose(np.cross(space(u, 0), flex), 0)
    assert abs(form(*CUBIC, *flex)) < 1e-12 and abs(form(*HESSE, *flex)) < 1e-12

R = (6.2, 3.0)


def pieces(coef):
    """The parts of the curve in the window, as lists of points (u, v)."""
    out = []
    th = np.linspace(-0.5, 0.5, 1601) * np.pi
    d = np.array([np.cos(th), np.sin(th)])
    one, two = (form(*coef, *space(*(k * d))) for k in (1, 2))      # A + B and 8A + 2B
    A, B = (two - 2 * one) / 6, (8 * one - two) / 6
    r2 = -B / A
    ok = (r2 > 0) & (r2 * d[0]**2 < (1.1 * R[0])**2) & (r2 * d[1]**2 * STRETCH**2 < (1.1 * R[1])**2)
    for run in np.split(np.arange(len(th)), np.flatnonzero(np.diff(ok.astype(int))) + 1):
        if ok[run[0]] and len(run) > 2:
            pts = (np.sqrt(r2[run]) * d[:, run]).T
            out += [pts, -pts]
    for pts in out:
        x, y, z = space(*pts.T)
        assert np.allclose(form(*coef, x, y, z), 0, atol=1e-6)
    return out


def thin(pts, step=0.07):
    keep = [0]
    for i in range(1, len(pts)):
        if np.hypot(*(pts[i] - pts[keep[-1]])) > step or i == len(pts) - 1:
            keep.append(i)
    return pts[keep] * [1, STRETCH]


ALT = ("A smooth cubic curve and, dashed, its Hessian curve. The two curves cross in three marked points, and a thin line "
       "goes through the three points.")


@figure("g7-pcrv-hessian", size=(FULL * 0.68, 1.8), alt=ALT)
def hesse(c):
    c.view(-R[0], R[0], -R[1], R[1])
    c.line((0, 0), (1, 0), color="muted", width=0.6)
    for pts in pieces(HESSE):
        c.path(thin(pts), color="ink", width=0.9, dash="dashed")
    for pts in pieces(CUBIC):
        c.path(thin(pts), color="accent", width=style.CURVE)
    for u in (-3, 0, 3):
        c.point((u, 0), color="ink")
