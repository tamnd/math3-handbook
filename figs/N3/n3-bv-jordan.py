"""N3, Chapter 12, fig:bv-jordan.

The function f(x) = sin(pi x) + x/2 on [0, 3] (solid), its positive variation p (dashed) and its negative variation n
(dotted), from the Jordan decomposition f = f(0) + p - n with f(0) = 0. Where f rises, p rises with it and n stays
flat; where f falls, n rises. At the end p(3) = 3.79, n(3) = 2.29 and p(3) - n(3) = f(3) = 1.5.

The method: the program computes p and n from the turning points, checks p - n = f on a grid, and checks the values
at 3 against sums over a fine partition.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return math.sin(math.pi * x) + x / 2


T0 = math.acos(-1 / (2 * math.pi)) / math.pi
X = [0.0, T0, 2 - T0, 2 + T0, 3.0]


def pn(x):
    p = n = 0.0
    for i in range(4):
        lo, hi = X[i], min(X[i + 1], x)
        if hi <= lo:
            break
        d = f(hi) - f(lo)
        if i % 2 == 0:
            p += d
        else:
            n -= d
    return p, n


GRID = [3 * i / 600 for i in range(601)]
for x in GRID:
    p, n = pn(x)
    assert abs(p - n - f(x)) < 1e-12 and p >= -1e-15 and n >= -1e-15
P3, N3 = pn(3.0)
assert round(P3, 2) == 3.79 and round(N3, 2) == 2.29
FINE = [3 * i / 30000 for i in range(30001)]
D = [f(FINE[i + 1]) - f(FINE[i]) for i in range(30000)]
assert abs(sum(d for d in D if d > 0) - P3) < 1e-6 and abs(-sum(d for d in D if d < 0) - N3) < 1e-6
ALT = ("Three curves on the interval from 0 to 3. A solid wave f. A dashed curve p that climbs while f climbs and is "
       "flat while f falls, ending at 3.79. A dotted curve n that is flat while f climbs and climbs while f falls, "
       "ending at 2.29.")


@figure("n3-bv-jordan", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def jordan(a):
    a.axes(0, 3.1, -0.5, 4.0, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3])
    a.function(f, 0, 3, n=300, color="series1", width=1.2)
    a.curve([(x, pn(x)[0]) for x in GRID], color="series2", width=1.0, dash="dashed")
    a.curve([(x, pn(x)[1]) for x in GRID], color="series3", width=1.0, dash="dotted")
    a.label((3, f(3)), r"f", pos="right", size="footnotesize", color="series1")
    a.label((3, P3), r"p", pos="right", size="footnotesize", color="series2")
    a.label((3, N3), r"n", pos="right", size="footnotesize", color="series3")
