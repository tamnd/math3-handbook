"""C1, Chapter 3, fig:itp-lebesgue. The Lebesgue functions of 10 equispaced and 10 Chebyshev points of [-1, 1].

The Lebesgue function is lambda(x) = sum_j |l_j(x)|; it is 1 at each node. The program computes it by the barycentric
formula and checks the two Lebesgue constants, the largest values, against the Go test: 17.8486 for the equispaced
points (in the end gaps) and 2.3619 for the Chebyshev points cos(j pi/9).
"""

import math

import numpy as np

from _itp import chebyshev, equispaced, lebesgue, lebesgue_fn, weights
from mhb.figlib import FULL, figure, style

N = 9
XE, XC = equispaced(N), np.sort(chebyshev(N))
T = np.linspace(-1, 1, 4001)
VE, VC = lebesgue_fn(XE, weights(XE), T), lebesgue_fn(XC, weights(XC), T)
assert abs(lebesgue(XE) - 17.8486) < 2e-3 and abs(lebesgue(XC) - 2.36186) < 2e-4
assert abs(T[VE.argmax()]) > 0.85

ALT = ("A plot over x from -1 to 1 with heights from 0 to 18. Both curves touch 1 at their own nodes. The black curve, "
       "for 10 equally spaced points, has arches of height 2 to 4.4 in the inner gaps and tall arches in the two end "
       "gaps, reaching about 17.8. The accent curve, for 10 Chebyshev points, stays between 1 and about 2.4 everywhere.")


@figure("c1-itp-lebesgue", size=(FULL, 2.1), aspect="auto", alt=ALT)
def leb(c):
    c.axes(-1, 1, 0, 19, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[1, 5, 10, 15],
           yticklabels=["1", "5", "10", "15"], origin=(-1, 0), zero="", over=0.06, grid=True)
    c.polyline(list(zip(T[::2], VE[::2])), color="ink", width=style.VECTOR)
    c.polyline(list(zip(T[::2], VC[::2])), color="accent", width=style.VECTOR)
    for x in XE:
        c.point((x, 1), r=1.2)
    c.label((-0.75, 12), r"\text{equispaced}", pos="right", size="footnotesize")
    c.label((0.0, 2.5), r"\text{Chebyshev}", pos="above", size="footnotesize", color="accent")
