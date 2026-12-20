"""N7, Chapter 3, fig:bop-neumann. The partial sums of the Neumann series for (I - V)^(-1) 1 and their limit e^x.

The partial sum of order N is the sum of V^k 1 = x^k/k! for k <= N, the Taylor polynomial of e^x. The program builds
the partial sums from the recursion t -> V t by the trapezoid rule, checks them against the Taylor polynomials, and
checks the gap e - s_N(1) < 2/(N + 1)! that the caption states.
"""

import math

from mhb.figlib import figure

N = 4000
GRID = [i / N for i in range(N + 1)]


def volterra(values):
    out, s = [0.0], 0.0
    for i in range(1, len(values)):
        s += (values[i - 1] + values[i]) / (2 * N)
        out.append(s)
    return out


def taylor(n):
    return lambda x: sum(x ** k / math.factorial(k) for k in range(n + 1))


term, total = [1.0] * (N + 1), [1.0] * (N + 1)
for n in range(1, 4):
    term = volterra(term)
    total = [a + b for a, b in zip(total, term)]
    assert max(abs(total[i] - taylor(n)(x)) for i, x in enumerate(GRID)) < 1e-6
for n in range(4):
    gap = math.e - taylor(n)(1)
    assert 0 < gap < 2 / math.factorial(n + 1)
    assert all(taylor(n)(x) <= math.exp(x) for x in GRID)

ALT = ("On the interval from 0 to 1, the curve e^x rising from 1 to about 2.72, and four partial sums below it: the "
       "constant 1, the line 1 + x ending at 2, the parabola 1 + x + x squared over 2 ending at 2.5, and the cubic "
       "ending at about 2.67. All start at 1 at x = 0, and each lies closer to e^x than the one before.")


@figure("n7-bop-neumann", size=(3.4, 2.4), aspect="auto", alt=ALT)
def neumann(c):
    c.axes(0, 1.1, 0, 3.0, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 2], over=0.06)
    for n in range(4):
        c.function(taylor(n), 0, 1, n=200, color=f"series{n + 1}", width=0.9, dash="dashed" if n % 2 else "solid")
        c.label((1, taylor(n)(1)), f"N = {n}", pos="right", size="scriptsize", color=f"series{n + 1}", gap=3)
    c.function(math.exp, 0, 1, n=200, color="ink", width=1.3)
    c.label((0.55, math.exp(0.55)), "e^x", pos="above left", size="footnotesize", gap=2)
