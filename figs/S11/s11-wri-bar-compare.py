"""S11, Chapter 2, fig:wri-bar-compare. Leo has n stamps and Mia has 7 fewer, n - 7. The bars are drawn with n = 15:
Mia's bar is Leo's bar with a dashed part of 7 taken off; the program asserts (n - 7) + 7 = n."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

N, LESS = 15, 7
SC = 0.3


ALT = ("Two bars. The bar of Leo is marked n. The bar of Mia is shorter and marked n minus 7; a dashed empty part "
       "of length 7 fills it up to the length of the bar of Leo.")


@figure("s11-wri-bar-compare", alt=ALT)
def tikz(_canvas) -> str:
    assert (N - LESS) + LESS == N
    out = text(-0.2, 1.25, "Leo", anchor="east") + text(-0.2, 0.3, "Mia", anchor="east")
    c, e = bar(0, 0.95, [(N, "n", "x")], scale=SC)
    out += c
    c, e2 = bar(0, 0, [(N - LESS, "n - 7", "x"), (LESS, "", "e")], scale=SC)
    out += c
    out += span((N - LESS) * SC, N * SC, -0.3, "7", above=False)
    return out
