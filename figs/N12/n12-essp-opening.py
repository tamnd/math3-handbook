"""N12, Chapter 8, fig:essp-opening. Two sech^2 wells, their eigenvalues and the essential spectrum.

(a) V = -2 sech^2 x with the eigenvalue -1 and the eigenfunction sech x. (b) V = -6 sech^2 x with the eigenvalues
-4 and -1 and the eigenfunctions sech^2 x and sech x tanh x. Each eigenfunction is drawn, scaled, at the height of
its eigenvalue; the strip above 0 is the essential spectrum [0, infinity). The program checks -u'' + V u = E u for
the three pairs by a centred second difference on [-8, 8], and that the eigenvalues of a finite difference matrix
on (-12, 12) below 0 are -1 for the first well and -4, -1 for the second.
"""

import numpy as np

from mhb.figlib import FULL, figure


def sech(x):
    return 1 / np.cosh(x)


PAIRS = [(2, -1.0, lambda x: sech(x)), (6, -4.0, lambda x: sech(x) ** 2),
         (6, -1.0, lambda x: sech(x) * np.tanh(x))]
H = 1e-3
X = np.arange(-8, 8 + H / 2, H)
for c, e, u in PAIRS:
    y = u(X)
    lap = (y[2:] - 2 * y[1:-1] + y[:-2]) / H ** 2
    res = -lap + (-c * sech(X[1:-1]) ** 2 - e) * y[1:-1]
    assert np.max(np.abs(res)) < 1e-5, (c, e)

HB = 0.04
XB = np.arange(-12 + HB, 12 - HB / 2, HB)
for c, want in ((2, [-1.0]), (6, [-4.0, -1.0])):
    n = len(XB)
    m = (np.diag(2 / HB ** 2 - c * sech(XB) ** 2) - np.eye(n, k=1) / HB ** 2 - np.eye(n, k=-1) / HB ** 2)
    ev = np.linalg.eigvalsh(m)
    neg = ev[ev < 0]
    assert len(neg) == len(want) and np.allclose(neg, want, atol=5e-3), (c, neg)

ALT = ("Two panels against x from -5 to 5, each with a shaded strip above the x axis. Left: the well "
       "-2 sech^2 x with its bottom at -2, a dashed level at -1 and a bump on that level. Right: the deeper well "
       "-6 sech^2 x with its bottom at -6, dashed levels at -4 and -1, a bump on the level -4 and an odd wave, "
       "negative on the left and positive on the right, on the level -1.")


def strip(c, top):
    c.region([(-5, 0), (5, 0), (5, top), (-5, top)], color="series1")
    c.label((3.6, top / 2), "\\sigma_{ess}", size="scriptsize", pos="center")


@figure("n12-essp-opening", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def opening(a, b):
    a.axes(-5, 5, -2.3, 1.0, xlabel="x", ylabel="", xticks=[-4, 4], yticks=[-2, -1], halo=("y-1",), zero="")
    strip(a, 1.0)
    a.function(lambda x: -2 * sech(x) ** 2, -5, 5, n=300, color="ink")
    a.segment((-5, -1), (5, -1), color="muted", width=0.5, dash="dashed")
    a.function(lambda x: -1 + 0.8 * sech(x), -5, 5, n=300, color="series2")
    a.label((-4.8, -1), "E = -1", pos="above right", size="scriptsize", color="series2")
    b.axes(-5, 5, -6.5, 2.5, xlabel="x", ylabel="", xticks=[-4, 4], yticks=[-6, -4, -1],
           halo=("y-4", "y-1"), zero="")
    strip(b, 2.5)
    b.function(lambda x: -6 * sech(x) ** 2, -5, 5, n=300, color="ink")
    for e in (-4, -1):
        b.segment((-5, e), (5, e), color="muted", width=0.5, dash="dashed")
    b.function(lambda x: -4 + 1.5 * sech(x) ** 2, -5, 5, n=300, color="series2")
    b.function(lambda x: -1 + 1.6 * sech(x) * np.tanh(x), -5, 5, n=300, color="series3")
    b.label((4.8, -4), "E = -4", pos="below left", size="scriptsize", color="series2")
    b.label((4.8, -1), "E = -1", pos="below left", size="scriptsize", color="series3")
    a.caption = r"$V = -2 \,\mathrm{sech}^2 x$"
    b.caption = r"$V = -6 \,\mathrm{sech}^2 x$"
