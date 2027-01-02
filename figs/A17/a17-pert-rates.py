"""A17, Chapter 6, fig:pert-rates. How far a change of size eps can move the eigenvalues, on logarithmic scales.

The horizontal axis is log10(eps) and the vertical axis is log10 of the move. For the n x n matrix N with ones
above the diagonal, the change eps E (one entry eps in the lower left corner) moves every eigenvalue from 0 to
the distance eps^(1/n), so the graph is the line y = x/n; the figure shows n = 2, 4 and 10. For a Hermitian
matrix and a Hermitian change of norm eps, Weyl's inequalities bound the move by eps, the line y = x.

The program checks the rate eps^(1/n) with numpy for n = 2, 4, 10, and the Weyl bound for the symmetric matrix
S = N + N^T of Section 6.1 with the change F of norm 1e-10. It also checks that the labels of the three lines sit above
their lines and apart from each other, and that the label of the diagonal sits below it.
"""

import numpy as np

from mhb.figlib import FULL, figure

LO = -16.0
NS = [2, 4, 10]


def shift(n, eps):
    m = np.diag(np.ones(n - 1), 1)
    m[n - 1, 0] = eps
    return m


for n in NS:
    eps = 1e-8 if n < 10 else 1e-10
    ev = np.linalg.eigvals(shift(n, eps))
    assert np.allclose(np.abs(ev), eps ** (1.0 / n), rtol=1e-5)
S = shift(10, 0.0) + shift(10, 0.0).T
F = np.zeros((10, 10))
F[0, 9] = F[9, 0] = 1e-10
assert np.isclose(np.linalg.norm(F, 2), 1e-10)
MOVE = np.max(np.abs(np.linalg.eigvalsh(S + F) - np.linalg.eigvalsh(S)))
assert MOVE <= 1e-10 * (1 + 1e-3)

# The labels stand at x = XL, a little above each line.
XL = -14.5
LAB = [(XL, XL / n + 0.3, rf"n = {n}") for n in NS]
HERM = (-8.4, -9.4)
assert HERM[1] < HERM[0] - 0.8
YS = sorted(y for _, y, _ in LAB[:3])
assert min(np.diff(YS)) > 1.6
for (x, y, _), n in zip(LAB, NS):
    assert y > x / n + 0.2

ALT = ("A graph on logarithmic scales. The horizontal axis is the size of the change, from 10 to the -16 to 1. The "
       "vertical axis is the move of the eigenvalues, from 10 to the -16 to 1. Three lines start at the point (1, 1) "
       "on the right and go down to the left with the slopes 1/2, 1/4 and 1/10; they belong to the matrices N of sizes "
       "2, 4 and 10. A dashed diagonal line with slope 1 is the bound for Hermitian matrices. Two dots mark the "
       "change 10 to the -10: on the line for n = 10 at the move 0.1, and on the diagonal at the move 10 to the -10.")

COLORS = ["series1", "series2", "series3"]
TICKS = [-12, -8, -4, 0]
TLAB = [r"10^{-12}", r"10^{-8}", r"10^{-4}", r"1"]


@figure("a17-pert-rates", size=(FULL, 2.8), aspect="auto", alt=ALT)
def rates(cv):
    cv.axes(LO, 0, LO, 0, xlabel=r"\varepsilon", ylabel=r"\text{move}", xticks=TICKS, yticks=TICKS,
            xticklabels=TLAB, yticklabels=TLAB, origin=(LO, LO), zero="", over=0.8)
    for n, color in zip(NS, COLORS):
        cv.curve(np.array([[LO, LO / n], [0.0, 0.0]]), color=color)
    cv.curve(np.array([[LO, LO], [0.0, 0.0]]), color="ink", dash="dashed")
    for (x, y, text), color in zip(LAB, COLORS):
        cv.label((x, y), text, pos="above", color=color, size="footnotesize")
    cv.label(HERM, r"\text{Hermitian}", pos="right", color="ink", size="footnotesize")
    cv.point((-10.0, -1.0), color="ink", r=2.2)
    cv.point((-10.0, -10.0), color="ink", r=2.2)
