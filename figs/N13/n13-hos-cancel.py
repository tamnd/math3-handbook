"""N13, Chapter 10, fig:hos-cancel. The real part of exp(i 50 x^2) on [-1, 1] with the zone |x| <= 50^(-1/2).

The program checks the end 0.141 of the zone and that the phase changes there by at most 1.
"""

import math

from mhb.figlib import FULL, figure

LAM = 50
ZONE = LAM ** -0.5
assert f"{ZONE:.3f}" == "0.141" and abs(LAM * ZONE ** 2 - 1) < 1e-12

N = 1200
PTS = [(-1 + 2 * i / N, math.cos(LAM * (-1 + 2 * i / N) ** 2)) for i in range(N + 1)]
assert min(y for x, y in PTS if abs(x) <= ZONE) >= math.cos(1) - 1e-12

ALT = ("A wave on the interval from -1 to 1. It has one wide hill in the middle around x = 0, where a band is shaded, and it "
       "oscillates faster and faster between 1 and -1 toward both ends.")


@figure("n13-hos-cancel", size=(FULL * 0.9, 2.0), aspect="auto", alt=ALT)
def cancel(c):
    c.region([(-ZONE, -1), (ZONE, -1), (ZONE, 1), (-ZONE, 1)])
    c.axes(-1.1, 1.1, -1.1, 1.2, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-1, 1], zero="", bare=("x-1", "x1", "y1"), over=0.12)
    c.curve(PTS, color="accent", width=1.1)
    c.brace((ZONE, -1.12), (-ZONE, -1.12), r"2\lambda^{-1/2}")
    c.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=2.6)
    c.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    c.label((0, 1), "1", pos="above left", size="footnotesize", gap=2.6)
