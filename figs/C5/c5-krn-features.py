"""C5, Chapter 11, fig:krn-features. The Gaussian kernel k(x, 0) = exp(-t^2 / 2) of width 1 at the points x = (t, 0)
of the plane, and its estimates z(x) . z(0) by D = 10, 100 and 1000 random Fourier features (seed 20261225, the
first D frequencies of one stream). On the 300 simulated rings the largest error over all pairs is 0.916, 0.327 and
0.095, and 0.034 with D = 10000. The program checks these numbers and the range of the curves."""

import numpy as np

from _krn import RFF_SEED, features, gauss, rff, ring_data
from mhb.figlib import FULL, figure

T = np.linspace(0, 4, 201)
P = np.column_stack([T, np.zeros_like(T)])
EST = {}
for D in (10, 100, 1000):
    W, b = rff(RFF_SEED, D, 2, 1.0)
    EST[D] = features(P, W, b) @ features(np.zeros((1, 2)), W, b)[0]
X, _ = ring_data()
K = gauss(X, X, 1.0)
ERR = {}
for D in (10, 100, 1000, 10000):
    W, b = rff(RFF_SEED, D, 2, 1.0)
    Z = features(X, W, b)
    ERR[D] = np.abs(Z @ Z.T - K).max()
assert [round(ERR[D], 3) for D in (10, 100, 1000, 10000)] == [0.916, 0.327, 0.095, 0.034]
LO, HI = min(v.min() for v in EST.values()), max(v.max() for v in EST.values())
assert -1.0 < LO and HI < 1.2
assert max(abs(EST[1000] - np.exp(-T ** 2 / 2))) < 0.05 and round(EST[10].min(), 2) == -0.85
assert 0.06 < min(EST[100] - np.exp(-T ** 2 / 2)) and max(EST[100] - np.exp(-T ** 2 / 2)) < 0.14
assert all(max(EST[D][T >= 2.8]) < 0.4 for D in EST)      # the key is clear of the curves

ALT = ("A bell-shaped curve falling from 1 at t = 0 to nearly 0 at t = 4, and three estimates of it. The estimate "
       "with 10 features wanders far from the curve and falls to about -0.85. The one with 100 features keeps the "
       "shape but lies 0.07 to 0.13 above the curve. The one with 1000 features lies close to it. A key at the upper "
       "right names the four lines.")


@figure("c5-krn-features", size=(FULL, 2.4), aspect="auto", alt=ALT)
def rff_figure(c):
    c.axes(0, 4.2, -1.0, 1.2, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[-1, -0.5, 0.5, 1],
           zero="", over=0.15)
    c.curve(list(zip(T, np.exp(-T ** 2 / 2))), color="ink", width=1.2)
    for n, D in enumerate((10, 100, 1000)):
        c.curve(list(zip(T, EST[D])), color=f"series{n + 1}", width=0.8, dash=["dotted", "dashed", "solid"][n])
    # a key in the empty upper right part
    rows = [(r"e^{-t^2/2}", "ink", "solid", 1.2)] + [
        (rf"D = {D}", f"series{n + 1}", ["dotted", "dashed", "solid"][n], 0.8) for n, D in enumerate((10, 100, 1000))]
    for k, (text, col, dash, w) in enumerate(rows):
        y = 1.05 - 0.17 * k
        c.segment((2.9, y), (3.3, y), color=col, width=w, dash=dash)
        c.label((3.3, y), text, pos="right", color=col, size="scriptsize")
