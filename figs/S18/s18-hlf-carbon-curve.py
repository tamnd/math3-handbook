"""S18, Chapter 10, fig:hlf-carbon-curve (04-hlf-dating.md).

f(t) = (1/2)^(t/5730) for t in [0, 30000] years, dots at t = 5730 k, k = 0..4, and the reading of f = 0.30 at
t = 5730 log2(1/0.3), about 9950 years.
"""
import math

from mhb.figlib import FULL, figure

H = 5730
f = lambda t: 0.5 ** (t / H)
AGE = H * math.log2(1 / 0.3)
assert abs(f(AGE) - 0.3) < 1e-12 and round(AGE, -1) == 9950


@figure("s18-hlf-carbon-curve", size=(FULL * 0.85, 2.3), aspect="auto", alt="A curve that falls from 1 at the age 0 to about 0.03 at 30 000 years. Dots at 5730, 11 460, 17 190 and 22 920 years have the heights 0.5, 0.25, 0.125 and 0.0625. Dashed lines go from the height 0.30 across to the curve and down to the age 9950 years.")
def fig(c):
    c.axes(0, 31000, 0, 1.05, xlabel=r"\text{years}", ylabel="f", xticks=[5730, 11460, 17190, 22920],
           xticklabels=["5730", "11 460", "17 190", "22 920"], yticks=[0.25, 0.5, 0.75, 1], zero="")
    c.function(f, 0, 30000, color="series1")
    for k in range(1, 5):
        c.point((k * H, f(k * H)), color="series1")
    c.point((0, 1), color="series1")
    c.segment((0, 0.3), (AGE, 0.3), color="series2", dash="dashed")
    c.segment((AGE, 0.3), (AGE, 0), color="series2", dash="dashed")
    c.point((AGE, 0.3), color="series2", r=1.4)
    c.label((AGE, 0.3), r"(9950,\ 0.30)", pos="above right", size="footnotesize", color="series2")
