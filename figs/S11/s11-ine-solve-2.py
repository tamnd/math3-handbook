"""S11, Chapter 10, fig:ine-solve-2. The solution set of -2x + 1 >= 7 is x <= -3: a ray to the left with a closed
dot, because -2(-3) + 1 = 7. Test numbers -5 (true) and 0 (false). The program asserts that -2x + 1 >= 7 and
x <= -3 agree for every whole number from -20 to 19."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_ine import test_point

from mhb.figlib import figure  # noqa: E402

LO, HI, U = -8, 3, 0.7
f = lambda x: -2 * x + 1


ALT = ("A number line from minus 8 to 3 with a closed dot at minus 3 and a thick ray to the left, marked x at most "
       "minus 3. A black arrowhead at minus 5, inside the ray, says true: minus 2 times minus 5 plus 1 equals 11. "
       "A white arrowhead at 0, outside the ray, says false: minus 2 times 0 plus 1 equals 1.")


@figure("s11-ine-solve-2", alt=ALT)
def tikz(_canvas) -> str:
    assert all((f(x) >= 7) == (x <= -3) for x in range(-20, 20))
    out = numberline(LO, HI, 0, U)
    out += ray(LO, HI, -3, True, False, 0, U)
    for v in (-5, 0):
        out += test_point(v, LO, U, 0, f"$-2 \\cdot ({v}) + 1 = {f(v)}$", f(v) >= 7)
    out += text(nl_x(-5.5, LO, U), -0.95, "$x \\le -3$")
    return out
