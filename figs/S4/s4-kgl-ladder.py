"""S4, Chapter 10, fig:kgl-ladder. The three pairs of units of the chapter: km and m, kg and g, L and mL. From the
large unit to the small unit is "x 1000" (an arrow over the pair); back is "/ 1000" (an arrow under it). One more
pair, cm and mm, has "x 10" and "/ 10".

Method: the pairs and their factors are a table in the code; the code checks each factor against the amounts of the
chapter (1 km = 1000 m, 1 kg = 1000 g, 1 L = 1000 mL, 1 cm = 10 mm).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import FILL, LIGHT  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

PAIRS = [("km", "m", 1000), ("kg", "g", 1000), ("L", "mL", 1000), ("cm", "mm", 10)]
FACTS = {"km": 1000, "kg": 1000, "L": 1000, "cm": 10}
assert all(FACTS[a] == f for a, _, f in PAIRS)


def unit_box(c, x, y, u, fill, w=0.9, h=0.6):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.1, color="ink", width=0.8, fill=fill)
    c.label((x, y), f"\\text{{{u}}}", pos="center", size="large")


def bend(c, p, q, up, text):
    t = np.linspace(0, 1, 30)
    h = 0.45 if up else -0.45
    pts = [(p[0] + (q[0] - p[0]) * s, p[1] + h * 4 * s * (1 - s)) for s in t]
    c.path(pts, color="accent" if up else "ink", width=1.0, arrow="->")
    c.label(((p[0] + q[0]) / 2, p[1] + h), text, pos="above" if up else "below", size="normalsize",
            color="accent" if up else "ink", gap=1.0)


@figure("s4-kgl-ladder", size=(FULL, 1.6), alt="Four pairs of units: kilometres and metres, kilograms and grams, litres and millilitres, each with times 1000 from the large unit to the small unit and divided by 1000 back; and centimetres and millimetres with times 10 and divided by 10.")
def ladder(c):
    kid(c)
    for i, (big, small, f) in enumerate(PAIRS):
        x = i * 3.4
        unit_box(c, x, 0.0, big, FILL)
        unit_box(c, x + 2.0, 0.0, small, LIGHT)
        bend(c, (x + 0.35, 0.32), (x + 1.65, 0.32), True, f"\\times {f}")
        bend(c, (x + 1.65, -0.32), (x + 0.35, -0.32), False, f"\\div {f}")
