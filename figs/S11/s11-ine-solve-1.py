"""S11, Chapter 10, fig:ine-solve-1. The solution set of 3x - 4 < 11 is x < 5: a ray to the left with an open dot at
5. The test number 2 (inside) makes the sentence true, the test number 6 (outside) makes it false. The program asserts
that 3x - 4 < 11 and x < 5 agree for every whole number from -20 to 19."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_ine import test_point

LO, HI, U = -2, 9, 0.7
f = lambda x: 3 * x - 4


def tikz() -> str:
    assert all((f(x) < 11) == (x < 5) for x in range(-20, 20))
    out = numberline(LO, HI, 0, U)
    out += ray(LO, HI, 5, False, False, 0, U)
    for v in (2, 6):
        out += test_point(v, LO, U, 0, f"$3 \\cdot {v} - 4 = {f(v)}$", f(v) < 11)
    out += text(nl_x(1.5, LO, U), -0.95, "$x < 5$")
    return out
