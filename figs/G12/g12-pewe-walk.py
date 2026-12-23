"""G12, Chapter 7, fig:pewe-walk.

The walk with turns by 90 degrees for n = 2, ..., 7 on a logarithmic scale: the bound sqrt(B_n)/2 (squares), the true
distance in total variation (dots), and the lower bound 3^(-n)/2 (circles).

The program computes the true distance from the character series by a sum over angles, compares it for n = 2 and 3 with
the exact densities, and checks the order of the three numbers and the printed values.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M = 40000
T = (np.arange(M) + 0.5) / M * math.pi
HAAR = (1 - np.cos(T)) / math.pi


def distance(p):
    return np.abs(p - HAAR).mean() * math.pi / 2


def series(n, L=200):
    s = np.zeros(M)
    for l in range(L + 1):
        r = math.sin((2 * l + 1) * math.pi / 4) / math.sin(math.pi / 4) / (2 * l + 1)
        s += (2 * l + 1) * r ** n * np.sin((2 * l + 1) * T / 2) / np.sin(T / 2)
    return s * HAAR


NS = range(2, 8)
UP = [math.sqrt(sum((2 * l + 1.0) ** (2 - 2 * n) for l in range(1, 200000))) / 2 for n in NS]
TRUE = [distance(np.sin(T / 2) / 2), distance(math.sqrt(2) / 4 * np.minimum(T, math.pi / 2) * np.sin(T / 2))]
assert abs(TRUE[1] - distance(series(3))) < 1e-4
TRUE += [distance(series(n)) for n in range(4, 8)]
LOW = [3.0 ** -n / 2 for n in NS]
assert all(a < b < c for a, b, c in zip(LOW, TRUE, UP))
for got, want in ((UP, (0.2417, 0.0606, 0.0190, 0.0062)), (TRUE, (0.1154, 0.0537, 0.0143, 0.0054)),
                  (LOW, (0.0556, 0.0185, 0.0062, 0.0021))):
    assert all(abs(g - w) < 5.1e-5 for g, w in zip(got, want))
ALT = ("Three falling rows of marks for 2 to 7 turns on a logarithmic scale, almost on parallel lines. The squares are "
       "above, the dots are close below them, and the circles are lowest.")
X, Y = 1.35, 1.05


@figure("g12-pewe-walk", size=(0.9 * FULL, 2.6), alt=ALT)
def picture(c):
    def P(n, d):
        return (X * (n - 1.5), Y * (math.log10(d) + 4))
    for e in (1, 2, 3):
        c.path([(0, Y * e), (X * 6, Y * e)], color="light", width=0.5, layer=0)
    c.axes(0, X * 6, 0, Y * 4, xlabel="n", ylabel="", xticks=[X * (n - 1.5) for n in NS], xticklabels=[str(n) for n in NS],
           yticks=[0, Y, 2 * Y, 3 * Y, 4 * Y], yticklabels=[r"10^{-4}", r"10^{-3}", r"10^{-2}", r"10^{-1}", "1"], over=0.3)
    for row, color in ((UP, "ink"), (TRUE, "accent"), (LOW, "muted")):
        c.path([P(n, d) for n, d in zip(NS, row)], color=color, width=0.6, dash="solid" if row is TRUE else "dotted")
    s = 0.075
    for n, u, t, w in zip(NS, UP, TRUE, LOW):
        x, y = P(n, u)
        c.path([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], closed=True, color="ink", width=0.9)
        c.point(P(n, t), color="accent", r=2.0)
        c.point(P(n, w), color="ink", hollow=True, r=2.0)
    c.label(P(2, UP[0]), r"\frac12\sqrt{B_n}", pos="above right", gap=5, box=(1.0, 0.55))
    c.label(P(5, LOW[3]), r"\frac12 \cdot 3^{-n}", pos="below left", gap=5, box=(1.1, 0.5))
