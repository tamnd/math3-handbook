"""S24, Chapter 11, fig:fit-residuals (05-fit-residuals.md).

A line fitted by hand to the stopping distances of Section 1, and its residuals. (a) The line of two groups, d = v - 56/3,
passes through the point of the means (70, 154/3) and the means of the left and the right half; the vertical segments are
the residuals. (b) The residual plot: the residuals 20/3, -4/3, -16/3, -16/3, -4/3, 20/3 form a U, so a line is the
wrong model.
"""
from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure

V = [20, 40, 60, 80, 100, 120]
D = [8, 20, 36, 56, 80, 108]
VM, DM = Fr(sum(V), 6), Fr(sum(D), 6)
L1 = (Fr(sum(V[:3]), 3), Fr(sum(D[:3]), 3))
L2 = (Fr(sum(V[3:]), 3), Fr(sum(D[3:]), 3))
SLOPE = (L2[1] - L1[1]) / (L2[0] - L1[0])
B = DM - SLOPE * VM
RES = [d - (SLOPE * v + B) for v, d in zip(V, D)]
assert (VM, DM) == (70, Fr(154, 3)) and SLOPE == 1 and B == Fr(-56, 3)
assert RES == [Fr(20, 3), Fr(-4, 3), Fr(-16, 3), Fr(-16, 3), Fr(-4, 3), Fr(20, 3)] and sum(RES) == 0

ALT = ("Two panels. Left: the six points of the stopping distances and a straight line d = v minus 18.7 through the "
       "point of the means, a hollow dot; short vertical segments join each point to the line. The points at the ends "
       "lie above the line and those in the middle below. Right: the residual plot, six dots at the heights 6.7, "
       "-1.3, -5.3, -5.3, -1.3 and 6.7 around a dashed zero line, forming a U.")


@figure("s24-fit-residuals", size=(WIDE, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def residuals(a, b):
    a.axes(0, 128, 0, 115, xlabel="v", ylabel="d", xticks=[40, 80, 120], yticks=[50, 100], over=4)
    a.curve([(19, 19 + float(B)), (125, 125 + float(B))], width=0.8)
    for v, d, r in zip(V, D, RES):
        a.segment((v, d), (v, d - float(r)), color="muted")
        a.point((v, d), r=1.9)
    a.point((70, float(DM)), r=2.2, hollow=True)
    a.label((70, float(DM)), "point of the means", pos="above left", size="scriptsize", math=False)   # clear of the d axis
    a.caption = "the line of two groups"
    b.axes(0, 128, -8, 8.5, xlabel="v", ylabel="r", xticks=[40, 80, 120], yticks=[-5, 0, 5], over=0.5,
           origin=(0, -8), zero="")
    b.segment((0, 0), (128, 0), color="muted", dash="dashed")
    for v, r in zip(V, RES):
        b.segment((v, 0), (v, float(r)), color="muted")
        b.point((v, float(r)), color="accent", r=1.9)
    b.caption = "residual plot"
