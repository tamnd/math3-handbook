"""N5, Chapter 4, fig:cif-liouville.

Cauchy's estimate on growing circles. For an entire function with |f| <= M, the circle of radius R about a gives
|f'(a)| <= M/R. Panel (a): the circles of radius 1, 2 and 3 about a = 0. Panel (b): the bound M/R for M = 1 as a
function of R, with the three values 1, 1/2 and 1/3 marked. The bound tends to 0, so f'(a) = 0.

The method: the program checks the three marked values of the bound.
"""

from mhb.figlib import FULL, figure

RS = (1, 2, 3)
assert [round(1 / r, 3) for r in RS] == [1.0, 0.5, 0.333]
ALT = ("Two panels. On the left, three concentric circles of radius 1, 2 and 3 about a point a, with a radius drawn "
       "in each. On the right, the graph of 1 over R for R from 0.3 to 6, falling towards 0, with three points marked "
       "at R = 1, 2 and 3.")


@figure("n5-cif-liouville", size=(FULL, 2.2), panels=2, share=False, ratios=(1, 1.4), alt=ALT)
def liouville(a, b):
    a.view(-3.4, 3.4, -3.3, 3.4)
    for k, r in enumerate(RS):
        a.circle((0, 0), r, color=f"series{k + 1}", width=0.9)
        a.segment((0, 0), (r * 0.8, r * 0.6), color=f"series{k + 1}", width=0.6)
        a.label((r * 0.8, r * 0.6), f"R = {r}", pos="right", size="scriptsize")
    a.point((0, 0), label="a", pos="below")
    a.caption = "Circles about $a$"
    b.view(-0.4, 6.8, -0.35, 3.4)
    b.axes(0, 6.2, 0, 3.1, xlabel="R", ylabel="M/R", xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3])
    b.curve([(0.33 + k * 0.0587, 1 / (0.33 + k * 0.0587)) for k in range(100)], color="ink", width=0.9)
    for k, r in enumerate(RS):
        b.point((r, 1 / r), color=f"series{k + 1}")
    b.caption = "The bound $M/R$ for $M = 1$"
