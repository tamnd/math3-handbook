"""D2, Chapter 7, fig:smb-parameter. The distribution of the number of parts of the compositions of 20.

The method: the program counts the compositions of 20 with k parts as binom(19, k - 1), checks that they add to
2^19, and computes the mean and the standard deviation from the counts: 10.5 and sqrt(19)/2, as @thm:smb-mean-variance
gives. The bars are in series1, the mean is the dashed line and the band of one standard deviation is shaded.
"""

import math
from math import comb

from mhb.figlib import WIDE, figure, style, tint

N = 20
COUNTS = {k: comb(N - 1, k - 1) for k in range(1, N + 1)}
TOTAL = sum(COUNTS.values())
MEAN = sum(k * a for k, a in COUNTS.items()) / TOTAL
VAR = sum(k * k * a for k, a in COUNTS.items()) / TOTAL - MEAN ** 2
assert TOTAL == 2 ** (N - 1) and MEAN == 10.5 and abs(VAR - 19 / 4) < 1e-9
SD = math.sqrt(VAR)
assert round(SD, 2) == 2.18
SCALE = 1e4

ALT = ("A bar chart of the number of compositions of 20 with k parts, for k from 1 to 20. The bars rise from 1 at "
       "k = 1 to a peak of 92378 at k = 10 and 11, and fall back to 1 at k = 20. A dashed vertical line marks the "
       "mean 10.5, and a shaded band covers the values within 2.18 of the mean.")


@figure("d2-smb-parameter", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def parameter(c):
    top = 10.0
    c.polygon([(MEAN - SD, 0), (MEAN + SD, 0), (MEAN + SD, top), (MEAN - SD, top)], color=None,
              fill=tint("muted", 0.85), layer=0)
    c.axes(0, N + 0.6, 0, top, xlabel="k", ylabel=r"\binom{19}{k-1}", xticks=[1, 5, 10, 15, 20],
           yticks=[0, 2.5, 5, 7.5], yticklabels=["0", "25\\,000", "50\\,000", "75\\,000"])
    for k, a in COUNTS.items():
        h = a / SCALE
        c.polygon([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, h), (k - 0.35, h)], color="series1",
                  width=style.AXIS, fill=tint("series1", 0.6))
    c.segment((MEAN, 0), (MEAN, top), color="ink", dash="dashed", width=style.VECTOR)
    c.label((MEAN, top), r"10.5", pos="above", size="footnotesize")
