"""A20, Chapter 8, fig:macd-strange. The three terms of Step 2 in the proof of the strange formula, for sl3 on the
line lambda = s rho, each divided by P = 2 s^3. With the normalized form, (alpha_1 | rho) = (alpha_2 | rho) = 1,
(theta | rho) = 2 and |rho|^2 = 2, so the product side is F(s) = (2 sinh(s/2))^2 2 sinh(s), and the terms are
F/P (solid), 1 + h |lambda|^2/24 = 1 + s^2/4 (dashed) and 1 (dotted). Checked: the numbers of sl3, the strange
formula |rho|^2 = h dim/12, the sum of the squares 1 + 1 + 4 = h |rho|^2, the series of F/P to order s^4 against the
function, and that each curve ends on the edge of the box."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

H, DIM, RHO2 = 3, 8, 2
PAIRS = [1, 1, 2]                      # (alpha | rho) for the three positive roots
assert RHO2 * 12 == H * DIM            # the strange formula for sl3
assert sum(p * p for p in PAIRS) == H * RHO2


def ratio(s):
    """The product side divided by P, on the line lambda = s rho."""
    f = 1.0
    for p in PAIRS:
        f *= 2 * math.sinh(p * s / 2) / (p * s)
    return f


def second(s):
    return 1 + H * RHO2 * s * s / 24


assert abs(second(1) - 1.25) < 1e-12
for s in (0.05, 0.1, 0.2):
    # the difference is of order s^4, so the quotient tends to a constant
    assert abs((ratio(s) - second(s)) / s ** 4 - (ratio(0.01) - second(0.01)) / 0.01 ** 4) < 0.01
assert abs(ratio(2) * 16 - 4 * math.sinh(1) ** 2 * 2 * math.sinh(2)) < 1e-9

XMAX, TOP = 2.4, 3.0
# where F/P meets the top edge, by bisection
lo, hi = 1.0, XMAX
assert ratio(lo) < TOP < ratio(hi)
for _ in range(60):
    mid = (lo + hi) / 2
    if ratio(mid) < TOP:
        lo = mid
    else:
        hi = mid
S1 = lo
assert abs(ratio(S1) - TOP) < 1e-9 and second(XMAX) < TOP
S0 = 1e-3                              # F/P is defined for s > 0 and tends to 1

ALT = ("Axes with s from 0 to 2.4 across and values from 0 to 3 up. A dotted horizontal line at height 1. A dashed "
       "parabola 1 + s^2/4 that starts at 1 and ends at about 2.44 on the right edge. A solid curve that starts at 1, "
       "stays close to the parabola for small s, then rises faster and leaves through the top edge near s = 2.27.")


@figure("a20-macd-strange", size=(FULL, 2.6), panels=1, aspect="auto", alt=ALT)
def draw(c):
    c.view(-0.25, 2.75, -0.35, 3.3)
    c.axes(0, XMAX, 0, TOP, xlabel="s", ylabel="", xticks=(0.5, 1, 1.5, 2), yticks=(1, 2, 3))
    c.curve([(0, 1), (XMAX, 1)], color="series3", dash="dotted")
    c.curve([(XMAX * k / 200, second(XMAX * k / 200)) for k in range(201)], color="series2", dash="dashed")
    c.curve([(S0 + (S1 - S0) * k / 300, ratio(S0 + (S1 - S0) * k / 300)) for k in range(301)],
            color="series1")
    c.label((1.55, ratio(1.55)), r"F/P", pos="above left", size="scriptsize", halo=True)
    c.label((2.0, second(2.0)), r"1 + s^2/4", pos="below right", size="scriptsize", halo=True)
    c.label((1.9, 1), r"P/P = 1", pos="above", size="scriptsize", halo=True)
