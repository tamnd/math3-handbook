"""S14, Chapter 9, fig:trd-errors. The line y = x and the eight students, with a vertical segment from each point
to the line. The errors are 2, 0, 2, -4, -1, 4, -2, -1, and they add up to 0."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, nf, plane

DATA = [(150, 152), (154, 154), (158, 160), (162, 158), (164, 163), (166, 170), (168, 166), (174, 173)]
BOX = (148, 176, 148, 176)


@figure("s14-trd-errors", size=(FULL * 0.6, 3.0), alt="The scatter plot of the eight students with the line y = x. From each dot a short vertical segment goes to the line. Each segment carries its error: 2, 0, 2, -4, -1, 4, -2 and -1. The longest segments are -4 at arm span 162 and 4 at arm span 166.")
def errors(c):
    errs = [y - x for x, y in DATA]
    assert errs == [2, 0, 2, -4, -1, 4, -2, -1] and sum(errs) == 0
    P = plane(c, *BOX, ux=0.1, xstep=2, ystep=2, xevery=4, yevery=4, names=("arm span (cm)", "height (cm)"))
    line(c, P, 1, 0, BOX, label="y = x", at=174, pos="above left")
    for (x, y), e in zip(DATA, errs):
        if e != 0:
            c.path([P((x, x)), P((x, y))], color="ink", width=1.0)
            c.label(P((x, y)), nf(e), pos="above" if e > 0 else "below", size="scriptsize", gap=4)
        dot(c, P, (x, y), color="ink", r=2.0)
