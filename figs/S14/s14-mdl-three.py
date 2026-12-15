"""S14, Chapter 10, fig:mdl-three. Three ways to pay for a pool: y = 20x, y = 10x + 60 and y = 150. The thick
broken line is the cheapest cost; it changes plans at 6 and at 9 visits."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, meet, plane

BOX = (0, 12, 0, 220)
PLANS = [(20, 0), (10, 60), (0, 150)]


@figure("s14-mdl-three", size=(FULL * 0.65, 2.8), alt="A coordinate plane with visits across, from 0 to 12, and cost up, from 0 to 220. Three lines: P, y = 20x, the steepest, from the origin; Q, y = 10x + 60; R, the horizontal line y = 150. A thick broken line follows P from 0 to 6 visits, Q from 6 to 9 visits and R after 9 visits. Dots mark the changes at (6, 120) and (9, 150).")
def three(c):
    A, B = meet(20, 0, 10, 60), meet(10, 60, 0, 150)
    assert A == (6, 120) and B == (9, 150)
    cheapest = lambda x: min(m * x + b for m, b in PLANS)
    assert cheapest(5) == 100 and cheapest(8) == 140 and cheapest(10) == 150
    P = plane(c, *BOX, ux=0.3, uy=0.012, xstep=1, ystep=20, xevery=2, yevery=2, names=("visits", "cost"))
    for (m, b), name, at, pos in zip(PLANS, ("P", "Q", "R"), (10.5, 12, 12), ("left", "right", "above")):
        line(c, P, m, b, BOX, color="muted", width=0.9, arrow="->", label=f"\\text{{{name}}}", at=at, pos=pos)
    c.path([P((0, 0)), P(A), P(B), P((12, 150))], color="accent", width=2.4)
    dot(c, P, A, label="(6, 120)", pos="above left", color="ink", check=(20, 0))
    dot(c, P, B, label="(9, 150)", pos="below right", color="ink", check=(10, 60))
