"""C17, Chapter 11, fig:scbr-moment. The standard normal density p against q(t) = exp(-(t + 1)) on [-1, oo).

Both have the mean 0 and the variance 1. The program finds the zeros b < c of p - q on (-1, oo) by bisection, and it
checks on a grid that p - q has the signs +, -, +, - on (-oo, -1), (-1, b), (b, c), (c, oo), and that
(t + 1)(t - b)(t - c) has the opposite sign on each piece, as in the proof of lem:scbr-third-moment.
"""

import math

import numpy as np

from mhb.figlib import figure


def p(t):
    return math.exp(-t * t / 2) / math.sqrt(2 * math.pi)


def q(t):
    return math.exp(-(t + 1)) if t >= -1 else 0.0


def zero(lo, hi):
    for _ in range(100):
        m = (lo + hi) / 2
        if (p(lo) - q(lo)) * (p(m) - q(m)) <= 0:
            hi = m
        else:
            lo = m
    return (lo + hi) / 2


B = zero(-0.5, 1.0)
C = zero(1.0, 4.0)
assert p(-0.5) < q(-0.5) and p(1.0) > q(1.0) and p(4.0) < q(4.0)
for t in np.linspace(-4, 8, 2401):
    d = p(t) - q(t)
    cub = (t + 1) * (t - B) * (t - C)
    if min(abs(t + 1), abs(t - B), abs(t - C)) > 1e-6:
        want = 1 if (t < -1 or B < t < C) else -1
        assert np.sign(d) == want and np.sign(cub) == -want, t

ALT = ("Two density curves over t from -3.5 to 4. The bell curve p is centred at 0. The curve q is 0 to the left "
       "of t = -1, jumps up to 1 at -1, and decreases from there. Dashed vertical lines mark t = -1, b and c, where "
       "the curves cross. The signs of p - q are written between them: plus left of -1, minus between -1 and b, plus "
       "between b and c, and minus right of c.")


@figure("c17-scbr-moment", size=(3.8, 2.3), aspect="auto", alt=ALT)
def moment(a):
    a.view(-3.9, 4.6, -0.2, 1.25)
    a.axes(-3.5, 4.0, 0, 1.0, xlabel="t", ylabel="", xticks=(-3, -1, 1, 3), yticks=(1,), over=0.3)
    a.function(p, -3.5, 4.0, color="accent")
    a.curve([(t, q(t)) for t in np.linspace(-1, 4.0, 200)], color="ink", width=1.0)
    a.segment((-3.5, 0), (-1, 0), color="ink", width=1.0)
    a.point((-1, 1.0), color="ink")
    a.point((-1, 0), color="ink", hollow=True)
    for t, s in ((-1, None), (B, "b"), (C, "c")):
        a.segment((t, 0), (t, 1.05), color="muted", width=0.5, dash="dashed")
        if s:
            a.label((t, 0), s, pos="below", gap=3, size="small")
    for t, s in ((-2.2, "+"), (-0.55, "-"), (0.6 * B + 0.4 * C, "+"), (3.2, "-")):
        a.label((t, 0.12), s, pos="center", size="small")
    a.label((0, p(0)), "p", pos="above right", gap=2, size="small")
    a.label((-0.75, q(-0.75)), "q", pos="right", gap=3, size="small")
