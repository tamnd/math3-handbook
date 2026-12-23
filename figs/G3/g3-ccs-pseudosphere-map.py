"""G3, Chapter 12, fig:ccs-pseudosphere-map.

Left: the strip 0 <= u <= 2 pi, 1 <= v <= 5 of the half-plane, with the lines u = k pi / 4 and v = 1, ..., 5, and the
geodesic triangle with the vertices A = (1.7, 1.4), B = (4.6, 1.6), C = (3.0, 4.0). Right: the images under
Phi(u, v) = (cos u / v, sin u / v, psi(log v)) of ex:ccs-pseudosphere-map, with
psi(s) = arcosh(e^s) - sqrt(1 - e^(-2s)). The faces of the surface whose centres lie in the triangle are shaded.

The method: the program finds each side as an arc of a half-circle, and checks at each vertex that the angle between
the images of the sides on the pseudosphere equals the angle in the half-plane. It checks that the area of the image,
the sum of the areas of small triangles of a fine mesh of the triangle, is pi minus the angle sum.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

VMAX = 5.0


def psi(s):
    return math.acosh(max(1.0, math.exp(s))) - math.sqrt(max(0.0, 1 - math.exp(-2 * s)))


def phi(u, v):
    return np.array([math.cos(u) / v, math.sin(u) / v, psi(math.log(v))])


def side(p, q, n=400):
    p, q = np.asarray(p, float), np.asarray(q, float)
    c = (q @ q - p @ p) / (2 * (q[0] - p[0]))
    r = math.hypot(p[0] - c, p[1])
    t0, t1 = math.atan2(p[1], p[0] - c), math.atan2(q[1], q[0] - c)
    return [np.array([c + r * math.cos(t), r * math.sin(t)]) for t in np.linspace(t0, t1, n)]


A, B, C = (1.7, 1.4), (4.6, 1.6), (3.0, 4.0)
SIDES = [side(A, B), side(B, C), side(C, A)]
BOUND = np.array([p for s in SIDES for p in s[:-1]])


def unit(w):
    return w / np.linalg.norm(w)


def angles(n):
    out2, out3 = [], []
    for p, q1, q2 in ((A, B, C), (B, C, A), (C, A, B)):
        s1, s2 = side(p, q1, n), side(p, q2, n)
        d1, d2 = unit(s1[1] - s1[0]), unit(s2[1] - s2[0])
        e1, e2 = unit(phi(*s1[1]) - phi(*s1[0])), unit(phi(*s2[1]) - phi(*s2[0]))
        out2.append(math.acos(d1 @ d2))
        out3.append(math.acos(e1 @ e2))
    return out2, out3


ANG2, ANG3 = angles(100001)
assert max(abs(x - y) for x, y in zip(ANG2, ANG3)) < 1e-3


def inside(u, v):
    """True when (u, v) lies in the triangle: on the same side of each arc as the third vertex."""
    for (p, q, o) in ((A, B, C), (B, C, A), (C, A, B)):
        p, q, o = (np.asarray(t, float) for t in (p, q, o))
        c = (q @ q - p @ p) / (2 * (q[0] - p[0]))
        r2 = (p[0] - c) ** 2 + p[1] ** 2
        if ((u - c) ** 2 + v ** 2 < r2) != ((o[0] - c) ** 2 + o[1] ** 2 < r2):
            return False
    return True


def image_area(n):
    us, vs = np.linspace(1.6, 4.7, n + 1), np.linspace(1.3, 4.1, n + 1)
    tot = 0.0
    for i in range(n):
        for j in range(n):
            um, vm = (us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2
            if inside(um, vm):
                a, b, c, d = phi(us[i], vs[j]), phi(us[i + 1], vs[j]), phi(us[i + 1], vs[j + 1]), phi(us[i], vs[j + 1])
                tot += (np.linalg.norm(np.cross(b - a, d - a)) + np.linalg.norm(np.cross(b - c, d - c))) / 2
    return tot


assert abs(image_area(300) - (math.pi - sum(ANG2))) < 1e-2
ALT = ("Two panels. Left: a horizontal strip of the half-plane between the lines v = 1 and v = 5, ruled by vertical "
       "and horizontal lines, with a shaded triangle whose three sides are arcs of half-circles. Right: a pseudosphere, "
       "a horn that narrows upward, ruled by its meridians and parallels, with the image of the shaded triangle on its "
       "front.")
NU, NV = 56, 28


@figure("g3-ccs-pseudosphere-map", size=(FULL, 2.4), panels=2, share=False, ratios=(1.5, 1), view=(180, 14), alt=ALT)
def pseudosphere_map(a, b):
    for k in range(9):
        a.path([(k * math.pi / 4, 1), (k * math.pi / 4, VMAX)], color="muted", width=0.4)
    for v in range(1, 6):
        a.path([(0, v), (2 * math.pi, v)], color="muted", width=0.4)
    a.region(BOUND, color="accent", k=0.7)
    for s in SIDES:
        a.path(s, color="accent", width=0.9)
    for p, lab, pos in ((A, "A", "below"), (B, "B", "below"), (C, "C", "above")):
        a.point(p, r=1.3)
        a.label(p, lab, pos=pos, size="footnotesize")
    a.label((0, 1), "1", pos="left", size="footnotesize")
    a.label((0, VMAX), "5", pos="left", size="footnotesize")
    a.label((2 * math.pi, 1), r"2\pi", pos="below", size="footnotesize")
    s = Scene(b)
    us, vs = np.linspace(0, 2 * math.pi, NU + 1), np.linspace(1, VMAX, NV + 1)
    P = grid(phi, 0, 2 * math.pi, 1, VMAX, NU, NV)

    def tri(i, j):
        return inside((us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2)

    s.surface(P, color="muted", edge="muted", width=0.03, k=(0.55, 0.95), skip=tri)
    s.surface(P, color="accent", edge="accent", width=0.03, k=(0.45, 0.75), skip=lambda i, j: not tri(i, j))
    for k in range(8):
        s.curve([phi(k * math.pi / 4, v) for v in np.linspace(1, VMAX, 40)], color="muted", width=0.4, bias=0.05)
    for v in range(1, 6):
        s.curve([phi(u, v) for u in np.linspace(0, 2 * math.pi, 65)], color="muted", width=0.4, bias=0.05)
    for sd in SIDES:
        s.curve([phi(*p) for p in sd[::8]] + [phi(*sd[-1])], color="accent", width=0.9, bias=0.1)
    s.draw()
