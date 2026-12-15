"""S10, Chapter 4, fig:isb-opening. In the morning it is -3 degrees, in the afternoon 5 degrees. The change from
-3 to 5 is the move +8, so 5 - (-3) = 8."""

from mhb.figlib import FULL, figure
from _s10 import brace_under, dot, move, signed_line

U = 0.42
MORNING, AFTERNOON = -3, 5


@figure("s10-isb-opening", size=(FULL, 1.7), alt="A number line from -5 to 7. An arrow marked +8 goes from a dot at -3 to a dot at 5. A brace under the line from -3 to 5 is marked 8 units.")
def opening(c):
    X = signed_line(c, -5, 7, unit=U)
    end = move(c, X, MORNING, AFTERNOON - MORNING, rise=0.6)
    assert end == AFTERNOON and AFTERNOON - MORNING == 8
    dot(c, X, MORNING)
    dot(c, X, AFTERNOON)
    brace_under(c, X, MORNING, AFTERNOON, y=0, text=r"\text{8 units}", size="footnotesize", depth=0.45)
