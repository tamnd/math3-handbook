"""S22, Chapter 8, fig:sdi-opening (index.md).

Thirty students each take a random sample of 25 students from a large school where 40% walk to school, and each
student finds the proportion of walkers in the sample. The 30 proportions, simulated with a fixed seed, as a dot plot.
"""
from collections import Counter

from mhb.figlib import FULL, figure
from s22_infer_draw import successes

N, P, REPS = 25, 0.4, 30
COUNTS = successes(8, N, P, REPS)
PHAT = sorted(k / N for k in COUNTS)
assert len(PHAT) == 30 and min(PHAT) == 0.2 and max(PHAT) == 0.56
assert Counter(COUNTS)[10] == 6            # six samples hit 0.40 exactly


@figure("s22-sdi-opening", size=(FULL, 1.7), aspect="auto", alt="A dot plot of 30 sample proportions on a scale from 0.1 to 0.7. The dots pile up between 0.28 and 0.44, with the highest columns of six dots at 0.36, 0.40 and 0.44. The smallest value is 0.20 and the largest is 0.56. A dashed vertical line marks the population proportion 0.4.")
def opening(c):
    c.axes(0.1, 0.7, 0, 7.2, xticks=[0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7], yticks=(), xlabel=r"\hat{p}", ylabel="",
           origin=(0.1, 0), zero="", over=0.03)
    for v, k in Counter(PHAT).items():
        for j in range(k):
            c.point((v, 0.55 + j * 1.05), color="accent", r=2.4)
    c.segment((0.4, 0), (0.4, 7.0), color="muted", dash="dashed")
    c.label((0.4, 7.0), "p = 0.4", pos="above", size="footnotesize")
