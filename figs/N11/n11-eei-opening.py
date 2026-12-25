"""N11, Chapter 8, fig:eei-opening. The first eigenfunction of a square drum with the density 1 | 4.

The function is X(x) sin(pi y). With lambda = L the factor X is sinh(k x) on the left, k^2 = pi^2 - L, and a multiple of
sin(m (1 - x)) on the right, m^2 = 4 L - pi^2. The slopes agree at x = 1/2. The program solves this equation.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def gap(lam):
    k, m = math.sqrt(PI ** 2 - lam), math.sqrt(4 * lam - PI ** 2)
    return k / math.tanh(k / 2) + m / math.tan(m / 2)


A, B = 5.0, 9.0
assert gap(A) > 0 > gap(B)
for _ in range(80):
    M = (A + B) / 2
    A, B = (M, B) if gap(M) > 0 else (A, M)
LAM = A
assert abs(LAM - 6.888) < 1e-3
K, Q = math.sqrt(PI ** 2 - LAM), math.sqrt(4 * LAM - PI ** 2)
TOP = 1 - PI / (2 * Q)
assert abs(TOP - 0.6265) < 1e-3
SIZE = math.sin(Q / 2) / math.sinh(K / 2)


def first(x):
    return SIZE * math.sinh(K * x) if x < 0.5 else math.sin(Q * (1 - x))


def level(c):
    """The closed curve first(x) sin(pi y) = c."""
    lo, hi = 0.0, TOP
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if first(mid) < c else (lo, mid)
    left, right = hi, 1 - math.asin(c) / Q
    xs = [(left + right) / 2 - (right - left) / 2 * math.cos(PI * i / 100) for i in range(101)]
    ys = [math.asin(min(1, c / max(first(x), c))) / PI for x in xs]
    return list(zip(xs, ys)) + [(x, 1 - y) for x, y in reversed(list(zip(xs, ys)))]


ALT = ("(a) A square with a dashed vertical middle line and five closed level lines, one inside the other. They are "
       "shifted to the right. (b) Two arches over (0, 1): the dashed one is symmetric, and the solid one has its top "
       "to the right of the middle.")


@figure("n11-eei-opening", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=(1, 1.5), alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=1.0)
    one.segment((0.5, 0), (0.5, 1), color="muted", width=0.9, dash="dashed")
    for c in (0.1, 0.3, 0.5, 0.7, 0.9):
        one.path(level(c), color="accent", width=1.1, closed=True)
    one.label((0.12, 0), r"\rho = 1", pos="below", size="footnotesize")
    one.label((0.88, 0), r"\rho = 4", pos="below", size="footnotesize")
    two.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=[r"\frac12", "1"], yticks=[1], over=0.1)
    xs = [i / 200 for i in range(201)]
    two.path([(x, math.sin(PI * x)) for x in xs], color="ink", width=1.0, dash="dashed")
    two.path([(x, first(x)) for x in xs], color="accent", width=1.3)
