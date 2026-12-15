"""S6, Chapter 9, fig:pcent-opening. The school garden as a hundred square of 100 equal plots: 35 plots of tomatoes
(shaded), 20 plots of beans (hatched) and 45 plots of flowers (white). A key on the right names the three kinds.

Method: hundred_square(35, hatched=20) shades the first 35 cells down the columns and hatches the next 20; the flower
count is 100 - 35 - 20, checked with an assert.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, SHADE, hatch, hundred_square, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TOM, BEAN = 35, 20
FLOW = 100 - TOM - BEAN
assert FLOW == 45
W = 3.0


@figure("s6-pcent-opening", size=(WIDE, 2.4), alt="A garden cut into 100 equal plots: 35 plots of tomatoes shaded, 20 plots of beans hatched and 45 plots of flowers left white.")
def opening(c):
    kid(c)
    hundred_square(c, TOM, w=W, hatched=BEAN)
    x, s = W + 0.6, 0.35
    for i, (fill, hat, word) in enumerate(((SHADE, False, f"tomatoes: {TOM} plots"), (LIGHT, True, f"beans: {BEAN} plots"),
                                           ("white", False, f"flowers: {FLOW} plots"))):
        y = W - 0.6 - 0.7 * i
        rect(c, x, y, x + s, y + s, fill=fill, width=0.5)
        if hat:
            hatch(c, x, y, x + s, y + s, step=0.1)
        c.text((x + s + 0.15, y + s / 2), word, pos="right", size="normalsize")
