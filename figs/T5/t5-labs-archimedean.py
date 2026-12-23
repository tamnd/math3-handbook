"""T5, Chapter 1, fig:labs-archimedean. The levels of f(z) = |xi^2 - (z + z')xi + z z'| for xi = 1 + i, with z' conjugate.

The curve of a level is found by the distance from the zeros: on each ray from the real axis the program solves the
equation by bisection. It checks the identity f(z) = |z - xi||z - xi'| and the two zeros.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

XI = 1 + 1j
LEVELS = [0.25, 0.5, 1, 2, 4, 8]


def f(z):
    return abs(XI * XI - (z + np.conj(z)) * XI + z * np.conj(z))


rng = np.random.default_rng(1)
sample = rng.uniform(-3, 3, 200) + 1j * rng.uniform(-3, 3, 200)
assert np.allclose(f(sample), abs(sample - XI) * abs(sample - np.conj(XI)))
assert f(XI) < 1e-12 and f(np.conj(XI)) < 1e-12 and math.isclose(f(1 + 0j), 1)

ALT = ("Closed curves in the plane of z round the points 1 + i and 1 - i. The levels one quarter and one half are two "
       "small ovals each. The level 1 is a figure eight that crosses itself at 1. The levels 2, 4 and 8 go round both "
       "points.")


def branches(level):
    """w^2 = -1 + level e^{iu} with w = z - 1: the curve |w^2 + 1| = level."""
    u = np.linspace(-math.pi, math.pi, 481)
    s = -1 + level * np.exp(1j * u)
    w = np.empty_like(s)
    w[0] = 1j * math.sqrt(1 + level)
    for i in range(1, len(s)):
        r = np.sqrt(s[i])
        w[i] = r if abs(r - w[i - 1]) <= abs(r + w[i - 1]) else -r
    return w


@figure("t5-labs-archimedean", size=(FULL * 0.75, 3.5), alt=ALT)
def plot(c):
    c.view(-2.2, 4.75, -3.35, 3.75)
    c.axes(-2.1, 4.3, -3.25, 3.3, xlabel=r"\operatorname{Re} z", ylabel=r"\operatorname{Im} z",
           xticks=[-2, 2], bare="x2")
    c.label((2, 0), "2", pos="below right", size="footnotesize", gap=2.6)
    for level in LEVELS:
        w = branches(level)
        for sign in (1, -1):
            z = 1 + sign * w
            assert np.allclose(f(z), level)
            c.curve([(p.real, p.imag) for p in z], color="accent", width=1.3 if level == 1 else 0.8)
    for level in (2, 4, 8):
        c.label((1, math.sqrt(level + 1)), str(level), pos="above", size="scriptsize", color="accent", gap=1.5)
    for y, name in ((1, r"\xi"), (-1, r"\bar\xi")):
        c.segment((1, y), (3.7, 2.5 * y), color="ink", width=0.5)
        c.point((1, y), color="ink", r=1.6)
        c.label((3.7, 2.5 * y), name, pos="right", size="footnotesize", gap=2)
