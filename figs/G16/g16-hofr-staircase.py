"""G16, Chapter 11, fig:hofr-staircase. The Fibonacci staircase s(a) of McDuff and Schlenk, and lower bounds after 7.

s is the formula of thm:hofr-staircase on [1, 7] (Staircase in examples/G16/capacities). The dots are the ECH lower
bounds max_k N_k(1, a)/N_k(1, 1) with k <= K = 4000 for a = m/100 (LowerBound in Go). The program asserts
that the bound equals the formula at grid points of [1, 7], and with exact integers that it is 8/3 at 7, 3 at 9, and
it lies above the volume bound sqrt(a) at 7, 7.1, 7.2, 7.4, 7.5 and 8 and below it at the other dots before 9.
"""

import math

import numpy as np

from mhb.figlib import figure

TAU = (1 + math.sqrt(5)) / 2
K = 4000


def staircase(a):
    if a >= TAU**4:
        return (a + 1) / 3
    g0, g1 = 1, 1
    while True:
        g2 = 3 * g1 - g0
        if a <= g2 / g0:
            return a * g0 / g1
        if a <= (g2 / g1) ** 2:
            return g2 / g1
        g0, g1 = g1, g2


def terms(p, q):
    """The K + 1 smallest numbers i p + j q with i, j >= 0, sorted, for integers 0 < p <= q."""
    lim = q
    while True:
        v = np.concatenate([j * q + p * np.arange((lim - j * q) // p + 1) for j in range(lim // q + 1)])
        if len(v) > K:
            return np.sort(v)[:K + 1]
        lim *= 2


BALL = terms(1, 1)


def lower(m):
    """The bound for a = m/100 as an exact fraction (num, den)."""
    n = terms(100, m)
    k = 1 + int(np.argmax(n[1:] / (100 * BALL[1:])))
    return int(n[k]), int(100 * BALL[k])


for m in (100, 150, 200, 300, 400, 450, 500, 600, 625, 650, 676, 680, 685, 700):
    num, den = lower(m)
    assert math.isclose(num / den, staircase(m / 100), rel_tol=1e-12)
assert lower(700)[0] * 3 == 8 * lower(700)[1] and lower(900)[0] == 3 * lower(900)[1]
BOUNDS = {m: lower(m) for m in range(700, 901, 10)}
SIGN = {m: (100 * n * n > m * d * d) - (100 * n * n < m * d * d) for m, (n, d) in BOUNDS.items()}
assert [m for m in SIGN if SIGN[m] > 0] == [700, 710, 720, 740, 750, 800] and SIGN[900] == 0
assert all(SIGN[m] < 0 for m in SIGN if m not in (700, 710, 720, 740, 750, 800, 900))
DOTS = [(m / 100, n / d) for m, (n, d) in BOUNDS.items() if m % 20 == 0]
CORNERS = [25 / 4, (13 / 5) ** 2, (34 / 13) ** 2]
assert np.allclose(CORNERS, [6.25, 6.76, 6.840236686], atol=1e-8)
assert all(math.isclose(staircase(c), math.sqrt(c), rel_tol=1e-12) for c in CORNERS)
assert CORNERS[-1] < TAU**4 < 7

ALT = ("Two panels. In the first, a dashed concave curve, the square root, from 1 to 9, and an orange solid curve "
       "from 1 to 7 that lies on it or above it and climbs in steps: slanted pieces that start on the dashed curve "
       "and flat pieces after them, with the steps getting smaller near 6.85, then a straight line to 7. From 7 to 9 "
       "a row of eleven blue dots: at 7, 7.2, 7.4 and 8 they lie a little above the dashed curve, at the other "
       "places a little below it, and at 9 on it. The second panel enlarges the part from 6 to 7. Three marked "
       "points a_2, a_3 and a_4 lie where the steps start on the dashed curve, and a dotted vertical line stands "
       "at tau^4.")


@figure("g16-hofr-staircase", size=(5.2, 2.5), panels=2, share=False, aspect="auto", ratios=(1, 1.35),
         alt=ALT)
def draw(a, b):
    x = np.linspace(1, 9, 801)
    a.axes(0, 9.2, 0, 3.2, xlabel="a", ylabel="s(a)", xticks=(1, 3, 5, 7, 9), yticks=(1, 2, 3), zero="0",
           over=0.35)
    a.path(np.stack([x, np.sqrt(x)], axis=-1), color="muted", width=0.9, dash="dashed")
    xs = np.linspace(1, 7, 3001)
    a.path(np.stack([xs, [staircase(v) for v in xs]], axis=-1), color="series2", width=1.3)
    a.scatter(DOTS, color="series1", r=1.4)
    a.view(-0.6, 10.2, -0.3, 3.75)
    x = np.linspace(6, 7, 401)
    b.axes(6, 7.08, 2.38, 2.72, xlabel="a", ylabel="", xticks=(6, 6.5, 7), yticks=(2.4, 2.5, 2.6),
           zero="", origin=(6, 2.38), over=0.04)
    b.path(np.stack([x, np.sqrt(x)], axis=-1), color="muted", width=0.9, dash="dashed")
    xs = np.linspace(6, 7, 4001)
    b.path(np.stack([xs, [staircase(v) for v in xs]], axis=-1), color="series2", width=1.3)
    b.path([(TAU**4, 2.39), (TAU**4, 2.7)], color="muted", width=0.8, dash="dotted")
    for c, lab, pos in zip(CORNERS, ("a_2", "a_3", "a_4"), ("below right", "above left", "above left")):
        b.point((c, math.sqrt(c)), label=lab, pos=pos, size="footnotesize")
    b.view(5.85, 7.2, 2.33, 2.78)
