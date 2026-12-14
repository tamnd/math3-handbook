"""S11, Chapter 7, fig:bot-halve. (a) 2x = 6: two equal unknowns balance six units; (b) half of each pan, x = 3.
Both equations have the solution 3 (checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *


def tikz() -> str:
    assert value_level(2, 0, 0, 6) == value_level(1, 0, 0, 3) == 3
    return pair(bal(2, 0, 0, 6), "before", bal(1, 0, 0, 3), "after", "$\\div\\, 2$")
