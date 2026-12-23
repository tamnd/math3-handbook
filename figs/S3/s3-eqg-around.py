"""S3, Chapter 1, fig:eqg-around. Equal groups at home: (a) 3 boxes of 6 eggs, each box 2 rows of 3; (b) 3 packs of 4 yogurts, each pack 2 by 2.

Method: an egg box is a rounded rectangle with 6 ovals (ellipses as scaled circles) in 2 rows of 3; a yogurt pack is a rectangle with 4 cups, each a trapezoid with a lid line. The code counts what it draws and checks 18 eggs and 12 yogurts.
"""
import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import FILL, LINE, THIN, check

BOXES, EGGS = 3, 6
PACKS, CUPS = 3, 4


def egg(c, x, y, w=0.2, h=0.26):
    t = np.linspace(0, 2 * np.pi, 41)
    c.polygon(list(zip(x + w * np.cos(t), y + h * np.sin(t))), color="ink", width=THIN, fill="white")


def egg_box(c, x, y):
    """A box of 6 eggs with its lower left corner at (x, y); gives back the number of eggs drawn."""
    c.rounded_rect(x, y, x + 1.5, y + 1.15, 0.12, color="ink", width=LINE, fill=FILL)
    n = 0
    for i in range(2):
        for j in range(3):
            egg(c, x + 0.3 + 0.45 * j, y + 0.32 + 0.52 * i)
            n += 1
    return n


def yogurt_pack(c, x, y):
    """A pack of 4 yogurt cups, 2 by 2, with its lower left corner at (x, y); gives back the number of cups."""
    c.polygon([(x, y), (x + 1.3, y), (x + 1.3, y + 1.5), (x, y + 1.5)], color="ink", width=LINE, fill="white")
    n = 0
    for i in range(2):
        for j in range(2):
            cx, cy = x + 0.35 + 0.6 * j, y + 0.1 + 0.7 * i
            c.polygon([(cx - 0.18, cy), (cx + 0.18, cy), (cx + 0.25, cy + 0.6), (cx - 0.25, cy + 0.6)],
                      color="ink", width=THIN, fill=FILL)
            c.segment((cx - 0.27, cy + 0.6), (cx + 0.27, cy + 0.6), color="ink", width=LINE)
            n += 1
    return n


ALT = ("(a) 3 egg boxes side by side, each holding 6 eggs in 2 rows of 3. (b) 3 packs of yogurt side by side, each "
       "holding 4 cups in 2 rows of 2.")


@figure("s3-eqg-around", size=(FULL, 1.5), panels=2, alt=ALT)
def around(a, b):
    kid(a)
    kid(b)
    eggs = sum(egg_box(a, k * 1.75, 0.0) for k in range(BOXES))
    check("eggs", eggs, BOXES * EGGS)
    a.caption = "3 boxes of 6"
    cups = sum(yogurt_pack(b, k * 1.6, 0.0) for k in range(PACKS))
    check("yogurts", cups, PACKS * CUPS)
    b.caption = "3 packs of 4"
