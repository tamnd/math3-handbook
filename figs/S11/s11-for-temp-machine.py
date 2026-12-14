"""S11, Chapter 11, fig:for-temp-machine. (a) The formula F = 1.8 C + 32 as two machines, and under them the two
machines that undo it, in the reverse order: take away 32, then divide by 1.8. (b) The same with C = 100, as two
lines of equal expressions. The program checks the numbers with exact fractions."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

W, GAP = 1.35, 1.6


def tikz() -> str:
    c = 100
    k = Fraction(9, 5)
    f = k * c + 32
    assert f == 212 and (f - 32) / k == c and k * c == 180
    out = machine(0.6, 0, ["\\times 1.8", "+\\,32"], "C", "F", back=["-\\,32", "\\div 1.8"], bstart="F", bend="C",
                  w=W, gap=GAP)
    xm = 0.6 + GAP + W + GAP / 2
    out += f"\\node[accent!80!black, above] at ({xm - 0.1:.3f},0.05) {{$1.8C$}};\n"
    out += f"\\node[accent!80!black, above] at ({xm - 0.1:.3f},-1.7) {{$F - 32$}};\n"
    cx = (0.6 + machine_width(2, W, GAP)) / 2
    out += text(cx, -2.6, "(a) the formula and its undo", anchor="north")
    out += text(cx, -3.4, "$1.8 \\cdot 100 + 32 = 180 + 32 = 212$", anchor="north")
    out += text(cx, -4.0, "$(212 - 32) \\div 1.8 = 180 \\div 1.8 = 100$", anchor="north")
    out += text(cx, -4.65, "(b) forward and back for $C = 100$", anchor="north")
    return out
