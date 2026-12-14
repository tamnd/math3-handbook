"""S11, Chapter 1, fig:let-machine. The expression 3n + 2 as two machines. (a) The rule: n goes in, 3n is on the belt, 3n + 2 comes
out. (b) The value for n = 5, computed here: 5 * 3 = 15 on the belt, 15 + 2 = 17 out. (c) The same work as one line
of equal expressions."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

N = 5
W, GAP = 1.35, 1.0


def row(y, start, mid, end):
    out = machine(0.6, y, ["\\times 3", "+\\,2"], start, end, w=W, gap=GAP)
    xm = 0.6 + GAP + W + GAP / 2           # the middle of the belt between the two machines
    out += f"\\node[accent!80!black, above, font=\\large] at ({xm - 0.1:.3f},{y + 0.05:.3f}) {{${mid}$}};\n"
    return out


def tikz() -> str:
    mid, end = 3 * N, 3 * N + 2
    assert (mid, end) == (15, 17)
    cx = (0.6 + machine_width(2, W, GAP)) / 2
    out = row(0, "n", "3n", "3n + 2")
    out += text(cx, -1.0, "(a) the rule", anchor="north")
    out += row(-2.6, f"{N}", f"{mid}", f"{end}")
    out += text(cx, -3.6, f"(b) the value for $n = {N}$", anchor="north")
    out += text(cx, -4.6, f"${3}n + 2 = 3 \\cdot {N} + 2 = {mid} + 2 = {end}$", anchor="north")
    out += text(cx, -5.25, "(c) the same work in one line", anchor="north")
    return out
