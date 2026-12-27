"""S11, Chapter 7, fig:bot-graph. The graphs of y = 3x + 4 and y = x + 10 cross at (3, 13); the crossing point
is computed from the equation 3x + 4 = x + 10."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402

SX, SY = 0.95, 0.2
X0, X1, Y0, Y1 = 0, 6, 0, 22


ALT = ("Two rising lines on a grid for x from 0 to 6. The steeper line y equals 3x plus 4 starts at height 4, and "
       "the line y equals x plus 10 starts at height 10. They cross at a dot with the label (3, 13), and dashed "
       "lines go from the dot to both axes.")


@figure("s11-bot-graph", alt=ALT)
def tikz(_canvas) -> str:
    x = value_level(3, 4, 1, 10)
    y = 3 * x + 4
    out = axes(X0, X1 + 0.4, Y0, Y1, SX, SY, ystep=2, ylabel_every=4)
    out += line(3, 4, X0, X1, Y0, Y1, SX, SY, style="accent", label="y = 3x + 4", at=4.0, pos="above left")
    out += line(1, 10, X0, X1, Y0, Y1, SX, SY, style="ink", label="y = x + 10", at=5.3, pos="below right")
    out += f"\\draw[muted, dashed, line width={CONSTR}pt] ({x * SX:.2f},0) -- ({x * SX:.2f},{y * SY:.2f}) -- (0,{y * SY:.2f});\n"
    out += dot(x * SX, y * SY, True)
    out += f"\\node[ink, above left, font=\\small, fill=white, inner sep=1pt] at ({x * SX - 0.05:.2f},{y * SY + 0.05:.2f}) {{$(3, 13)$}};\n"
    return out
