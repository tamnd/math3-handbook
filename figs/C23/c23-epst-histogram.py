"""C23, Chapter 5, fig:epst-histogram. The final sizes of 10 000 runs of the standard epidemic in the invented town
of sec:epst-opening: 1 000 susceptible people, one infected visitor, rate 2/1000 per pair, exponential infectious
times of mean 1, so R0 = 2.

The counts in bins of width 20 come from TestTown in examples/C23/stochastic (Sellke's construction, PCG seed
(1000, 2)). The program checks that they add up to 10 000, that 5 088 runs lie below 300, and that 1000 z = 796.8
for the root z of 1 - z = exp(-2 z).
"""

import math

from mhb.figlib import FULL, figure

BINS = [5076, 10, 2] + [0] * 29 + [1, 1, 10, 38, 136, 374, 775, 1238, 1281, 790, 239, 28, 1] + [0] * 5
assert len(BINS) == 50 and sum(BINS) == 10000 and sum(BINS[:15]) == 5088
z = 1.0
for _ in range(10000):
    z = 1 - math.exp(-2 * z)
assert abs(1000 * z - 796.8) < 0.05

ALT = ("A bar chart of 10 000 final sizes, from 0 to 1000 across. One tall bar at the left, near 0, holds 5 076 "
       "runs. Nothing lies between 60 and 640. A second group of bars forms a hump between 640 and 900, highest "
       "near 800, with 1 281 runs in the highest bar. A dashed line marks 797, the final size of the differential "
       "equation.")


@figure("c23-epst-histogram", size=(0.8 * FULL, 2.3), aspect="auto", alt=ALT)
def histogram(c):
    c.axes(0, 1000, 0, 5500, xlabel="T", ylabel="\\text{runs}", xticks=[200, 400, 600, 800, 1000],
           yticks=[1000, 2000, 3000, 4000, 5000], over=40)
    for k, h in enumerate(BINS):
        if h:
            c.polygon([(20 * k, 0), (20 * k + 20, 0), (20 * k + 20, h), (20 * k, h)], fill="accent", color="ink",
                      width=0.4)
    c.segment((1000 * z, 0), (1000 * z, 3000), color="muted", dash="dashed")
    c.label((1000 * z, 3000), "1000 z = 797", pos="above", size="footnotesize", color="muted")
    c.label((20, 5076), "5076", pos="right", size="footnotesize")
