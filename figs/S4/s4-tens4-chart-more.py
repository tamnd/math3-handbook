"""S4, Chapter 4, fig:s4-tens4-chart-more. Times 100 and times 1000 on the place value chart: (a) times 100, each
digit of 36 moves two places to the left and two zeros fill the tens and the ones: 3600; (b) times 1000, each digit
moves three places to the left: 36 000.

Method: the second row is the first row times 100 or 1000; the code checks that its digits are those of 36 followed
by two or three zeros.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_tens4 import chart, shift, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 36
CASES = [(100, 2), (1000, 3)]
for m, z in CASES:
    assert str(N * m) == str(N) + "0" * z


@figure("s4-tens4-chart-more", size=(FULL, 2.0), panels=2, ratios=(1, 1), share=True, alt="Two place value charts with the places ten thousands, thousands, hundreds, tens and ones. In the first, the digits of 36 move two places to the left and give 3600. In the second, they move three places to the left and give 36 000. Zeros fill the empty places on the right.")
def chart_more(a, b):
    for c, (m, z) in ((a, CASES[0]), (b, CASES[1])):
        kid(c)
        cell = chart(c, [N, N * m], k=5, cw=0.5, head="tiny", new=[0, z])
        shift(c, cell, 0, [3, 4], z)
        c.caption = f"${N} \\times {m} = {tex(N * m)}$"
