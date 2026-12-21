"""N4, Chapter 6, fig:frob-hermite. The Hermite functions H_n(t) exp(-t^2/2) / sqrt(2^n n!) for n = 0 to 3.

H_n comes from the recurrence eq:frob-hermite-recurrence with the leading coefficient 2^n. The program checks
H_0 to H_4 against the list of the text, that u = H_n exp(-t^2/2) solves -u'' + t^2 u = (2n + 1) u by central
differences to 1e-6, that the n-th function has n zeros, and that the integrals of the products of the drawn
functions are 0 and sqrt(pi) to 1e-9 (trapezoidal rule on [-10, 10]).
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style


def hermite(n):
    a = [0.0] * (n + 1)
    a[n % 2] = 1.0
    for k in range(n % 2, n - 1, 2):
        a[k + 2] = 2 * (k - n) * a[k] / ((k + 2) * (k + 1))
    s = 2 ** n / a[n]
    return [c * s for c in a]


assert hermite(2) == [-2.0, 0.0, 4.0] and hermite(3) == [0.0, -12.0, 0.0, 8.0]
assert hermite(4) == [12.0, 0.0, -48.0, 0.0, 16.0]


def u(n, t):
    return np.polyval(hermite(n)[::-1], t) * np.exp(-t * t / 2) / math.sqrt(2 ** n * math.factorial(n))


for n in range(4):
    for t in np.linspace(-4, 4, 33):
        h = 1e-4
        d2 = (u(n, t + h) - 2 * u(n, t) + u(n, t - h)) / (h * h)
        assert abs(-d2 + t * t * u(n, t) - (2 * n + 1) * u(n, t)) < 1e-6
G = np.linspace(-10, 10, 20001)
for m in range(4):
    for n in range(4):
        val = np.trapezoid(u(m, G) * u(n, G), G)
        assert abs(val - (math.sqrt(math.pi) if m == n else 0.0)) < 1e-9
TS = np.linspace(-4.5, 4.5, 900)
for n in range(4):
    y = u(n, TS)
    assert int(np.sum(y[:-1] * y[1:] < 0)) == n

ALT = ("Four bell-like curves over t from minus 4.5 to 4.5, all decaying to 0 at both ends. The first is a positive "
       "bell, the second is odd with one zero at 0, the third is even with two zeros, and the fourth is odd with "
       "three zeros.")
H_IN = 2.3
COLORS = ["series1", "series2", "series3", "series4"]
DASH = ["solid", "dashed", "solid", "dashed"]


@figure("n4-frob-hermite", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def hermite_fig(c):
    c.view(-4.9, 5.0, -1.12, 1.05)
    c.axes(-4.6, 4.7, -0.95, 0.95, xlabel="t", ylabel="u", xticks=[-4, -2, 2, 4], yticks=[-0.5, 0.5], halo=True)
    for n in range(4):
        c.path([(float(t), float(y)) for t, y in zip(TS, u(n, TS))], color=COLORS[n], width=style.VECTOR,
               dash=DASH[n])
    for n, (t, pos) in enumerate([(0.0, "above"), (-1.0, "below"), (-1.6, "above left"), (-2.6, "below left")]):
        c.label((t, float(u(n, t))), f"n = {n}", pos=pos, color=COLORS[n], size="footnotesize", math=True)
