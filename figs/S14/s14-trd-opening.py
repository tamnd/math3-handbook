"""S14, Chapter 9, fig:trd-opening. The arm span and the height of eight students as a scatter plot, with the
dashed line y = x."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane

DATA = [(150, 152), (154, 154), (158, 160), (162, 158), (164, 163), (166, 170), (168, 166), (174, 173)]
BOX = (148, 176, 148, 176)


@figure("s14-trd-opening", size=(FULL * 0.6, 3.0), alt="A coordinate plane with the arm span in cm across, from 148 to 176, and the height in cm up, from 148 to 176. Eight dots rise from the lower left to the upper right. A dashed line y = x passes close to all of them; some dots are a little above it and some a little below.")
def opening(c):
    assert sum(x for x, _ in DATA) == 1296 and sum(y for _, y in DATA) == 1296
    P = plane(c, *BOX, ux=0.1, xstep=2, ystep=2, xevery=4, yevery=4, names=("arm span (cm)", "height (cm)"))
    line(c, P, 1, 0, BOX, color="ink", dash="dashed", width=0.9, label="y = x", at=174, pos="above left")
    for p in DATA:
        dot(c, P, p)
