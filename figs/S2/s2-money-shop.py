"""S2, Chapter 10, fig:money-shop. A toy shop with four price tags: a ball 46, a book 38, a kite 75 and a cap 29.

Method: tag() of the chapter helper s2money with the name of each thing under its tag.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2money import tag

ITEMS = (("ball", 46), ("book", 38), ("kite", 75), ("cap", 29))


ALT = ("Four price tags in a row with a name under each: ball 46, book 38, kite 75 and cap 29.")


@figure("s2-money-shop", size=(FULL, 0.9), alt=ALT)
def shop(c):
    kid(c)
    for i, (name, price) in enumerate(ITEMS):
        x = 1.6 * i
        tag(c, (x, 0), str(price), w=1.05)
        c.text((x, -0.55), name, size="large")
