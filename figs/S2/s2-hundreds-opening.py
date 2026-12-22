"""S2, Chapter 1, fig:hundreds-opening. (a) A heap of 246 sticks. (b) The same sticks in 2 big bundles of a hundred, 4 bundles of ten and 6 loose sticks.

Method: (a) 246 short strokes at places drawn from a fixed seed inside an ellipse, each at a random angle, so the heap looks hard to count; the code checks the count. (b) big_bundle() twice (each exactly ten bundles of ten), bundle() 4 times and stick() 6 times; the code adds 100 + 100 + 10 + 10 + 10 + 10 + 6 ones and checks 246.
"""
import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import FILL, big_bundle, bundle, check, stick


ALT = ("(a) A heap of sticks: a tangle of many sticks lying every which way. (b) In bundles: 2 big bundles of a "
       "hundred, each tied with two bands, 4 bundles of ten and 6 loose sticks.")


@figure("s2-hundreds-opening", size=(FULL, 2.0), panels=2, ratios=(0.75, 1.5), alt=ALT)
def opening(a, b):
    kid(a)
    kid(b)
    rng = np.random.default_rng(246)
    n = 0
    while n < 246:
        x, y = rng.uniform(-1, 1, 2)
        if x * x + y * y > 1:
            continue
        t = rng.uniform(0, math.pi)
        cx, cy, h = 1.6 * x, 1.0 * y, 0.3
        a.segment((cx - h * math.cos(t), cy - h * math.sin(t)), (cx + h * math.cos(t), cy + h * math.sin(t)),
                  color="ink", width=0.45)
        n += 1
    check("sticks in the heap", n, 246)
    a.caption = "a heap of sticks"
    x, total = 0.0, 0
    for _ in range(2):
        x += big_bundle(b, x, 0.0, 1.9, w=0.15) + 0.4
        total += 100
    for _ in range(4):
        x += bundle(b, x, 0.0, 1.9, w=0.06) + 0.2
        total += 10
    x += 0.1
    for k in range(6):
        stick(b, x + k * 0.16, 0.0, 1.9, w=0.06)
        total += 1
    check("sticks in bundles", total, 246)
    b.caption = "in bundles"
