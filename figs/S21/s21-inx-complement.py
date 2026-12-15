"""S21, Chapter 6, fig:inx-complement (01-inx-complement.md).

The rectangle is the set U of the 10 000 codes 0000 to 9999. The shaded disc is the set A of the codes with at least
one 7, and the rest of the rectangle is the complement, the 9^4 = 6561 codes with no 7. So |A| = 10 000 - 6561 = 3439.
"""
from itertools import product

from mhb.figlib import FULL, figure, tint

U = 10 ** 4
NO7 = sum(1 for code in product(range(10), repeat=4) if 7 not in code)
assert NO7 == 9 ** 4 == 6561 and U - NO7 == 3439


@figure("s21-inx-complement", size=(FULL * 0.7, 1.9), alt="A rectangle labelled U, all 10 000 codes. Inside it a shaded disc labelled A, 3439 codes with at least one 7. The rest of the rectangle is labelled A complement, 6561 codes with no 7.")
def complement(c):
    c.polygon([(0, 0), (6, 0), (6, 3), (0, 3)], color="ink")
    c.circle((2.2, 1.5), 1.05, color="ink", fill=tint("accent", 0.7))
    c.label((2.2, 1.75), "A", pos="center")
    c.label((2.2, 1.2), "3439", pos="center", size="small")
    c.label((4.6, 1.75), "A^{c}", pos="center")
    c.label((4.6, 1.2), "6561", pos="center", size="small")
    c.label((0.1, 2.9), "U", pos="below right")
    c.label((5.9, 2.9), "10\\,000", pos="below left", size="small")
