"""S6, Chapter 3, fig:rnd-opening. Three pumpkins in a row, each with a tag under it: Lan's pumpkin has a mass of
2.3 kg, Ben's 2.25 kg and Kim's 2.08 kg. The names are under the tags. Which pumpkin is the heaviest?

Method: the masses are Fractions; the tags are dec() of the masses. Each pumpkin is drawn as three overlapping
ellipses with a stem, and its width grows with the cube root of its mass, so the heaviest is a little wider. The
program checks that 2.3 is the largest mass and 2.08 the smallest.
"""

import os
import sys
from fractions import Fraction as F

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import GREY, LIGHT, SHADE, dec, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

PUMPKINS = [("Lan", F(23, 10)), ("Ben", F(225, 100)), ("Kim", F(208, 100))]
MASSES = [m for _, m in PUMPKINS]
assert max(MASSES) == F(23, 10) and min(MASSES) == F(208, 100)


def ellipse(c, cx, cy, rx, ry, fill):
    t = np.linspace(0, 2 * np.pi, 80, endpoint=False)
    c.polygon(list(zip(cx + rx * np.cos(t), cy + ry * np.sin(t))), fill=fill, color="ink", width=0.8)


def pumpkin(c, x, y, s):
    """A pumpkin with its centre at (x, y) and half width s."""
    rect(c, x - 0.08, y + 0.62 * s, x + 0.08, y + 0.95 * s, fill=GREY, width=0.7)
    for dx, fill in [(-0.45, LIGHT), (0.45, LIGHT), (0.0, SHADE)]:
        ellipse(c, x + dx * s, y, 0.55 * s, 0.7 * s, fill)


@figure("s6-rnd-opening", size=(WIDE, 2.4), alt="Three pumpkins with tags. Lan's pumpkin is 2.3 kg, Ben's pumpkin is 2.25 kg and Kim's pumpkin is 2.08 kg.")
def opening(c):
    kid(c)
    for i, (name, m) in enumerate(PUMPKINS):
        x = 1.6 + i * 3.6
        s = 1.0 * float(m / max(MASSES)) ** (1 / 3)
        pumpkin(c, x, 0.0, s)
        rect(c, x - 0.95, -1.45, x + 0.95, -0.9, fill="white", width=0.8)
        c.label((x, -1.175), dec(m) + r"\text{ kg}", pos="center")
        c.text((x, -1.55), name, pos="below", size="large")
