"""D5, Chapter 13, fig:ldec-sudan. A received word of RS_13[13, 2] and the zeros of the polynomial Q.

Q = 3 (y - 2x - 1)(y + x - 1)(y - 4x^2 - 12x - 11) over the field with 13 elements. The program checks that Q is 0 at
the 13 received points, that each line passes through five of them and that the parabola passes through the other four.
TestFigure in examples/D5/listdecode finds the same list for this word.
"""

from mhb.figlib import FULL, figure

Y = [1, 0, 5, 7, 6, 9, 8, 2, 12, 5, 11, 10, 3]
F1 = [(2 * x + 1) % 13 for x in range(13)]
F2 = [(1 - x) % 13 for x in range(13)]
F3 = [(4 * x * x + 12 * x + 11) % 13 for x in range(13)]
A1 = {x for x in range(13) if F1[x] == Y[x]}
A2 = {x for x in range(13) if F2[x] == Y[x]}
A3 = {x for x in range(13) if F3[x] == Y[x]}
assert A1 == {0, 2, 3, 7, 11} and A2 == {0, 1, 5, 6, 9} and set(range(13)) - A1 - A2 == {4, 8, 10, 12} == A3

ALT = ("A grid of 13 times 13 points. The line y = 2x + 1 modulo 13 appears as pieces with slope 2, and the line "
       "y = 1 - x as two pieces with slope -1. Thirteen filled points, one in each column, are the received letters. Five "
       "lie on each line, with one common point at (0, 1). The other four lie on small crosses, the zeros of the third "
       "factor.")


@figure("d5-ldec-sudan", size=(FULL * 0.72, 3.5), aspect="equal", alt=ALT)
def draw(c):
    for x in range(13):
        for y in range(13):
            c.point((x, y), color="light", r=0.8)
        if x % 3 == 0:
            c.label((x, -0.5), str(x), pos="below", size="scriptsize", color="muted")
            c.label((-0.5, x), str(x), pos="left", size="scriptsize", color="muted")
    for p, q in [((-0.2, 0.6), (5.75, 12.5)), ((5.75, -0.5), (12.2, 12.4))]:
        c.segment(p, q, color="series1", width=1.1)
    for p, q in [((-0.2, 1.2), (1.5, -0.5)), ((1.5, 12.5), (12.2, 1.8))]:
        c.segment(p, q, color="series2", width=1.1)
    for x in range(13):
        a, b, s = x, F3[x], 0.2
        c.segment((a - s, b - s), (a + s, b + s), color="series3", width=0.9)
        c.segment((a - s, b + s), (a + s, b - s), color="series3", width=0.9)
        c.point((x, Y[x]), color="ink", r=2.4)
    c.label((12.3, 12.3), "y = 2x + 1", pos="right", size="footnotesize", color="series1")
    c.label((12.3, 1.8), "y = 1 - x", pos="right", size="footnotesize", color="series2")
    c.label((12.4, 7.2), r"y = 4x^2 + 12x + 11", pos="right", size="footnotesize", color="series3")
    c.label((13.2, -0.5), "x", pos="below", size="footnotesize")
    c.label((-0.5, 13), "y", pos="left", size="footnotesize")
