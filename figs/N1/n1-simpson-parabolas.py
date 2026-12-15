"""N1, Chapter 13, fig:num-simpson. Simpson's rule: parabolas through three points, for 1/x on [1/2, 5/2].

(a) S_2: one parabola through the values at 1/2, 3/2 and 5/2; it misses the graph by up to 0.24, and
S_2 = 76/45 = 1.6889. (b) S_4: two parabolas, one on each pair of panels; they miss the graph by less than 0.1,
and S_4 = 1.6222. The integral is ln 5 = 1.6094. The program fits each parabola by the Lagrange formula, checks that
it passes through its three points, checks that its integral is (h/3)(f_0 + 4 f_1 + f_2), and checks the values.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

A, B = F(1, 2), F(5, 2)


def f(x):
    return 1 / x


def parabola(x0, h):
    """The parabola through (x0 + j h, f(x0 + j h)) for j = 0, 1, 2, in Lagrange form."""
    ys = [f(x0 + j * h) for j in range(3)]

    def p(x):
        t = (x - x0) / h
        return ys[0] * (t - 1) * (t - 2) / 2 - ys[1] * t * (t - 2) + ys[2] * t * (t - 1) / 2
    return p, ys


def simpson(n):
    h = (B - A) / n
    total, pieces = F(0), []
    for k in range(0, n, 2):
        p, ys = parabola(A + k * h, h)
        assert all(p(A + (k + j) * h) == ys[j] for j in range(3))
        total += h / 3 * (ys[0] + 4 * ys[1] + ys[2])
        pieces.append((A + k * h, A + (k + 2) * h, p))
    return total, pieces


S2, P2 = simpson(2)
S4, P4 = simpson(4)
assert S2 == F(76, 45) and abs(float(S4) - 1.6222) < 1e-4
# the integral of the parabola over its two panels, by a fine midpoint sum, agrees with the weights 1, 4, 1
lo, hi, p = P2[0]
mid = sum(p(lo + (k + F(1, 2)) * (hi - lo) / 400) for k in range(400)) * (hi - lo) / 400
assert abs(float(mid - S2)) < 1e-5


def gap(pieces):
    return max(abs(float(p(lo + (hi - lo) * k / 200) - f(lo + (hi - lo) * k / 200))) for lo, hi, p in pieces
               for k in range(201))


assert 0.23 < gap(P2) < 0.24 and 0.09 < gap(P4) < 0.1

ALT = ("Two panels with the graph of 1 over x from one half to five halves. Left: one parabola through three "
       "marked points of the graph, which departs visibly from the graph between them. Right: two parabolas, "
       "each through three marked points, which almost cover the graph.")


@figure("n1-simpson-parabolas", size=(FULL, 2.0), panels=2, share=True, aspect="auto", alt=ALT)
def simpson_fig(a, b):
    for cv, n, pieces in ((a, 2, P2), (b, 4, P4)):
        cv.axes(0.3, 2.65, 0, 2.15, xlabel="x", ylabel="", xticks=[0.5, 1.5, 2.5], yticks=[1, 2],
                origin=(0.3, 0), zero="")
        for lo, hi, p in pieces:
            xs = [float(lo + (hi - lo) * k / 80) for k in range(81)]
            cv.region([(float(lo), 0)] + [(x, float(p(F(x)))) for x in xs] + [(float(hi), 0)], color="accent")
            cv.curve([(x, float(p(F(x)))) for x in xs], color="accent", width=style.VECTOR)
            cv.segment((float(hi), 0), (float(hi), float(f(hi))), color="accent", width=style.CONSTR)
        cv.function(lambda x: 1 / x, 0.45, 2.6, color="ink", width=style.CURVE)
        h = (B - A) / n
        for k in range(n + 1):
            x = A + k * h
            cv.point((float(x), float(f(x))), r=1.4)
        cv.caption = f"$S_{n}$"
