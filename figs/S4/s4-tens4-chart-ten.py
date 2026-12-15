"""S4, Chapter 4, fig:s4-tens4-chart-ten. Times 10 on the place value chart: each digit moves one place to the
left, and a 0 fills the ones place. (a) 36 becomes 360; (b) 245 becomes 2450.

Method: the second row of each chart is the first row times 10; the code checks that its digits are the digits of
the first row followed by a 0, and draws an arrow from each digit to the place on its left.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_tens4 import chart, shift  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

CASES = [36, 245]
for n in CASES:
    assert str(10 * n) == str(n) + "0"


@figure("s4-tens4-chart-ten", size=(FULL, 1.9), panels=2, ratios=(1, 1), share=True, alt="Two place value charts with the places thousands, hundreds, tens and ones. In the first, 36 moves one place to the left and becomes 360. In the second, 245 moves one place to the left and becomes 2450. A 0 fills the ones place each time.")
def chart_ten(a, b):
    for c, n in ((a, CASES[0]), (b, CASES[1])):
        kid(c)
        cell = chart(c, [n, 10 * n], k=4, cw=0.62, head="scriptsize", new=[0, 1])
        js = [4 - len(str(n)) + i for i in range(len(str(n)))]
        shift(c, cell, 0, js, 1)
        c.caption = f"${n} \\times 10 = {10 * n}$"
