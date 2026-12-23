"""C1, Chapter 3, fig:itp-node-polynomial. The size of the node polynomial for 12 equispaced and 12 Chebyshev points.

The node polynomial l(x) = (x - x_0) ... (x - x_11) is evaluated on [-1, 1] for the equispaced points and for the
Chebyshev points cos(j pi/11). The plot shows log10 |l(x)|. The program checks that the largest value for the
equispaced points is near the ends and more than 50 times the value near 0, and that for the Chebyshev points the
largest value is 2^(1 - n) = 2^-10 (attained at 0 by (x^2 - 1) U_10(x)/2^10, up to 1%).
"""

import math

import numpy as np

from _itp import chebyshev, equispaced
from mhb.figlib import FULL, figure, style

N = 11
T = np.linspace(-1, 1, 20001)


def node(x, t):
    return np.prod(t[:, None] - x[None, :], axis=1)


LE, LC = np.abs(node(equispaced(N), T)), np.abs(node(chebyshev(N), T))
mid = np.abs(T) < 0.1
assert LE.max() > 50 * LE[mid].max() and abs(T[LE.argmax()]) > 0.85
assert abs(LC.max() / 2.0 ** (1 - N) - 1) < 0.01


def logs(v):
    return [(t, math.log10(max(y, 1e-9))) for t, y in zip(T[::10], v[::10])]


ALT = ("A plot over x from -1 to 1 of the size of the node polynomial on a scale of powers of ten from 10^-7 to "
       "10^-2. The black curve, for 12 equally spaced points, dips to 0 at each point; its arches are low in the "
       "middle, near 3 times 10^-5, and rise to about 6 times 10^-3 in the end gaps. The accent curve, for 12 Chebyshev points, has "
       "arches near 10^-3 in the middle that get lower toward the ends, about 2 times 10^-4 in the end gaps.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-itp-node-polynomial", size=(FULL, 2.1), aspect="auto", alt=ALT)
def nodep(c):
    halo_axes(c, -1, 1, -7, -2, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-7, -6, -5, -4, -3, -2],
              yticklabels=["10^{-7}", "", "10^{-5}", "", "10^{-3}", ""], origin=(-1, -7), zero="", over=0.06, grid=True)
    c.polyline(logs(LE), color="ink", width=style.VECTOR)
    c.polyline(logs(LC), color="accent", width=style.VECTOR)
    c.label((-0.93, math.log10(LE.max())), r"\text{equispaced}", pos="right", size="footnotesize")
    c.label((0.05, math.log10(2.0 ** (1 - N))), r"\text{Chebyshev}", pos="above", size="footnotesize",
            color="accent")
    c.view(-1.2, 1.15, -7.3, -1.7)
