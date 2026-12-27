"""N23, Chapter 13, fig:jkbn-kernel. The kernel B(t) = (pi - t)/2, its approximation tau in T_2, and the difference.

The program checks that the difference is 0 at j pi/3 for j = 1 to 5, that it changes its sign there and nowhere else, and that the integral
of its absolute value is pi^2/6.
"""

import math

from mhb.figlib import FULL, figure

A1, A2 = math.pi / math.sqrt(12), math.pi / math.sqrt(108)
Z = [j * math.pi / 3 for j in range(1, 6)]


def B(t):
    return (math.pi - t) / 2


def tau(t):
    return A1 * math.sin(t) + A2 * math.sin(2 * t)


def d(t):
    return B(t) - tau(t)


assert abs(A1 - 0.9069) < 1e-5 and abs(A2 - 0.3023) < 1e-5
assert max(abs(d(z)) for z in Z) < 1e-12
_N = 6000
_h = 2 * math.pi / _N
for _k in range(_N):
    _t = (_k + 0.5) * _h
    assert d(_t) * (-1) ** int(_t / (math.pi / 3)) > 0
assert abs(sum(abs(d((k + 0.5) * _h)) for k in range(_N)) * _h - math.pi ** 2 / 6) < 1e-5
assert abs(math.pi ** 2 / 6 - 1.6449) < 5e-5

ALT = ("Left: a thin line that falls from pi over 2 at 0 to minus pi over 2 at 2 pi, and a thick curve that starts at 0, rises to "
       "about 1, crosses the line five times at equal distances and ends at 0. Right: the difference. It falls from pi over 2 at 0, "
       "swings four times around the axis with small waves, meets the axis at five dots, and falls to minus pi over 2 at 2 pi. The "
       "area between the curve and the axis is shaded.")


@figure("n23-jkbn-kernel", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def kernel(left, right):
    P = math.pi
    for c in (left, right):
        c.axes(0, 6.4, -1.68, 1.62, xlabel="t", ylabel="", yticks=[-1, 0, 1], over=0.12, zero="", origin=(0, -1.68),
               xticks=[0, P / 2, P, 3 * P / 2, 2 * P], xticklabels=["0", r"\tfrac{\pi}{2}", r"\pi", r"\tfrac{3\pi}{2}", r"2\pi"])
        c.segment((0, 0), (6.4, 0), color="muted", width=0.4)
    left.segment((0, P / 2), (2 * P, -P / 2), color="ink", width=0.6)
    left.function(tau, 0, 2 * P, n=300, color="series1", width=1.6)
    cuts = [0, *Z, 2 * P]
    for a, b in zip(cuts, cuts[1:]):
        right.region([(a, 0)] + [(a + (b - a) * k / 40, d(a + (b - a) * k / 40)) for k in range(41)] + [(b, 0)], color="series1", k=0.8)
    right.function(d, 0, 2 * P, n=400, color="series1", width=1.3)
    right.points([(z, 0) for z in Z], color="series1", r=1.9)
