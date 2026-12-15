"""S14, Chapter 4, fig:tpt-between. Linear interpolation: the heights 12 cm on day 4 and 20 cm on day 8, the line
y = 2x + 4 through them (solid between the measures, dashed outside), and the estimate 14 cm on day 5."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import LINE, dot, line, nf, plane

P1, P2 = (4, 12), (8, 20)
M = Fraction(P2[1] - P1[1], P2[0] - P1[0])
B = P1[1] - M * P1[0]
X = 5
BOX = (0, 11, 0, 26)


@figure("s14-tpt-between", size=(FULL * 0.6, 2.6), alt="A coordinate plane with the day across, from 0 to 11, and the height in cm up, from 0 to 26. Dots mark (4, 12) and (8, 20). A solid line joins them, and a dashed line continues beyond them on both sides. A hollow dot on the line at day 5 has the height 14, with dashed guides down to the day axis and across to the height axis.")
def between(c):
    P = plane(c, *BOX, ux=0.3, uy=0.1, ystep=2, yevery=2, names=("x", "y"))
    line(c, P, M, B, BOX, dash="dashed", width=0.7)
    c.path([P(P1), P(P2)], color="accent", width=LINE)
    Y = M * X + B
    assert Y == 14
    c.path([P((X, 0)), P((X, Y)), P((0, Y))], color="muted", width=0.6, dash="dashed")
    for p, pos in ((P1, "below right"), (P2, "above left")):
        dot(c, P, p, label=f"({p[0]}, {p[1]})", pos=pos, check=(M, B), size="scriptsize")
    dot(c, P, (X, Y), hollow=True, check=(M, B))
    c.label(P((X, Y)), nf(Y), pos="below right", size="scriptsize", gap=3)
