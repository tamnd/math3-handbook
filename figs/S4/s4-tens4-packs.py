"""S4, Chapter 4, fig:s4-tens4-packs. 4500 pencils packed in packs of 100: 45 packs, in four rows of 10 and a row
of 5.

Method: the code draws 45 packs and checks that 45 x 100 = 4500, so 4500 / 100 = 45.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_tens4 import pack  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N, SIZE = 4500, 100
PACKS = N // SIZE
assert PACKS * SIZE == N and PACKS == 45
W, H, DXP, DYP = 0.36, 0.5, 0.46, 0.68


@figure("s4-tens4-packs", size=(FULL * 0.75, 2.6), alt="45 packs of 100 pencils, in four rows of 10 packs and one row of 5 packs. Together they hold 4500 pencils.")
def packs(c):
    kid(c)
    for k in range(PACKS):
        row, col = divmod(k, 10)
        pack(c, col * DXP, -row * DYP, W, H)
    for row in range(5):
        n = min(10, PACKS - 10 * row)
        c.label((10 * DXP + 0.1, -row * DYP + H / 2), f"{n * SIZE}", pos="right", size="small")
