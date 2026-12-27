"""S11, Chapter 12, fig:how-decide. The decision for ax = b: first ask whether a is 0, then whether b is 0. The
three ends are the three cases of thm:how-ax-b."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402


def box(x, y, s, fill="white", w=3.4):
    return (f"\\node[draw=ink, fill={fill}, line width=0.6pt, rounded corners=3pt, minimum height=0.75cm, "
            f"text width={w}cm, align=center] at ({x:.2f},{y:.2f}) {{{s}}};\n")


def arrow(x0, y0, x1, y1, lab, pos="left"):
    return (f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({x0:.2f},{y0:.2f}) -- ({x1:.2f},{y1:.2f}) "
            f"node[midway, {pos}, font=\\small] {{{lab}}};\n")


ALT = ("A chart that starts at a x equals b. The first question is whether a is not 0. Yes leads to x equals b "
       "over a. No leads to the second question, whether b is 0. There yes leads to every number, and no leads to "
       "no solution.")


@figure("s11-how-decide", alt=ALT)
def tikz(_canvas) -> str:
    out = box(0, 0, "$ax = b$", "muted!15", 2.0)
    out += box(0, -1.6, "Is $a \\ne 0$?", "white", 2.6)
    out += box(-3.2, -3.4, "$x = \\frac{b}{a}$", "accent!20")
    out += box(3.2, -3.4, "Is $b = 0$?", "white", 2.6)
    out += box(1.2, -5.2, "every number", "accent!20")
    out += box(5.2, -5.2, "no solution", "accent!20", 2.6)
    out += arrow(0, -0.4, 0, -1.2, "")
    out += arrow(-0.6, -2.0, -2.6, -3.0, "yes", "above left")
    out += arrow(0.6, -2.0, 2.6, -3.0, "no", "above right")
    out += arrow(2.7, -3.8, 1.6, -4.8, "yes", "above left")
    out += arrow(3.7, -3.8, 4.8, -4.8, "no", "above right")
    return out
