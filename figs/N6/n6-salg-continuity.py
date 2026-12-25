"""N6, Chapter 2, fig:salg-continuity. Continuity from below, and why continuity from above needs a finite measure.

Left: the increasing sets A_n = [0, 1 - 2^-n) of the line, n = 1, ..., 5, with their lengths 1 - 2^-n rising to
the length 1 of their union [0, 1). Right: the decreasing sets A_n = {n, n + 1, n + 2, ...} of the natural numbers
under counting measure, n = 1, ..., 4. Each has measure infinity, but their intersection is empty.

The program checks that the left sets increase with lengths below 1 and that each right set lies in the one above.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

N = 5
LEFT = [1 - Fraction(1, 2 ** n) for n in range(1, N + 1)]
assert all(a < b < 1 for a, b in zip(LEFT, LEFT[1:]))
RIGHT = [list(range(n, 9)) for n in range(1, 5)]
assert all(set(b) <= set(a) for a, b in zip(RIGHT, RIGHT[1:]))
H = 0.3
ALT = ("(a) Five bars from 0 with lengths 1/2, 3/4, 7/8, 15/16 and 31/32, labelled m(A1) to m(A5), over a bold bar "
       "m(union of the An) = 1, on a scale 0 to 1. (b) Rows A1 to A4 of dots over 1 to 8, each starting one place "
       "later and going on. Below: mu(An) = infinity, intersection empty.")


OPTS = dict(size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", ratios=(1.1, 1.0))


@figure("n6-salg-continuity", alt=ALT, **OPTS)
def continuity(a, b):
    for i, r in enumerate(LEFT):
        y = -H * i
        a.segment((0, y), (float(r), y), color="accent", width=2.2)
        a.label((1.05, y), r"m(A_%d) = %s" % (i + 1, r"\tfrac{%d}{%d}" % (r.numerator, r.denominator)),
                pos="right", size="footnotesize")
    y = -H * N
    a.segment((0, y), (1, y), color="ink", width=2.2)
    a.label((1.05, y), r"m\bigl(\bigcup A_n\bigr) = 1", pos="right", size="footnotesize")
    a.label((0, y), "0", pos="below", size="footnotesize")
    a.label((1, y), "1", pos="below", size="footnotesize")
    a.caption = "increasing sets"
    for i, row in enumerate(RIGHT):
        y = -H * i
        for k in row:
            b.point((k, y), color="accent", r=1.6)
        b.label((8.4, y), r"\cdots", pos="right", size="footnotesize")
        b.label((0.6, y), r"A_%d" % (i + 1), pos="left", size="footnotesize")
    y = -H * len(RIGHT)
    for k in range(1, 9):
        b.label((k, y + 0.05), str(k), pos="below", size="scriptsize")
    b.label((4.5, y - 0.35), r"\mu(A_n) = \infty, \quad \bigcap A_n = \emptyset", pos="center",
            size="footnotesize")
    b.caption = "decreasing sets, counting measure"
