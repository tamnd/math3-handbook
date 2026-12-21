"""C5, Chapter 2, fig:linm-spline-basis. The seven cubic B-splines on [46, 230] with the interior knots 75, 93 and
125, the quartiles of horsepower: five knots counting the two ends. The program checks the knots, that the seven
functions are at least 0 and add up to 1 at every point, and that each one is 0 outside the four intervals that
start at its first knot."""

import numpy as np

from _linm import bsplines, cars, knots, quantile
from mhb.figlib import WIDE, figure

MPG, W, HP, ORG, NAME = cars()
INNER = [quantile(HP, q) for q in (0.25, 0.5, 0.75)]
assert INNER == [75, 93, 125]
T = knots(46.0, 230.0, INNER)
X = np.linspace(46, 230, 737)
B = bsplines(T, 3, X)
assert B.shape == (737, 7) and B.min() > -1e-15 and np.abs(B.sum(1) - 1).max() < 1e-12
for j in range(7):
    outside = (X < T[j]) | (X > T[j + 4])
    assert not outside.any() or np.abs(B[outside, j]).max() < 1e-15
PEAK = [float(X[np.argmax(B[:, j])]) for j in range(7)]

ALT = ("A plot of seven bell-shaped and corner curves over horsepower from 46 to 230, with values from 0 to 1. "
       "Dashed vertical lines mark the knots 46, 75, 93, 125 and 230. The first curve starts at 1 at the left end "
       "and the last ends at 1 at the right end; each of the other curves rises from 0 and falls back to 0 over at "
       "most four intervals between knots. At every point the seven heights add up to 1.")


@figure("c5-linm-spline-basis", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def spline_basis(c):
    c.axes(40, 240, 0, 112, xlabel=r"\text{horsepower}", ylabel="", xticks=[46, 75, 93, 125, 230],
           yticks=[50, 100], yticklabels=["0.5", "1"], origin=(40, 0), zero="0", over=8)
    for k in [46, 75, 93, 125, 230]:
        c.segment((k, 0), (k, 105), color="muted", width=0.4, dash="dashed")
    for j in range(7):
        col = "series1" if j % 2 == 0 else "series2"
        c.curve(list(zip(X, 100 * B[:, j])), color=col, width=1.0)
        top = 100 * B[:, j].max()
        c.label((PEAK[j], top), rf"B_{{{j}}}", pos={0: "above right", 6: "above left"}.get(j, "above"), color=col, size="scriptsize")
