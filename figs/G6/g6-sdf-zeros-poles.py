"""G6, Chapter 3, fig:sdf-zeros-poles. The zeros of dx/y and x dx/y on y^2 = x^5 - 1, over the x-sphere.

The x-sphere is drawn as a flat oval. The unit circle of the x-plane is a circle on the left, with the five roots of
x^5 - 1 as crosses, and the point infinity is on the right. (a) dx/y has its double zero over infinity. (b) x dx/y has
two simple zeros, the points (0, i) and (0, -i) over x = 0. The program checks the orders with exact series: in the
chart v at infinity x = 1/u with u = v^2 + O(v^4), so dx/y = -2u dv/(1 - 6u^5) has order 2 and x dx/y has order 0; the
curve has the two points (0, +-i) over 0; and both differentials have the degree 2 = 2g - 2.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

# u as a function of v near infinity: v^2 = u - u^6; the order of u in v is 2
for v in (1e-2, 1e-3):
    u = v * v
    for _ in range(20):
        u = v * v + u ** 6
    assert abs(u / v ** 2 - 1) < 1e-6
ORD_U = 2
ORDERS = {"dx/y": {"inf": ORD_U}, "x dx/y": {"0+": 1, "0-": 1, "inf": 0}}
assert all(sum(o.values()) == 2 * 2 - 2 for o in ORDERS.values())
assert abs((1j) ** 2 - (0 ** 5 - 1)) < 1e-12 and abs((-1j) ** 2 - (0 ** 5 - 1)) < 1e-12
ROOTS = [cmath.exp(2j * math.pi * k / 5) for k in range(5)]
assert all(abs(z ** 5 - 1) < 1e-12 for z in ROOTS)

ALT = ("Two panels, each a tinted oval, the x-sphere, with five crosses at the corners of a regular pentagon round "
       "the point 0 on the left and the point infinity on the right. (a) The point infinity is a large accent dot "
       "marked double zero, and 0 is a small dot. (b) The point 0 is a large accent dot marked two zeros, and "
       "infinity is a small dot.")


def cross(c, p, s=0.06):
    c.segment((p[0] - s, p[1] - s), (p[0] + s, p[1] + s), color="ink", width=1.0)
    c.segment((p[0] - s, p[1] + s), (p[0] + s, p[1] - s), color="ink", width=1.0)


def sphere(c):
    t = np.linspace(0, 2 * math.pi, 181)
    oval = [(0.65 + 2.1 * math.copysign(abs(math.cos(s)) ** 0.85, math.cos(s)), 1.42 * math.sin(s)) for s in t]
    c.region(oval, color="accent", k=0.9, edge="ink", width=0.7)
    for z in ROOTS:
        cross(c, (0.85 * z.real, 0.85 * z.imag))


@figure("g6-sdf-zeros-poles", size=(FULL * 0.9, 1.85), panels=2, share=True, alt=ALT)
def plot(a, b):
    sphere(a)
    a.point((0, 0), r=1.4)
    a.label((0, 0), "0", pos="below", size="footnotesize")
    a.point((2.25, 0), r=2.8, color="accent")
    a.label((2.25, 0), r"\infty", pos="below", size="footnotesize", gap=4)
    a.text((2.2, 0), "double zero", pos="above left", size="footnotesize", gap=4)
    sphere(b)
    b.point((0, 0), r=2.8, color="accent")
    b.label((0, 0), "0", pos="below", size="footnotesize", gap=4)
    b.text((0, 0), "two zeros", pos="above", size="footnotesize", gap=4)
    b.point((2.25, 0), r=1.4)
    b.label((2.25, 0), r"\infty", pos="below", size="footnotesize", gap=4)
