"""S4, Chapter 6, fig:s4-ldiv-layout. The long division of 936 by 6, with the names of its parts: the divisor 6 on
the left of the bracket, the dividend 936 under the bar, and the quotient 156 over the bar. Under the dividend are the
products 6, 30 and 36 and what is left after each one.

Method: long_steps(936, 6) gives the digits of the quotient and the rows; the program checks the quotient 156, the
rows, and the remainder 0.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import check, long_division, long_steps  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

_, QD, ROWS, R = long_steps(936, 6)
check("quotient", QD, [1, 5, 6])
check("rows", [t for t, _, _ in ROWS], ["6", "33", "30", "36", "36", "0"])
check("remainder", R, 0)


@figure("s4-ldiv-layout", size=(WIDE, 2.7), alt="The long division of 936 by 6. The divisor 6 is on the left of the bracket, the dividend 936 is under the bar, and the quotient 156 is over the bar. Under 936 are the rows 6, 33, 30, 36, 36 and 0.")
def layout(c):
    kid(c)
    out = long_division(c, 936, 6, cw=0.42, rh=0.48)
    check("drawn", out["q"], "156")
    xr = out["x"][-1] + 0.4
    c.arrow((xr + 0.9, 0.24), (xr + 0.1, 0.24), color="ink", width=0.6)
    c.text((xr + 1.5, 0.24), "quotient", size="normalsize")
    c.arrow((xr + 0.9, -0.24), (xr + 0.1, -0.24), color="ink", width=0.6)
    c.text((xr + 1.5, -0.24), "dividend", size="normalsize")
    c.arrow((-1.05, -0.95), (-0.35, -0.4), color="ink", width=0.6)
    c.text((-1.1, -1.15), "divisor", size="normalsize")
