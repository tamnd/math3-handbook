"""N6, Chapter 10, fig:ldiff-weak-type. The set where the maximal function is large.

f(x) = max(0, 1 - 4|x|) + max(0, 1 - 2|x - 2|), with ||f||_1 = 1/4 + 1/2 = 0.75. The primitive of f is exact and
piecewise quadratic, so each average is exact. Mf is the largest average over the radii r = 0.002, 0.004, ..., 12.
The set {Mf > 0.3} is found on a grid of step 0.02 on [-5, 7], and its ends by bisection; it is two intervals,
drawn thick on the axis.

The program checks the norm, that the set is two intervals of total length 1.45 to two places, and that this is
below the bound 3 ||f||_1 / alpha = 7.5 of the maximal inequality.
"""

from mhb.figlib import FULL, figure

ALPHA = 0.3


def tri(x, c, h):
    return max(0.0, 1 - abs(x - c) / h)


def f(x):
    return tri(x, 0, 0.25) + tri(x, 2, 0.5)


def P(x, c, h):
    t = min(max((x - c) / h, -1.0), 1.0)
    return h * (0.5 + t - t * abs(t) / 2)


def F(x):
    return P(x, 0, 0.25) + P(x, 2, 0.5)


RADII = [0.002 * k for k in range(1, 6001)]


def M(x):
    return max((F(x + r) - F(x - r)) / (2 * r) for r in RADII)


NORM = F(20) - F(-20)
assert abs(NORM - 0.75) < 1e-12
COARSE = [-5 + 0.02 * k for k in range(601)]
IN = [x for x in COARSE if M(x) > ALPHA]
PIECES = []
for x in IN:
    if PIECES and x - PIECES[-1][1] < 0.03:
        PIECES[-1][1] = x
    else:
        PIECES.append([x, x])


def edge(inside, outside):
    for _ in range(30):
        mid = (inside + outside) / 2
        if M(mid) > ALPHA:
            inside = mid
        else:
            outside = mid
    return inside


PIECES = [[edge(a, a - 0.02), edge(b, b + 0.02)] for a, b in PIECES]
LENGTH = sum(b - a for a, b in PIECES)
assert len(PIECES) == 2 and round(LENGTH, 2) == 1.45, (PIECES, LENGTH)
assert LENGTH < 3 * NORM / ALPHA

ALT = ("Two triangular bumps, at 0 with height 1 and half width 1/4 and at 2 with height 1 and half width 1/2, and "
       "their maximal function, which is larger and falls slowly on both sides. A dashed line at height 0.3; the "
       "two intervals where the maximal function lies above it are thick on the x axis, around -0.24 to 0.24 and "
       "1.52 to 2.48.")


@figure("n6-ldiff-weak-type", size=(FULL, 1.8), aspect="auto", alt=ALT)
def weak(c):
    c.axes(-3, 5, 0, 1.15, xlabel="x", ylabel="", xticks=[-2, 0, 2, 4], yticks=[0.3, 1], origin=(-3, 0),
           zero="", over=0.12)
    c.segment((-3, ALPHA), (5, ALPHA), color="muted", width=0.6, dash="dashed")
    c.label((5, ALPHA), r"\alpha", pos="above left")
    c.function(f, -3, 5, n=800, color="ink", width=1.0)
    c.function(M, -3, 5, n=400, color="accent", width=1.1)
    for a, b in PIECES:
        c.segment((a, 0), (b, 0), color="accent", width=3.0)
