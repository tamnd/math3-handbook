"""S3, Chapter 2, fig:arr-rows. (a) An array of stamps, 3 rows of 4; (b) buttons in rows of 4, 2 and 3, which are not an array.

Method: a stamp is a square with a wavy edge drawn as a ring of small half circles, and a small picture square inside; a button is a circle with two holes. The rows of (b) start at the left, so their lengths differ at the right end. The code checks 12 stamps and 9 buttons.
"""
import numpy as np

from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import FILL, LINE, THIN, check

STAMPS = (3, 4)
BUTTONS = (4, 2, 3)


def stamp(c, x, y, a=0.62):
    """A stamp with its middle at (x, y) and side a."""
    h = a / 2
    c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], color="ink", width=THIN,
              fill="white")
    for t in np.linspace(-h, h, 6)[1:-1]:
        for p in ((x + t, y + h), (x + t, y - h), (x - h, y + t), (x + h, y + t)):
            c.circle(p, 0.035, color=None, fill="white")
    c.polygon([(x - 0.18, y - 0.18), (x + 0.18, y - 0.18), (x + 0.18, y + 0.18), (x - 0.18, y + 0.18)],
              color="ink", width=THIN, fill=FILL)


def button(c, x, y, r=0.28):
    c.circle((x, y), r, color="ink", width=LINE, fill=FILL)
    for s in (-1, 1):
        c.circle((x + s * 0.08, y), 0.04, color=None, fill="ink")


ALT = ("(a) an array: 12 stamps in 3 rows of 4, lined up in rows and columns; each stamp is a small coloured square "
       "in a dashed frame. (b) not an array: 9 round buttons with two holes each, in rows of 4, 2 and 3 from top to "
       "bottom, all starting at the left.")


@figure("s3-arr-rows", size=(WIDE, 1.5), panels=2, alt=ALT)
def rows(a, b):
    kid(a)
    kid(b)
    n = 0
    for i in range(STAMPS[0]):
        for j in range(STAMPS[1]):
            stamp(a, j * 0.72, -i * 0.72)
            n += 1
    check("stamps", n, 12)
    m = 0
    for i, k in enumerate(BUTTONS):
        for j in range(k):
            button(b, j * 0.72, -i * 0.72)
            m += 1
    check("buttons", m, 9)
    a.caption = "an array"
    b.caption = "not an array"
