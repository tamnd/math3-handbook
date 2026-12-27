"""S11, Chapter 11, fig:for-taxi-graph. The taxi cost C = 3 + 2k for k = 0 to 10 km as dots. Reading backward from
C = 19: across to a dot, then down to k = (19 - 3) / 2 = 8, which the program checks."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

SX, SY = 0.55, 0.2


ALT = ("Eleven dots on a grid for k from 0 to 10, rising in a straight row from height 3 to height 23. A dashed "
       "arrow goes from 19 on the C axis across to a dot, and a second one goes from that dot down to 8 on the k "
       "axis.")


@figure("s11-for-taxi-graph", alt=ALT)
def tikz(_canvas) -> str:
    out = axes(0, 10.5, 0, 24, SX, SY, xstep=1, ystep=2, xlabel_every=1, ylabel_every=4, letter="k", yletter="C")
    for k in range(0, 11):
        out += dot(k * SX, (3 + 2 * k) * SY, True, r=0.06)
    cost = 19
    k = (cost - 3) / 2
    assert k == 8 and 3 + 2 * k == cost
    arrow = "-{Stealth[length=5pt]}"
    out += f"\\draw[accent, line width={VECTOR}pt, dashed, {arrow}] (0,{cost * SY:.3f}) -- ({k * SX - 0.1:.3f},{cost * SY:.3f});\n"
    out += f"\\draw[accent, line width={VECTOR}pt, dashed, {arrow}] ({k * SX:.3f},{cost * SY - 0.1:.3f}) -- ({k * SX:.3f},0.05);\n"
    out += text(-0.4, cost * SY, f"${cost}$", anchor="east", size="\\scriptsize", color="accent")
    return out
