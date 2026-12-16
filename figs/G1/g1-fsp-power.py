"""G1, Chapter 12, fig:fsp-power. The maps x^n on [0, 1] for n = 1, 2, 4, 8, 16.

At each x < 1 the values decrease to 0, and at x = 1 they are all 1. The pointwise limit is 0 on [0, 1) and 1 at 1,
drawn as a segment with a hollow end and a filled point. Each graph comes within 1/4 of the limit only on part of
the interval: x^n = 1/2 at the point 2^(-1/n), where the limit is 0. The program checks these values.
"""

from mhb.figlib import FULL, figure

NS = [1, 2, 4, 8, 16]
assert all((0.9 ** a) > (0.9 ** b) for a, b in zip(NS, NS[1:]))
assert all(abs((2 ** (-1 / n)) ** n - 0.5) < 1e-12 and 2 ** (-1 / n) < 1 for n in NS)
ALT = ("Axes over the unit square with the graphs of x to the n for n equal to 1, 2, 4, 8 and 16. The graphs bend "
       "down towards the x-axis as n grows and all pass through the point (1, 1). The limit is drawn in accent "
       "colour: the segment from 0 to 1 on the x-axis with a hollow end at 1, and a filled point at (1, 1).")


@figure("g1-fsp-power", size=(FULL * 0.55, 2.2), aspect="equal", alt=ALT)
def power(c):
    c.axes(0, 1.05, 0, 1.08, xticks=[1], yticks=[1])
    for n in NS:
        c.function(lambda x, n=n: x ** n, 0, 1, color="ink", width=0.9)
    c.label((0.55, 0.55), "n = 1", pos="above left", size="scriptsize")
    c.label((0.94, 0.94 ** 16), "n = 16", pos="right", size="scriptsize")
    c.segment((0, 0), (1, 0), color="accent", width=1.8)
    c.point((1, 0), r=1.8, color="accent", hollow=True)
    c.point((1, 1), r=1.8, color="accent")
    c.view(-0.08, 1.25, -0.12, 1.2)
