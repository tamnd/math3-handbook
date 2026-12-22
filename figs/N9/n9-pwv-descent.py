"""N9, Chapter 6, fig:pwv-descent. The disc in the plane, the upper half of the sphere above it, and one patch.

The patch lies above a square with the center y. The program checks that its area, by a sum over small triangles, is
t/gamma times the area of the square up to three percent, where gamma = sqrt(t^2 - |y|^2) is the height.
"""

import math

from mhb.figlib import WIDE, figure

T = 1.0
Y, S = (0.56, -0.40), 0.11


def lift(p):
    return (p[0], p[1], math.sqrt(T * T - p[0] ** 2 - p[1] ** 2))


def cross(a, b, c):
    u = [b[i] - a[i] for i in range(3)]
    v = [c[i] - a[i] for i in range(3)]
    return math.sqrt((u[1] * v[2] - u[2] * v[1]) ** 2 + (u[2] * v[0] - u[0] * v[2]) ** 2
                     + (u[0] * v[1] - u[1] * v[0]) ** 2)


def corner(i, j, n):
    return (Y[0] - S + 2 * S * i / n, Y[1] - S + 2 * S * j / n)


N = 60
AREA = sum(cross(lift(corner(i, j, N)), lift(corner(i + 1, j, N)), lift(corner(i, j + 1, N))) / 2
           + cross(lift(corner(i + 1, j + 1, N)), lift(corner(i + 1, j, N)), lift(corner(i, j + 1, N))) / 2
           for i in range(N) for j in range(N))
GAMMA = math.sqrt(T * T - Y[0] ** 2 - Y[1] ** 2)
assert abs(AREA / (4 * S * S * T / GAMMA) - 1) < 0.03

ALT = ("A flat disc in the plane, seen from the side, with a transparent half sphere above it. A small square on "
       "the disc near its edge is shaded, and vertical dashed lines join its corners with a larger curved patch on "
       "the sphere. The center x of the disc and the height gamma are marked.")


@figure("n9-pwv-descent", size=(WIDE * 0.9, 2.3), view=(-62, 22), alt=ALT)
def draw(c):
    ring = [2 * math.pi * i / 120 for i in range(121)]
    c.path([(math.cos(a), math.sin(a), 0) for a in ring], color="muted", width=0.8, fill="muted!10")
    for z in (0.35, 0.65, 0.87):
        r = math.sqrt(1 - z * z)
        c.path([(r * math.cos(a), r * math.sin(a), z) for a in ring], color="series1", width=0.35)
    for k in range(6):
        b = math.pi * k / 6
        c.path([(math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a))
                for a in [math.pi * i / 60 for i in range(61)]], color="series1", width=0.35)
    base = [corner(0, 0, 1), corner(1, 0, 1), corner(1, 1, 1), corner(0, 1, 1)]
    c.path([(x, y, 0) for x, y in base], color="ink", width=0.6, closed=True, fill="accent!35")
    m = 10
    edge = [corner(i, 0, m) for i in range(m)] + [corner(m, i, m) for i in range(m)]
    edge += [corner(m - i, m, m) for i in range(m)] + [corner(0, m - i, m) for i in range(m)]
    c.path([lift(p) for p in edge], color="ink", width=0.7, closed=True, fill="accent!45")
    for p in base:
        c.path([(p[0], p[1], 0), lift(p)], color="ink", width=0.45, dash="dashed")
    c.point((0, 0, 0), color="ink")
    c.label((0, 0, 0), "x", pos="left", size="footnotesize", gap=3)
    c.label((base[1][0], base[1][1], GAMMA * 0.42), r"\gamma", pos="right", size="footnotesize", gap=3)
    c.label((base[0][0], base[0][1], 0), "dy", pos="below", size="footnotesize", gap=4)
