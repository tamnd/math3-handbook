"""S11, Chapter 1, fig:let-square. N times n is the number of small squares in a square of side n, written n^2."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

SIDES = [1, 2, 3, 4]
S = 0.4


ALT = ("Four squares on one level, made of small squares: 1 for n equal to 1, 2 rows of 2 for n equal to 2, 3 rows "
       "of 3 for n equal to 3, and 4 rows of 4 for n equal to 4. Under them n squared is 1, 4, 9 and 16.")


@figure("s11-let-square", alt=ALT)
def tikz(_canvas) -> str:
    out, x = "", 0.0
    for n in SIDES:
        out += f"\\fill[accent!15] ({x:.2f},0) rectangle ({x + n * S:.2f},{n * S:.2f});\n"
        out += f"\\draw[ink, line width=0.5pt, step={S}, shift={{({x:.2f},0)}}] (0,0) grid ({n * S:.2f},{n * S:.2f});\n"
        out += f"\\draw[ink, line width=0.8pt] ({x:.2f},0) rectangle ({x + n * S:.2f},{n * S:.2f});\n"
        out += f"\\node[ink, below] at ({x + n * S / 2:.2f},-0.05) {{$n = {n}$}};\n"
        out += f"\\node[ink, below] at ({x + n * S / 2:.2f},-0.55) {{$n^2 = {n * n}$}};\n"
        x += n * S + 1.0
    return out
