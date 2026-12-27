"""S14, Chapter 9, fig:trd-groups. The method of two groups for the eight students: the points of the means
A = (156, 156) and B = (168, 168), the line y = x through them, and the point of the means M = (162, 162)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane

DATA = [(150, 152), (154, 154), (158, 160), (162, 158), (164, 163), (166, 170), (168, 166), (174, 173)]
BOX = (148, 176, 148, 176)


def mean(pts):
    return (Fraction(sum(x for x, _ in pts), len(pts)), Fraction(sum(y for _, y in pts), len(pts)))


@figure("s14-trd-groups", size=(FULL * 0.6, 3.0), alt="The scatter plot of the eight students. A dotted vertical line at arm span 163 splits the dots into a left group of four, drawn hollow, and a right group of four, drawn filled. A large dot A at (156, 156) is the point of the means of the left group, and a large dot B at (168, 168) is that of the right group. The line through A and B is y = x. A third large dot M at (162, 162) lies on it, between A and B.")
def groups(c):
    A, B, M = mean(DATA[:4]), mean(DATA[4:]), mean(DATA)
    assert A == (156, 156) and B == (168, 168) and M == (162, 162)
    assert M == ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    P = plane(c, *BOX, ux=0.1, xstep=2, ystep=2, xevery=4, yevery=4, names=("arm span (cm)", "height (cm)"))
    c.path([P((163, 148)), P((163, 176))], color="ink", width=0.6, dash="dotted")
    line(c, P, 1, 0, BOX, label="y = x", at=174, pos="above left")
    for p in DATA[:4]:
        dot(c, P, p, color="ink", hollow=True, r=2.0)
    for p in DATA[4:]:
        dot(c, P, p, color="ink", r=2.0)
    dot(c, P, A, label="A", pos="below right", r=3.2, check=(1, 0))
    dot(c, P, B, label="B", pos="below right", r=3.2, check=(1, 0))
    dot(c, P, M, label="M", pos="below right", r=3.2, check=(1, 0))
