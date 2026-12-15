"""S4, Chapter 3, fig:s4-rnd4-recall. The number 4372 on two number lines. (a) From 4370 to 4380: 4372 is 2 from
4370 and 8 from 4380, so to the nearest ten it rounds to 4370. (b) From 4300 to 4400: 4372 is 72 from 4300 and 28
from 4400, so to the nearest hundred it rounds to 4400. The dashed lines mark the middles, 4375 and 4350.

Method: round_line() of the kit draws each stretch with the hops to both ends; the code checks the two roundings with
rnd() and the four distances.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import rnd, round_line  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 4372
assert rnd(N, 10) == 4370 and rnd(N, 100) == 4400
assert (N - 4370, 4380 - N, N - 4300, 4400 - N) == (2, 8, 72, 28)


@figure("s4-rnd4-recall", size=(FULL, 3.2), alt="Two number lines. The first goes from 4370 to 4380 with 4372 on it, 2 from 4370 and 8 from 4380. The second goes from 4300 to 4400 with 4372 on it, 72 from 4300 and 28 from 4400. Dashed lines mark the middles 4375 and 4350.")
def recall(c):
    kid(c)
    for k, unit in enumerate((10, 100)):
        y = -3.2 * k
        c.text((0, y + 0.9), f"({'ab'[k]})", pos="right", size="large")
        round_line(c, N, unit, y=y, x0=1.0, length=12.0)
