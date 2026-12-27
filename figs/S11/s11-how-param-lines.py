"""S11, Chapter 12, fig:how-param-lines. The lines y = ax for a = -2, 1, 2, 3 meet the line y = 6 at x = 6/a. For a = 0 the line y = 0x is
the x-axis, which never meets y = 6: the equation 0x = 6 has no solution."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

SX, SY = 0.5, 0.32
X0, X1, Y0, Y1 = -4, 7, -3, 9


def ticks_on_top(code: str) -> tuple[str, str]:
    """Split the axes code into the drawing and the tick labels. The tick labels get a white halo (with the same
    place as before) and are drawn after the lines, which cross some of them. The label 0 at the origin, where all
    lines meet, is left out."""
    rest, ticks = [], []
    for ln in code.splitlines(keepends=True):
        if ln.startswith("\\node[ink, below left, font=\\scriptsize] at (0,0)"):
            continue
        if ln.startswith(("\\node[ink, below, font=\\scriptsize]", "\\node[ink, left, font=\\scriptsize]")):
            ticks.append(ln.replace("\\node[ink, ", "\\node[ink, fill=white, inner sep=1pt, outer sep=1.5pt, ", 1))
        else:
            rest.append(ln)
    return "".join(rest), "".join(ticks)


ALT = ("Lines through the origin for a equal to minus 2, 1, 2 and 3, and the level line y equals 6. They cross it "
       "at dots above minus 3, 6, 3 and 2. The line for a equal to 0 lies on the x axis and does not cross the "
       "level line.")


@figure("s11-how-param-lines", alt=ALT)
def tikz(_canvas) -> str:
    out, ticks = ticks_on_top(axes(X0, X1, Y0, Y1, SX, SY, xstep=1, ystep=1, xlabel_every=1, ylabel_every=2))
    out += line(0, 6, X0, X1, Y0, Y1, SX, SY, style="ink", label="y = 6", at=-1.4, pos="above")
    places = {-2: (-2.0, "below left"), 1: (5.0, "below right"), 2: (4.5, "above right"), 3: (3.0, "above left")}
    for a in (-2, 1, 2, 3):
        x = Fraction(6, a)
        assert a * x == 6
        out += line(a, 0, X0, X1, Y0, Y1, SX, SY, style="accent", label=f"a = {a}", at=places[a][0], pos=places[a][1])
        out += dot(float(x) * SX, 6 * SY, True, r=0.07)
    out += ticks
    out += f"\\draw[accent, line width=2.2pt, opacity=0.5] ({X0 * SX:.2f},0) -- ({X1 * SX:.2f},0);\n"
    out += text(X1 * SX - 0.1, -0.5, "$a = 0$", anchor="east", size="\\small")
    return out
