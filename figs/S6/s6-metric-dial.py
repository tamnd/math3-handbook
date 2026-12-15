"""S6, Chapter 8, fig:metric-dial. The dial of a kitchen scale from 0 to 1 kg. There is a tick at each 50 g, a long
tick at each 100 g, and the numbers 0, 0.2, 0.4, 0.6, 0.8 and 1 in kilograms. The pointer shows 0.65 kg, which is
650 g.

Method: the dial turns 300 degrees clockwise from 0 at the top; a mass m kg sits at the angle 90 - 300 m degrees. The
ticks run over the 21 multiples of 0.05 kg, and the labels come from dec().
"""

import math
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, dec, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R = 1.6
READ = F(65, 100)
assert READ * 1000 == 650


def P(m, r):
    a = math.radians(90 - 300 * float(m))
    return (r * math.cos(a), r * math.sin(a))


@figure("s6-metric-dial", size=(WIDE, 2.4), alt="The dial of a kitchen scale from 0 to 1 kilogram, with a tick at each 50 grams. The pointer is at 0.65 kilograms.")
def dial(c):
    kid(c)
    c.circle((0, 0), R + 0.25, color="ink", width=1.1, fill=LIGHT)
    c.circle((0, 0), R, color="ink", width=0.6, fill="white")
    for k in range(21):
        m = F(k, 20)
        t = 0.3 if k % 2 == 0 else 0.17
        c.segment(P(m, R), P(m, R - t), color="ink", width=0.8 if k % 2 == 0 else 0.5)
        if k % 4 == 0:
            c.label(P(m, R - 0.62), dec(m), pos="center", size="normalsize")
    c.text((0, 0.55), "kg", pos="center", size="normalsize")
    c.path([(0, 0), P(READ, R - 0.12)], color="accent", width=1.6, arrow="->")
    c.circle((0, 0), 0.08, color="accent", fill="accent")
