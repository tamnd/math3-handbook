"""A20, Chapter 8, fig:macd-pentagonal. The exponents g(j) = j(3j - 1)/2 of Euler's identity for |j| <= 5, as
points (j, g(j)) on the parabola y = x(3x - 1)/2, filled for the sign + (j even) and hollow for the sign - (j odd).
Checked: the values, that they are distinct, that g(-j) = g(j) + j, and that the product prod (1 - q^n) has the
coefficient (-1)^j at q^g(j) and 0 elsewhere up to q^40. The curve ends where it meets the top edge y = 42."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402


def g(j):
    return j * (3 * j - 1) // 2


J = range(-5, 6)
assert [g(j) for j in J] == [40, 26, 15, 7, 2, 0, 1, 5, 12, 22, 35]
assert len({g(j) for j in range(-40, 41)}) == 81
assert all(g(-j) == g(j) + j for j in range(60))
phi = [1] + [0] * 40
for n in range(1, 41):
    for k in range(40, n - 1, -1):
        phi[k] -= phi[k - n]
want = [0] * 41
for j in J:
    want[g(j)] = (-1) ** (j % 2)
assert phi == want

TOP = 42.0
X0 = (1 - math.sqrt(1 + 24 * TOP)) / 6   # the two roots of x(3x - 1)/2 = TOP
X1 = (1 + math.sqrt(1 + 24 * TOP)) / 6
assert abs(X0 * (3 * X0 - 1) / 2 - TOP) < 1e-9 and abs(X1 * (3 * X1 - 1) / 2 - TOP) < 1e-9

ALT = ("Axes with j from -6 to 6 across and the exponent from 0 to 42 up. A parabola y = x(3x - 1)/2 with eleven "
       "points on it at j = -5, ..., 5, the point at j = 0 is the origin, and the others are marked with their heights 40, 26, 15, 7, 2, 1, 5, 12, 22, 35. Points with "
       "j even are filled and points with j odd are hollow. The left branch is a little higher than the right.")


@figure("a20-macd-pentagonal", size=(FULL, 2.8), panels=1, aspect="auto", alt=ALT)
def draw(c):
    c.view(-6.8, 6.8, -4.0, 45.0)
    c.axes(-6, 6, -1, TOP, xlabel="j", ylabel="", xticks=(-4, -2, 2, 4), yticks=(10, 20, 30, 40))
    c.curve([(X0 + (X1 - X0) * k / 300, (X0 + (X1 - X0) * k / 300) * (3 * (X0 + (X1 - X0) * k / 300) - 1) / 2)
             for k in range(301)], color="muted", width=0.6)
    for j in J:
        p = (j, g(j))
        c.point(p, r=2.2, hollow=(j % 2 != 0))
        if j == 0:
            continue   # the point at the origin needs no label, and a label there would touch the axes
        pos = {1: "above right", -1: "above left"}.get(j, "right" if j > 0 else "left")
        c.label(p, str(g(j)), pos=pos, size="scriptsize", halo=True)
