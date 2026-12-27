"""C7, Chapter 1, fig:gopt-growth. The number of the tours of n towns and three polynomials on a logarithmic scale.

The number of the tours is (n-1)!/2 for n from 3 to 15. The program checks where the tours pass the polynomials: n^2 at
n = 6, n^3 at n = 7 and n^5 at n = 10."""

import math

from mhb.figlib import WIDE, figure

NS = range(3, 16)
TOURS = {n: math.factorial(n - 1) // 2 for n in range(3, 30)}
for k, first in ((2, 6), (3, 7), (5, 10)):
    assert min(n for n in TOURS if TOURS[n] > n**k) == first
    assert all(TOURS[n] > n**k for n in TOURS if n >= first)
assert TOURS[8] == 2520 and TOURS[11] == 1814400
lg = math.log10

ALT = ("A plot with n from 3 to 15 and a logarithmic scale from 1 to 10^11. The solid line with dots, the number of the "
       "tours, starts at 1 for n = 3, has the values 2520 at n = 8 and 1814400 at n = 11, and reaches 4.4 times 10^10 "
       "at n = 15. The three curves n^2 (dotted), n^3 (dashed) and n^5 (thin solid) are above it at first and end at "
       "225, 3375 and 759375. The tours pass them at n = 6, n = 7 and n = 10.")


@figure("c7-gopt-growth", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def growth(c):
    c.view(2.2, 17.2, -1.0, 11.6)
    c.axes(3, 15, 0, 11, xlabel="n", ylabel="", origin=(3, 0), zero="", xticks=[3, 5, 7, 9, 11, 13, 15],
           yticks=[0, 2, 4, 6, 8, 10], yticklabels=["1", "10^2", "10^4", "10^6", "10^8", "10^{10}"])
    xs = [3 + i / 10 for i in range(121)]
    for k, dash, w, col in ((2, "dotted", 1.2, "series2"), (3, "dashed", 1.0, "series3"), (5, "solid", 0.6, "series4")):
        c.polyline([(x, k * lg(x)) for x in xs], color=col, width=w, dash=dash)
        c.label((15, k * lg(15)), f"n^{k}", pos="right", color=col)
    pts = [(n, lg(TOURS[n])) for n in NS]
    c.polyline(pts, color="series1", width=1.2)
    for p in pts:
        c.point(p, color="series1", r=1.6)
    c.text((13.6, 10.0), "tours", pos="left", color="series1")
