"""N1, Chapter 13, fig:num-digits. Correct digits of three methods for the root p of x^3 = x + 1.

The root is p = 1.324717957244746. The program runs, in float64: bisection on [1, 2] (the midpoint of each interval),
the fixed point iteration x -> (x + 1)^(1/3) from 1.5, and Newton's method from 1.5. For each step n it plots the
number of correct digits -log10 |x_n - p|, cut at 16, where float64 runs out of digits. Bisection gains about 0.3
digits for each step, the fixed point iteration about 0.72 (the slope -log10 g'(p) with g'(p) = 1/(3p^2) = 0.19), and
Newton doubles the count in each step. The program checks the slopes and the five steps of Newton.
"""

import math

from mhb.figlib import FULL, figure, style

P = 1.324717957244746
CAP = 16.0


def f(x):
    return x ** 3 - x - 1


assert abs(f(P)) < 1e-15


def digits(x):
    e = abs(x - P)
    return CAP if e == 0 else min(CAP, -math.log10(e))


def bisection(n):
    a, b, out = 1.0, 2.0, []
    for _ in range(n + 1):
        m = (a + b) / 2
        out.append(m)
        if f(m) < 0:
            a = m
        else:
            b = m
    return out


def iterate(g, x, n):
    out = [x]
    for _ in range(n):
        x = g(x)
        out.append(x)
    return out


N = 24
BIS = [digits(x) for x in bisection(N)]
FIX = [digits(x) for x in iterate(lambda x: (x + 1) ** (1 / 3), 1.5, N)]
NEW = [digits(x) for x in iterate(lambda x: x - f(x) / (3 * x * x - 1), 1.5, 6)]
assert abs((BIS[24] - BIS[0]) / 24 - math.log10(2)) < 0.06
assert abs((FIX[16] - FIX[4]) / 12 + math.log10(1 / (3 * P * P))) < 0.01
assert NEW[4] > 13 and NEW[5] == CAP and all(b > 1.9 * a for a, b in zip(NEW[1:4], NEW[2:5]))

ALT = ("A plot of correct digits against the step n. The bisection points rise slowly and unevenly, about 8 digits "
       "after 24 steps. The fixed point iteration rises along a straight line to 16 digits after about 20 steps. "
       "Newton's method reaches 16 digits after 5 steps, along a curve that bends upward.")


@figure("n1-newton-error-log", size=(FULL, 2.4), aspect="auto", alt=ALT)
def digits_plot(a):
    a.axes(0, N + 0.5, 0, 17, xlabel="n", ylabel="", xticks=[0, 4, 8, 12, 16, 20, 24],
           yticks=[0, 4, 8, 12, 16])
    a.segment((0, CAP), (N + 0.5, CAP), color="light", width=style.GRID)
    a.polyline(list(enumerate(BIS)), color="muted", width=style.VECTOR, dash="dashed")
    for k, d in enumerate(BIS):
        a.point((k, d), color="muted", r=1.1)
    fix = [(k, d) for k, d in enumerate(FIX)]
    a.polyline(fix, color="ink", width=style.VECTOR)
    for k, d in fix:
        a.point((k, d), color="ink", hollow=True, r=1.2)
    new = list(enumerate(NEW))[:6]
    a.polyline(new, color="accent", width=style.CURVE)
    for k, d in new:
        a.point((k, d), color="accent", r=1.5)
    a.label((5, CAP), "\\text{Newton}", pos="above left", color="accent", size="footnotesize")
    a.label((13, FIX[13]), "\\text{fixed point}", pos="above left", size="footnotesize")
    a.label((21.5, 5.6), "\\text{bisection}", pos="center", color="muted", size="footnotesize")
    a.label((0, 17), "\\text{digits}", pos="right", size="footnotesize", gap=4)
