"""S11, Chapter 7, fig:bot-form. The parts of the linear equation 5x - 3 = 2x + 9 in the form
a x + b = c x + d: a = 5, b = -3, c = 2, d = 9. The two sides are checked against lin()."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402

PARTS = [("5", "a = 5", True), ("x", "", False), ("-\\,3", "b = -3", True), ("=", "", False), ("2", "c = 2", True),
         ("x", "", False), ("+\\,9", "d = 9", True)]
W = {"5": 0.5, "x": 0.45, "-\\,3": 0.95, "=": 0.8, "2": 0.5, "+\\,9": 0.95}


ALT = ("The form a x plus b equals c x plus d, and under it the equation 5x minus 3 equals 2x plus 9. Four parts "
       "of the equation stand in boxes, each with a label below: a equals 5, b equals minus 3, c equals 2, d "
       "equals 9.")


@figure("s11-bot-form", alt=ALT)
def tikz(_canvas) -> str:
    assert lin(5, -3) == "5x - 3" and lin(2, 9) == "2x + 9"
    out, x = "", 0.0
    for tex, lab, boxed in PARTS:
        w = W[tex]
        if boxed:
            out += f"\\draw[accent, line width={VECTOR}pt, rounded corners=2pt] ({x + 0.04:.2f},-0.32) rectangle ({x + w - 0.04:.2f},0.36);\n"
            out += f"\\draw[ink, line width={CONSTR}pt] ({x + w / 2:.2f},-0.32) -- ({x + w / 2:.2f},-0.75);\n"
            out += text(x + w / 2, -0.98, f"${lab}$", size="\\small")
        out += f"\\node[ink, font=\\Large] at ({x + w / 2:.2f},0.02) {{${tex}$}};\n"
        x += w
    out += text(x / 2, 0.85, "$ax + b = cx + d$", color="muted")
    return out
