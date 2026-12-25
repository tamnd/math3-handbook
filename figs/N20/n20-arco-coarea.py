"""N20, Chapter 3, fig:arco-coarea. Level lines of (x^2 - 1)^2 + y^2 and the strips between two close levels.

On the line u = t we have x^2 = 1 + sqrt(t) cos s and y = sqrt(t) sin s. The program checks this, and it checks that the
integral of |Du| over each strip is about 1/10 times the length of the line, with the areas in the plane of (s, t).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

LEVELS, WIDTH = (0.25, 1.0, 4.0), 0.1


def u(x, y):
    return (x * x - 1) ** 2 + y * y


def quarter(t, n=81):
    """The part of the line u = t with x >= 0 and y >= 0, from the right end to the left end."""
    q = math.sqrt(t)
    end = math.pi if t < 1 else math.acos(-1 / q)
    s = end * np.sin(np.linspace(0, math.pi / 2, n))
    x = np.sqrt(np.maximum(1 + q * np.cos(s), 0))
    return np.stack([x, q * np.sin(s)], axis=1)


def length(t):
    p = quarter(t, 4001)
    return 4 * float(np.linalg.norm(np.diff(p, axis=0), axis=1).sum())


for t, value in zip(LEVELS, (4.878, 10.479, 13.355)):
    assert np.allclose(u(*quarter(t).T), t, atol=1e-9) and abs(length(t) - value) < 2e-3
x, y = np.meshgrid(np.linspace(-2, 2, 1601), np.linspace(-2.2, 2.2, 1761))
grad = np.hypot(4 * x * (x * x - 1), 2 * y)
for t in LEVELS:
    strip = (u(x, y) >= t) & (u(x, y) < t + WIDTH)
    mean = np.mean([length(t + WIDTH * (k + 0.5) / 20) for k in range(20)])
    assert math.isclose(float(grad[strip].sum()) * 0.0025 ** 2 / WIDTH, mean, rel_tol=0.01)
ALT = ("Two panels. (a) Three level lines. The level one quarter consists of two small ovals, one on each side of "
       "the origin. The level 1 is a figure eight through the origin. The level 4 is one large oval with dents at "
       "the top and the bottom. (b) Thin strips along the same lines. They are widest near the origin. The strips of "
       "the two small ovals are wide at the top and the bottom. The strip of the large oval is very thin.")


@figure("n20-arco-coarea", size=(FULL * 0.95, 2.9), panels=2, alt=ALT)
def draw(one, two):
    for t in LEVELS:
        p = quarter(t)
        outer = quarter(t + WIDTH)
        if t < 1:                       # two rings, each cut along the axis
            inner, outer = ([np.concatenate([q, (q * (1, -1))[::-1]]) * (a, 1) for a in (1, -1)] for q in (p, outer))
        else:                           # the upper and the lower half
            inner, outer = ([np.concatenate([q, (q * (-1, 1))[::-1]]) * (1, b) for b in (1, -1)] for q in (p, outer))
        for q, w in zip(inner, outer):
            one.path(q, color="accent", width=1.2)
            two.region(np.concatenate([q, w[::-1]]), color="accent", k=0.25)
            two.path(q, color="ink", width=0.4)
            two.path(w, color="ink", width=0.4)
    for sign in (1, -1):
        one.label((sign, 0), r"\frac14", pos="center", size="footnotesize")
    one.label((1, 1), "1", pos="above", size="footnotesize", gap=3)
    one.label((0, 1.7321), "4", pos="above", size="footnotesize", gap=4)
