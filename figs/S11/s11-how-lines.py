"""S11, Chapter 12, fig:how-lines. The graphs of the two sides of three equations, as panels. (a) y = 2x + 3 and
y = 5 cross at (1, 5); (b) y = 2x + 3 and y = 2x + 5 have the same steepness 2 and never meet; (c) y = 2(x + 3) and
y = 2x + 6 are one line. The crossing point is computed and checked."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

SX, SY = 0.55, 0.17
X0, X1, Y0, Y1 = -3.5, 3, -2, 12
W = (X1 - X0) * SX + 0.5


def ticks_on_top(code: str) -> tuple[str, str]:
    """Split the axes code into the drawing and the tick labels. The tick labels get a white halo (with the same
    place as before) and are drawn after the lines, which cross some of them."""
    rest, ticks = [], []
    for ln in code.splitlines(keepends=True):
        if ln.startswith("\\node[ink, ") and "font=\\scriptsize" in ln:
            ticks.append(ln.replace("\\node[ink, ", "\\node[ink, fill=white, inner sep=1pt, outer sep=1.5pt, ", 1))
        else:
            rest.append(ln)
    return "".join(rest), "".join(ticks)


def graph(lines, meet=None, extra=""):
    out = f"\\begin{{scope}}[shift={{({-X0 * SX:.3f},{-Y0 * SY:.3f})}}]\n"
    code, ticks = ticks_on_top(axes(X0, X1, Y0, Y1, SX, SY, ystep=2, ylabel_every=4, xlabel_every=2))
    out += code
    for a, b, style, lab, at, pos in lines:
        out += line(a, b, X0, X1, Y0, Y1, SX, SY, style=style, label=lab, at=at, pos=pos)
    out += ticks
    if meet:
        out += dot(meet[0] * SX, meet[1] * SY, True, r=0.07)
    return out + extra + "\\end{scope}\n"


ALT = ("Three graphs. (a), one point: the rising line y equals 2x plus 3 crosses the level line y equals 5 at a "
       "dot above x equal to 1. (b), no point: the parallel lines y equals 2x plus 5 and y equals 2x plus 3. (c), "
       "one line: a dashed line lies on a wide tinted line, y equals 2x plus 6.")


@figure("s11-how-lines", alt=ALT)
def tikz(_canvas) -> str:
    x = 1
    assert 2 * x + 3 == 5
    a = graph([(2, 3, "accent", "y = 2x + 3", -0.9, "right"), (0, 5, "ink", "y = 5", -3.4, "above right")], meet=(x, 5))
    b = graph([(2, 3, "accent", "y = 2x + 3", 0.6, "right"), (2, 5, "ink", "", None, "")],
              extra=text(-3.3 * SX, 9.5 * SY, "$y = 2x + 5$", "west", size="\\small"))
    c = graph([(2, 6, "accent!35", "", None, ""), (2, 6, "accent, dashed", "", None, "")],
              extra=text(-3.3 * SX, 9.5 * SY, "$y = 2x + 6$", "west", size="\\small"))
    c = c.replace(f"line width={CURVE}pt", "line width=4pt", 1)
    return panels([(a, W, "one point"), (b, W, "no point"), (c, W, "one line")], gap=0.6, ycap=-0.35)
