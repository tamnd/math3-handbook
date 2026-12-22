"""C6, Chapter 7, fig:wvlt-tree. Three steps of the fast wavelet transform as a tree of filters.

From a_j the upper way goes through the filter bar h and the circle to a_(j-1), and the lower way goes through bar g
and the circle to d_(j-1). The program checks the count N/2 + N/4 + N/8 details and N/8 averages of N values.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

assert sum(Fraction(1, 2 ** k) for k in (1, 2, 3)) + Fraction(1, 8) == 1

ALT = ("From left to right: a_J goes through a box with bar h and a circle with an arrow down and 2, which gives "
       "a_(J-1). The same step gives a_(J-2) and a_(J-3). Before each box a branch goes down through a box with bar "
       "g and a circle to d_(J-1), d_(J-2) and d_(J-3).")
STEP = 4.6


def box(c, x, y, name):
    c.path([(x - 0.5, y - 0.42), (x + 0.5, y - 0.42), (x + 0.5, y + 0.42), (x - 0.5, y + 0.42)], closed=True, width=0.7,
           fill=tint("accent", 0.8), layer=1)
    c.label((x, y), name, pos="center", size="footnotesize")


def half(c, x, y):
    c.circle((x, y), 0.46, width=0.7)
    c.label((x, y), r"{\downarrow}2", pos="center", size="footnotesize")


@figure("c6-wvlt-tree", size=(FULL * 0.95, 2.0), alt=ALT)
def tree(c):
    c.label((-0.75, 0), "a_J", pos="center", size="footnotesize")
    for k in range(3):
        x = STEP * k
        c.arrow((x - 0.3, 0), (x + 0.8, 0), width=0.6)
        box(c, x + 1.3, 0, r"\bar h")
        c.arrow((x + 1.8, 0), (x + 2.34, 0), width=0.6)
        half(c, x + 2.8, 0)
        end = x + STEP - 0.3
        name = rf"a_{{J-{k + 1}}}"
        if k < 2:
            c.segment((x + 3.26, 0), (end, 0), width=0.6)
            c.label((x + 3.75, 0), name, pos="above", size="footnotesize", gap=3)
        else:
            c.arrow((x + 3.26, 0), (end - 0.4, 0), width=0.6)
            c.label((end - 0.4, 0), name, pos="right", size="footnotesize", gap=3)
        c.path([(x, 0), (x, -1.5), (x + 0.8, -1.5)], width=0.6, arrow="->")
        box(c, x + 1.3, -1.5, r"\bar g")
        c.arrow((x + 1.8, -1.5), (x + 2.34, -1.5), width=0.6)
        half(c, x + 2.8, -1.5)
        c.arrow((x + 2.8, -1.96), (x + 2.8, -2.7), width=0.6)
        c.label((x + 2.8, -2.7), rf"d_{{J-{k + 1}}}", pos="below", size="footnotesize", gap=3)
