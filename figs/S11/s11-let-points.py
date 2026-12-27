"""S11, Chapter 1, fig:let-points. The points (n, 3n + 1) for n = 0 to 6 lie on a straight line, because each step of 1 to the
right goes 3 up."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

SX, SY = 0.9, 0.22


ALT = ("Seven dots on a grid with n to the right and 3n plus 1 upward. They stand above n from 0 to 6 at the "
       "heights 1, 4, 7, 10, 13, 16 and 19, on one dashed straight line. A small step between the dots of 4 and 5 "
       "is marked 1 to the right and 3 up.")


@figure("s11-let-points", alt=ALT)
def tikz(_canvas) -> str:
    out = axes(0, 6.5, 0, 20.5, SX, SY, ystep=2, ylabel_every=4, letter="n", yletter="3n+1")
    out += line(3, 1, 0, 6.3, 0, 20, SX, SY, style="accent!60, dashed")
    for n in range(0, 7):
        out += dot(n * SX, (3 * n + 1) * SY, True, r=0.07)
    n = 4
    out += f"\\draw[ink, line width=0.6pt] ({n * SX:.2f},{(3 * n + 1) * SY:.2f}) -- ({(n + 1) * SX:.2f},{(3 * n + 1) * SY:.2f}) -- ({(n + 1) * SX:.2f},{(3 * n + 4) * SY:.2f});\n"
    out += text((n + 0.5) * SX, (3 * n + 1) * SY - 0.22, "$1$", size="\\small")
    out += text((n + 1) * SX + 0.22, (3 * n + 2.5) * SY, "$3$", size="\\small")
    return out
