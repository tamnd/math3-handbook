"""G25, Chapter 2, fig:dsrg-translation. Two translations with different centres and their sum.

The lines of T_C are horizontal, and those of T_C' go up to the right. The translation tau moves O by (3, 0), and sigma
moves it by (1, 2). The program checks that both orders give the same point.
"""

from mhb.figlib import FULL, figure

O, TAU, SIGMA = (0.0, 0.0), (3.0, 0.0), (1.0, 2.0)


def add(p, v):
    return (p[0] + v[0], p[1] + v[1])


A, B = add(O, TAU), add(O, SIGMA)
S = add(A, SIGMA)
assert S == add(B, TAU)

ALT = ("A parallelogram with the corner O at the lower left. An arrow tau goes from O to the right, and an arrow sigma from O "
       "up to the right. The same two arrows start again at the ends of the first two and meet in the fourth corner. An "
       "arrow along the diagonal is tau plus sigma. Thin lines go on in the three directions.")


@figure("g25-dsrg-translation", size=(FULL * 0.65, 2.2), alt=ALT)
def plot(a):
    for y in (0.0, 2.0):
        a.segment((-0.9 + y / 2, y), (4.1 + y / 2, y), color="muted", width=0.6)
    for x in (0.0, 3.0):
        a.segment((x - 0.25, -0.5), (x + 1.25, 2.5), color="muted", width=0.6)
    a.arrow(O, A, width=1.1)
    a.arrow(O, B, width=1.1)
    a.arrow(A, S, width=1.1)
    a.arrow(B, S, width=1.1)
    a.arrow(O, S, color="accent", width=1.1)
    a.label((1.5, 0.0), r"\tau", pos="below")
    a.label((2.5, 2.0), r"\tau", pos="above")
    a.label((0.5, 1.0), r"\sigma", pos="left")
    a.label((3.5, 1.0), r"\sigma", pos="right")
    a.label((2.2, 1.1), r"\tau + \sigma", pos="above left", color="accent")
    a.point(O, "O", pos="below right", r=2.0)
    a.label((4.1, 0.0), r"\to C", pos="right", color="muted")
    a.label((4.25, 2.5), r"\to C'", pos="right", color="muted")
