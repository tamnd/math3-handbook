"""S4, Chapter 4, fig:s4-tens4-divide. Dividing by 10 and by 100 on the place value chart, for numbers that end in
zeros: (a) 360 divided by 10, each digit moves one place to the right and the 0 in the ones place drops off: 36;
(b) 4500 divided by 100, each digit moves two places to the right: 45.

Method: the code checks 360 / 10 = 36 and 4500 / 100 = 45 with no remainder, and that the digits of the answer are
the digits of the number without its last zeros. The zeros that drop off are drawn in the accent and crossed out.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_tens4 import chart, shift  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

CASES = [(360, 10, 1), (4500, 100, 2)]
for n, m, z in CASES:
    assert n % m == 0 and str(n // m) + "0" * z == str(n)


@figure("s4-tens4-divide", size=(FULL, 1.9), panels=2, ratios=(1, 1), share=True, alt="Two place value charts with the places thousands, hundreds, tens and ones. In the first, the digits 3 and 6 of 360 move one place to the right and give 36; the 0 drops off. In the second, the digits 4 and 5 of 4500 move two places to the right and give 45; the two zeros drop off.")
def divide(a, b):
    for c, (n, m, z) in ((a, CASES[0]), (b, CASES[1])):
        kid(c)
        cell = chart(c, [n, n // m], k=4, cw=0.62, head="scriptsize")
        moving = [4 - len(str(n)) + i for i in range(len(str(n)) - z)]
        shift(c, cell, 0, moving, -z, side="left")
        for j in range(4 - z, 4):
            (x, y) = cell(0, j)
            c.segment((x - 0.13, y - 0.15), (x + 0.13, y + 0.15), color="accent", width=0.9)
        c.caption = f"${n} \\div {m} = {n // m}$"
