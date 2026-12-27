"""D14, Chapter 12, fig:inap-rounding. Four values go down to multiples of K = 76.5."""

import math

from mhb.figlib import WIDE, figure, tint

VALUES = [297, 401, 498, 612]
K = 0.5 * max(VALUES) / len(VALUES)
SMALL = [math.floor(v / K) for v in VALUES]
assert math.isclose(K, 76.5) and SMALL == [3, 5, 6, 8]

ALT = ("Four columns over horizontal lines at the heights 0, K, 2K and so on up to 8K. The columns have the values "
       "297, 401, 498 and 612. The dark part of each column ends at a line, at 3K, 5K, 6K and 8K. Above it a light "
       "part goes on to the value. It is almost a whole step high for 297, about a quarter of a step for 401, about "
       "half a step for 498, and it is missing for 612.")

U, W, GAP = 0.58, 1.1, 2.3


@figure("d14-inap-rounding", size=(WIDE, 2.4), alt=ALT)
def rounding(c):
    right = GAP * len(VALUES) + 0.1
    for k in range(9):
        c.segment((0, U * k), (right, U * k), color="ink" if k == 0 else "light", width=0.6)
        c.label((0, U * k), "0" if k == 0 else "K" if k == 1 else f"{k}K", pos="left", size="footnotesize")
    for i, (v, s) in enumerate(zip(VALUES, SMALL)):
        x = 0.65 + GAP * i
        top = U * v / K
        c.polygon([(x, 0), (x + W, 0), (x + W, U * s), (x, U * s)], width=0.7, fill=tint("accent", 0.45))
        if top - U * s > 1e-9:
            c.polygon([(x, U * s), (x + W, U * s), (x + W, top), (x, top)], width=0.7, fill=tint("accent", 0.9))
        c.label((x + W / 2, top), str(v), pos="above", size="small")
        c.label((x + W / 2, 0), rf"{v} \to {s}", pos="below", size="footnotesize", gap=4)
