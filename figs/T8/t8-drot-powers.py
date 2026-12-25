"""T8, Chapter 8, fig:drot-powers. The distance from (3/2)^n to the nearest integer for 1 <= n <= 200.

The program computes the distances as r / 2^n with integers and checks the statements of the caption.
"""

from fractions import Fraction as F
from math import log10

from mhb.figlib import figure

DIST = {}
for n in range(1, 201):
    r = 3**n % 2**n
    DIST[n] = F(min(r, 2**n - r), 2**n)
LEAST = min(DIST, key=DIST.get)
assert LEAST == 163 and f"{float(DIST[163]):.4f}" == "0.0045"
assert [n for n in DIST if DIST[n] < F(3, 4) ** n] == [1, 2, 3, 4, 7]
assert all(DIST[n] >= F(1, 2**n) for n in DIST) and sum(d > F(1, 20) for d in DIST.values()) > 150
assert all(F(3**k % 2**k, 2**k) <= 1 - F(3, 4) ** k for k in range(2, 201))

ALT = ("A plot over n from 1 to 200 with a logarithmic vertical axis from 0.001 to 1. The 200 points lie between 0.0045 and 0.5, most of "
       "them above 0.05, without a visible order. The point at n = 163 is the lowest. Two curves fall steeply at the left edge: 2^-n "
       "leaves the picture near n = 10, and (3/4)^n near n = 24.")


@figure("t8-drot-powers", size=(5.2, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-22, 214, -3.32, 0.2)
    c.axes(0, 206, -3, 0.08, xlabel="n", ylabel="", xticks=[50, 100, 150, 200], yticks=[-3, -2, -1, 0],
           yticklabels=["0.001", "0.01", "0.1", "1"], origin=(0, -3), zero="", over=2)
    c.path([(0, 0), (3 / log10(2), -3)], color="muted", width=0.9)
    c.path([(0, 0), (3 / log10(4 / 3), -3)], color="series2", width=0.9)
    for n, d in DIST.items():
        c.point((n, log10(d)), color="series1", r=0.95)
    c.label((3 / log10(2) - 0.6, -2.72), "2^{-n}", pos="right", color="muted", size="scriptsize")
    c.label((3 / log10(4 / 3) - 1.5, -2.72), "(3/4)^n", pos="right", color="series2", size="footnotesize")
    c.label((163, log10(DIST[163])), "n = 163", pos="below", color="series1", size="footnotesize")
