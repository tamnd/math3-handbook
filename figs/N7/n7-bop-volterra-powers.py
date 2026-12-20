"""N7, Chapter 3, fig:bop-volterra-powers. The functions V^n 1 = x^n/n! for n = 0, ..., 5.

The program applies the Volterra operator n times to the constant 1 by the trapezoid rule on a fine grid, and checks
the result against x^n/n!. It also checks that the values 1/n! at x = 1 fall below 2^(-n) from n = 4 on, and below
any fixed geometric sequence later.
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


u = [1.0] * (N + 1)
for n in range(6):
    assert max(abs(u[i] - x ** n / math.factorial(n)) for i, x in enumerate(GRID)) < 1e-6
    u = volterra(u)
assert all(1 / math.factorial(n) < 2.0 ** (-n) for n in range(4, 30))
assert all(1 / math.factorial(n) < 0.1 ** n for n in range(25, 40))

ALT = ("On the interval from 0 to 1, six curves that start at 0, except the first. The constant 1, the line x, and "
       "the curves x squared over 2, x cubed over 6, x to the fourth over 24 and x to the fifth over 120. At x = 1 "
       "they end at 1, 1, 1/2, 1/6, 1/24 and 1/120, and the last two are close to the axis over most of the "
       "interval.")

COLORS = ["ink", "series1", "series2", "series3", "series4", "series5"]


def power(n):
    return lambda x: x ** n / math.factorial(n)


@figure("n7-bop-volterra-powers", size=(3.4, 2.4), aspect="auto", alt=ALT)
def volterra_powers(c):
    c.axes(0, 1.3, 0, 1.15, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06)
    for n in range(6):
        c.function(power(n), 0, 1, n=200, color=COLORS[n], width=1.0)
    c.label((0.3, 1), "n = 0", pos="above", size="scriptsize", color=COLORS[0], gap=1.5)
    c.label((0.6, 0.6), "n = 1", pos="above left", size="scriptsize", color=COLORS[1], gap=1.5)
    c.label((1, 0.5), "n = 2", pos="right", size="scriptsize", color=COLORS[2], gap=3)
    c.label((1, 1 / 6), "n = 3", pos="right", size="scriptsize", color=COLORS[3], gap=3)
    c.label((1, 0.095), "n = 4", pos="right", size="scriptsize", color=COLORS[4], gap=3)
    c.label((1, 0.03), "n = 5", pos="right", size="scriptsize", color=COLORS[5], gap=3)
