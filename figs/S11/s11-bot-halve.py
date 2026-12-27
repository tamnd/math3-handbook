"""S11, Chapter 7, fig:bot-halve. (a) 2x = 6: two equal unknowns balance six units; (b) half of each pan, x = 3.
Both equations have the solution 3 (checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402


ALT = ("Left, (a), before: a level balance with 2 boxes x on the left pan and 6 squares on the right pan. An arrow "
       "marked divided by 2 goes to the right. Right, (b), after: a level balance with 1 box x on the left pan and "
       "3 squares on the right pan.")


@figure("s11-bot-halve", alt=ALT)
def tikz(_canvas) -> str:
    assert value_level(2, 0, 0, 6) == value_level(1, 0, 0, 3) == 3
    return pair(bal(2, 0, 0, 6), "before", bal(1, 0, 0, 3), "after", "$\\div\\, 2$")
