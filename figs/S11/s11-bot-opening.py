"""S11, Chapter 7, fig:bot-opening. Three bags and 4 marbles balance one bag and 10 marbles: the balance of
3x + 4 = x + 10, level. The value x = 3 where both sides weigh 13 is computed and checked."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

A, B, C, D = 3, 4, 1, 10


def tikz() -> str:
    x = value_level(A, B, C, D)
    assert A * x + B == C * x + D == 13
    return balance_eq(A, B, C, D, value=x)
