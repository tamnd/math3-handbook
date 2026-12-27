"""S11, milestone check, fig:s11-mile-balance. Four bags and 2 marbles balance one bag and 11 marbles: the level
balance of 4x + 2 = x + 11, with no labels under the pans. The program asserts that x = 3 makes both sides weigh 14,
so the picture can be level."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402

A, B, C, D = 4, 2, 1, 11


ALT = ("A level balance. The left pan holds 4 boxes x and 2 small squares. The right pan holds 1 box x and 11 "
       "small squares.")


@figure("s11-mile-balance", alt=ALT)
def tikz(_canvas) -> str:
    x = value_level(A, B, C, D)
    assert x == 3 and A * x + B == C * x + D == 14
    return balance_eq(A, B, C, D, show=False)
