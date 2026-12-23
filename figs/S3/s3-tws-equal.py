"""S3, Chapter 11, fig:tws-equal. Two bars of equal parts: (a) 4 parts with 6 in each, and a question mark over the whole; (b) a whole of 30 cm over 5 parts with a question mark in each.

Method: bar() of the school kit, with the parts in proportion (the same unit in both panels) and the whole over a brace. The code checks 4 x 6 = 24 and 30 / 5 = 6.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import bar, kid

from s3kit import check

U = 0.1


ALT = ("(a) A bar of 4 equal parts, each marked 6, with a brace and a question mark over it. (b) A bar of 5 equal "
       "parts, each with a question mark, and a brace over it with 30 cm.")


@figure("s3-tws-equal", size=(FULL, 1.3), panels=2, ratios=(4, 5), alt=ALT)
def equal(a, b):
    kid(a)
    kid(b)
    check("stickers", 4 * 6, 24)
    check("one piece", 30 // 5, 6)
    bar(a, [6] * 4, ["6"] * 4, unit=U, total="?", math=False)
    bar(b, [6] * 5, ["?"] * 5, unit=U, total="30 cm", math=False)
