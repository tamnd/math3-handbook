"""S10, Chapter 3, fig:iad-opening. At 6 in the morning the air is at -7 degrees; by 10 it is 4 degrees warmer. On
the number line, the move +4 from -7 ends at -3, so -7 + 4 = -3."""

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line

U = 0.45
START, CHANGE = -7, 4


@figure("s10-iad-opening", size=(FULL, 1.5), alt="A number line from -9 to 3. An arrow marked +4 goes from a dot at -7 to a dot at -3.")
def opening(c):
    X = signed_line(c, -9, 3, unit=U)
    end = move(c, X, START, CHANGE, rise=0.6)
    assert end == -3
    dot(c, X, START)
    dot(c, X, end)
