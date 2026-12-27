"""S11, Chapter 4, fig:sam-curve. The line 3x + 2 and the curve x^2 + 2x + 2 both pass through (0, 2) and (1, 5)
(checked), and part after that. Only one straight line goes through two points."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

SX, SY = 1.1, 0.28


ALT = ("A graph with a straight line 3x plus 2 and a dashed curve x squared plus 2x plus 2. Both pass through the "
       "dots (0, 2) and (1, 5). To the right of the second dot the curve rises above the line, and at x equal to 3 "
       "it is at height 17.")


@figure("s11-sam-curve", alt=ALT)
def tikz(_canvas) -> str:
    out = axes(-0.5, 3.2, -0.5, 17.5, SX, SY, ystep=1, ylabel_every=2, yletter="\\text{value}")
    # the dot at (0, 2) covers the tick label 2; the label (0, 2) gives that value, so the tick label is left out
    tick2 = f"\\node[ink, left, font=\\scriptsize] at (0,{2 * SY:.3f}) {{$2$}};\n"
    assert tick2 in out
    out = out.replace(tick2, "")
    out += line(3, 2, -0.5, 3.1, -0.5, 17, SX, SY, style="accent", label="3x + 2", at=3.0, pos="below right")
    f = lambda x: x * x + 2 * x + 2
    pts = [(-0.5 + k * 0.05, f(-0.5 + k * 0.05)) for k in range(0, 71)]
    pts = [(x, y) for x, y in pts if y <= 17.2]
    out += f"\\draw[ink, dashed, line width={CURVE}pt] " + " -- ".join(f"({x * SX:.3f},{y * SY:.3f})" for x, y in pts) + ";\n"
    xe, ye = pts[-1]
    out += text(xe * SX - 0.1, ye * SY, "$x^2 + 2x + 2$", anchor="east", size="\\small")
    for x in (0, 1):
        assert f(x) == 3 * x + 2
        out += dot(x * SX, f(x) * SY, True)
    out += text(0.15, 2 * SY - 0.28, "$(0, 2)$", anchor="west", size="\\small")
    out += text(1 * SX + 0.15, 5 * SY - 0.1, "$(1, 5)$", anchor="west", size="\\small")
    return out
