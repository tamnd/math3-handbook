"""S4, Chapter 4, fig:s4-tens4-practice. Machines for the exercises, each with one number missing: (a) 58 into a
times 100 machine; (b) a number into a times 10 machine gives 4300; (c) 7000 into a divide by 1000 machine; (d) 60
into a machine that gives 6000.

Method: the answers are 5800, 430, 7 and times 100; the code checks them.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid, machine  # noqa: E402

assert 58 * 100 == 5800 and 430 * 10 == 4300 and 7000 // 1000 == 7 and 60 * 100 == 6000
ROWS = [(["\\times 100"], ["58", "?"]), (["\\times 10"], ["?", "4300"]), (["\\div 1000"], ["7000", "?"]),
        (["?"], ["60", "6000"])]


@figure("s4-tens4-practice", size=(FULL, 2.4), panels=4, cols=2, share=True, alt="Four machines, each with one number missing. The first takes 58 and multiplies by 100. The second multiplies by 10 and gives 4300. The third takes 7000 and divides by 1000. The fourth takes 60 and gives 6000.")
def practice(a, b, c2, d):
    for c, (steps, values) in zip((a, b, c2, d), ROWS):
        kid(c)
        machine(c, steps, values, w=1.3, gap=1.5)
