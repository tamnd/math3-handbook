"""N9, Chapter 8, fig:pne-cone. The energy in the slices of a backward cone for n = 1.

(a) The cone with the tip (0, 1), three slices, and arrows for the energy that leaves. (b) The energy in |x| < 1 - t and
in |x| < 1 for u = (g(x+t) + g(x-t))/2 with g(x) = exp(-10 x^2), both divided by the energy at the start. The energy
density is (g'(x+t)^2 + g'(x-t)^2)/4, so the integrals are integrals of g'^2 over intervals. The program checks them
against a direct sum of the density, and checks that the energy in the slices falls.
"""

import math

from mhb.figlib import FULL, figure


def dg2(y):
    return (20 * y * math.exp(-10 * y * y)) ** 2


def integral(a, b, m=600):
    if b <= a:
        return 0.0
    h = (b - a) / m
    return h * sum(dg2(a + (j + 0.5) * h) for j in range(m))


def slices(t):
    return integral(-1 + 2 * t, 1) / integral(-1, 1)


def fixed(t):
    return integral(-1 + t, 1 + t) / integral(-1, 1)


def density_sum(r, t, m=4000):
    h = 2 * r / m
    xs = (-r + (j + 0.5) * h for j in range(m))
    return h * sum((dg2(x + t) + dg2(x - t)) / 4 for x in xs)


for t in (0.1, 0.4, 0.7):
    start = density_sum(1, 0)
    assert abs(density_sum(1 - t, t) / start - slices(t)) < 1e-5
    assert abs(density_sum(1, t) / start - fixed(t)) < 1e-5
values = [slices(j / 100) for j in range(101)]
assert values[0] == 1 and values[100] == 0 and all(b <= a + 1e-12 for a, b in zip(values, values[1:]))
assert all(slices(j / 50) <= fixed(j / 50) + 1e-12 for j in range(51))

ALT = ("Two panels. Left: a shaded triangle with the base from -1 to 1 and the tip at (0, 1), with three horizontal "
       "slices and arrows that point outward through the two sloping sides. Right: two curves that start at 1. The "
       "energy in the slices falls to one half near t = 0.5 and is almost 0 from t = 0.8 on. The energy in the fixed "
       "interval stays near 1 longer and ends at one half.")


@figure("n9-pne-cone", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def cone(left, right):
    left.axes(-1.35, 1.35, 0, 1.1, xlabel="x", ylabel="t", xticks=[-1, 1], yticks=[1], over=0.07, bare=("y1",))
    left.region([(-1, 0), (1, 0), (0, 1)], color="series1")
    left.path([(-1, 0), (0, 1), (1, 0)], color="series1", width=0.6)
    for t in (0.0, 0.25, 0.5, 0.75):
        left.path([(-(1 - t), t), (1 - t, t)], color="series1", width=1.4 if t == 0 else 0.9)
    for t in (0.125, 0.375, 0.625):
        for side in (-1, 1):
            left.arrow((side * (1 - t), t), (side * (1 - t + 0.26), t + 0.1), color="series2", width=0.8)
    left.label((0, 1), "(0, 1)", pos="right", size="footnotesize", gap=5)
    left.caption = "the slices $|x| < 1 - t$"
    right.axes(0, 1, 0, 1.1, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.05)
    right.function(fixed, 0, 1, n=120, color="muted", width=0.9)
    right.function(slices, 0, 1, n=200, color="series1", width=1.2)
    right.label((0.8, fixed(0.8)), "|x| < 1", pos="above right", size="footnotesize", color="muted", gap=4)
    right.label((0.38, slices(0.38)), "|x| < 1 - t", pos="below left", size="footnotesize", color="series1", gap=3)
    right.caption = "the energy in two intervals"
