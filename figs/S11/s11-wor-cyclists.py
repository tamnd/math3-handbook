"""S11, Chapter 9, fig:wor-cyclists. Two cyclists start 60 km apart and ride toward each other at 18 km/h and 12 km/h. The
program computes their places after each hour and asserts that they meet after 60 / 30 = 2 hours. One row for each hour."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

D, VA, VB = 60, 18, 12
T = D // (VA + VB)
U = 0.16


ALT = ("Three number lines from 0 to 60 km, with a round mark for A, 18 km/h, and a square mark for B, 12 km/h. "
       "(a), t equals 0: A at 0 and B at 60, 60 km apart. (b), t equals 1: A at 18 and B at 48, 30 km apart. (c), "
       "t equals 2: both at 36.")


@figure("s11-wor-cyclists", alt=ALT)
def tikz(_canvas) -> str:
    assert VA * T + VB * T == D
    out = ""
    for t in range(T + 1):
        y = -t * 1.65
        out += numberline(0, D, y, unit_cm=U, step=6, label_every=12, arrows=False)
        out += text(-0.5, y, f"({chr(97 + t)}) $t = {t}$", anchor="east", size="\\small")
        a, b = VA * t, D - VB * t
        out += f"\\filldraw[draw=ink, fill=accent!60] ({a * U:.3f},{y + 0.25:.3f}) circle (0.12);\n"
        out += f"\\filldraw[draw=ink, fill=white] ({b * U - 0.07:.3f},{y + 0.18:.3f}) rectangle ({b * U + 0.07:.3f},{y + 0.32:.3f});\n"
        if t < T:
            out += span(a * U, b * U, y + 0.6, f"{b - a} \\text{{ km}}", above=True)
    out += text(0, 0.95, "$A$, $18$ km/h", anchor="west", size="\\small")
    out += text(D * U, 0.95, "$B$, $12$ km/h", anchor="east", size="\\small")
    return out
