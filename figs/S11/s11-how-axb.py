"""S11, Chapter 12, fig:how-axb. The three cases of ax = b as balances, in panels. (a) 3x = 12 is level for x = 4
(checked); (b) 0x = 5 has no box on the left, so the right pan is 5 units heavier for every x; (c) 0x = 0 has two
empty pans and is level for every x."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

HALF, PAN = 1.75, 2.1
W = 2 * HALF + PAN


ALT = ("Three balances. (a), x equals 4: 3 boxes x against 12 squares, level. (b), no solution: an empty left pan, "
       "0x, against 5 squares, and the right pan hangs lower. (c), every number: two empty pans, 0x and 0, level.")


@figure("s11-how-axb", alt=ALT)
def tikz(_canvas) -> str:
    assert [x for x in range(-20, 21) if 3 * x == 12] == [4]
    c = W / 2
    a = balance_eq(3, 0, 0, 12, value=4, half=HALF, pan=PAN, ox=c)
    b = balance(items(0, 0), items(0, 5), -8.0, "x", "0x", "5", HALF, PAN, c)
    cc = balance(items(0, 0), items(0, 0), 0.0, "x", "0x", "0", HALF, PAN, c)
    return panels([(a, W, "$x = 4$"), (b, W, "no solution"), (cc, W, "every number")], gap=0.5, ycap=-0.65)
