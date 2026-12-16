"""S20, Chapter 10, fig:inf-harmonic-log (03-inf-without-bound.md).

The partial sums H_n of the harmonic series for n = 1 to 40 as dots, and the curve y = ln x + 0.5772 for x from 0.8
to 40. One unit of n is drawn 0.2 wide and one unit of height 1 high.
"""
import math

from mhb.figlib import FULL, figure

G = 0.5772
H = [sum(1 / k for k in range(1, n + 1)) for n in range(1, 41)]
assert abs(H[9] - 2.929) < 1e-3 and abs(H[39] - 4.2785) < 1e-3
assert all(0 < h - (math.log(n) + G) < 0.5 for n, h in enumerate(H, 1))   # the dots lie above the curve
SX = 0.2


@figure("s20-inf-harmonic-log", size=(FULL * 0.8, 2.0), aspect="auto", alt="Dots of the partial sums of the harmonic series for n from 1 to 40. They start at 1, 1.5, 1.83 and climb more and more slowly to about 4.28. A curve of the natural logarithm of x plus 0.5772 runs just below the dots, and the gap shrinks.")
def harmonic_log(c):
    c.axes(0, 40 * SX + 0.2, 0, 4.6, xlabel="n", ylabel="", xticks=[10 * SX, 20 * SX, 30 * SX, 40 * SX],
           xticklabels=["10", "20", "30", "40"], yticks=[1, 2, 3, 4])
    c.function(lambda x: math.log(x / SX) + G, 0.8 * SX, 40 * SX, n=120, color="muted")
    c.points([(n * SX, h) for n, h in enumerate(H, 1)], color="accent", r=1.6)
    c.label((24 * SX, math.log(24) + G - 0.15), r"y = \ln x + 0.5772", pos="below right", size="footnotesize")
    c.label((5 * SX, H[4] + 0.1), r"H_n", pos="above left", size="footnotesize", color="accent")
