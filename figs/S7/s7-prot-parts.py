"""S7, Chapter 2, fig:prot-parts. The parts of a protractor: the base line, the centre mark in the middle of it, the
outer ring of numbers that counts from 0 on the left, and the inner ring that counts from 0 on the right. A small
pointer shows that the two rings give 80 and 100 at the same mark.

Method: protractor() of s7_prot draws the tool; reading() gives the two numbers in the direction of the pointer,
and an assert checks them against the caption.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import kid, polar, protractor, reading  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

C, R = (0.0, 0.0), 4.0
D = 100                         # the direction of the pointer: 80 on the outer ring, 100 on the inner ring
assert reading(D) == (80, 100)


@figure("s7-prot-parts", size=(FULL, 2.9), alt="A protractor with its parts named: the base line, the centre mark, the outer ring of numbers from 0 on the left and the inner ring from 0 on the right.")
def prot_parts(c):
    kid(c)
    protractor(c, C, R, size="scriptsize")
    c.arrow(polar(C, R + 0.9, D), polar(C, R + 0.05, D), width=0.8, color="accent")
    c.text(polar(C, R + 1.25, D), "80 and 100", size="normalsize", color="accent")
    c.arrow((1.9, -0.75), (0.08, -0.05), width=0.6)
    c.text((2.0, -0.85), "centre mark", pos="right", size="normalsize")
    c.arrow((-2.6, -0.75), (-2.6, -0.03), width=0.6)
    c.text((-2.6, -1.05), "base line", size="normalsize")
    c.arrow((-5.2, 4.0), polar(C, 3.62, 148), width=0.6)
    c.text((-5.2, 4.3), "outer ring: 0 on the left", size="normalsize")
    c.arrow((5.2, 4.0), polar(C, 2.92, 32), width=0.6)
    c.text((5.2, 4.3), "inner ring: 0 on the right", size="normalsize")
