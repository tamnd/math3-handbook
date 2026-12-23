"""N16, Chapter 10, fig:edc-histogram. Conditional measures from a histogram of 10^5 points of the density x + y.

The rule, fixed before the run: random.Random(1), 10^5 points, ten strips, ten cells, and the pictures of the first
and the last strip. A point has the density 2x in x or 2y in y, each with the probability 1/2, and is uniform in the
other coordinate. The program asserts that each of the 100 cells is within 4.5 standard deviations of the exact
measure of the middle line of its strip.
"""

import math
import random

from mhb.figlib import FULL, figure, tint

G = random.Random(1)
COUNT = [[0] * 10 for _ in range(10)]
for _ in range(100000):
    u, v = math.sqrt(G.random()), G.random()
    x, y = (u, v) if G.random() < 0.5 else (v, u)
    COUNT[min(int(10 * x), 9)][min(int(10 * y), 9)] += 1
DENSITY = []
for s, row in enumerate(COUNT):
    n, x = sum(row), (s + 0.5) / 10
    DENSITY.append([10 * k / n for k in row])
    for c, k in enumerate(row):
        p = (x + (c + 0.5) / 10) / (x + 0.5) / 10
        assert abs(k / n - p) < 4.5 * math.sqrt(p * (1 - p) / n)

ALT = ("Two histograms with ten bars each over y from 0 to 1, and a straight line through the tops of the bars. "
       "Left, the line rises from near 0 to 1.9. Right, it rises from 0.66 to 1.34.")


@figure("n16-edc-histogram", size=(FULL * 0.95, 2.4), panels=2, aspect="auto", alt=ALT)
def histogram(left, right):
    for p, s in ((left, 0), (right, 9)):
        x = (s + 0.5) / 10
        for c, h in enumerate(DENSITY[s]):
            p.polygon([(c / 10, 0), ((c + 1) / 10, 0), ((c + 1) / 10, h), (c / 10, h)], fill=tint("accent", 0.75),
                      color="muted", width=0.4)
        p.axes(0, 1.1, 0, 2.1, xlabel="y", ylabel="", xticks=[0.5, 1], xticklabels=["0.5", "1"], yticks=[1, 2],
               yticklabels=["1", "2"], zero="0", over=0.0)
        p.segment((0, x / (x + 0.5)), (1, (x + 1) / (x + 0.5)), color="ink", width=1.1)
        p.label((0.5, 2.0), f"x = {x:.2f}", pos="center", size="footnotesize")
