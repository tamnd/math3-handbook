"""N16, Chapter 4, fig:wmx-density. The sequence that is 1 at the squares and 0 elsewhere, and its means.

The program asserts that the mean over n < N is the number of the squares below N, divided by N, that this number is
at most sqrt N + 1, and that the last mean is 1/10.
"""

import math

from mhb.figlib import FULL, figure

N = 100
SEQ = [1 if math.isqrt(n) ** 2 == n else 0 for n in range(N)]
MEAN = [sum(SEQ[:k]) / k for k in range(1, N + 1)]
assert sum(SEQ) == 10 and MEAN[-1] == 0.1 and MEAN[0] == 1.0
assert all(k * m <= math.sqrt(k) + 1 for k, m in enumerate(MEAN, 1))

ALT = ("A graph over n from 0 to 99. Dots at height 1 stand at the squares 0, 1, 4, 9 and so on up to 81, and all "
       "other dots are at height 0. A line, the means, starts at 1 and goes down with small jumps to 0.1.")


@figure("n16-wmx-density", size=(FULL * 0.9, 2.0), aspect="auto", alt=ALT)
def density(c):
    c.axes(0, 104, 0, 1.12, xlabel="n", ylabel="", xticks=[4, 9, 16, 25, 36, 49, 64, 81, 100], yticks=[0.5, 1],
           yticklabels=["0.5", "1"], over=0.0)
    c.curve([(k, m) for k, m in enumerate(MEAN, 1)], color="ink", width=1.2)
    for n, a in enumerate(SEQ):
        if a:
            c.segment((n, 0), (n, 1), color="light", width=0.6)
        c.point((n, a), color="accent", r=2.0 if a else 1.1)
    c.text((57, 0.17), "means", pos="above", size="footnotesize")
    c.label((81, 1), "a_n", pos="right", size="footnotesize", gap=5)
