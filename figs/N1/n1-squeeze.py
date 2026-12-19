"""N1, Chapter 2, fig:seq-squeeze. The squeeze theorem for sin(n)/n.

The points (n, sin(n)/n) for n = 1 to 30 lie between the points of -1/n and 1/n, drawn as dashed curves; both outer
sequences tend to 0, so the middle one is squeezed to 0 too. The method: the program checks
-1/n <= sin(n)/n <= 1/n for n up to 1000.
"""

import math

from mhb.figlib import FULL, figure, style

NMAX = 30
assert all(-1 / n <= math.sin(n) / n <= 1 / n for n in range(1, 1001))

ALT = ("A plot over n = 1 to 30. Two dashed curves, 1/n above the axis and -1/n below it, close in on the axis "
       "from both sides. Points of the sequence sin(n)/n jump between them, never outside, and are squeezed toward "
       "0 with them.")


@figure("n1-squeeze", size=(FULL, 2.4), aspect="auto", alt=ALT)
def squeeze(c):
    c.axes(0, NMAX + 0.5, -1.2, 1.05, xlabel="n", ylabel="", xticks=[1, 10, 20], yticks=[-1, 0, 1], origin=(0, -1.2))
    c.segment((0, 0), (NMAX + 0.5, 0), color="muted", width=style.CTRL, dash="dashed")
    c.function(lambda x: 1 / x, 0.95, NMAX + 0.5, color="accent", width=style.CTRL, dash="dashed")
    c.function(lambda x: -1 / x, 0.95, NMAX + 0.5, color="accent", width=style.CTRL, dash="dashed")
    for n in range(1, NMAX + 1):
        c.point((n, 1 / n), r=1.0, color="accent")
        c.point((n, -1 / n), r=1.0, color="accent")
        c.point((n, math.sin(n) / n), r=1.5)
    c.label((4, 0.25), r"c_n = \tfrac{1}{n}", pos="above right", color="accent", size="footnotesize", gap=2)
    c.label((4, -0.25), r"a_n = -\tfrac{1}{n}", pos="below right", color="accent", size="footnotesize", gap=2)
    c.arrow((22, 0.45), (20.2, 0.08), width=style.CTRL)
    c.label((22, 0.45), r"b_n = \tfrac{\sin n}{n}", pos="above", size="footnotesize", gap=2)
