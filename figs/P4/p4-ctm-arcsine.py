"""P4, Chapter 12, fig:ctm-arcsine. Five paths with their last zero before 1, and the law of the last zero.

Panel a: seed 27, five paths of 1000 steps, the last zero is the last sign change. Panel b: the same generator gives
20000 paths with 100 steps, and the bridge step finds zeros between two values of the same sign. The program checks
each class against the arcsine law within four standard errors.
"""

import math

import numpy as np
from _ctm import bars, thin, walk

from mhb.figlib import FULL, figure

rng = np.random.default_rng(27)
PATHS = [walk(rng, 1000, 1e-3) for _ in range(5)]
LAST = [(int(np.nonzero(p[:-1] * p[1:] <= 0)[0][-1]) + 1) * 1e-3 for p in PATHS]
assert min(np.diff(sorted(LAST))) > 0.07

RUNS, N, CLASSES = 20000, 100, 20
B = np.hstack([np.zeros((RUNS, 1)), np.cumsum(rng.standard_normal((RUNS, N)) / math.sqrt(N), axis=1)])
X, Y = B[:, :-1], B[:, 1:]
ZERO = (X * Y <= 0) | (rng.random(X.shape) < np.exp(-2 * np.abs(X * Y) * N))
STEP = N - 1 - np.argmax(ZERO[:, ::-1], axis=1)
FREQ = np.bincount(STEP // (N // CLASSES), minlength=CLASSES) / RUNS


def law(s):
    return 2 / math.pi * math.asin(math.sqrt(s))


for i, f in enumerate(FREQ):
    p = law((i + 1) / CLASSES) - law(i / CLASSES)
    assert abs(f - p) < 4 * math.sqrt(p * (1 - p) / RUNS)

ALT = ("Two panels. In panel a five ragged paths in five colours run from 0 over the times from 0 to 1. On the axis a "
       "dot for each path marks its last zero, two of them before the time 0.2 and one after 0.6. In panel b a "
       "histogram on the range from 0 to 1 has its highest bars at the two ends and is low and flat between them. A "
       "smooth curve in the form of a U fits it.")


@figure("p4-ctm-arcsine", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def arcsine(a, b):
    a.axes(0, 1, -1.5, 1.5, xlabel="t", ylabel="B_t", xticks=[1], yticks=[-1, 1], over=0.06, zero="", halo=True)
    b.axes(0, 1, 0, 3.2, xlabel="s", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3], over=0.06)
    for i, (p, g) in enumerate(zip(PATHS, LAST), start=1):
        a.curve(thin(1e-3 * np.arange(1001), p, 140), color=f"series{i}", width=0.4)
    for i, g in enumerate(LAST, start=1):
        a.point((g, 0), color=f"series{i}", r=2.0)
    bars(b, 0, 1 / CLASSES, [float(f) * CLASSES for f in FREQ], "series1", 0.7)
    s0 = 0.0101
    b.curve([(s, 1 / (math.pi * math.sqrt(s * (1 - s)))) for s in
             (0.5 - math.cos(math.pi * k / 80) * (0.5 - s0) for k in range(81))], color="ink", width=0.9)
