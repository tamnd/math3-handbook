"""S11, Chapter 10, fig:ine-mirror. Multiplying by -1 reflects the number line in 0: 2 goes to -2 and 5 goes to -5.
The dots are the numbers 2 and 5, the squares their images. 2 < 5, but -2 > -5 (asserted): the order turns round."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

LO, HI, U = -7, 7, 0.55
PTS = [2, 5]


ALT = ("A number line from minus 7 to 7 with a dashed upright line at 0, marked mirror. Curved arrows go from the "
       "dots at 2 and 5 over that line to squares at minus 2 and minus 5. Below stands 2 less than 5 on the right "
       "and minus 2 greater than minus 5 on the left.")


@figure("s11-ine-mirror", alt=ALT)
def tikz(_canvas) -> str:
    out = numberline(LO, HI, 0, U)
    z = nl_x(0, LO, U)
    out += f"\\draw[muted, dashed, line width={CONSTR}pt] ({z:.3f},-0.6) -- ({z:.3f},2.0);\n"
    out += text(z, 2.25, "mirror", size="\\small", color="muted")
    for k, p in enumerate(PTS):
        h = 0.55 + 0.5 * k
        out += f"\\draw[accent, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({nl_x(p, LO, U):.3f},0.15) .. controls ({nl_x(p, LO, U):.3f},{h + 0.6:.3f}) and ({nl_x(-p, LO, U):.3f},{h + 0.6:.3f}) .. ({nl_x(-p, LO, U):.3f},0.15);\n"
        q = nl_x(-p, LO, U)
        out += dot(nl_x(p, LO, U), 0, True)
        out += f"\\filldraw[draw=ink, fill=accent!25, line width={VECTOR}pt] ({q - 0.1:.3f},-0.1) rectangle ({q + 0.1:.3f},0.1);\n"
    out += text(nl_x(3.5, LO, U), -0.95, "$2 < 5$")
    out += text(nl_x(-3.5, LO, U), -0.95, "$-2 > -5$")
    assert -PTS[0] > -PTS[1]
    return out
