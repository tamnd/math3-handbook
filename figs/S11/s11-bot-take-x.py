"""S11, Chapter 7, fig:bot-take-x. (a) 3x + 4 = x + 10 with one unknown crossed out on each pan; (b) what is left,
2x + 4 = 10. Both equations have the solution 3 (checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402


ALT = ("Left, (a), before: a level balance with 3 boxes x and 4 squares on the left pan and 1 box x and 10 squares "
       "on the right pan; one box is crossed out on each pan. An arrow marked minus x goes to the right. Right, "
       "(b), after: a level balance with 2 boxes x and 4 squares against 10 squares.")


@figure("s11-bot-take-x", alt=ALT)
def tikz(_canvas) -> str:
    assert value_level(3, 4, 1, 10) == value_level(2, 4, 0, 10) == 3
    return pair(bal(3, 4, 1, 10, cross_left=(1, 0), cross_right=(1, 0)), "before", bal(2, 4, 0, 10), "after",
                "$-x$")
