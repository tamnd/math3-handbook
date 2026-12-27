"""G16, Chapter 2, fig:darb-chart. The Darboux chart Q = q, P = (1 + q^2) p of the form (1 + q^2) dq ^ dp.

(a) The curves on which Q or P is a multiple of 1/2, in the plane of q and p. (b) The same lines in the plane of Q and
P. The program computes the area of each cell on the left for the form and asserts that it is 1/4.
"""

import math

import numpy as np

from mhb.figlib import figure, style

G = np.arange(-3, 4) / 2
u, w = np.polynomial.legendre.leggauss(20)


def low(P, q):
    return P / (1 + q * q)


for i in range(6):
    q = G[i] + (u + 1) / 4
    for j in range(6):
        usual = low(G[j + 1], q) - low(G[j], q)
        assert math.isclose(float(np.sum(w * (1 + q * q) * usual)) / 4, 0.25, abs_tol=1e-12)

ALT = ("Two panels. Left, a grid with vertical lines and with curves that are far apart near the vertical axis and "
       "come together at the left and right edges. Right, a grid of equal squares. One cell near the axis and one cell "
       "at the edge are shaded in both panels.")


@figure("g16-darb-chart", size=(5.0, 2.7), panels=2, alt=ALT)
def chart(a, b):
    q = np.linspace(-1.5, 1.5, 121)
    for c, bend, names in ((a, True, ("q", "p")), (b, False, ("Q", "P"))):
        c.view(-1.75, 2.0, -1.7, 2.05)

        def m(Q, P):
            Q, P = np.broadcast_arrays(np.asarray(Q, float), np.asarray(P, float))
            return np.array([Q, low(P, Q) if bend else P]).T

        for (i, j), col in (((3, 4), "series3"), ((5, 4), "series2")):
            s = np.linspace(G[i], G[i + 1], 31)
            c.region(np.concatenate([m(s, G[j]), m(s[::-1], G[j + 1])]), color=col, k=0.65)
        for v in G:
            c.path(m(v, np.array([-1.5, 1.5])), color="series3", width=0.8)
            c.path(m(q, v) if bend else m(np.array([-1.5, 1.5]), v), color="series1", width=0.8)
        c.axes(-1.5, 1.5, -1.5, 1.5, xlabel=names[0], ylabel=names[1], xticks=(), yticks=(), over=0.3, zero="")
