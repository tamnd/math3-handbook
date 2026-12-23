"""N20, Chapter 1, fig:hcov-steiner. The Steiner symmetrization of a triangle in the vertical direction.

The program computes the chords, and checks the kite, the areas, the diameters and the chord over x = 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

T = [(0, 0), (4, 0), (1, 3)]
KITE = [(0, 0), (1, -1.5), (4, 0), (1, 1.5)]


def area(p):
    return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1]))) / 2


def diameter(p):
    return max(math.dist(a, b) for a in p for b in p)


def chord(p, x):
    """The lowest and the highest point of the convex polygon p on the vertical line at x."""
    ys = [a[1] + (x - a[0]) * (b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(p, p[1:] + p[:1])
          if a[0] != b[0] and min(a[0], b[0]) - 1e-12 <= x <= max(a[0], b[0]) + 1e-12]
    return min(ys), max(ys)


for X in np.linspace(0, 4, 81):
    (A, B), (C, D) = chord(T, X), chord(KITE, X)
    assert math.isclose(B - A, D - C, abs_tol=1e-9) and math.isclose(C, -D, abs_tol=1e-9)
assert math.isclose(area(T), 6) and math.isclose(area(KITE), 6)
assert math.isclose(diameter(T), math.sqrt(18)) and math.isclose(diameter(KITE), 4)
assert np.allclose(chord(T, 2), (0, 2)) and np.allclose(chord(KITE, 2), (-1, 1))

ALT = ("(a) A triangle on a horizontal side of length 4 with its top at the left. A thick vertical chord of length 2 "
       "stands on the horizontal side. Its longest side has the length 4.243. (b) A kite, symmetric about the "
       "horizontal line. The thick chord has the same length and its midpoint is on the line. The kite is 4 long.")


@figure("n20-hcov-steiner", size=(FULL * 0.95, 2.0), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    for c, p in ((one, T), (two, KITE)):
        c.region(p, k=0.85)
        c.path(p, color="ink", width=0.8, closed=True)
        low, high = chord(p, 2)
        c.segment((2, low), (2, high), color="accent", width=1.8)
        c.label((2, (low + high) / 2 + 0.4), "2", pos="right", color="accent")
    one.helper((-0.4, 0), (4.4, 0))
    two.helper((-0.4, 0), (4.4, 0))
    two.point((2, 0), color="ink", r=1.5)
    one.label((2.5, 1.5), "4.243", pos="above right")
    one.label((0.9, 0), "4", pos="above")
    two.label((0.9, 0), "4", pos="above")
