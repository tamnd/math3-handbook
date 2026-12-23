"""N16, Chapter 6, fig:gkm-map. The first branches of the Gauss map with E = [0.4, 0.7] and its preimages.

The preimage of E in branch k is the interval from 1/(k + 0.7) to 1/(k + 0.4). The program asserts the Gauss measure
0.2801 of E, the measures 0.1102, 0.0479 and 0.0268 of the first three preimages, and that the measures of all
preimages add up to the measure of E.
"""

import math

from mhb.figlib import FULL, figure

A, B, SHOWN = 0.4, 0.7, 9


def gauss(a, b):
    return math.log2((1 + b) / (1 + a))


PRE = [(1 / (k + B), 1 / (k + A)) for k in range(1, 200001)]
MU = [gauss(a, b) for a, b in PRE]
assert abs(gauss(A, B) - 0.2801) < 5e-5 and abs(sum(MU) - gauss(A, B)) < 1e-5
assert all(abs(m - v) < 5e-5 for m, v in zip(MU, (0.1102, 0.0479, 0.0268)))

ALT = ("The graph of the Gauss map on the unit square. Each branch falls from 1 to 0, and the branches get narrower "
       "to the left. A horizontal band marks the interval from 0.4 to 0.7, and vertical strips lead from the branches "
       "down to its preimages on the horizontal axis.")


@figure("n16-gkm-map", size=(FULL * 0.72, 2.8), aspect="auto", alt=ALT)
def branches(c):
    c.region([(0, A), (1, A), (1, B), (0, B)], color="light", k=0.55)
    for k in range(1, SHOWN + 1):
        a, b = PRE[k - 1]
        top = [(a + (b - a) * i / 20, 1 / (a + (b - a) * i / 20) - k) for i in range(21)]
        c.region([(a, 0), *top, (b, 0)], color="accent", k=0.65)
    c.axes(0, 1, 0, 1, xlabel="x", ylabel="Gx", xticks=[1 / 4, 1 / 3, 1 / 2, 1],
           xticklabels=[r"\tfrac14", r"\tfrac13", r"\tfrac12", "1"], yticks=[A, B, 1], over=0.05)
    for k in range(1, SHOWN + 1):
        c.function(lambda x, k=k: 1 / x - k, 1 / (k + 1), 1 / k, n=60, color="ink", width=0.9)
        c.segment((PRE[k - 1][0], 0), (PRE[k - 1][1], 0), color="accent", width=2.4)
    c.segment((0, A), (0, B), color="accent", width=2.4)
    c.label((0.93, (A + B) / 2), "E", pos="center", size="footnotesize")
