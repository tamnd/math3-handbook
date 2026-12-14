"""S11, Chapter 9, fig:wor-meet-graph. The distance from the start of A for both cyclists: 18t for A and 60 - 12t for B. The
program asserts that the lines cross at t = 2 and 36 km."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

D, VA, VB = 60, 18, 12
T = D / (VA + VB)
SX, SY = 1.5, 0.07


def tikz() -> str:
    assert VA * T == D - VB * T == 36
    out = axes(0, 4.2, 0, 64, SX, SY, xstep=0.5, ystep=6, xlabel_every=1, ylabel_every=12, letter="t", yletter="\\text{km}")
    out += line(VA, 0, 0, 4.2, 0, 64, SX, SY, style="accent", label="18t", at=3.0, pos="below right")
    out += line(-VB, D, 0, 4.2, 0, 64, SX, SY, style="ink", label="60 - 12t", at=3.6, pos="above right")
    out += f"\\draw[muted, dashed, line width={CONSTR}pt] ({T * SX:.2f},0) -- ({T * SX:.2f},{36 * SY:.2f}) -- (0,{36 * SY:.2f});\n"
    out += dot(T * SX, 36 * SY, True)
    out += text(2.1 * SX, 25.0 * SY, "$(2, 36)$", anchor="north west", size="\\small")
    return out
