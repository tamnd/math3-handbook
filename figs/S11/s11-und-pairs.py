"""S11, Chapter 6, fig:und-pairs. Each operation and its inverse make a round trip back to the start. (a) Add 7,
then subtract 7: 4 goes to 11 and back to 4. (b) Multiply by 3, then divide by 3: 6 goes to 18 and back to 6.
Both trips are computed here and asserted to return to the start."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

TRIPS = [(4, "+\\,7", "-\\,7", lambda v: v + 7, lambda v: v - 7),
         (6, "\\times 3", "\\div 3", lambda v: v * 3, lambda v: v // 3)]
DX = 3.0


def trip(start, go, back, f, g, i):
    end = f(start)
    assert g(end) == start
    out = (f"\\node[draw=ink, fill=muted!20, circle, minimum size=0.8cm, line width={VECTOR}pt] (a{i}) at (0.4,0.9) {{${start}$}};\n"
           f"\\node[draw=ink, fill=accent!20, circle, minimum size=0.8cm, line width={VECTOR}pt] (b{i}) at ({0.4 + DX:.2f},0.9) {{${end}$}};\n"
           f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] (a{i}) to[bend left=40] node[above] {{${go}$}} (b{i});\n"
           f"\\draw[accent, line width={VECTOR}pt, dashed, -{{Stealth[length=5pt]}}] (b{i}) to[bend left=40] node[below] {{${back}$}} (a{i});\n")
    return out, DX + 0.8, f"${go}$ then ${back}$"


ALT = ("Left, (a): an arrow marked plus 7 goes from the circle 4 to the circle 11, and a dashed arrow marked minus "
       "7 goes back. Right, (b): an arrow marked times 3 goes from the circle 6 to the circle 18, and a dashed "
       "arrow marked divided by 3 goes back.")


@figure("s11-und-pairs", alt=ALT)
def tikz(_canvas) -> str:
    return panels([trip(*t, i) for i, t in enumerate(TRIPS)], gap=1.4, ycap=-0.4)
