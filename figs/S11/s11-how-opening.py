"""S11, Chapter 12, fig:how-opening. Three balances as panels. (a) 2x + 3 = 5 is level only for x = 1; (b) 2x + 3 =
2x + 5 is never level, because the right pan is 2 units heavier for every x; (c) 2(x + 3) = 2x + 6 is level for every
x, because both pans hold 2 boxes and 6 units. The tilts and the items are computed from the coefficients."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

HALF, PAN = 1.75, 2.1
W = 2 * HALF + PAN


def check():
    assert [x for x in range(-10, 11) if 2 * x + 3 == 5] == [1]
    assert all((2 * x + 3) - (2 * x + 5) == -2 for x in range(-10, 11))
    assert all(2 * (x + 3) == 2 * x + 6 for x in range(-10, 11))


ALT = ("Three balances. (a), one number: 2 boxes x and 3 squares against 5 squares, level. (b), never: 2 boxes x "
       "and 3 squares against 2 boxes x and 5 squares, and the right pan hangs lower. (c), every number: 2 boxes x "
       "and 6 squares on each pan, level, with the labels 2 times the bracket x plus 3, and 2x plus 6.")


@figure("s11-how-opening", alt=ALT)
def tikz(_canvas) -> str:
    check()
    c = W / 2
    a = balance_eq(2, 3, 0, 5, value=1, half=HALF, pan=PAN, ox=c)
    b = balance_eq(2, 3, 2, 5, value=1, half=HALF, pan=PAN, ox=c)
    cc = balance(items(2, 6), items(2, 6), 0.0, "x", "2(x + 3)", "2x + 6", HALF, PAN, c)
    return panels([(a, W, "one number"), (b, W, "never"), (cc, W, "every number")], gap=0.5, ycap=-0.65)
