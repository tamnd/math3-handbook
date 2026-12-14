"""S11, Chapter 11, fig:for-temp-graph. The graph of F = 1.8 C + 32 for C = -10 to 40. Reading backward from
F = 86: across to the line, then down to C = (86 - 32) / 1.8 = 30, which the program checks."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

SX, SY = 0.14, 0.045


def tikz() -> str:
    out = axes(-10, 40, 0, 110, SX, SY, xstep=10, ystep=10, xlabel_every=10, ylabel_every=20, letter="C",
               yletter="F")
    out += line(1.8, 32, -10, 40, 0, 110, SX, SY, style="ink", label="F = 1.8C + 32", at=12, pos="below right")
    f = 86
    c = (f - 32) / 1.8
    assert abs(c - 30) < 1e-9
    arrow = "-{Stealth[length=5pt]}"
    out += f"\\draw[accent, line width={VECTOR}pt, dashed, {arrow}] (0,{f * SY:.3f}) -- ({c * SX - 0.08:.3f},{f * SY:.3f});\n"
    out += f"\\draw[accent, line width={VECTOR}pt, dashed, {arrow}] ({c * SX:.3f},{f * SY - 0.08:.3f}) -- ({c * SX:.3f},0.05);\n"
    out += dot(c * SX, f * SY, True, r=0.07)
    out += text(-0.45, f * SY, f"${f}$", anchor="east", size="\\scriptsize", color="accent")
    return out
