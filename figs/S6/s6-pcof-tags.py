"""S6, Chapter 10, fig:pcof-tags. Four price tags at a sale, A to D: A 60 with 50 % off, B 80 with 25 % off, C 120
with 10 % off and D 250 with 20 % off.

Method: the tags are rect() with a small hole; the asserts check that each discount is a whole number, so the prices
stay whole.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TAGS = [("A", 60, 50), ("B", 80, 25), ("C", 120, 10), ("D", 250, 20)]
for _, price, p in TAGS:
    assert (F(p, 100) * price).denominator == 1
TW, TH, GAP = 1.4, 1.1, 0.35


@figure("s6-pcof-tags", size=(WIDE, 1.3), alt="Four price tags. A: 60, 50 percent off. B: 80, 25 percent off. C: 120, 10 percent off. D: 250, 20 percent off.")
def tags(c):
    kid(c)
    for i, (name, price, p) in enumerate(TAGS):
        x = i * (TW + GAP)
        rect(c, x, 0.0, x + TW, TH, fill="white", width=1.0)
        c.circle((x + 0.15, TH - 0.15), 0.05, color="ink")
        c.label((x + TW / 2, TH * 0.66), str(price), pos="center", size="Large")
        c.label((x + TW / 2, TH * 0.24), "%d\\,\\%% \\text{ off}" % p, pos="center", size="normalsize", color="accent")
        c.text((x + TW / 2, -0.2), name, pos="below")
