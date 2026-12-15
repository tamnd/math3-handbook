"""S10, Chapter 3, fig:iad-chain. Leo's account for one week, as moves from 0, stacked from the bottom up: +12, -5, -8, +3, -6. The moves end
at -4, the sum of the five changes."""

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line
from s10kit_iad import ladder

U = 0.3
MOVES = [12, -5, -8, 3, -6]


@figure("s10-iad-chain", size=(FULL, 2.4), alt="A number line from -6 to 14. Five arrows stacked one above the other: +12 from 0 to 12, -5 to 7, -8 to -1, +3 to 2, and -6 to -4.")
def chain_fig(c):
    X = signed_line(c, -6, 14, unit=U, every=2)
    end = ladder(c, X, 0, MOVES)
    assert end == -4
    dot(c, X, 0, r=2.0, color="ink")
    dot(c, X, end, r=2.4, hollow=True)
