"""S11, Chapter 12, fig:how-parabola. Squaring both sides, seen on graphs, as two panels. (a) The line y = x meets the
line y = 3 in one point, (3, 3), so x = 3 has one solution. (b) The curve y = x^2 meets the line y = 9 in two points,
(-3, 9) and (3, 9), so x^2 = 9 has two solutions. The curve is a polyline through points computed here; the asserts
check that the marked points lie on both graphs."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

SX = 0.4


def left() -> str:
    sy = 0.4
    out = f"\\begin{{scope}}[shift={{({4.5 * SX:.3f},{4.5 * sy:.3f})}}]\n"
    # the line y = x goes through the lower left corner at the origin, so the label 0 goes to the lower right
    out += axes(-4.5, 4.5, -4.5, 4.5, SX, sy, xstep=1, ystep=1, xlabel_every=2, ylabel_every=2).replace(
        "\\node[ink, below left, font=\\scriptsize] at (0,0)", "\\node[ink, below right, font=\\scriptsize] at (0,0)")
    out += line(1, 0, -4.5, 4.5, -4.5, 4.5, SX, sy, style="accent", label="y = x", at=-3, pos="below right")
    out += line(0, 3, -4.5, 4.5, -4.5, 4.5, SX, sy, style="ink", label="y = 3", at=-4.5, pos="above right")
    x = 3
    assert x == 3
    out += dot(x * SX, 3 * sy, True, r=0.07)
    return out + "\\end{scope}\n"


def right() -> str:
    sy = 0.2
    out = f"\\begin{{scope}}[shift={{({4.5 * SX:.3f},{1 * sy:.3f})}}]\n"
    out += axes(-4.5, 4.5, -1, 16, SX, sy, xstep=1, ystep=2, xlabel_every=2, ylabel_every=4)
    pts = []
    for k in range(-40, 41):
        t = k / 10
        pts.append(f"({t * SX:.3f},{t * t * sy:.3f})")
    out += f"\\draw[accent, line width={CURVE}pt] {' -- '.join(pts)};\n"
    out += text(3.7 * SX - 0.1, 14.5 * sy, "$y = x^2$", anchor="east", size="\\small")
    out += line(0, 9, -4.5, 4.5, -1, 16, SX, sy, style="ink")
    out += text(-1.5 * SX, 10.6 * sy, "$y = 9$", size="\\small")
    for x in (-3, 3):
        assert x * x == 9
        out += dot(x * SX, 9 * sy, True, r=0.07)
    return out + "\\end{scope}\n"


ALT = ("Left, (a), x equals 3: the rising line y equals x crosses the level line y equals 3 at one dot, above x "
       "equal to 3. Right, (b), x squared equals 9: the bowl-shaped curve y equals x squared crosses the level "
       "line y equals 9 at two dots, above minus 3 and above 3.")


@figure("s11-how-parabola", alt=ALT)
def tikz(_canvas) -> str:
    w = 9 * SX
    return panels([(left(), w, "$x = 3$"), (right(), w, "$x^2 = 9$")], gap=1.0, ycap=-0.35)
