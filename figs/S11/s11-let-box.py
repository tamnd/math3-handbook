"""S11, Chapter 1, fig:let-box. A letter is the name of a box that can hold any number. The box with the name n holds 2, then 5,
then 13; the name tag stays the same."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

VALUES = [(2, "today"), (5, "tomorrow"), (13, "the day after")]
W, H = 1.3, 1.0


def box(v):
    out = f"\\filldraw[draw=ink, fill=accent!15, line width={VECTOR}pt] (0,0) rectangle ({W},{H});\n"
    out += f"\\node[ink, font=\\Large] at ({W / 2},{H / 2}) {{${v}$}};\n"
    out += f"\\filldraw[draw=ink, fill=white, line width=0.6pt, rounded corners=2pt] (-0.22,{H - 0.18}) rectangle (0.22,{H + 0.22});\n"
    out += f"\\node[ink] at (0,{H + 0.02}) {{$n$}};\n"
    return out


ALT = ("Three boxes, each with a name tag n on its corner. Box (a), today, holds the number 2. Box (b), tomorrow, "
       "holds 5. Box (c), the day after, holds 13.")


@figure("s11-let-box", alt=ALT)
def tikz(_canvas) -> str:
    return panels([(box(v), W, w) for v, w in VALUES], gap=1.2, ycap=-0.15)
