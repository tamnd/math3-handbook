"""N7, Chapter 6, fig:refl-no-nearest. The function x_0(t) = 2 - 4t of C[0, 1] and points of ker phi near it.

phi(f) = int_0^{1/2} f - int_{1/2}^1 f has the norm 1 and phi(x_0) = 1, so the distance from x_0 to ker phi is 1.
With the ramps h_k of fig:refl-not-attained and c_k = 1/phi(h_k) = 2k/(2k - 1), the functions n_k = x_0 - c_k h_k lie
in ker phi, and ||x_0 - n_k||_inf = c_k, which is 4/3, 8/7 and 16/15 for k = 2, 4, 8. The program checks phi(n_k) = 0
and the distances with exact integrals of the piecewise linear functions.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

KS = (2, 4, 8)


def x0(t):
    return 2 - 4 * t


def h(k, t):
    lo, hi = Q(1, 2) - Q(1, 2 * k), Q(1, 2) + Q(1, 2 * k)
    if t <= lo:
        return Q(1)
    if t >= hi:
        return Q(-1)
    return 1 - 2 * (t - lo) / (hi - lo)


def corners(k):
    return sorted({Q(0), Q(1, 2) - Q(1, 2 * k), Q(1, 2), Q(1, 2) + Q(1, 2 * k), Q(1)})


def phi(fn, k):
    total = Q(0)
    pts = corners(k)
    for a, b in zip(pts, pts[1:]):
        sign = 1 if b <= Q(1, 2) else -1
        total += sign * (b - a) * (fn(a) + fn(b)) / 2
    return total


assert phi(x0, 2) == 1
C = {}
for k in KS:
    C[k] = Q(2 * k, 2 * k - 1)
    assert C[k] == 1 / phi(lambda t: h(k, t), k)
    nk = lambda t, k=k: x0(t) - C[k] * h(k, t)
    assert phi(nk, k) == 0
    assert max(abs(x0(t) - nk(t)) for t in corners(k)) == C[k]
assert [C[k] for k in KS] == [Q(4, 3), Q(8, 7), Q(16, 15)]

ALT = ("A graph over the interval from 0 to 1. A shaded band of half-width 1 surrounds the falling line x_0 from 2 "
       "to -2. Three broken lines n_2, n_4 and n_8 run from just below 1 at t = 0 to 0 at t = 1/2 and to just above "
       "-1 at t = 1, with a rising piece in the middle. The two outer pieces of each one run just outside the band, "
       "parallel to its edges, and they come closer to the band for larger k.")


@figure("n7-refl-no-nearest", size=(4.25, 2.4), aspect="auto", alt=ALT)
def no_nearest(c):
    c.axes(0, 1.05, -2.4, 2.4, xlabel="t", ylabel="", xticks=[1], yticks=[-2, -1, 1, 2], over=0.08)
    c.region([(0, 2.4), (0.15, 2.4), (1, -1), (1, -2.4), (0.85, -2.4), (0, 1)], color="series1", k=0.9)
    c.path([(0, 2), (1, -2)], color="ink", width=0.9)
    c.label((0.15, x0(0.15)), "x_0", pos="above right", size="scriptsize")
    for k, colour in ((2, "muted"), (4, "series2"), (8, "series1")):
        pts = [(float(t), float(x0(t) - C[k] * h(k, t))) for t in corners(k)]
        c.path(pts, color=colour, width=0.8)
        lo = Q(1, 2) - Q(1, 2 * k)
        c.label((float(lo), float(x0(lo) - C[k] * h(k, lo))), f"n_{k}", pos="below left", size="scriptsize",
                color=colour, gap=1.5)
