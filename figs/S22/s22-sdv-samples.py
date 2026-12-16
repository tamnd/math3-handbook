"""S22, Chapter 3, fig:sdv-samples.

The population 1, 2, 3 has the mean 2 and sigma^2 = 2/3. The 9 ordered samples of size 2, drawn with replacement,
are equally likely. For each sample, v is the mean square deviation with the divisor n = 2, and s^2 uses the divisor
n - 1 = 1. The values of v are 0 (3 times), 0.25 (4 times) and 1 (2 times), with the mean 1/3. The values of s^2 are
0, 0.5 and 2, with the mean 2/3 = sigma^2.
"""
from fractions import Fraction as F
from itertools import product

from mhb.figlib import FULL, figure

POP = [1, 2, 3]
MU = F(sum(POP), 3)
VAR = sum((x - MU) ** 2 for x in POP) / 3
V, S2 = [], []
for a, b in product(POP, POP):
    m = F(a + b, 2)
    ss = (a - m) ** 2 + (b - m) ** 2
    V.append(ss / 2)
    S2.append(ss / 1)
assert MU == 2 and VAR == F(2, 3)
assert sorted(V) == [0] * 3 + [F(1, 4)] * 4 + [1] * 2 and sum(V) / 9 == F(1, 3)
assert sum(S2) / 9 == VAR


@figure("s22-sdv-samples", size=(FULL, 1.9), aspect="auto", alt="Two dot plots from 0 to 2. The top row shows the 9 values of v, the mean square deviation with divisor 2: three at 0, four at 0.25, two at 1, with mean 1/3. The bottom row shows the 9 values of s squared: three at 0, four at 0.5, two at 2, with mean 2/3. A dashed vertical line at 2/3 marks the population variance.")
def samples(c):
    c.segment((0, 0), (2.2, 0), color="muted", width=0.5)
    for t in (0, 0.5, 1, 1.5, 2):
        c.tick((t, 0), (0, 1))
        c.label((t, 0), f"{t:g}", pos="below", size="footnotesize", gap=2.6)
    c.segment((2 / 3, 0), (2 / 3, 3.7), color="ink", dash="dashed", width=0.8)
    c.label((2 / 3, 3.7), r"\sigma^2 = \tfrac23", pos="above", size="footnotesize")
    for y, vals, name, mean in ((2.6, V, "v", F(1, 3)), (0.8, S2, "s^2", F(2, 3))):
        seen = {}
        for x in vals:
            k = seen.get(x, 0)
            seen[x] = k + 1
            c.point((float(x), y + 0.22 * k), color="accent")
        c.segment((float(mean), y - 0.3), (float(mean), y - 0.05), color="ink", width=1.2)
        c.label((-0.05, y), name, pos="left", size="footnotesize")
        c.text((float(mean), y - 0.3), f"mean {mean}", pos="below right", size="scriptsize")
