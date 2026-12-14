"""S11, Chapter 7, fig:bot-take-units. (a) 2x + 4 = 10 with 4 units crossed out on each pan; (b) what is left,
2x = 6. Both equations have the solution 3 (checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *


def tikz() -> str:
    assert value_level(2, 4, 0, 10) == value_level(2, 0, 0, 6) == 3
    return pair(bal(2, 4, 0, 10, cross_left=(0, 4), cross_right=(0, 4)), "before", bal(2, 0, 0, 6), "after", "$-4$")
