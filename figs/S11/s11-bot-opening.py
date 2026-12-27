"""S11, Chapter 7, fig:bot-opening. Three bags and 4 marbles balance one bag and 10 marbles: the balance of
3x + 4 = x + 10, level. The value x = 3 where both sides weigh 13 is computed and checked."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402

A, B, C, D = 3, 4, 1, 10


ALT = ("A level balance. The left pan holds 3 bags x and 4 marbles, drawn as small squares, and is labelled 3x "
       "plus 4. The right pan holds 1 bag x and 10 marbles and is labelled x plus 10.")


@figure("s11-bot-opening", alt=ALT)
def tikz(_canvas) -> str:
    x = value_level(A, B, C, D)
    assert A * x + B == C * x + D == 13
    return balance_eq(A, B, C, D, value=x)
