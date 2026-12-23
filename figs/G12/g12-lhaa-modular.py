"""G12, Chapter 5, fig:lhaa-modular.

The box Q: 1 <= a <= 2, 0 <= b <= 1 in the group of the maps x -> a x + b, its left translate gQ and its right translate
Qg for g = (2, 1), with b to the right and a upward.

The program multiplies random elements of Q by g, checks the two regions, and finds the left measures 1/2, 1/2, 1/4 of
the three regions as integrals of (width in b) da/a^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def product(g, h):
    return g[0] * h[0], g[0] * h[1] + g[1]


def measure(a0, a1, width):
    n = 4000
    d = (a1 - a0) / n
    a = a0 + (np.arange(n) + 0.5) * d
    return float(np.sum(width(a) / a ** 2) * d)


G = (2.0, 1.0)
rng = np.random.default_rng(5)
for a, b in zip(rng.uniform(1, 2, 200), rng.uniform(0, 1, 200)):
    x, y = product(G, (a, b))
    assert 2 <= x <= 4 and 1 <= y <= 3
    x, y = product((a, b), G)
    assert 2 <= x <= 4 and x / 2 <= y <= x / 2 + 1 and math.isclose(y - x / 2, b, abs_tol=1e-12)
Q = [(1, 0), (1, 1), (2, 1), (2, 0)]
LEFT = [product(G, q) for q in Q]
RIGHT = [product(q, G) for q in Q]
assert np.allclose(RIGHT, [(2, 1), (2, 2), (4, 3), (4, 2)]) and np.allclose(LEFT, [(2, 1), (2, 3), (4, 3), (4, 1)])
assert math.isclose(measure(1, 2, lambda a: np.ones_like(a)), 0.5, abs_tol=1e-6)
assert math.isclose(measure(2, 4, lambda a: 2 * np.ones_like(a)), 0.5, abs_tol=1e-6)
assert math.isclose(measure(2, 4, lambda a: np.ones_like(a)), 0.25, abs_tol=1e-6)
ALT = ("Two half-planes. In the first one a unit square and a square of side 2 above it and to the right. In the second one "
       "the same unit square and a parallelogram of width 1 and height 2, which leans to the right.")


def flip(pts):
    return [(b, a) for a, b in pts]


@figure("g12-lhaa-modular", size=(0.9 * FULL, 2.75), panels=2, alt=ALT)
def picture(l, r):
    for c, pts, name, m, at in ((l, LEFT, "gQ", r"\tfrac12", (2, 3)), (r, RIGHT, "Qg", r"\tfrac14", (2, 3))):
        c.polygon(flip(Q), fill=tint("ink", 0.88), color="ink", width=1.0)
        c.polygon(flip(pts), fill=tint("accent", 0.8), color="accent", width=1.2)
        c.axes(-0.4, 3.2, 0, 4, xlabel="b", ylabel="a", xticks=[1, 2, 3], yticks=[1, 2, 4], over=0.35, zero="0")
        c.label((0.5, 1.5), r"\tfrac12", pos="center", box=(0.25, 0.5))
        c.label((1.0, 1.25), "Q", pos="right", gap=4)
        c.label(at, m, pos="center", box=(0.25, 0.5), color="accent")
        c.label((3.0, 3.75) if c is l else (3.0, 3.75), name, pos="right", gap=4, color="accent")
    l.caption, r.caption = "left translate", "right translate"
