"""S11, milestone check, fig:s11-mile-line. The set of the numbers x with x <= 2 on a number line from -4 to 5: a
closed dot at 2 and a thick ray to the left. The program asserts that the test numbers 2 and -4 are in the set and
that 3 is not."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

LO, HI, U, END = -4, 5, 0.8, 2


ALT = ("A number line from minus 4 to 5 with a closed dot at 2 and a thick ray from this dot to the left.")


@figure("s11-mile-line", alt=ALT)
def tikz(_canvas) -> str:
    inside = lambda v: v <= END
    assert inside(2) and inside(-4) and not inside(3)
    return numberline(LO, HI, 0, U) + ray(LO, HI, END, True, right=False, unit_cm=U)
