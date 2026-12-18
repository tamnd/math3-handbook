"""N6, Chapter 9, fig:radn-conditional. A function and its conditional expectation on four cells.

f(x) = 1 + sin(2 pi x) + x on [0, 1], and the cells [0, 0.2), [0.2, 0.5), [0.5, 0.7), [0.7, 1]. On each cell
E[f | G] is the average of f. The averages are about 1.650, 2.044, 1.050 and 1.156.

The program computes the averages from the antiderivative, checks them with midpoint sums, and checks that the
integral of f - E[f | G] over each cell is 0.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 1 + math.sin(2 * math.pi * x) + x


def Fi(x):
    return x - math.cos(2 * math.pi * x) / (2 * math.pi) + x * x / 2


CELLS = [(0, 0.2), (0.2, 0.5), (0.5, 0.7), (0.7, 1)]
AV = [(Fi(b) - Fi(a)) / (b - a) for a, b in CELLS]
for (a, b), v, want in zip(CELLS, AV, (1.650, 2.044, 1.050, 1.156)):
    n = 20000
    s = sum(f(a + (b - a) * (i + 0.5) / n) for i in range(n)) / n
    assert abs(s - v) < 1e-8 and abs(v - want) < 5e-4, (a, v)
    assert abs(sum(f(a + (b - a) * (i + 0.5) / n) - v for i in range(n)) * (b - a) / n) < 1e-8

ALT = ("A graph on [0, 1] of a wave that rises to about 2.3 near x = 0.28, falls to about 0.7 near x = 0.72 and "
       "rises to 2 at x = 1. Dashed lines cut the interval into four cells, and on each cell a flat thick segment "
       "is drawn at the height of the average of the wave on that cell.")


@figure("n6-radn-conditional", size=(FULL * 0.7, 2.1), aspect="auto", alt=ALT)
def conditional(p):
    p.axes(0, 1.06, 0, 2.5, xlabel="x", ylabel="", xticks=[0.2, 0.5, 0.7, 1], yticks=[1, 2], over=0.06)
    for a, b in CELLS[1:]:
        p.helper((a, 0), (a, 2.35))
    p.function(f, 0, 1, n=300, color="muted", width=1.0)
    for (a, b), v in zip(CELLS, AV):
        p.segment((a, v), (b, v), color="accent", width=1.8)
    p.label((1, f(1)), "f", pos="right", size="small")
    p.label((0.79, AV[3]), r"\mathbb{E}[f \mid \mathcal{G}]", pos="above", size="small")
