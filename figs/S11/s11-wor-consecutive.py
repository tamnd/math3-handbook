"""S11, Chapter 9, fig:wor-consecutive. Three consecutive whole numbers add up to 72. The program solves 3n + 3 = 72,
asserts n + (n + 1) + (n + 2) = 72, and marks the three numbers on a number line."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

SUM = 72
N = (SUM - 3) // 3
LO, HI, U = 20, 28, 0.8


ALT = ("A number line from 20 to 28 with dots at 23, 24 and 25, marked n, n plus 1 and n plus 2. Below stands 23 "
       "plus 24 plus 25 equals 72.")


@figure("s11-wor-consecutive", alt=ALT)
def tikz(_canvas) -> str:
    assert N + (N + 1) + (N + 2) == SUM
    out = numberline(LO, HI, 0, unit_cm=U)
    for k, lab in enumerate(["n", "n + 1", "n + 2"]):
        x = nl_x(N + k, LO, U)
        out += dot(x, 0, True)
        out += text(x, 0.45, f"${lab}$", size="\\small")
    out += text(nl_x(N + 1, LO, U), -0.95, f"${N} + {N + 1} + {N + 2} = {SUM}$", size="\\small")
    return out
