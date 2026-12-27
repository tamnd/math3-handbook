"""S11, Chapter 9, fig:wor-triangle. The angles of a triangle are x, 2x and x + 20 degrees. The program solves 4x + 20 = 180,
asserts that the angles add up to 180, and draws the triangle with these angles (law of sines for the third corner)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

X = (180 - 20) // 4
A, B, C = X, 2 * X, X + 20
BASE = 5.0


ALT = ("A triangle with the angle x at the lower left, the angle 2x at the lower right and the angle x plus 20 at "
       "the top. Below stands x equals 40, 2x equals 80, x plus 20 equals 60.")


@figure("s11-wor-triangle", alt=ALT)
def tikz(_canvas) -> str:
    assert A + B + C == 180
    ac = BASE * math.sin(math.radians(B)) / math.sin(math.radians(C))
    cx, cy = ac * math.cos(math.radians(A)), ac * math.sin(math.radians(A))
    out = f"\\filldraw[draw=ink, fill=accent!15, line width={VECTOR}pt] (0,0) -- ({BASE:.3f},0) -- ({cx:.3f},{cy:.3f}) -- cycle;\n"
    r = 0.7
    out += f"\\draw[ink, line width={VECTOR}pt] ({r:.2f},0) arc (0:{A}:{r:.2f});\n"
    out += f"\\draw[ink, line width={VECTOR}pt] ({BASE - r:.3f},0) arc (180:{180 - B}:{r:.2f});\n"
    a0 = math.degrees(math.atan2(-cy, -cx))
    a1 = math.degrees(math.atan2(-cy, BASE - cx))
    out += f"\\draw[ink, line width={VECTOR}pt] ({cx + r * math.cos(math.radians(a0)):.3f},{cy + r * math.sin(math.radians(a0)):.3f}) arc ({a0:.2f}:{a1:.2f}:{r:.2f});\n"
    m = 1.15
    out += f"\\node[ink, font=\\small] at ({m * math.cos(math.radians(A / 2)):.3f},{m * math.sin(math.radians(A / 2)):.3f}) {{$x$}};\n"
    out += f"\\node[ink, font=\\small] at ({BASE - m * math.cos(math.radians(B / 2)):.3f},{m * math.sin(math.radians(B / 2)):.3f}) {{$2x$}};\n"
    mid = math.radians((a0 + a1) / 2)
    out += f"\\node[ink, font=\\small] at ({cx + 1.25 * math.cos(mid):.3f},{cy + 1.25 * math.sin(mid):.3f}) {{$x + 20$}};\n"
    out += text(BASE / 2, -0.4, f"$x = {A}$, $2x = {B}$, $x + 20 = {C}$", size="\\small")
    return out
