"""C13, Chapter 4, fig:imps-opening. The log10 of the standard normal density phi(x) and of the shifted density
phi(x - 5) for x in [-3, 9], with the tail x > 5 shaded. Checked: P(Z > 5) = erfc(5/sqrt 2)/2 = 2.86651572e-7, the
mass 0.5 of the tail under the shifted density, and the gap at x = 6.5, which is -log10 w(6.5) = 8.686."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

LN10 = math.log(10)


def lphi(x):
    """The log10 of the standard normal density at x."""
    return (-x * x / 2 - 0.5 * math.log(2 * math.pi)) / LN10


assert abs(0.5 * math.erfc(5 / math.sqrt(2)) - 2.86651572e-7) < 1e-15
assert abs(0.5 * math.erfc(0.0) - 0.5) < 1e-15
GAP = lphi(6.5 - 5) - lphi(6.5)
assert abs(GAP - (6.5 * 5 - 12.5) / LN10) < 1e-12 and abs(GAP - 8.686) < 0.001
XS = np.linspace(-3, 9, 241)
assert min(lphi(x) for x in XS) > -18.5

ALT = ("A plot of two bell curves on a log scale from 10 to the minus 18 to 1, for x from -3 to 9. The standard "
       "normal density has its top at 0, and the shifted density has its top at 5. The band x > 5 is shaded. A "
       "vertical segment at x = 6.5 joins the two curves; its length is the log of the weight.")


@figure("c13-imps-opening", size=(FULL, 3.0), aspect="auto", alt=ALT)
def draw(c):
    c.region([(5, -18), (9, -18), (9, 0), (5, 0)], color="series2", k=0.9)
    c.axes(-3, 9, -18, 0, xlabel="x", ylabel=r"\text{density}", xticks=[-2, 0, 2, 4, 5, 6, 8],
           yticks=range(-18, 1, 3), yticklabels=[f"10^{{{j}}}" for j in range(-18, 1, 3)], origin=(-3, -18),
           over=0.25)
    c.curve([(x, lphi(x)) for x in XS], color="series1")
    c.curve([(x, lphi(x - 5)) for x in XS], color="series2")
    c.label((-1.6, lphi(-1.6)), r"\varphi(x)", pos="left", color="series1")
    c.label((7.4, lphi(7.4 - 5)), r"\varphi(x - 5)", pos="above right", color="series2")
    c.segment((6.5, lphi(6.5)), (6.5, lphi(1.5)), color="ink", width=style.CTRL, dash="dashed")
    c.label((6.5, (lphi(6.5) + lphi(1.5)) / 2), r"\log_{10} (1/w)", pos="right", size="footnotesize")
