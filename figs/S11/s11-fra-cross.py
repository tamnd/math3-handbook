"""S11, Chapter 8, fig:fra-cross. Cross-multiplication: (a) in 4/6 = 10/15 the products along the two crossing
lines are equal, 4 times 15 = 60 and 6 times 10 = 60; (b) the rule a/b = c/d gives ad = bc. The program checks that
the fractions are equal and that the products agree."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

A, B, C, D = 4, 6, 10, 15


def frac_cross(a, b, c, d, w):
    """The fraction a/b at x = 0 and c/d at x = w, with the two crossing arrows behind the equal sign."""
    out = ""
    for x, top, bot in ((0, a, b), (w, c, d)):
        out += text(x, 0.45, f"${top}$", size="\\large") + text(x, -0.45, f"${bot}$", size="\\large")
        out += f"\\draw[ink, line width={VECTOR}pt] ({x - 0.32:.2f},0) -- ({x + 0.32:.2f},0);\n"
    out += f"\\draw[accent, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] (0.42,0.4) -- ({w - 0.42:.2f},-0.4);\n"
    out += f"\\draw[ink, line width={VECTOR}pt, dashed, -{{Stealth[length=5pt]}}] (0.42,-0.4) -- ({w - 0.42:.2f},0.4);\n"
    out += f"\\node[ink, fill=white, inner sep=1.5pt, font=\\large] at ({w / 2:.2f},0) {{$=$}};\n"
    return out


ALT = ("Left, (a): 4 over 6 equals 10 over 15. A solid arrow goes from 4 to 15 and a dashed arrow from 6 to 10; "
       "beside them stands 4 times 15 equals 60 and 6 times 10 equals 60. Right, (b): a over b equals c over d, "
       "with a solid arrow from a to d and a dashed arrow from b to c, and beside them ad equals bc.")


@figure("s11-fra-cross", alt=ALT)
def tikz(_canvas) -> str:
    assert Fraction(A, B) == Fraction(C, D) and A * D == B * C
    w = 2.4
    p1 = frac_cross(A, B, C, D, w)
    p1 += text(w + 0.8, 0.35, f"${A} \\cdot {D} = {A * D}$", anchor="west")
    p1 += text(w + 0.8, -0.35, f"${B} \\cdot {C} = {B * C}$", anchor="west")
    p1 = f"\\begin{{scope}}[shift={{(0.4,0.9)}}]\n{p1}\\end{{scope}}\n"
    p2 = frac_cross("a", "b", "c", "d", w)
    p2 += text(w + 0.8, 0, "$ad = bc$", anchor="west")
    p2 = f"\\begin{{scope}}[shift={{(0.4,0.9)}}]\n{p2}\\end{{scope}}\n"
    return panels([(p1, 5.4, ""), (p2, 4.6, "")], gap=1.0, ycap=-0.1)
