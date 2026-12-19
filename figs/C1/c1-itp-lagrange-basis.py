"""C1, Chapter 3, fig:itp-lagrange-basis. The Lagrange basis polynomials of the six points 0, 1, ..., 5.

Each l_j(x) = prod_(k != j) (x - k)/(j - k) is 1 at x = j and 0 at the other nodes. The program checks this and that
the six polynomials add up to 1 everywhere, and draws l_2 in the accent colour.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

X = np.arange(6.0)
T = np.linspace(0, 5, 501)


def ell(j, t):
    return np.prod([(t - X[k]) / (X[j] - X[k]) for k in range(6) if k != j], axis=0)


L = [ell(j, T) for j in range(6)]
assert all(abs(ell(j, np.array([X[k]]))[0] - (j == k)) < 1e-14 for j in range(6) for k in range(6))
assert np.abs(sum(L) - 1).max() < 1e-12
LO, HI = min(l.min() for l in L), max(l.max() for l in L)
assert -0.9 < LO < -0.8 and 1.2 < HI < 1.3

ALT = ("A plot over x from 0 to 5 with six thin curves. Each curve is 1 at one of the nodes 0, 1, 2, 3, 4, 5 and 0 at "
       "the other five; between the nodes they swing down to about -0.86 and up to about 1.26, most near the ends. The curve l_2, which is "
       "1 at x = 2, is in the accent colour.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-itp-lagrange-basis", size=(FULL, 2.0), aspect="auto", alt=ALT)
def basis(c):
    halo_axes(c, 0, 5, -0.9, 1.3, xlabel="x", ylabel="", xticks=range(6), yticks=[-0.5, 0, 0.5, 1],
              yticklabels=["-1/2", "", "", "1"], origin=(0, 0), zero="", over=0.15, grid=True)
    for j in range(6):
        if j != 2:
            c.polyline(list(zip(T, L[j])), color="ink", width=style.CTRL)
    c.curve(list(zip(T, L[2])), color="accent", width=style.CURVE)
    c.label((2, 1.0), r"\ell_2", pos="above right", color="accent", size="footnotesize")
    for x in X:
        c.point((x, 1.0), r=1.2, color="muted")
