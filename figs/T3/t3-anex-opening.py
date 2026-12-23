"""T3, Chapter 9, fig:anex-opening. The partial sums of e(n a), e(n^2 a) and e(p a) with 1000 steps, a the golden ratio.

The program checks the end points: |sum| = 0.11 and 32.83, and that the first walk stays in a disc of radius 0.54
round its center."""

from math import hypot, pi, sin

import numpy as np

from _anex import GOLDEN, walk
from _anpt import primes
from mhb.figlib import FULL, figure

n = np.arange(1, 1001)
P = np.array([int(p) for p in primes(7919)])
assert len(P) == 1000 and P[-1] == 7919
W = [walk(n * GOLDEN), walk(n * n * GOLDEN), walk(P * GOLDEN)]
assert abs(hypot(*W[0][-1]) - 0.1143) < 1e-3 and abs(hypot(*W[1][-1]) - 32.8334) < 1e-3
R = 1 / (2 * sin(pi * GOLDEN))
C = np.array(W[0]).mean(axis=0)
assert R < 0.54 and all(abs(hypot(x - C[0], y - C[1]) - R) < 0.01 for x, y in W[0])
print("ends", [round(hypot(*w[-1]), 2) for w in W], "radius", R)
ALT = ("Three paths of 1000 steps of length 1, each with a small scale bar below. Left: the chords fill a ring round an empty "
       "disc, with an outer radius of about one half. Middle and right: two tangled walks that look random, of a size of "
       "some tens of steps. The bar has length 1 on the left and length 10 in the other two.")


@figure("t3-anex-opening", size=(FULL, 2.1), panels=3, share=False, alt=ALT)
def opening(a, b, c):
    for k, w, bar in ((a, W[0], 1), (b, W[1], 10), (c, W[2], 10)):
        k.curve(w, width=0.25 if bar == 1 else 0.45)
        k.point(w[0], r=1.6)
        k.point(w[-1], r=1.6, hollow=True)
        xs, ys = zip(*w)
        mid, low, tall = (min(xs) + max(xs)) / 2, min(ys), max(ys) - min(ys)
        y = low - 0.1 * tall
        k.segment((mid - bar / 2, y), (mid + bar / 2, y), width=1.0)
        k.label((mid, y), str(bar), pos="below", size="footnotesize")
