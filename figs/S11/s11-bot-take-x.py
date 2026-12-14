"""S11, Chapter 7, fig:bot-take-x. (a) 3x + 4 = x + 10 with one unknown crossed out on each pan; (b) what is left,
2x + 4 = 10. Both equations have the solution 3 (checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *


def tikz() -> str:
    assert value_level(3, 4, 1, 10) == value_level(2, 4, 0, 10) == 3
    return pair(bal(3, 4, 1, 10, cross_left=(1, 0), cross_right=(1, 0)), "before", bal(2, 4, 0, 10), "after",
                "$-x$")
