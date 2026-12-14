"""Helpers for the figures of S11 Chapter 7 (tag bot): a balance drawn as a panel, two panels with an arrow and the
move between them, and a check of the value where two linear expressions agree."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

HALF, PAN = 1.9, 2.4            # a smaller balance, so that two panels fit in one row
BW = 2 * HALF + PAN             # the width of one balance panel
PGAP = 1.5                      # the gap between two panels, where the arrow goes
YCAP = -0.75                    # the height of the captions under the panels


def bal(a: int, b: int, c: int, d: int, cross_left=(0, 0), cross_right=(0, 0), value=None) -> str:
    """The balance of a x + b = c x + d with its lower left corner near (0, 0)."""
    return balance_eq(a, b, c, d, value=value, cross_left=cross_left, cross_right=cross_right, ox=BW / 2,
                      half=HALF, pan=PAN)


def pair(left: str, cap_left: str, right: str, cap_right: str, move: str) -> str:
    """Two balance panels (a) and (b) with an arrow between them and the move as math above the arrow."""
    out = panels([(left, BW, cap_left), (right, BW, cap_right)], gap=PGAP, ycap=YCAP)
    x0, x1 = BW + 0.2, BW + PGAP - 0.2
    out += f"\\draw[accent, line width={VECTOR}pt, -{{Stealth[length=6pt]}}] ({x0:.2f},1.0) -- ({x1:.2f},1.0);\n"
    out += f"\\node[ink, above] at ({(x0 + x1) / 2:.2f},1.05) {{{move}}};\n"
    return out


def value_level(a: int, b: int, c: int, d: int) -> int:
    """The value of x where a x + b = c x + d, checked to be a whole number."""
    assert a != c and (d - b) % (a - c) == 0
    return (d - b) // (a - c)
