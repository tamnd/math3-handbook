"""S11, Chapter 4, fig:sam-lines-meet. The graphs of 2x + 3 and x + 5 meet at one point, x = 2, where both values
are 7 (checked). Agreement at one value of x does not make two expressions equivalent."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

SX, SY = 0.85, 0.3


ALT = ("A graph with a line 2x plus 3 and a less steep dashed line x plus 5. They cross at the dot (2, 7), and a "
       "thin dashed line goes from the dot down to 2 on the x axis.")


@figure("s11-sam-lines-meet", alt=ALT)
def tikz(_canvas) -> str:
    out = axes(-1, 5.5, -1, 13.5, SX, SY, ystep=1, ylabel_every=2, yletter="\\text{value}")
    out += line(2, 3, -1, 5.3, -1, 13.3, SX, SY, style="accent", label="2x + 3", at=4.0, pos="above left")
    out += line(1, 5, -1, 5.3, -1, 13.3, SX, SY, style="ink, dashed", label="x + 5", at=5, pos="below right")
    assert 2 * 2 + 3 == 2 + 5 == 7
    out += dot(2 * SX, 7 * SY, True)
    out += f"\\draw[muted, dashed, line width={CONSTR}pt] ({2 * SX:.2f},0) -- ({2 * SX:.2f},{7 * SY:.2f});\n"
    out += text(2 * SX - 0.15, 7 * SY + 0.3, "$(2, 7)$", anchor="east", size="\\small")
    return out
