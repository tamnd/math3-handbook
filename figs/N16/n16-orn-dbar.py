"""N16, Chapter 9, fig:orn-dbar. The best coupling of the laws (0.5, 0.5) and (0.6, 0.4), and two texts.

One uniform number u gives both symbols: a = 0 if u < 0.5, and b = 0 if u < 0.6. The texts use the first 60 numbers of
the generator with seed 1, a rule fixed before the first run. The program asserts the four masses of the coupling and
that the share of differing places among 10^5 numbers is within 0.005 of 0.1.
"""

import random

from mhb.figlib import FULL, figure, tint

N, ROW = 60, 20
RNG = random.Random(1)
U = [RNG.random() for _ in range(10 ** 5)]
A = [int(u >= 0.5) for u in U]
B = [int(u >= 0.6) for u in U]
assert abs(sum(a != b for a, b in zip(A, B)) / len(U) - 0.1) < 0.005
CUTS = [0, 0.5, 0.6, 1]
MASS = {}
for lo, hi in zip(CUTS, CUTS[1:]):
    m = (lo + hi) / 2
    MASS[(int(m >= 0.5), int(m >= 0.6))] = hi - lo
assert all(abs(MASS.get(k, 0) - v) < 1e-12 for k, v in {(0, 0): 0.5, (0, 1): 0, (1, 0): 0.1, (1, 1): 0.4}.items())

ALT = ("Left: two bars from 0 to 1. The upper one is cut at 0.5 into the symbols 0 and 1, the lower one at 0.6, and the "
       "strip between 0.5 and 0.6 is marked. Right: two texts of sixty symbols in three pairs of rows, with marks "
       "where they differ.")


@figure("n16-orn-dbar", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", ratios=(1.0, 1.7), alt=ALT)
def dbar(left, right):
    left.polygon([(0.5, -0.25), (0.6, -0.25), (0.6, 2.25), (0.5, 2.25)], fill=tint("accent", 0.76), color=None)
    for y, cut, name in ((1.2, 0.5, "p"), (0, 0.6, "q")):
        left.polygon([(0, y), (1, y), (1, y + 0.8), (0, y + 0.8)], color="ink", width=0.8)
        left.segment((cut, y), (cut, y + 0.8), color="ink", width=0.8)
        left.label((cut / 2, y + 0.4), "0", pos="center")
        left.label(((1 + cut) / 2, y + 0.4), "1", pos="center")
        left.label((0, y + 0.4), name, pos="left", gap=4)
    left.label((0.55, 2.25), "0.1", pos="above", size="footnotesize", color="accent")
    left.label((0.25, -0.05), "0.5", pos="below", size="footnotesize")
    left.label((0.8, -0.05), "0.4", pos="below", size="footnotesize")
    for k in range(3):
        top = 6.4 - 3.0 * k
        for i in range(ROW):
            a, b = A[k * ROW + i], B[k * ROW + i]
            if a != b:
                right.polygon([(i, top - 2.0), (i + 1, top - 2.0), (i + 1, top), (i, top)], fill=tint("accent", 0.65),
                              color=None)
            right.label((i + 0.5, top - 0.5), str(a), pos="center", size="footnotesize")
            right.label((i + 0.5, top - 1.5), str(b), pos="center", size="footnotesize")
        right.label((0, top - 0.5), "x", pos="left", size="footnotesize")
        right.label((0, top - 1.5), "y", pos="left", size="footnotesize")
