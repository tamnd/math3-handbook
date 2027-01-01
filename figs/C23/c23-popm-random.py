"""C23, Chapter 3, fig:popm-random. Twenty paths of ln N_t for ex:popm-good-bad: each year the factor is 2 or
0.45 with probability 1/2, N_0 = 1, t = 0, ..., 100. The upper line is t ln 1.225, the log of the mean E N_t; the
lower line is t E ln(lambda) = -0.0527 t.

The paths come from a fixed seed. The program checks E lambda = 1.225 and E ln lambda = ln(0.9)/2, and that the
mean of ln N_100 over the twenty paths lies within three standard errors of -5.27.
"""

import math
import random

from mhb.figlib import figure

UP, DOWN = 2.0, 0.45
MEAN = (UP + DOWN) / 2
MLOG = (math.log(UP) + math.log(DOWN)) / 2
assert abs(MEAN - 1.225) < 1e-12 and abs(MLOG - math.log(0.9) / 2) < 1e-12
SD = (math.log(UP) - math.log(DOWN)) / 2
rng = random.Random(20261231)
PATHS = []
for _ in range(20):
    x, p = 0.0, [(0, 0.0)]
    for t in range(1, 101):
        x += math.log(UP if rng.random() < 0.5 else DOWN)
        p.append((t, x))
    PATHS.append(p)
ends = [p[-1][1] for p in PATHS]
assert abs(sum(ends) / 20 - 100 * MLOG) < 3 * SD * 10 / math.sqrt(20)
LOW = min(min(y for _, y in p) for p in PATHS)
HIGH = max(max(y for _, y in p) for p in PATHS)
assert LOW > -25 and HIGH < 100 * math.log(MEAN)

ALT = ("Time t from 0 to 100 across, ln N up from -25 to 20. Twenty thin grey zigzag paths start at 0 and spread "
       "out; most drift down. A straight line rises from 0 to 20.3 at t = 100: the log of the mean. A second "
       "straight line falls from 0 to -5.3: the typical path. The paths stay around the lower line and far below "
       "the upper one.")


@figure("c23-popm-random", size=(0.7 * 5.3, 2.4), aspect="auto", alt=ALT)
def random_paths(c):
    c.axes(0, 104, -25, 22, xlabel="t", ylabel="\\ln N_t", xticks=[25, 50, 75, 100], yticks=[-20, -10, 0, 10, 20],
           over=2, origin=(0, -25), zero="")
    for p in PATHS:
        c.polyline(p, color="muted", width=0.4)
    c.segment((0, 0), (100, 100 * math.log(MEAN)), color="series1", width=1.2)
    c.segment((0, 0), (100, 100 * MLOG), color="series2", width=1.2)
    c.label((60, 60 * math.log(MEAN)), "t \\ln 1.225", pos="above left", size="footnotesize", color="series1")
    c.label((100, 100 * MLOG), "t \\, \\mathbb{E} \\ln \\lambda", pos="right", size="footnotesize",
            color="series2")
