"""S11, Chapter 11, fig:for-taxi. A taxi ride of k = 6 km as a bar model: a part of 3 for the start, then one part of
2 for each kilometre. The program checks that the bar has length 3 + 2k = 15 units."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

START, RATE, K = 3, 2, 6


def tikz() -> str:
    segs = [(START, "3", "n")] + [(RATE, "2", "x")] * K
    code, end = bar(0, 0, segs, h=0.6, scale=0.5)
    assert abs(end - (START + RATE * K) * 0.5) < 1e-9 and START + RATE * K == 15
    out = code
    out += span(0, START * 0.5, 0.95, "\\text{start}")
    out += span(START * 0.5, end, 0.95, f"k = {K} \\text{{ km}}")
    out += span(0, end, -0.35, f"C = 3 + 2 \\cdot {K} = {START + RATE * K}", above=False)
    return out
