"""N12, Chapter 8, fig:essp-confining. The potential x^2 y^2 has channels, but its spectrum is discrete.

(a) The level sets x^2 y^2 = 1, 4, 16 (that is |xy| = 1, 2, 4) in [-5, 5]^2, with the region x^2 y^2 < 4 shaded:
four channels along the axes, of width 4/|y| at the height y. (b) The lowest eigenvalue of -d^2/dx^2 + y^2 x^2
against y, computed by finite differences on (-X, X) with a Sturm count and bisection, with the line |y|. The
program checks the computed values against |y| to 1e-3 and the Sturm count against numpy for one matrix.
"""

import numpy as np

from mhb.figlib import FULL, figure


def sturm(diag, off, lam):
    """The number of eigenvalues below lam of the symmetric tridiagonal matrix with the diagonal diag and all
    off-diagonal entries off: the number of negative pivots of the LDL^T factorization of the matrix - lam."""
    d = diag[0] - lam
    count = int(d < 0)
    o2 = off * off
    for a in diag[1:]:
        if d == 0:
            d = 1e-300
        d = a - lam - o2 / d
        count += d < 0
    return count


def lowest(y, h=0.01):
    big = 7 / np.sqrt(y)
    x = np.arange(-big + h, big - h / 2, h)
    diag = [float(v) for v in 2 / h ** 2 + (y * x) ** 2]
    lo, hi = 0.0, 2 * y + 1
    for _ in range(50):
        mid = (lo + hi) / 2
        if sturm(diag, -1 / h ** 2, mid) >= 1:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


XT = np.arange(-3 + 0.05, 3 - 0.025, 0.05)
DT = [float(v) for v in 2 / 0.05 ** 2 + XT ** 2]
MT = np.diag(DT) - np.eye(len(XT), k=1) / 0.05 ** 2 - np.eye(len(XT), k=-1) / 0.05 ** 2
EV = np.linalg.eigvalsh(MT)
for lam in (0.5, 2.0, 5.5, 20.0):
    assert int(sturm(DT, -1 / 0.05 ** 2, lam)) == int(np.sum(EV < lam)), lam

YS = [0.25 * k for k in range(1, 13)]
E0 = [lowest(y) for y in YS]
for y, e in zip(YS, E0):
    assert abs(e - y) < 1e-3, (y, e)

ALT = ("Two panels. Left: in the square from -5 to 5, three families of hyperbolas |xy| = 1, 2 and 4, one branch "
       "in each quadrant, and a shaded cross-shaped region around both axes, bounded by |xy| = 2, that narrows "
       "away from the origin. Right: twelve dots for y from 0.25 to 3 on the straight line through the origin of "
       "slope 1.")


def branch(c, q):
    t = np.linspace(c / 5, 5, 200)
    sx, sy = q
    return [(sx * float(u), sy * c / float(u)) for u in t]


@figure("n12-essp-confining", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def confining(a, b):
    a.axes(-5, 5, -5, 5, xlabel="x", ylabel="y", xticks=[-4, 0, 4], yticks=[-4, 0, 4], over=0.5, origin=(-5, -5))
    a.segment((-5, 0), (5, 0), color="muted", width=0.4)
    a.segment((0, -5), (0, 5), color="muted", width=0.4)
    quads = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    pts = []
    for q in quads:
        p = branch(2.0, q)
        pts += p if q[0] * q[1] < 0 else p[::-1]
    a.region(pts, color="series1")
    for c, col in ((1.0, "series1"), (2.0, "series2"), (4.0, "series3")):
        for q in quads:
            a.curve(branch(c, q), color=col, width=0.7)
    b.axes(0, 3.2, 0, 3.2, xlabel="y", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3])
    b.segment((0, 0), (3.2, 3.2), color="muted", width=0.6, dash="dashed")
    for y, e in zip(YS, E0):
        b.point((y, e), color="series1", r=1.5)
    b.label((2.2, 2.2), "|y|", pos="below right", size="scriptsize", color="muted")
    a.caption = r"$x^2 y^2 = 1, 4, 16$"
    b.caption = r"$\min \sigma\big(-\tfrac{d^2}{dx^2} + y^2 x^2\big)$"
