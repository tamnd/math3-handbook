"""N12, Chapter 8, fig:essp-coulomb. The levels of -Delta - 1/|x| crowd under the essential spectrum [0, infinity).

The eigenvalues of -Delta - 1/|x| on L^2(R^3) are -1/(4k^2) with multiplicity k^2. (a) The potential -1/r with the
levels for k = 1, ..., 8, each drawn from r = 0 to its turning point 4k^2 (cut at the edge of the panel). (b) The
levels as dots on the energy axis, with [0, infinity) thick. The program checks the radial equation
-(u'' + 2u'/r) - u/r = E u for u = e^(-r/2), E = -1/4 and for u = (1 - r/4) e^(-r/4), E = -1/16 by centred
differences, and that the multiplicities k^2 count the pairs (l, m) with 0 <= l < k and |m| <= l.
"""

import numpy as np

from mhb.figlib import FULL, figure

H = 1e-3
R = np.arange(0.5, 30, H)
for u, e in ((lambda r: np.exp(-r / 2), -0.25), (lambda r: (1 - r / 4) * np.exp(-r / 4), -1 / 16)):
    y = u(R)
    d1 = (y[2:] - y[:-2]) / (2 * H)
    d2 = (y[2:] - 2 * y[1:-1] + y[:-2]) / H ** 2
    r = R[1:-1]
    res = -(d2 + 2 * d1 / r) - y[1:-1] / r - e * y[1:-1]
    assert np.max(np.abs(res)) < 1e-6, e
for k in range(1, 9):
    assert sum(2 * l + 1 for l in range(k)) == k * k

KS = list(range(1, 9))
LEV = [-1 / (4 * k * k) for k in KS]
RMAX = 40

ALT = ("Two panels. Left: the curve -1/r rising towards 0 for r from 3 to 40, and eight horizontal levels under "
       "0; the level -1/4 ends at r = 4, the level -1/16 at r = 16, the level -1/36 at r = 36, and the others "
       "run across the panel and crowd under 0. Right: an energy axis from -0.28 to 0.12, with eight dots at the "
       "levels, crowding towards 0 from the left, labelled with the multiplicities 1, 4 and 9, and a thick bar "
       "from 0 to the right.")


@figure("n12-essp-coulomb", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def coulomb(a, b):
    # panel (a) is drawn in the units 0.01 of energy, so that both axes have spans of about 35
    a.axes(0, RMAX, -30, 2, xlabel="r", ylabel="", xticks=[4, 16, 36], yticks=[-25, -6.25, 0],
           yticklabels=["-\\tfrac14", "-\\tfrac1{16}", "0"], origin=(0, -30))
    a.segment((0, 0), (RMAX, 0), color="muted", width=0.5, dash="dashed")
    a.function(lambda r: -100 / r, 1 / 0.3, RMAX, n=300, color="ink")
    for k, e in zip(KS, LEV):
        a.segment((0, 100 * e), (min(4 * k * k, RMAX), 100 * e), color="series2", width=0.6)
    a.label((12, -100 / 12), "-1/r", pos="below right", size="scriptsize")
    b.path([(-0.29, -0.06), (0.14, 0.08)], color=None)
    b.path([(-0.29, 0), (0.14, 0)], color="ink", width=0.5, arrow="->")
    b.label((0.14, 0), "E", pos="below left", gap=2)
    for x, t in ((-0.25, "-\\tfrac14"), (-1 / 16, "-\\tfrac1{16}"), (0, "0"), (0.1, "0.1")):
        b.tick((x, 0), (0, 1))
        b.label((x, 0), t, pos="below", size="footnotesize", gap=2.6)
    b.segment((0, 0), (0.13, 0), color="series1", width=2.6)
    for k, e in zip(KS, LEV):
        b.point((e, 0), color="series2", r=1.5)
    for k in (1, 2, 3):
        b.label((LEV[k - 1], 0), f"{k * k}", pos="above", size="scriptsize", color="series2", gap=4)
    b.label((0.06, 0), "\\sigma_{ess}", pos="above", size="scriptsize", color="series1", gap=4)
    a.caption = r"$V = -1/r$ and the levels $-\tfrac{1}{4k^2}$"
    b.caption = r"the levels and $[0, \infty)$"
