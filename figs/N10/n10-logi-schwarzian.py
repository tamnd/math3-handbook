"""N10, Chapter 7, fig:logi-schwarzian. The Schwarzian derivative of the logistic map and of its second iterate.

(a) For f(x) = mu x (1 - x), f''' = 0 and Sf(x) = -(3/2) (f''/f')^2 = -6 / (1 - 2x)^2, the same for every mu, negative
on [0, 1] and tending to minus infinity at the critical point 1/2. (b) For mu = 3.2 the Schwarzian of f^2, by the
rule S(g o f) = (Sg o f) (f')^2 + Sf of prop:logi-schwarzian-composition; it is negative wherever it is defined and
tends to minus infinity at the three critical points of f^2, which are 1/2 and the two points that f sends to 1/2.
Both panels draw S on a logarithmic scale, from -1 down to -10^4. The program checks the formula of (a) against the definition by finite differences, the rule of (b) against
finite differences of f^2 at a few points, and that the values in (b) are negative on a grid that avoids the
critical points.
"""

import math

from mhb.figlib import FULL, figure

MU = 3.2
YMIN = -4.0      # the canvas draws -log10(-S), down to S = -10^4


def S(x):
    return -6 / (1 - 2 * x) ** 2


def f(x):
    return MU * x * (1 - x)


def S2(x):
    return S(f(x)) * (MU * (1 - 2 * x)) ** 2 + S(x)


def schwarzian_fd(g, x, h=1e-3):
    d1 = (g(x + h) - g(x - h)) / (2 * h)
    d2 = (g(x + h) - 2 * g(x) + g(x - h)) / h ** 2
    d3 = (g(x + 2 * h) - 2 * g(x + h) + 2 * g(x - h) - g(x - 2 * h)) / (2 * h ** 3)
    return d3 / d1 - 1.5 * (d2 / d1) ** 2


for x in (0.1, 0.3, 0.7, 0.9):
    assert abs(schwarzian_fd(f, x) - S(x)) < 1e-3 * abs(S(x))
for x in (0.1, 0.25, 0.6):
    assert abs(schwarzian_fd(lambda t: f(f(t)), x) - S2(x)) < 1e-2 * abs(S2(x))
CRIT = sorted([0.5, 0.5 - math.sqrt(0.25 - 0.5 / MU), 0.5 + math.sqrt(0.25 - 0.5 / MU)])
for c in CRIT:
    assert abs(f(f(c + 1e-7)) - f(f(c - 1e-7))) < 1e-10
GRID = [k / 2000 for k in range(2001) if all(abs(k / 2000 - c) > 1e-3 for c in CRIT)]
assert all(S2(x) < 0 for x in GRID)
SY = 1 / 4       # the canvas squeezes the four decades into one unit

ALT = ("Two graphs over [0, 1] on a logarithmic scale going down from minus 1 to minus 10 to the 4. Left: the Schwarzian derivative of "
       "the logistic map, a single trough that plunges to minus infinity at x = 1/2 and is minus 6 at the ends. "
       "Right: the Schwarzian derivative of the second iterate at mu = 3.2, with three troughs, at 1/2 and at the two "
       "points that the map sends to 1/2. Both curves stay below the axis.")


def piece(g, a, b, n=300):
    pts = []
    for k in range(n + 1):
        x = a + (b - a) * k / n
        y = -math.log10(-g(x))
        if y >= YMIN:
            pts.append((x, SY * y))
    return pts


@figure("n10-logi-schwarzian", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def schwarzian(a, b):
    for c, g, cuts, cap in [(a, S, [0.5], r"$Sf_\mu = -6/(1-2x)^2$"), (b, S2, CRIT, r"$S(f_\mu^2)$, $\mu = 3.2$")]:
        c.view(-0.08, 1.15, SY * YMIN - 0.08, 0.24)
        c.axes(0, 1, SY * YMIN, 0, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=["", "1"],
               yticks=[SY * -1, SY * -2, SY * -3, SY * -4], yticklabels=["-10", "-10^2", "-10^3", "-10^4"],
               zero="", over=0.12)
        c.label((0, 0), "-1", pos="left", gap=4)
        c.label((0.5, 0), r"\frac{1}{2}", pos="above", size="footnotesize", gap=2.6)     # below is the dashed line
        ends = [0.0] + cuts + [1.0]
        for lo, hi in zip(ends, ends[1:]):
            c.curve(piece(g, lo + 1e-4, hi - 1e-4))
        for x in cuts:
            c.helper((x, 0), (x, SY * YMIN))
        c.caption = cap
