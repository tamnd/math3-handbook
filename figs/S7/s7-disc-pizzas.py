"""S7, Chapter 9, fig:disc-pizzas. One big pizza or two small ones? (a) One pizza with a diameter of 30 cm: its area
is 3.14 x 15 x 15 = 706.5 square centimetres. (b) Two pizzas with a diameter of 20 cm: 2 x 3.14 x 10 x 10 = 628
square centimetres. The one big pizza has more.

Method: the pizzas are drawn to the same scale (1 unit = 1 cm), each cut into 8 slices. The asserts check the two
areas and that the big one is larger.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, circ, close, kid, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

BIG, SMALL = 15, 10
assert close(circ(BIG), 706.5) and close(2 * circ(SMALL), 628) and circ(BIG) > 2 * circ(SMALL)


def pizza(c, o, r, d):
    c.circle(o, r, fill=LIGHT, width=1.0)
    c.circle(o, r - 1.2, width=0.5, color="muted")
    for k in range(4):
        c.segment(polar(o, r, 45 * k + 22.5), polar(o, r, 45 * k + 202.5), width=0.4, color="muted")
    c.segment((o[0] - r, o[1]), (o[0] + r, o[1]), width=1.0)
    c.text((o[0], o[1] + r), d, pos="above", size="normalsize")


@figure("s7-disc-pizzas", size=(WIDE, 1.45), panels=2, ratios=(30, 44), share=True, alt="(a) One round pizza with a diameter of 30 cm, cut into 8 slices. (b) Two round pizzas with a diameter of 20 cm each, drawn to the same scale.")
def disc_pizzas(a, b):
    kid(a)
    kid(b)
    pizza(a, (0, 0), BIG, "30 cm")
    a.caption = "one pizza, 30 cm across"
    pizza(b, (0, 0), SMALL, "20 cm")
    pizza(b, (23, 0), SMALL, "20 cm")
    b.view(-11, 34, -15.5, 15.5)
    b.caption = "two pizzas, 20 cm across"
