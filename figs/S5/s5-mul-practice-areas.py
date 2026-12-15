"""S5, Chapter 9, fig:mul-practice-areas. Three area models for the exercises: (a) 2 rows and 4 columns with the cells
of the top row and the first 3 columns double-shaded (1/2 x 3/4); (b) 3 rows and 5 columns, top 2 rows and first 2
columns (2/3 x 2/5); (c) 4 rows and 3 columns, top 3 rows and first column (3/4 x 1/3). In each square the chosen
columns are shaded and the chosen rows of them are hatched.

Method: each double count is rows x columns of the product; the program checks the three products.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CASES = [(1, 2, 3, 4), (2, 3, 2, 5), (3, 4, 1, 3)]
for a, b, cc, d in CASES:
    assert F(len(cells(range(a), range(cc))), b * d) == F(a, b) * F(cc, d)
W = 2.4


@figure("s5-mul-practice-areas", size=(FULL, 1.6), panels=3, share=True, alt="Three squares cut into equal cells. In each, some columns are shaded and some rows of the shaded columns are hatched: two rows by four columns, three rows by five columns, and four rows by three columns.")
def practice_areas(p, q, r):
    for k, (a, b, cc, d) in zip((p, q, r), CASES):
        kid(k)
        square(k, b, d, shade=cells(range(b), range(cc)), hatched=cells(range(a), range(cc)), w=W)
        k.caption = ""
