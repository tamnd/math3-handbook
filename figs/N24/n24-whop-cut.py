"""N24, Chapter 9, fig:whop-cut. Solutions of two cut equations for T = 2, 4, 8.

Left: u_T(x) = 4 - 6/(3 + exp(-T/2)) (exp(-x/2) + exp(-(T - x)/2)) for the kernel (3/8) exp(-|x|) and g = 1. Right:
u_T(x) = (1 + 2(T - x)) exp(-x) for the symbol (w + i)/(w - i), that is, the kernel k(x) = 2 exp(x) for x < 0 and 0 for x > 0,
and g = exp(-x). The program puts both into u - int_0^T k(x - y) u(y) dy = g.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TS = (2, 4, 8)


def first(T, x):
    x = np.asarray(x, float)
    return 4 - 6 / (3 + math.exp(-T / 2)) * (np.exp(-x / 2) + np.exp(-(T - x) / 2))


def second(T, x):
    x = np.asarray(x, float)
    return (1 + 2 * (T - x)) * np.exp(-x)


def left_side(u, T, x, below, above):
    """u(x) minus the integral; the kernel is below(x - y) for y < x and above(x - y) for y > x."""
    a, b = np.linspace(0, x, 20001), np.linspace(x, T, 20001)
    return u(T, x) - np.trapezoid(below(x - a) * u(T, a), a) - np.trapezoid(above(x - b) * u(T, b), b)


for _T in TS:
    for _x in (0.0, 0.7, 1.9):
        assert np.isclose(left_side(first, _T, _x, lambda s: 3 / 8 * np.exp(-s), lambda s: 3 / 8 * np.exp(s)), 1, atol=1e-5)
        assert np.isclose(left_side(second, _T, _x, lambda s: 0 * s, lambda s: 2 * np.exp(s)), math.exp(-_x), atol=1e-5)

ALT = ("Two panels, left over x from 0 to 8 and right over x from 0 to 5. Left, three thin arches start between the heights 1.5 and 2 at x = 0 and end at the same height at "
       "x = 2, 4 and 8. The longer the interval, the closer is the first part of the arch to a thick curve that rises from 2 to "
       "4. Right, three thin curves start at the heights 5, 9 and 17 and decrease. The curve for a larger T is higher everywhere.")
assert np.allclose([second(T, 0) for T in TS], [5, 9, 17])
assert all(1.5 < first(T, 0) < 2 and np.isclose(first(T, 0), first(T, T)) for T in TS)


@figure("n24-whop-cut", size=(FULL * 0.95, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def cut(left, right):
    left.axes(0, 8.4, 0, 4.2, xlabel="x", ylabel="", xticks=[2, 4, 6, 8], yticks=[1, 2, 3, 4], over=0.3)
    right.axes(0, 5, 0, 18, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[5, 9, 17], over=1.0)
    xs = np.linspace(0, 8.4, 121)
    left.curve([(float(x), 4 - 2 * math.exp(-x / 2)) for x in xs], color="series1", width=2.0)
    for T, color, y in zip(TS, ("series2", "series3", "series4"), (12.0, 13.6, 15.2)):
        x = np.linspace(0, T, 121)
        left.curve([(float(a), float(b)) for a, b in zip(x, first(T, x))], color=color, width=0.9)
        left.point((T, float(first(T, T))), color=color, r=1.4)
        left.label((T, float(first(T, T))), f"T = {T}", pos="below", size="scriptsize", color=color, gap=3)
        x = np.linspace(0, min(T, 5), 121)
        right.curve([(float(a), float(b)) for a, b in zip(x, second(T, x))], color=color, width=1.1)
        right.segment((2.2, y), (2.75, y), color=color, width=1.1)
        right.label((2.75, y), f"T = {T}", pos="right", size="scriptsize", color=color, gap=3)
    left.caption = r"$\kappa = 0$"
    right.caption = r"$\kappa = -1$"
