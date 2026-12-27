"""S11, Chapter 7, fig:bot-take-units. (a) 2x + 4 = 10 with 4 units crossed out on each pan; (b) what is left,
2x = 6. Both equations have the solution 3 (checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402


ALT = ("Left, (a), before: a level balance with 2 boxes x and 4 squares on the left pan and 10 squares on the "
       "right pan; 4 squares are crossed out on each pan. An arrow marked minus 4 goes to the right. Right, (b), "
       "after: a level balance with 2 boxes x against 6 squares.")


@figure("s11-bot-take-units", alt=ALT)
def tikz(_canvas) -> str:
    assert value_level(2, 4, 0, 10) == value_level(2, 0, 0, 6) == 3
    return pair(bal(2, 4, 0, 10, cross_left=(0, 4), cross_right=(0, 4)), "before", bal(2, 0, 0, 6), "after", "$-4$")
