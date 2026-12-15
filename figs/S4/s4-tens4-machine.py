"""S4, Chapter 4, fig:s4-tens4-machine. Times 100 is times 10 and then times 10 again: (a) 36 goes through two
times-10 machines, 36, 360, 3600; (b) one times-100 machine takes 36 straight to 3600.

Method: the code checks that 10 x (10 x 36) = 100 x 36 = 3600.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid, machine  # noqa: E402

assert 10 * (10 * 36) == 100 * 36 == 3600


@figure("s4-tens4-machine", size=(FULL * 0.8, 2.0), panels=2, cols=1, share=True, alt="Two rows of machines. In the first row, 36 goes into a times 10 machine and comes out as 360, then goes into a second times 10 machine and comes out as 3600. In the second row, 36 goes into one times 100 machine and comes out as 3600.")
def machines(a, b):
    kid(a)
    machine(a, ["\\times 10", "\\times 10"], ["36", "360", "3600"], w=1.2, gap=1.5)
    kid(b)
    machine(b, ["\\times 100"], ["36", "3600"], w=1.2, gap=1.5)
