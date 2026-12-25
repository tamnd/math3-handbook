"""A2, Chapter 3, fig:dual-lagrange-basis. The Lagrange polynomials for the nodes 0, 1, 2, 3.

l_i is the polynomial of degree 3 with l_i(i) = 1 and l_i(k) = 0 for the other nodes k. The four of them are the basis
of the polynomials of degree at most 3 that is dual to the four evaluations at the nodes. The program checks the
values at the nodes, that l_0 = 1 - 11x/6 + x^2 - x^3/6 (the value in the Go tests), and that the l_i add up to 1.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

T = [0, 1, 2, 3]
COLS = ["series1", "series2", "series3", "series4"]


def lag(i):
    def f(x):
        p = 1.0
        for k in T:
            if k != i:
                p *= (x - k) / (T[i] - k)
        return p
    return f


for i in range(4):
    for k in T:
        assert abs(lag(i)(k) - (1.0 if k == T[i] else 0.0)) < 1e-12
xs = np.linspace(-0.3, 3.3, 37)
assert np.allclose(lag(0)(xs), 1 - 11 * xs / 6 + xs**2 - xs**3 / 6)
assert np.allclose(sum(lag(i)(xs) for i in range(4)), 1.0)

ALT = ("Four cubic curves over the interval from 0 to 3, one in each colour. The curve l i passes through the point "
       "(i, 1) and through the points (k, 0) at the three other nodes. The four points at height 1 are marked, and "
       "the nodes 0, 1, 2, 3 are marked on the x axis.")


@figure("a2-dual-lagrange-basis", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def lagrange(c):
    c.axes(-0.4, 3.5, -0.5, 1.3, xlabel="x", ylabel="y", xticks=(1, 2, 3), yticks=(1,),
           xticklabels=["1", "2", ""], zero="")
    # Two curves pass close to the 0 below left of the origin, so it gets a halo.
    c.label((0, 0), "0", pos="below left", size="footnotesize", halo=True)
    # Three curves cross the axis at 3, so the label 3 goes below right of its tick, in a gap between them.
    c.label((3, 0), "3", pos="below right", gap=3.5, size="footnotesize")
    pos = ["above right", "above left", "above left", "right"]
    for i in range(4):
        c.function(lag(i), -0.25, 3.25, color=COLS[i], width=style.CURVE)
        c.point((T[i], 1.0), color=COLS[i], r=2.0)
        c.label((T[i], 1.0), f"l_{i}", pos=pos[i], color=COLS[i])
    for k in T:
        c.point((k, 0.0), color="ink", r=1.6)
