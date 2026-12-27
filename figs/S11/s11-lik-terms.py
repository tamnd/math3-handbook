"""S11, Chapter 3, fig:lik-terms. The expression 5x^2 - 3x + 7 with a bracket under each of its three terms and
the coefficient of each term (the constant term has no letter)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

# (term as TeX, x position of its centre, width of its bracket, label under it)
TERMS = [("5x^2", 0.0, 1.0, "coefficient $5$"), ("-\\,3x", 2.5, 1.0, "coefficient $-3$"), ("+\\,7", 5.0, 0.8, "constant term")]


ALT = ("The expression 5x squared, minus 3x, plus 7, with a bracket under each of its three parts, and each part "
       "is called a term. The first has the coefficient 5, the second has the coefficient minus 3, and the third "
       "is the constant term.")


@figure("s11-lik-terms", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    for tex, x, w, what in TERMS:
        out += f"\\node[ink, font=\\Large] at ({x:.2f},0) {{${tex}$}};\n"
        out += (f"\\draw[accent, line width={VECTOR}pt] ({x - w / 2:.2f},-0.35) -- ({x - w / 2:.2f},-0.45) -- "
                f"({x + w / 2:.2f},-0.45) -- ({x + w / 2:.2f},-0.35);\n")
        out += f"\\draw[accent, line width={VECTOR}pt] ({x:.2f},-0.45) -- ({x:.2f},-0.6);\n"
        out += text(x, -0.85, "term", size="\\small")
        out += text(x, -1.3, what, size="\\small")
    return out
