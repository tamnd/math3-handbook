"""S11, Chapter 1, fig:let-square. N times n is the number of small squares in a square of side n, written n^2."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

SIDES = [1, 2, 3, 4]
S = 0.4


def tikz() -> str:
    out, x = "", 0.0
    for n in SIDES:
        out += f"\\fill[accent!15] ({x:.2f},0) rectangle ({x + n * S:.2f},{n * S:.2f});\n"
        out += f"\\draw[ink, line width=0.5pt, step={S}, shift={{({x:.2f},0)}}] (0,0) grid ({n * S:.2f},{n * S:.2f});\n"
        out += f"\\draw[ink, line width=0.8pt] ({x:.2f},0) rectangle ({x + n * S:.2f},{n * S:.2f});\n"
        out += f"\\node[ink, below] at ({x + n * S / 2:.2f},-0.05) {{$n = {n}$}};\n"
        out += f"\\node[ink, below] at ({x + n * S / 2:.2f},-0.55) {{$n^2 = {n * n}$}};\n"
        x += n * S + 1.0
    return out
