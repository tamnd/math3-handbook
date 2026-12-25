"""N20, Chapter 9, fig:fefl-opening. k parallel segments with the multiplicity 1/k, for k = 2, 5, 14.

The width of a line is proportional to 1/k. The program checks that the mass is 1 for each k, and that the current applied to one form
tends to the integral over the square.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

COUNTS = (2, 5, 14)
WIDTH = 8.0


def value(k):
    """T_k on the form exp(x + y) dx."""
    return (math.e - 1) * np.exp(np.arange(1, k + 1) / k).mean()


LIMIT = (math.e - 1) ** 2
errors = [abs(value(k) - LIMIT) for k in (*COUNTS, 10**5)]
assert errors == sorted(errors, reverse=True) and errors[-1] < 1e-4
assert np.allclose([sum(WIDTH / k for _ in range(k)) for k in COUNTS], WIDTH)
ALT = ("Three equal squares with horizontal lines. The first square has two thick lines, the second has five thinner lines, and the "
       "third has fourteen thin lines. Arrows point to the right.")


@figure("n20-fefl-opening", size=(FULL * 0.95, 1.95), panels=3, share=True, ratios=[1, 1, 1], alt=ALT)
def draw(*panels):
    for c, k in zip(panels, COUNTS):
        c.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="muted", width=0.6)
        for j in range(1, k + 1):
            c.segment((0, j / k), (1, j / k), color="series1", width=WIDTH / k)
        c.arrow((0.3, 0.06 if k < 14 else -0.09), (0.7, 0.06 if k < 14 else -0.09), color="series1", width=1.0)
        c.caption = f"$k = {k}$"
