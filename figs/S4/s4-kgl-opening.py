"""S4, Chapter 10, fig:kgl-opening. A trip to a farm in three pictures: (a) a car on a road and a sign "Farm 3 km";
(b) a kitchen scale with apples on its pan, the pointer at 2 kg; (c) a bottle of milk with the label "1 L".

Method: the dial goes from 0 to 3000 g with a tick at each 100 g and a number at each whole kilogram; the pointer is
at 2000 g, and the code checks that 2000 g is 2 kg.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import bottle, dial, glass, rect, sign  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import apple, car, kid, road  # noqa: E402

FARM_KM = 3
APPLES_G = 2000
assert APPLES_G // 1000 == 2 and APPLES_G % 1000 == 0


@figure("s4-kgl-opening", size=(FULL, 2.3), panels=3, ratios=(1.25, 1, 0.8), share=False, alt="Three pictures of a trip to a farm: a car on a road passes a sign that says Farm 3 km; a kitchen scale with apples shows 2 kg; a bottle of milk has the label 1 L.")
def opening(a, b, c):
    for k in (a, b, c):
        kid(k)
    road(a, 0.0, 4.2, 0.0, 0.5)
    car(a, (1.0, 0.0), 1.3)
    sign(a, 3.0, 0.3, f"\\text{{Farm }} {FARM_KM}\\ \\text{{km}}", w=1.9)
    a.caption = "how far?"
    dial(b, 3000, 100, 1000, APPLES_G, at=(0.0, 0.0), R=1.25, name=lambda g: f"{g // 1000}\\ \\text{{kg}}", sweep=270)
    rect(b, -1.25, 1.55, 1.25, 1.7, fill="white")
    for i, x in enumerate((-0.6, 0.0, 0.6)):
        apple(b, (x, 1.98 + (0.12 if i == 1 else 0)), 0.55)
    b.caption = "how heavy?"
    bottle(c, 0.0, 0.0, w=0.95, h=2.6, text="1\\ \\text{L}", size="large")
    glass(c, 1.35, 0.0, 0.6, 0.95, 0.0)
    c.caption = "how much?"
