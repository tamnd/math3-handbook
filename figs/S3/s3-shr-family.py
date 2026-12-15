"""S3, Chapter 6, fig:shr-family. A fact family: a triangle card with 24 at the top and 4 and 6 at the bottom corners, and its four facts 6 x 4 = 24, 4 x 6 = 24, 24 / 6 = 4 and 24 / 4 = 6 at the right.

Method: fact_triangle() of the kit; the facts are labels one under the other. The code checks the four facts.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import check, fact_triangle

FACTS = ((r"6 \times 4 = 24", 6 * 4 == 24), (r"4 \times 6 = 24", 4 * 6 == 24), (r"24 \div 6 = 4", 24 // 6 == 4),
         (r"24 \div 4 = 6", 24 // 4 == 6))


@figure("s3-shr-family", size=(WIDE, 1.6))
def family(c):
    kid(c)
    fact_triangle(c, 24, 4, 6)
    for k, (text, ok) in enumerate(FACTS):
        c.label((3.8, 1.6 - k * 0.5), text, pos="center")
        check(text, ok, True)
