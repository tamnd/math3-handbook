"""S11, Chapter 1, fig:let-bags. Three bags with n sweets in each and 2 loose sweets make 3n + 2 sweets."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

BAGS, LOOSE = 3, 2


ALT = ("Three bags in a row, each marked n, and two single round sweets on the right. A measure under all of them "
       "says 3n plus 2.")


@figure("s11-let-bags", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    x = 0.0
    for k in range(BAGS):
        out += f"\\filldraw[draw=ink, fill=accent!25, line width=0.6pt, rounded corners=5pt] ({x:.2f},0) -- ({x + 0.15:.2f},0.9) -- ({x + 0.85:.2f},0.9) -- ({x + 1.0:.2f},0) -- cycle;\n"
        out += f"\\draw[ink, line width=0.8pt] ({x + 0.3:.2f},0.9) -- ({x + 0.5:.2f},1.1) -- ({x + 0.7:.2f},0.9);\n"
        out += f"\\node[ink] at ({x + 0.5:.2f},0.42) {{$n$}};\n"
        x += 1.3
    for k in range(LOOSE):
        out += f"\\filldraw[draw=ink, fill=muted!45, line width=0.5pt] ({x + 0.18:.2f},0.18) circle (0.16);\n"
        x += 0.45
    out += span(0, x - 0.1, -0.35, lin(BAGS, LOOSE, "n"), above=False)
    return out
