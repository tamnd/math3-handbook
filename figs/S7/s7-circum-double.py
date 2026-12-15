"""S7, Chapter 8, fig:circum-double. A circle twice as wide is twice as far round. (a) A circle with a diameter of
2 cm and its circumference laid straight: 6.28 cm. (b) A circle with a diameter of 4 cm: its circumference is
12.56 cm, twice as long. In both, the circumference divided by the diameter is 3.14.

Method: drawing units are centimetres; the straight lines are 3.14 x d long, and the asserts check the two lengths,
that the second is twice the first, and that both divide by their diameter to 3.14.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, PI, kid, span  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

DS = (2.0, 4.0)
CS = tuple(PI * d for d in DS)
assert abs(CS[0] - 6.28) < 1e-9 and abs(CS[1] - 12.56) < 1e-9 and abs(CS[1] - 2 * CS[0]) < 1e-9
assert all(abs(c / d - 3.14) < 1e-12 for c, d in zip(CS, DS))


@figure("s7-circum-double", size=(FULL, 2.1), alt="A circle 2 cm across with its circumference laid straight, 6.28 cm, and a circle 4 cm across with its circumference laid straight, 12.56 cm.")
def circum_double(c):
    kid(c)
    y0 = 0.0
    for k, (d, cc) in enumerate(zip(DS, CS)):
        y = y0 + (4.6 if k == 0 else 0.0)
        cx = d / 2
        c.circle((cx, y + d / 2), d / 2, color="accent", width=1.3, fill=LIGHT)
        c.segment((0, y + d / 2), (d, y + d / 2), color="ink", width=0.8)
        c.text((cx, y + d / 2), f"{d:g} cm", pos="above")
        x0 = 5.0
        c.segment((x0, y + d / 2), (x0 + cc, y + d / 2), color="accent", width=2.0)
        span(c, (x0, y + d / 2), (x0 + cc, y + d / 2), f"{cc:.2f} cm", off=(0, -0.45), pos="below")
