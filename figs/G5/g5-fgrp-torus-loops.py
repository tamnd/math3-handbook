"""G5, Chapter 2, fig:fgrp-torus-loops. The straight line homotopy from a . b to b . a in the square of the torus.

The square [0, 1]^2 carries the word a b a^{-1} b^{-1}: the bottom and top sides are a, run left to right, and the
left and right sides are b, run upward. P_0 goes along the bottom and up the right side, which is a . b; P_1 goes up
the left side and along the top, which is b . a. The stages are P_t = (1 - t) P_0 + t P_1. The program checks that
every stage starts at (0, 0) and ends at (1, 1), so its image in the torus is a loop at x_0, and that P_{1/2} is the
diagonal s -> (s, s).
"""

import numpy as np

from mhb.figlib import FULL, figure


def P0(s):
    return np.array([2 * s, 0.0]) if s <= 0.5 else np.array([1.0, 2 * s - 1])


def P1(s):
    return np.array([0.0, 2 * s]) if s <= 0.5 else np.array([2 * s - 1, 1.0])


def P(s, t):
    return (1 - t) * P0(s) + t * P1(s)


S = np.linspace(0, 1, 101)
for t in np.linspace(0, 1, 11):
    assert np.allclose(P(0, t), (0, 0)) and np.allclose(P(1, t), (1, 1))
assert all(np.allclose(P(s, 0.5), (s, s)) for s in S)

ALT = ("Three squares. Each has arrows on its sides: a on the bottom and the top, pointing right, and b on the left "
       "and the right, pointing up. In the first a thick path runs along the bottom and up the right side. In the "
       "second it runs up the left side and along the top. In the third dashed paths sweep between the two, with "
       "the diagonal among them.")


def square(c):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent")
    for p, q, lab, pos in (((0, 0), (1, 0), "a", "below"), ((0, 1), (1, 1), "a", "above"),
                           ((0, 0), (0, 1), "b", "left"), ((1, 0), (1, 1), "b", "right")):
        p, q = np.array(p, float), np.array(q, float)
        c.segment(p, q, color="ink", width=0.7)
        c.arrow(p + 0.45 * (q - p), p + 0.6 * (q - p), width=0.8)
        c.label((p + q) / 2, lab, pos=pos, size="footnotesize")
    c.point((0, 0), r=1.5)
    c.point((1, 1), r=1.5)


@figure("g5-fgrp-torus-loops", size=(FULL * 0.85, 1.7), panels=3, alt=ALT)
def plot(a, b, c):
    for cv in (a, b, c):
        square(cv)
    a.path([P0(s) for s in S], color="accent", width=1.6)
    a.label((0.5, 0.5), r"a \cdot b", pos="center", size="footnotesize")
    b.path([P1(s) for s in S], color="accent", width=1.6)
    b.label((0.5, 0.5), r"b \cdot a", pos="center", size="footnotesize")
    for t in (0.125, 0.25, 0.375, 0.625, 0.75, 0.875):
        c.path([P(s, t) for s in S], color="muted", width=0.5, dash="dashed")
    c.path([P(s, 0.5) for s in S], color="accent", width=1.1)
