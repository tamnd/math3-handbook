"""S4, Chapter 3, fig:s4-rnd4-news. Three short news items with rounded numbers, and under each the exact number:
"About 25 000 people at the match" (24 873, to the nearest thousand), "A city of about 3 million" (3 040 500, to the
nearest million) and "The new bridge is about 1200 m long" (1187 m, to the nearest hundred).

Method: rnd() of the kit rounds each exact number to the place of the news item; the code checks the three rounded
numbers.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import LIGHT, rnd, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

ITEMS = [(24873, 1000, "people at the match", "About", "$25\\,000$"), (3040500, 1000000, "people in the city", "About", "3 million"), (1187, 100, "metres: the new bridge", "About", "1200")]
assert [rnd(n, u) for n, u, *_ in ITEMS] == [25000, 3000000, 1200]
W, H, G = 4.1, 2.6, 0.35


@figure("s4-rnd4-news", size=(FULL, 2.1), alt="Three news cards. About 25 000 people at the match, exact 24 873. About 3 million people in the city, exact 3 040 500. About 1200 metres, the new bridge, exact 1187.")
def news(c):
    kid(c)
    for k, (n, u, words, about, big) in enumerate(ITEMS):
        x0 = k * (W + G)
        c.rounded_rect(x0, 0, x0 + W, H, 0.12, color="ink", width=0.8, fill=LIGHT)
        c.text((x0 + W / 2, H - 0.4), about, size="large")
        c.label((x0 + W / 2, H - 1.0), big, pos="center", size="LARGE", color="accent", math=False)
        c.text((x0 + W / 2, H - 1.6), words, size="normalsize")
        c.segment((x0 + 0.25, 0.65), (x0 + W - 0.25, 0.65), color="ink", width=0.4, dash="dashed")
        c.label((x0 + W / 2, 0.33), "\\text{exact: }" + tex(n), pos="center", size="normalsize")
