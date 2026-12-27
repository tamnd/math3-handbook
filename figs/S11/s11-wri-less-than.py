"""S11, Chapter 2, fig:wri-less-than. For n = 8 the program computes n - 5 = 3 and 5 - n = -3 and asserts that they
are opposite numbers. (a) n - 5: an arrow of length 5 from n to the left. (b) 5 - n: an arrow of length n from 5 to
the left. Both panels use the same number line from -4 to 10."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

N = 8
LO, HI, U = -4, 10, 0.55
W = (HI - LO) * U


def panel(start, step, label):
    end = start - step
    out = numberline(LO, HI, 0, U)
    xa, xb = nl_x(start, LO, U), nl_x(end, LO, U)
    out += (f"\\draw[accent, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({xa:.2f},0.15) to[bend right=40] "
            f"({xb:.2f},0.15);\n")
    out += text((xa + xb) / 2, 0.42 + 0.19 * abs(xa - xb), label, size="\\small")
    out += dot(xa, 0, True, r=0.07) + dot(xb, 0, True, r=0.07)
    return out


ALT = ("Two number lines from minus 4 to 10. (a), n minus 5 equals 8 minus 5 equals 3: an arrow marked minus 5 "
       "goes from the dot at 8 to the dot at 3. (b), 5 minus n equals 5 minus 8 equals minus 3: an arrow marked "
       "minus 8 goes from the dot at 5 to the dot at minus 3.")


@figure("s11-wri-less-than", alt=ALT)
def tikz(_canvas) -> str:
    assert N - 5 == 3 and 5 - N == -3 and (N - 5) == -(5 - N)
    out = panel(N, 5, "$-5$")
    out += text(W / 2, -0.75, f"(a) $n - 5 = {N} - 5 = {N - 5}$", anchor="north")
    out += "\\begin{scope}[shift={(0,-2.6)}]\n" + panel(5, N, f"$-{N}$") + "\\end{scope}\n"
    out += text(W / 2, -3.35, f"(b) $5 - n = 5 - {N} = {5 - N}$", anchor="north")
    return out
