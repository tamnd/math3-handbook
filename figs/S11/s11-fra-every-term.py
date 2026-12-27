"""S11, Chapter 8, fig:fra-every-term. To double both sides of x/2 + 3 = 5, double every term. Two copies of the left bar are x + 6 and
two copies of the right bar are 10. The bars are drawn for the solution x = 4."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

X = 4
S = 0.55


ALT = ("(a) one copy: a bar made of x over 2 and 3 equals a bar 5. (b) two copies: a bar made of x over 2, x over "
       "2, 3 and 3 equals a bar made of 5 and 5. Under the left bar the measures are x and 6, and under the right "
       "bar the measure is 10.")


@figure("s11-fra-every-term", alt=ALT)
def tikz(_canvas) -> str:
    half = Fraction(X, 2)
    assert half + 3 == 5 and X + 6 == 10
    out = ""
    # one copy
    code, end = bar(0, 2.0, [(half, "\\tfrac{x}{2}", "x"), (3, "3", "n")], scale=S)
    out += code
    code, end2 = bar(end + 1.0, 2.0, [(5, "5", "w")], scale=S)
    out += code + text(end + 0.5, 2.3, "$=$")
    out += text(-0.3, 2.3, "(a) one copy", anchor="east")
    # two copies, the same pieces in pairs
    code, e = bar(0, 0, [(half, "\\tfrac{x}{2}", "x"), (half, "\\tfrac{x}{2}", "x"), (3, "3", "n"), (3, "3", "n")], scale=S)
    out += code
    out += span(0, 2 * half * S, -0.35, "x", above=False)
    out += span(2 * half * S, e, -0.35, "6", above=False)
    code, e2 = bar(e + 1.0, 0, [(5, "5", "w"), (5, "5", "w")], scale=S)
    out += code + text(e + 0.5, 0.3, "$=$")
    out += span(e + 1.0, e2, -0.35, "10", above=False)
    out += text(-0.3, 0.3, "(b) two copies", anchor="east")
    return out
