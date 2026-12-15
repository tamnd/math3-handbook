"""S4, Chapter 11, fig:s4-est4-practice. A number line from 0 to 10 000 with the points A, B, C and D at 1000, 3000,
6000 and 9000. The exercise matches each product to the point nearest to it: 19 x 52 = 988 (A), 61 x 49 = 2989 (B),
98 x 61 = 5978 (C), 89 x 101 = 8989 (D).

Method: the code checks each product and that its nearest point is the one of the answer.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_est4 import line, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

POINTS = {"A": 1000, "B": 3000, "C": 6000, "D": 9000}
PRODUCTS = [((19, 52), "A"), ((61, 49), "B"), ((98, 61), "C"), ((89, 101), "D")]
for (p, q), name in PRODUCTS:
    assert min(POINTS, key=lambda k: abs(POINTS[k] - p * q)) == name


@figure("s4-est4-practice", size=(FULL, 1.2), alt="A number line from 0 to 10 000 with ticks at each thousand. Arrows mark A at 1000, B at 3000, C at 6000 and D at 9000.")
def practice(c):
    kid(c)
    X = line(c, 0, 10_000, 1000, 10.0 / 10_000, size="small", fmt=tex)
    for name, v in POINTS.items():
        c.arrow((X(v), 0.75), (X(v), 0.2), color="accent", width=0.9)
        c.label((X(v), 0.75), name, pos="above", size="normalsize", math=False, gap=1)
