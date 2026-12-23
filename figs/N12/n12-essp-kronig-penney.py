"""N12, Chapter 8, fig:essp-kronig-penney. The bands of the Kronig-Penney model with alpha = 5.

f(k) = cos k + (alpha / 2k) sin k for alpha = 5 and 0 < k <= 4 pi, with the strip -1 <= f <= 1 shaded. The energy
E = k^2 lies in a band if and only if |f(k)| <= 1. The program finds the band edges on a grid and refines them by
bisection, checks that the four bands end at pi, 2 pi, 3 pi and 4 pi to 1e-12 and start at 1.86151, 4.21275,
6.97179 and 9.91860 (the values of the Go program essential.go), and that the gaps narrow.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ALPHA = 5.0
TOP = 4 * math.pi


def f(k):
    return math.cos(k) + ALPHA / (2 * k) * math.sin(k)


def inside(k):
    return abs(f(k)) <= 1


def edge(a, b):
    ia = inside(a)
    for _ in range(200):
        m = (a + b) / 2
        if inside(m) == ia:
            a = m
        else:
            b = m
    return (a + b) / 2


GRID = np.linspace(0.01, TOP + 0.2, 4001)
BANDS, start = [], None
for k0, k1 in zip(GRID[:-1], GRID[1:]):
    if inside(k0) != inside(k1):
        e = edge(float(k0), float(k1))
        if start is None:
            start = e
        else:
            BANDS.append((start, e))
            start = None
assert len(BANDS) == 4 and start is None
for m, (lo, hi) in enumerate(BANDS, start=1):
    assert abs(hi - m * math.pi) < 1e-12, (m, hi)
for (lo, _), want in zip(BANDS, (1.86151, 4.21275, 6.97179, 9.91860)):
    assert abs(lo - want) < 5e-6, lo
GAPS = [BANDS[0][0]] + [BANDS[i + 1][0] - BANDS[i][1] for i in range(3)]
assert all(GAPS[i + 1] < GAPS[i] for i in range(1, 3))

ALT = ("A curve against k from 0 to 4 pi, starting at 3.5 near k = 0 and oscillating with a decreasing amplitude "
       "about 0, with the horizontal strip between -1 and 1 shaded. Four thick bars on the k axis mark the "
       "bands, each ending at a multiple of pi; the gaps between them, just above pi, 2 pi and 3 pi, get "
       "narrower.")


@figure("n12-essp-kronig-penney", size=(FULL, 1.8), aspect="auto", alt=ALT)
def kronig_penney(c):
    c.axes(0, TOP + 0.3, -2, 3.6, xlabel="k", ylabel="", xticks=[math.pi * m for m in (1, 2, 3, 4)],
           xticklabels=["\\pi", "2\\pi", "3\\pi", "4\\pi"], yticks=[-1, 1, 3], halo=True)
    c.region([(0, -1), (TOP + 0.3, -1), (TOP + 0.3, 1), (0, 1)], color="series1", k=0.85)
    c.function(f, 0.05, TOP + 0.3, n=800, ymax=3.6, color="series2")
    for lo, hi in BANDS:
        c.segment((lo, 0), (hi, 0), color="series1", width=2.6)
    c.label((1.0, 3.2), "\\cos k + \\tfrac{5}{2k} \\sin k", pos="right", size="scriptsize", color="series2")
