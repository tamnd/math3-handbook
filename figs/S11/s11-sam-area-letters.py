"""S11, Chapter 4, fig:sam-area-letters. The area model of (a + b)^2: the square of side a + b is cut into a^2, two
rectangles ab and b^2. The lengths are any lengths; the cuts follow the sides a and b."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, B = 2.2, 1.3   # lengths in cm; any lengths give the same four pieces


ALT = ("A large square cut into four parts. Its top side and its left side are each cut into a longer piece a and "
       "a shorter piece b. The parts are the square a squared, two grey rectangles ab, and the small square b "
       "squared.")


@figure("s11-sam-area-letters", alt=ALT)
def tikz(_canvas) -> str:
    cols = [(A, "a"), (B, "b")]
    rows = [(A, "a"), (B, "b")]
    cells = [["a^2", "ab"], ["ab", "b^2"]]
    fills = [["accent!25", "muted!30"], ["muted!30", "accent!25"]]
    return area(0, 0, cols, rows, cells, fills)
