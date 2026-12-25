"""N1, Chapter 10, fig:ri-dirichlet-not-integrable. Each lower sum of Dirichlet's function is 0 and each upper sum is 1.

Dirichlet's function is 1 at the rational points of [0, 1] and 0 at the irrational points. (a) Its graph, drawn as two
dotted lines: no picture can show it, since both sets are dense. (b) For any partition, here one with five pieces,
each piece holds a rational and an irrational point, so m_k = 0 and M_k = 1. The upper rectangles fill the unit
square, and the lower rectangles are flat. The program checks that the upper sum is 1 and the lower sum 0 for the
partition shown, with fractions.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style

P = [Fr(0), Fr(1, 6), Fr(2, 5), Fr(1, 2), Fr(4, 5), Fr(1)]
assert sum((P[k] - P[k - 1]) * 1 for k in range(1, len(P))) == 1
assert sum((P[k] - P[k - 1]) * 0 for k in range(1, len(P))) == 0


@figure("n1-dirichlet-not-integrable", size=(FULL, 1.9), panels=2, aspect="auto", alt="Left: two dotted horizontal lines over the unit interval, one at height 1 for the rational x and one at height 0 for the irrational x. Right: the unit square split into five tall rectangles of height 1, the upper rectangles; the lower rectangles have height 0.")
def dirichlet(a, b):
    a.axes(0, 1.1, 0, 1.25, xlabel="x", ylabel="y", xticks=[1], yticks=[1])
    a.segment((0, 1), (1, 1), color="accent", width=style.CURVE, dash="dotted")
    a.segment((0, 0.012), (1, 0.012), color="grey", width=style.CURVE, dash="dotted")
    a.label((0.5, 1), r"x \in \mathbb{Q}", pos="above", size="footnotesize")
    a.label((0.5, 0.012), r"x \notin \mathbb{Q}", pos="above", size="footnotesize")
    a.caption = "Dirichlet's function"
    b.axes(0, 1.1, 0, 1.25, xlabel="x", ylabel="y", xticks=[float(x) for x in P], xticklabels=[r"$x_0$", r"$x_1$", r"$x_2$", r"$x_3$", r"$x_4$", r"$x_5$"], yticks=[1])
    for k in range(1, len(P)):
        x0, x1 = float(P[k - 1]), float(P[k])
        b.region([(x0, 0), (x1, 0), (x1, 1), (x0, 1)], color="grey", k=0.75, edge="ink", width=style.CONSTR)
    b.segment((0, 0), (1, 0), color="accent", width=style.CURVE)
    b.caption = r"$U(f, P) = 1$, $L(f, P) = 0$"
