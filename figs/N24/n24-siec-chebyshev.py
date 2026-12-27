"""N24, Chapter 7, fig:siec-chebyshev. The density T_3/sqrt(1 - t^2) and its finite Hilbert transform U_2.

The program checks the transform with the sum over the zeros of T_64, at points in the middle between them.
"""

import math

from mhb.figlib import FULL, figure


def density(t):
    return (4 * t ** 3 - 3 * t) / math.sqrt(1 - t * t)


def transform(x):
    return 4 * x * x - 1


for _k in (3, 17, 40):
    _x = math.cos(math.pi * _k / 64)
    _nodes = [math.cos(math.pi * (i + 0.5) / 64) for i in range(64)]
    _v = sum((4 * t ** 3 - 3 * t) / 64 / (t - _x) for t in _nodes)
    assert abs(_v - transform(_x)) < 1e-10

ALT = ("Two panels over the interval from -1 to 1. Left, a curve with three zeros that falls to minus infinity at the left end, "
       "has a maximum of about 1.2 and a minimum of about -1.2, and rises to plus infinity at the right end. Right, a "
       "parabola with the values 3 at both ends and -1 in the middle.")
M = 3.2


@figure("n24-siec-chebyshev", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def chebyshev(left, right):
    left.axes(-1.1, 1.15, -M, M, xlabel="t", ylabel="", xticks=[-1, 1], yticks=[-2, 2], over=0.05, zero="",
              halo=("x-1", "x1"))
    right.axes(-1.1, 1.15, -M, M, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-2, 2], over=0.05, zero="")
    for x in (-1, 1):
        left.construction((x, -M), (x, M), dash="dashed")
    lo, hi = 0.9, 0.99999
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if density(mid) < M else (lo, mid)
    left.function(density, -lo, lo, n=400, color="series1", width=1.4)
    right.function(transform, -1, 1, n=200, color="series2", width=1.4)
    left.label((-0.5, 1.2), r"\frac{T_3(t)}{\sqrt{1 - t^2}}", pos="above", size="footnotesize", color="series1", gap=4)
    right.label((0.8, transform(0.8)), r"U_2(x)", pos="above left", size="footnotesize", color="series2", gap=4)
