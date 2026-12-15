"""S12, Chapter 7, fig:sqr-squeeze. Squeezing the square root of 40: the top line runs from 6 to 7 in steps of 0.1,
and the part from 6.3 to 6.4 is marked; the bottom line magnifies this part, in steps of 0.01, and the part from
6.32 to 6.33 is marked. Dashed lines join the ends of the magnified part.

Method: the bounds come from squeeze of the kit, which works in whole numbers: 63^2 <= 4000 < 64^2 and
632^2 <= 400000 < 633^2. The code checks the squares 6.3^2 = 39.69, 6.4^2 = 40.96, 6.32^2 = 39.9424 and
6.33^2 = 40.0689 with exact fractions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_sqr import MID, ruler, squeeze  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

lo1, hi1 = squeeze(40, 1)
lo2, hi2 = squeeze(40, 2)
assert (lo1, hi1) == (6.3, 6.4) and (lo2, hi2) == (6.32, 6.33)
assert F("6.3") ** 2 == F("39.69") and F("6.4") ** 2 == F("40.96")
assert F("6.32") ** 2 == F("39.9424") and F("6.33") ** 2 == F("40.0689")
assert F("6.32") ** 2 < 40 < F("6.33") ** 2

W = 10.0
TOP, BOT = 1.8, 0.0


def t(v):
    return (v - 6) * W


def b(v):
    return (v - 6.3) * W * 10


@figure("s12-sqr-squeeze", size=(WIDE, 2.0), alt="Two number lines. The top line goes from 6 to 7 in steps of 0.1, and the part from 6.3 to 6.4 is shaded. The bottom line magnifies this part: it goes from 6.3 to 6.4 in steps of 0.01, and the part from 6.32 to 6.33 is shaded.")
def squeeze_fig(c):
    c.polygon([(t(lo1), TOP - 0.1), (t(hi1), TOP - 0.1), (t(hi1), TOP + 0.1), (t(lo1), TOP + 0.1)], fill=MID,
              color=None)
    c.polygon([(b(lo2), BOT - 0.1), (b(hi2), BOT - 0.1), (b(hi2), BOT + 0.1), (b(lo2), BOT + 0.1)], fill=MID,
              color=None)
    top_vals = [6 + k / 10 for k in range(11)]
    ruler(c, 0, W, TOP, [t(v) for v in top_vals], [f"{v:.1f}" if k % 2 == 0 or k in (3, 4) else ""
                                                  for k, v in enumerate(top_vals)], above=True)
    bot_vals = [6.3 + k / 100 for k in range(11)]
    ruler(c, 0, W, BOT, [b(v) for v in bot_vals], [f"{v:.2f}" for v in bot_vals])
    c.segment((t(lo1), TOP - 0.12), (b(lo1), BOT + 0.12), color="muted", dash="dashed")
    c.segment((t(hi1), TOP - 0.12), (b(hi1), BOT + 0.12), color="muted", dash="dashed")
