"""G3, Chapter 12, fig:ccs-chebyshev.

Left: the pseudosphere Phi(u, v) = (cos u / v, sin u / v, psi(log v)) of ex:ccs-pseudosphere-map for 1 <= v <= 5, with
the asymptotic curves u = c + arcosh v and u = c - arcosh v for c = k pi / 4. Right: the same curves in the strip
0 <= u <= 2 pi, 1 <= v <= 5 of the half-plane. The quadrilateral between the curves with c = pi / 2, 3 pi / 4 of the
first family and c = 3 pi / 2, 7 pi / 4 of the second family is shaded in both pictures.

The curves on the pseudosphere are drawn where the outer normal points to the eye. The method: the program checks that the curves are asymptotic, II(t, t) = 0 for their tangents t, from central
differences of Phi, and that the opposite sides of the shaded quadrilateral have the same length on the pseudosphere,
the length (pi / 4) / 2 found from the arc length arcosh v along each curve.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

VMAX = 5.0
Q = math.pi / 4
P1, P2, M1, M2 = 2 * Q, 3 * Q, 6 * Q, 7 * Q


def psi(s):
    return math.acosh(max(1.0, math.exp(s))) - math.sqrt(max(0.0, 1 - math.exp(-2 * s)))


def phi(u, v):
    return np.array([math.cos(u) / v, math.sin(u) / v, psi(math.log(v))])


def second_form(u, v, du, dv, h=1e-4):
    x = phi
    xu = (x(u + h, v) - x(u - h, v)) / (2 * h)
    xv = (x(u, v + h) - x(u, v - h)) / (2 * h)
    n = np.cross(xu, xv)
    n /= np.linalg.norm(n)
    xuu = (x(u + h, v) - 2 * x(u, v) + x(u - h, v)) / h ** 2
    xvv = (x(u, v + h) - 2 * x(u, v) + x(u, v - h)) / h ** 2
    xuv = (x(u + h, v + h) - x(u + h, v - h) - x(u - h, v + h) + x(u - h, v - h)) / (4 * h * h)
    return n @ xuu * du * du + 2 * n @ xuv * du * dv + n @ xvv * dv * dv


for v in np.linspace(1.3, 4.5, 6):
    for sg in (1, -1):
        du, dv = sg / math.sqrt(v * v - 1), 1.0
        t = math.hypot(du, dv)
        assert abs(second_form(1.0, v, du / t, dv / t)) < 1e-4


def corner(c, d):
    """The meeting point of u = c + arcosh v and u = d - arcosh v."""
    a = (d - c) / 2
    return (c + a, math.cosh(a))


def length3(c, sg, a0, a1, n=4000):
    pts = [phi(c + sg * a, math.cosh(a)) for a in np.linspace(a0, a1, n)]
    return float(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum())


for c, sg, d0, d1 in ((P1, 1, M1, M2), (P2, 1, M1, M2), (M1, -1, P1, P2), (M2, -1, P1, P2)):
    a0, a1 = sorted((abs(d0 - c) / 2, abs(d1 - c) / 2))
    assert abs(length3(c, sg, a0, a1) - Q / 2) < 1e-5


def front(u, v, eye):
    """True when the outer normal of the pseudosphere at Phi(u, v) points toward the eye: the curves are drawn only
    there, on top of the faces."""
    w = math.sqrt(1 - 1 / v ** 2)
    n = np.array([w * math.cos(u), w * math.sin(u), 1 / v])
    return n @ eye > 0


def in_quad(u, v):
    a = math.acosh(v)
    return P1 < u - a < P2 and M1 < u + a < M2


CS = [k * Q for k in range(-12, 21)]
ALT = ("Two panels. Left: a pseudosphere, a horn that narrows upward, covered by two families of curves that wind up "
       "it to the left and to the right and cross in small four-sided cells; one cell is shaded. Right: a strip of "
       "the half-plane above the line v = 1 with the same two families of curves, which touch the line v = 1 and "
       "from there bend upward, one family to the left and the other to the right; the same cell is shaded.")
NU, NV = 80, 40


@figure("g3-ccs-chebyshev", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.5), view=(-170, 14), alt=ALT)
def chebyshev(a, b):
    s = Scene(a)
    us, vs = np.linspace(0, 2 * math.pi, NU + 1), np.linspace(1, VMAX, NV + 1)

    eye = s.cam.eye

    def quad(i, j):
        return in_quad((us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2)

    def back(i, j):
        return not front((us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2, eye)

    P = grid(phi, 0, 2 * math.pi, 1, VMAX, NU, NV)
    s.surface(P, color="muted", edge="muted", width=0.02, k=(0.6, 0.95), skip=lambda i, j: quad(i, j) or back(i, j))
    s.surface(P, color="accent", edge="accent", width=0.02, k=(0.4, 0.7), skip=lambda i, j: not quad(i, j))
    A = np.linspace(0, math.acosh(VMAX), 60)
    for c in CS[12:20]:
        for sg, col in ((1, "accent"), (-1, "ink")):
            pts = [(c + sg * x, math.cosh(x)) for x in np.linspace(0, math.acosh(VMAX), 96)]
            for p0, p1 in zip(pts[:-1], pts[1:]):
                if front((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, eye):
                    s.curve([phi(*p0), phi(*p1)], color=col, width=0.6, bias=0.5)
    s.draw()
    b.view(0, 2 * math.pi, 1, VMAX)
    region = [corner(P1, M1), corner(P2, M1), corner(P2, M2), corner(P1, M2)]
    edges = []
    a0, a1, a2, a3 = ((M1 - P1) / 2, (M1 - P2) / 2, (M2 - P2) / 2, (M2 - P1) / 2)
    edges += [(P1 + x, math.cosh(x)) for x in np.linspace(a0, a3, 30)]
    edges += [(M2 - x, math.cosh(x)) for x in np.linspace(a3, a2, 30)]
    edges += [(P2 + x, math.cosh(x)) for x in np.linspace(a2, a1, 30)]
    edges += [(M1 - x, math.cosh(x)) for x in np.linspace(a1, a0, 30)]
    assert np.allclose(edges[0], region[0])
    b.region(edges, color="accent", k=0.6)
    for c in CS:
        for sg, col in ((1, "accent"), (-1, "ink")):
            b.path([(c + sg * x, math.cosh(x)) for x in A], color=col, width=0.6)
    b.path([(0, 1), (2 * math.pi, 1)], color="ink", width=0.6)
    for u in (0, 2 * math.pi):
        b.path([(u, 1), (u, VMAX)], color="muted", width=0.4, dash="dashed")
    b.path([(0, VMAX), (2 * math.pi, VMAX)], color="muted", width=0.4, dash="dashed")
    b.label((0, 1), "1", pos="left", size="footnotesize")
    b.label((0, VMAX), "5", pos="left", size="footnotesize")
    b.label((2 * math.pi, 1), r"2\pi", pos="below", size="footnotesize")
