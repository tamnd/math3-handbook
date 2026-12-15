"""S14, Chapter 1, fig:fn-read. Reading the graph of the bike rental c = 4h + 6 both ways: from the input 5 up to the
line and across to the output 26, and from the output 30 across to the line and down to the input 6."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane

RULE = (4, 6)
BOX = (0, 8, 0, 40)


@figure("s14-fn-read", size=(FULL * 0.7, 3.0), alt="The hours across, from 0 to 8, and the cost up, from 0 to 40. A line from (0, 6) to (8, 38). A dashed path goes up from 5 on the hours axis to the line at (5, 26) and then left to 26 on the cost axis. A second dashed path goes right from 30 on the cost axis to the line at (6, 30) and then down to 6 on the hours axis.")
def read(c):
    P = plane(c, *BOX, ux=0.5, uy=0.075, xstep=1, ystep=2, xevery=1, yevery=5, names=("hours", "cost"))
    line(c, P, *RULE, BOX, arrow="")
    for h, cost, first_up in ((5, 26, True), (6, 30, False)):
        assert RULE[0] * h + RULE[1] == cost
        if first_up:
            c.path([P((h, 0)), P((h, cost)), P((0, cost))], color="accent", width=0.8, dash="dashed", arrow="->")
        else:
            c.path([P((0, cost)), P((h, cost)), P((h, 0))], color="ink", width=0.8, dash="dashed", arrow="->")
        dot(c, P, (h, cost), check=RULE, label=f"({h}, {cost})", pos="above left" if first_up else "below right",
            size="scriptsize")
