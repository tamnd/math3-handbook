"""C3, Chapter 3, fig:luc-bunch-kaufman. The steps of Bunch-Kaufman pivoting on a random symmetric matrix of order
100 in the plane of lambda / sigma and |a_kk| / lambda.

The matrix is B + B^T with B standard normal from numpy's generator default_rng(0); TestBunchKaufman uses its own
random matrix of the same kind. The program runs _luc.bunch_kaufman_steps, which records for each step the two
ratios and the case of def:luc-bunch-kaufman, and checks that each case lies in its region: case 1 on or above
the line at alpha, case 2 between that line and the line y = alpha x, cases 3 and 4 below both. It checks the
counts 26, 10, 17 and 23 of the four cases and that the 23 pivots of order 2 and 53 of order 1 eliminate 99
columns, the last column needing no step."""

import numpy as np

from _luc import ALPHA, bunch_kaufman_steps
from mhb.figlib import WIDE, figure

rng = np.random.default_rng(0)
B = rng.standard_normal((100, 100))
STEPS, GROWTH = bunch_kaufman_steps(B + B.T)
for x, y, case in STEPS:
    assert 0 < x <= 1
    assert (case == 1) == (y >= ALPHA)
    assert case != 2 or ALPHA * x <= y < ALPHA
    assert case < 3 or y < ALPHA * x
COUNT = [sum(1 for s in STEPS if s[2] == k) for k in (1, 2, 3, 4)]
assert COUNT == [26, 10, 17, 23]
assert COUNT[0] + COUNT[1] + COUNT[2] + 2 * COUNT[3] == 99
YMAX = 2.2
assert max(y for _, y, _ in STEPS) < YMAX

ALT = ("A square plot with lambda over sigma from 0 to 1 across and the ratio of the diagonal entry to lambda from "
       "0 to 2.2 up. A horizontal line at alpha = 0.64 and a line from the origin to the point (1, alpha) bound "
       "the regions. Black dots lie above the horizontal line (case 1) and between the two lines (case 2). Below "
       "both lines lie grey circles (case 3) and accent dots (case 4), spread over the whole width.")

STYLE = {1: dict(r=1.3, color="ink"), 2: dict(r=1.3, color="ink"), 3: dict(r=2.2, color="muted", hollow=True),
         4: dict(r=1.6, color="accent")}


@figure("c3-luc-bunch-kaufman", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def bunch_kaufman(c):
    c.axes(0, 1.05, 0, YMAX, xlabel=r"\lambda / \sigma", ylabel=r"\lvert a_{kk} \rvert / \lambda",
           xticks=[0, 0.5, 1], yticks=[0, ALPHA, 1, 2], xticklabels=["0", "0.5", "1"],
           yticklabels=["", r"\alpha", "1", "2"], origin=(0, 0), zero="0", over=0.05)
    c.curve([(0, ALPHA), (1.05, ALPHA)], color="ink", width=0.5, dash="dashed")
    c.curve([(0, 0), (1.05, 1.05 * ALPHA)], color="ink", width=0.5, dash="dashed")
    for x, y, case in STEPS:
        c.point((x, y), **STYLE[case])
    c.label((0.08, 1.9), "case 1", pos="right", math=False, size="footnotesize")
    c.label((0.08, 0.5), "case 2", pos="right", math=False, size="footnotesize")
    c.label((0.3, 0.08), "cases 3, 4", pos="center", math=False, size="footnotesize")
