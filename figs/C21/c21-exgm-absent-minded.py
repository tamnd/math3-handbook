"""C21, Chapter 5, fig:exgm-absent-minded. The absent-minded driver of Piccione and Rubinstein.

Left: the tree. At the first junction E (exit) gives 0 and C (continue) leads to the second junction, where E gives 4
and C gives 1. The dashed curve joins the two junctions, which form one information set. Right: the payoff
4p - 3p^2 of the behavior strategy that continues with the probability p at each junction, with the payoffs 0 of
exit and 1 of continue. The program computes the payoff from the tree and checks the text: it is 4p - 3p^2, it is
largest at p = 2/3 with the value 4/3, and the mixtures of the two pure strategies give at most 1.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def payoff(p):
    """The payoff of continue with the probability p at each junction, computed along the three paths of the tree."""
    return (1 - p) * 0 + p * (1 - p) * 4 + p * p * 1


GRID = [Fr(k, 300) for k in range(301)]
assert all(payoff(p) == 4 * p - 3 * p * p for p in GRID)
assert max(GRID, key=payoff) == Fr(2, 3) and payoff(Fr(2, 3)) == Fr(4, 3)
assert all((1 - a) * payoff(0) + a * payoff(1) <= 1 for a in GRID)

ROOT, SECOND, END = (0.0, 2.0), (0.9, 1.0), (1.8, 0.0)
EXIT1, EXIT2 = (-0.9, 1.0), (0.0, 0.0)


def bezier(a, c, b, n=40):
    return [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * c[0] + t * t * b[0],
             (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * c[1] + t * t * b[1]) for t in (k / n for k in range(n + 1))]


ALT = ("Two panels. Left: a game tree. At the first node, E leads to the payoff 0 and C leads to a second node; at "
       "the second node, E leads to 4 and C leads to 1. A dashed curve joins the two nodes. Right: the graph of 4p "
       "minus 3 p squared for p from 0 to 1, a parabola that starts at 0, has its top 4 thirds at p equal to 2 "
       "thirds, and ends at 1. A dashed line at height 1 is marked continue, and the axis at height 0 is marked "
       "exit.")


@figure("c21-exgm-absent-minded", size=(FULL * 0.75, 1.95), panels=2, aspect="auto", alt=ALT)
def absent_minded(tree, graph):
    tree.view(-1.3, 2.3, -0.4, 2.45)
    for a, b, name, side in ((ROOT, EXIT1, "E", "above left"), (ROOT, SECOND, "C", "above right"),
                             (SECOND, EXIT2, "E", "above left"), (SECOND, END, "C", "above right")):
        tree.segment(a, b, color="ink", width=0.8)
        tree.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), name, pos=side, gap=1.5)
    tree.curve(bezier(ROOT, (1.15, 2.15), SECOND), color="ink", width=0.8, dash="dashed")
    tree.label((0.95, 1.85), "1", pos="right", gap=2)
    for q in (ROOT, SECOND):
        tree.point(q)
    for q, pay in ((EXIT1, 0), (EXIT2, 4), (END, 1)):
        tree.label(q, str(pay), pos="below", gap=3)

    graph.view(-0.25, 1.3, -0.3, 1.75)
    graph.axes(0, 1, 0, 1.45, xlabel="p", ylabel="", xticks=[Fr(2, 3), 1], yticks=[1, Fr(4, 3)],
               xticklabels=[r"\tfrac23", "1"], yticklabels=["1", r"\tfrac43"], over=0.12)
    graph.segment((0, 1), (1, 1), color="muted", width=0.5, dash="dashed")
    graph.helper((2 / 3, 0), (2 / 3, 4 / 3))
    graph.helper((0, 4 / 3), (2 / 3, 4 / 3))
    graph.function(lambda x: 4 * x - 3 * x * x, 0, 1, color="accent")
    graph.point((2 / 3, 4 / 3), color="accent")
    graph.text((0.69, 1), "continue", pos="below right", size="footnotesize")
    graph.text((0.3, 0), "exit", pos="above", size="footnotesize")
