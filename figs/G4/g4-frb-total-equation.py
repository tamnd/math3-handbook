"""G4, Chapter 11, fig:frb-total-equation.

The solution u = exp(xy) of u_x = yu, u_y = xu through (0, 0, 1). (a) The surface over |x|, |y| <= 1, with small
squares of the planes du = yu dx + xu dy at five points of it. (b) The two paths of the method of the text from
(0, 0, 1) to the point over (1, 0.5): along x and then y, and along y and then x, over the faint surface.

The program checks that each square is spanned by (1, 0, yu) and (0, 1, xu), the tangent vectors of the surface,
and integrates the two paths by the classical Runge-Kutta method with 200 steps on each leg. Both end within
1e-10 of exp(0.5).
"""

import math

import numpy as np

from g4kit import Scene, patch
from mhb.figlib import FULL, figure


def u(x, y):
    return math.exp(x * y)


def rk4(f, t0, t1, y0, n=200):
    """The value at t1 of the solution of y' = f(t, y) with y(t0) = y0, and the points of the path."""
    h = (t1 - t0) / n
    t, y = t0, y0
    out = [(t, y)]
    for _ in range(n):
        k1 = f(t, y)
        k2 = f(t + h / 2, y + h / 2 * k1)
        k3 = f(t + h / 2, y + h / 2 * k2)
        k4 = f(t + h, y + h * k3)
        y += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        out.append((t, y))
    return y, out


A, B = 1.0, 0.5
# Along x then y: u_x = yu with y = 0, then u_y = xu with x = A.
u1, leg1 = rk4(lambda x, w: 0.0 * w, 0.0, A, 1.0)
u2, leg2 = rk4(lambda y, w: A * w, 0.0, B, u1)
PATH_XY = [(x, 0.0, w) for x, w in leg1] + [(A, y, w) for y, w in leg2]
# Along y then x.
v1, leg3 = rk4(lambda y, w: 0.0 * w, 0.0, B, 1.0)
v2, leg4 = rk4(lambda x, w: B * w, 0.0, A, v1)
PATH_YX = [(0.0, y, w) for y, w in leg3] + [(x, B, w) for x, w in leg4]
assert abs(u2 - math.exp(0.5)) < 1e-10 and abs(v2 - math.exp(0.5)) < 1e-10
H = 1e-6
SQ_PTS = [(-0.6, -0.6), (0.6, -0.6), (0.0, 0.0), (-0.6, 0.6), (0.6, 0.6)]
SQUARES = []
for x, y in SQ_PTS:
    w = u(x, y)
    e1, e2 = np.array([1.0, 0.0, y * w]), np.array([0.0, 1.0, x * w])
    assert abs((u(x + H, y) - u(x - H, y)) / (2 * H) - e1[2]) < 1e-6
    assert abs((u(x, y + H) - u(x, y - H)) / (2 * H) - e2[2]) < 1e-6
    SQUARES.append((np.array([x, y, w]), e1 / np.linalg.norm(e1), e2 / np.linalg.norm(e2)))
XS = np.linspace(-1, 1, 11)
SURF = np.array([[[x, y, u(x, y)] for y in XS] for x in XS])
ALT = ("Two panels in space. On the left, a saddle-shaped surface over a square with five small tiles lying flat "
       "on it. On the right, the same surface drawn faintly, with two paths from a common start point to a "
       "common end point: one goes along the x direction first and then the y direction, the other the other "
       "way round.")


def axes(s, o=(-1.35, -1.35, 0.0), L=0.55):
    o = np.asarray(o, float)
    for k, name in enumerate("xyu"):
        e = np.zeros(3)
        e[k] = L
        s.arrow(o, o + e, color="muted", width=0.5)
        s.ax.label(o + 1.25 * e, name, pos="center", color="muted", size="footnotesize")


@figure("g4-frb-total-equation", size=(FULL, 2.6), panels=2, view=(-15, 24), share=False, alt=ALT)
def total_equation(a, b):
    s = Scene(a)
    axes(s)
    s.surface(SURF, color="series1", edge="series1", width=0.08, k=(0.6, 0.88))
    for p, e1, e2 in SQUARES:
        nn = np.cross(e1, e2)
        s.surface(patch(p + 0.04 * nn / np.linalg.norm(nn), e1, e2, 0.16, n=1), color="series2", edge="series2", width=0.5,
                  k=(0.35, 0.5))
    s.draw()
    s = Scene(b)
    axes(s)
    s.surface(SURF, color="muted", edge="muted", width=0.05, k=(0.85, 0.94), opacity=0.7)
    s.draw()
    b.path(PATH_XY, color="series2", width=1.1)
    b.path(PATH_YX, color="series3", width=1.1)
    b.point((0, 0, 1), r=1.4)
    b.label((0, 0, 1), "(0, 0, 1)", pos="above left", size="footnotesize")
    b.point((A, B, u2), r=1.4)
    b.label((A, B, u2), r"e^{0.5}", pos="above left", size="footnotesize", gap=3.0)
    b.label((0.5, 0.0, 1.0), "x", pos="below", color="series2", size="footnotesize", gap=4.0)
    b.label((0.0, 0.25, 1.0), "y", pos="above", color="series3", size="footnotesize")
