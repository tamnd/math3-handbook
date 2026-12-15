"""S10, Chapter 6, fig:idv-opening. The temperature falls by 12 degrees in 3 hours at a steady rate. The move -12
splits into 3 equal moves of -4, so (-12) / 3 = -4."""

from mhb.figlib import FULL, figure
from _s10 import brace_under, dot, move, signed_line

U = 0.31
FALL, HOURS = -12, 3


@figure("s10-idv-opening", size=(FULL, 1.9), alt="A number line from -14 to 2. Three dashed arrows, each marked -4, go from 0 to -4, from -4 to -8 and from -8 to -12. A brace under the line from -12 to 0 is marked a fall of 12 in 3 hours.")
def opening(c):
    X = signed_line(c, -14, 2, unit=U, every=2)
    step = FALL // HOURS
    assert step * HOURS == FALL and step == -4
    at = 0
    for _ in range(HOURS):
        at = move(c, X, at, step, rise=0.45)
    assert at == FALL
    dot(c, X, 0, hollow=True)
    dot(c, X, FALL)
    brace_under(c, X, FALL, 0, y=0, text=r"\text{a fall of 12 in 3 hours}", size="footnotesize", depth=0.45)
