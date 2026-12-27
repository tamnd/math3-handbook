"""N23, Chapter 8, fig:opol-families. P_5, L_5 and H_5/100 with their weights.

The program finds the five zeros of each polynomial by bisection, and checks that each one is orthogonal to the degrees 0 to 4.
"""

import math

from mhb.figlib import FULL, figure


def p5(x):
    return (63 * x**5 - 70 * x**3 + 15 * x) / 8


def l5(x):
    return (-x**5 + 25 * x**4 - 200 * x**3 + 600 * x**2 - 600 * x + 120) / 120


def h5(x):
    return (32 * x**5 - 160 * x**3 + 120 * x) / 100


def zero(f, lo, hi):
    s = f(lo)
    assert s * f(hi) < 0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) * s > 0 else (lo, mid)
    return (lo + hi) / 2


ZP = [zero(p5, *e) for e in ((-1, -0.7), (-0.7, -0.3), (-0.3, 0.31), (0.3, 0.7), (0.7, 1))]
ZL = [zero(l5, *e) for e in ((0, 1), (1, 3), (3, 5), (5, 10), (10, 14))]
ZH = [zero(h5, *e) for e in ((-3, -1.5), (-1.5, -0.5), (-0.5, 0.51), (0.5, 1.5), (1.5, 3))]
assert abs(ZP[4] - 0.9061798459) < 1e-9 and abs(ZL[4] - 12.6408008443) < 1e-9 and abs(ZH[4] - 2.0201828705) < 1e-9

# the integrals of x^m times the polynomial and its weight, from the moments
for _m in range(5):
    def mp(k):
        return 2 / (k + 1) if k % 2 == 0 else 0.0

    def mh(k):
        return math.gamma((k + 1) / 2) if k % 2 == 0 else 0.0

    assert abs(63 * mp(5 + _m) - 70 * mp(3 + _m) + 15 * mp(1 + _m)) < 1e-12
    assert abs(32 * mh(5 + _m) - 160 * mh(3 + _m) + 120 * mh(1 + _m)) < 1e-9
    assert sum(q * math.factorial(k + _m) for k, q in enumerate((120, -600, 600, -200, 25, -1))) == 0

TOP = 4.0
L4, L5 = zero(lambda x: l5(x) - TOP, 6, 9), zero(lambda x: l5(x) - TOP, 11, 12.64)

ALT = ("Three panels. Left: a wave from -1 to 1 with five zeros, and a dashed horizontal line of the height 1. Middle: a curve that "
       "starts at 1, has small waves that grow, leaves the panel at the top near 7.6 and comes back near 12.5. The dashed weight falls "
       "fast to zero. Right: an odd wave with five zeros between -2.1 and 2.1, and a dashed bell.")


@figure("n23-opol-families", size=(FULL, 2.2), aspect="auto", alt=ALT, panels=3)
def families(a, b, c):
    a.axes(-1, 1, -1.1, 1.25, xlabel="", ylabel="", xticks=[-1, 1], xticklabels=["", ""], yticks=[], over=0.3, zero="")
    a.label((-1, 0), "-1", pos="above left", size="footnotesize")
    a.label((1, 0), "1", pos="below right", size="footnotesize")
    a.label((1.3, 0), "x", pos="right", gap=2)
    a.segment((-1, 1), (1, 1), color="series2", width=0.9, dash="dashed")
    a.function(p5, -1, 1, n=160, color="series1", width=1.2)
    a.points([(x, 0) for x in ZP], color="ink", r=1.6)
    b.axes(0, 13.2, -TOP, TOP, xlabel="x", ylabel="", xticks=[5, 10], yticks=[-3, 3], over=1.0, zero="", origin=(0, 0))
    b.function(lambda x: math.exp(-x), 0, 8, n=100, color="series2", width=0.9, dash="dashed")
    b.function(l5, 0, L4, n=160, color="series1", width=1.2)
    b.function(l5, L5, zero(lambda x: l5(x) + TOP, 12.64, 13.5), n=20, color="series1", width=1.2)
    b.points([(x, 0) for x in ZL], color="ink", r=1.6)
    c.axes(-2.2, 2.2, -1.35, 1.35, xlabel="x", ylabel="", xticks=[-1, 1], xticklabels=["", ""], yticks=[], over=0.4, zero="")
    for x in (-1, 1):
        c.label((x, 0), str(x), pos="below left", size="footnotesize")
    c.function(lambda x: math.exp(-x * x), -2.2, 2.2, n=160, color="series2", width=0.9, dash="dashed")
    c.function(h5, -2.12, 2.12, n=160, color="series1", width=1.2)
    c.points([(x, 0) for x in ZH], color="ink", r=1.6)
