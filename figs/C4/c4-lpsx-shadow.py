"""C4, Chapter 5, fig:lpsx-shadow. The optimal cost of the diet problem as a function of the first demand.

The first demand 2x + y >= 4 becomes 2x + y >= t, and the other data stay. The program solves the problem by the
two-phase method of _c4lp for every t = 0, 1/4, 1/2, ..., 14 and checks that the optimal cost p(t) is 6 for t <= 3,
t + 3 on [3, 9/2], (7t + 6)/5 on [9/2, 12] and 3t/2 for t >= 12. The slopes 0, 1, 7/5 and 3/2 are the dual prices
of the first demand on the four pieces; at t = 4 the dual prices are (1, 1, 0). So p is convex and piecewise linear,
and its slope at t is the shadow price of the first demand."""

from fractions import Fraction as Fr

from _c4lp import prices, two_phase
from mhb.figlib import WIDE, figure

A = [[2, 1, -1, 0, 0], [1, 1, 0, -1, 0], [1, 3, 0, 0, -1]]
C = [3, 2, 0, 0, 0]


def formula(t):
    if t <= 3:
        return Fr(6)
    if t <= Fr(9, 2):
        return t + 3
    if t <= 12:
        return (7 * t + 6) / 5
    return 3 * t / 2


for k in range(57):
    t = Fr(k, 4)
    st, T, _ = two_phase(A, [t, 3, 6], C)
    assert st == "optimal" and T.value() == formula(t), t
st, T, _ = two_phase(A, [4, 3, 6], C)
assert prices(A, C, T.basis) == [1, 1, 0]
st, T, _ = two_phase(A, [8, 3, 6], C)
assert prices(A, C, T.basis)[0] == Fr(7, 5)

BREAKS = [(0, 6), (3, 6), (4.5, 7.5), (12, 18), (14, 21)]
SLOPES = [((1.5, 6), "0", "above"), ((3.75, 6.75), "1", "above left"), ((8.25, 12.75), r"\tfrac75", "above left"),
          ((13, 19.5), r"\tfrac32", "above left")]

ALT = ("A graph of the optimal diet cost against the first demand t from 0 to 14. It is flat at 6 up to t = 3, then "
       "rises with slopes 1, 7/5 and 3/2, with corners at t = 3, 9/2 and 12. The point t = 4 with cost 7 is an "
       "accent dot, and an accent segment of slope 1 lies along the graph there. The slopes are written on the "
       "pieces.")


@figure("c4-lpsx-shadow", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def shadow(c):
    c.axes(0, 14, 0, 22, xlabel="t", ylabel="p", xticks=[3, 4.5, 12], yticks=[6, 18], over=0.6,
           xticklabels=["3", r"\tfrac92", "12"])
    c.polyline(BREAKS, color="ink", width=1.0)
    for p in BREAKS[1:4]:
        c.point(p)
    c.segment((2.6, 5.6), (5.4, 8.4), color="accent", width=0.9, dash="dashed")
    c.point((4, 7), label="(4, 7)", pos="below right", color="accent")
    for p, s, pos in SLOPES:
        c.label(p, rf"\text{{slope }} {s}", pos=pos, size="footnotesize")
