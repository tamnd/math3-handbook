"""S12, Chapter 8, fig:irr-closer. Fractions close to sqrt(2) on two number lines. The top line goes from 1.3 to 1.55
with 7/5 on the left of sqrt(2) and 10/7 and 3/2 on the right. The bottom line magnifies the part from 1.413 to
1.417 with 41/29 on the left of sqrt(2) and 99/70 and 17/12 on the right. Dashed lines join the ends of the part.

Method: the code compares each fraction p/q with sqrt(2) in whole numbers, by the sign of p^2 - 2 q^2, and checks
that each fraction lies in its range and on the side that the picture shows.
"""

import math
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import ruler  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R2 = math.sqrt(2)
TOP = [(F(7, 5), "below"), (F(10, 7), "above"), (F(3, 2), "above")]
BOT = [(F(41, 29), "above"), (F(99, 70), "above"), (F(17, 12), "above")]
T0, T1 = F(13, 10), F(31, 20)
B0, B1 = F(1413, 1000), F(1417, 1000)
for fr, _ in TOP:
    assert T0 <= fr <= T1
for fr, _ in BOT:
    assert B0 <= fr <= B1
left = [fr for fr, _ in TOP + BOT if fr.numerator ** 2 < 2 * fr.denominator ** 2]
assert left == [F(7, 5), F(41, 29)]
assert B0 ** 2 < 2 < B1 ** 2
W = 10.0
YT, YB = 1.9, 0.0


def t(v):
    return float((v - T0) / (T1 - T0)) * W


def b(v):
    return float((v - B0) / (B1 - B0)) * W


def frac(fr):
    return rf"\tfrac{{{fr.numerator}}}{{{fr.denominator}}}"


@figure("s12-irr-closer", size=(WIDE, 2.1), alt="Two number lines. The top line from 1.3 to 1.55 marks 7 fifths on the left of root 2 and 10 sevenths and 3 halves on the right. The bottom line magnifies the part from 1.413 to 1.417; it marks 41 over 29 on the left of root 2 and 99 over 70 and 17 over 12 on the right.")
def closer(c):
    ticks = [T0 + F(k, 20) for k in range(6)]
    ruler(c, 0, W, YT, [t(v) for v in ticks], [str(float(v)) for v in ticks], above=False)
    bt = [B0 + F(k, 1000) for k in range(5)]
    ruler(c, 0, W, YB, [b(v) for v in bt], [str(float(v)) if k % 2 == 0 else "" for k, v in enumerate(bt)])
    for fr, pos in TOP:
        c.point((t(fr), YT), frac(fr), pos="above", size="footnotesize")
    for fr, pos in BOT:
        c.point((b(fr), YB), frac(fr), pos=pos, size="footnotesize")
    c.point((t(R2), YT), r"\sqrt{2}", pos="above", color="accent", size="footnotesize")
    c.point((b(R2), YB), r"\sqrt{2}", pos="below", color="accent", size="footnotesize")
    c.segment((t(B0), YT - 0.45), (b(B0), YB + 0.12), color="muted", dash="dashed")
    c.segment((t(B1), YT - 0.45), (b(B1), YB + 0.12), color="muted", dash="dashed")
