"""P1, Chapter 3, fig:rv-density-transform. The density of Y = X^2 for X uniform in [-1, 1].

(a) X has the density 1/2 on [-1, 1]; the event {Y <= 1/4} is {-1/2 <= X <= 1/2}, of probability 1/2. (b) The map
y = x^2 takes [-1/2, 1/2] onto [0, 1/4]. (c) Y has the density 1/(2 sqrt(y)) on (0, 1], unbounded near 0; the area over
[0, 1/4] is again 1/2. The program checks this area by the exact integral sqrt(1/4) and by a midpoint sum.
"""

import math

from mhb.figlib import FULL, figure, tint

Y0 = 0.25
X0 = math.sqrt(Y0)
N = 200000
MID = sum(1 / (2 * math.sqrt((k + 0.5) * Y0 / N)) for k in range(N)) * Y0 / N
assert abs(MID - 0.5) < 2e-3 and abs(math.sqrt(Y0) - 0.5) < 1e-12 and abs(2 * X0 * 0.5 - 0.5) < 1e-12

ALT = ("Three panels. (a) A flat density at height 1/2 over [-1, 1], with the part over [-1/2, 1/2] shaded. (b) The "
       "parabola y = x^2 over [-1, 1]; a dashed line at height 1/4 meets it at -1/2 and 1/2, and the interval "
       "[-1/2, 1/2] on the x axis is in the accent. (c) The density 1/(2 sqrt y) over (0, 1], high near 0 and falling "
       "to 1/2 at 1; the region over [0, 1/4] is shaded.")

H = 2.2           # the height of the frames
S = 1.2           # the vertical scale of the densities: the value 1 sits at S


@figure("p1-density-transform", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def transform(a, b, c):
    a.axes(-1.3, 1.3, 0, 0.6 * H, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1],
           xticklabels=["-1", r"-\tfrac12", "0", r"\tfrac12", "1"], yticks=[S / 2], yticklabels=[r"\tfrac12"],
           origin=(-1.3, 0), zero="")
    a.region([(-X0, 0), (X0, 0), (X0, S / 2), (-X0, S / 2)], color="accent", k=0.6)
    a.curve([(-1, S / 2), (1, S / 2)])
    a.construction((-1, 0), (-1, S / 2))
    a.construction((1, 0), (1, S / 2))
    a.caption = "density of $X$"
    b.axes(-1.3, 1.3, 0, H, xlabel="x", ylabel="y", xticks=[-1, -0.5, 0, 0.5, 1],
           xticklabels=["-1", r"-\tfrac12", "0", r"\tfrac12", "1"], yticks=[0.9 * H * Y0, 0.9 * H],
           yticklabels=[r"\tfrac14", "1"], origin=(-1.3, 0), zero="")
    b.function(lambda x: 0.9 * H * x * x, -1, 1, color="ink")
    b.helper((-1.3, 0.9 * H * Y0), (X0, 0.9 * H * Y0))
    b.helper((-X0, 0), (-X0, 0.9 * H * Y0))
    b.helper((X0, 0), (X0, 0.9 * H * Y0))
    b.segment((-X0, 0), (X0, 0), color="accent", width=2.2)
    b.caption = "$y = x^2$"
    c.axes(-0.15, 1.3, 0, H, xlabel="y", ylabel="", xticks=[0.25, 1], xticklabels=[r"\tfrac14", "1"],
           yticks=[S / 2, S], yticklabels=[r"\tfrac12", "1"], origin=(0, 0))
    lo = 1 / (4 * (H / S) ** 2)                     # where the density leaves the frame
    xs = [lo + k * (Y0 - lo) / 80 for k in range(81)]
    c.region([(0, 0), (0, H)] + [(x, S / (2 * math.sqrt(x))) for x in xs] + [(Y0, 0)], color="accent", k=0.6)
    c.function(lambda y: S / (2 * math.sqrt(y)), lo, 1, color="accent")
    c.construction((1, 0), (1, S / 2))
    c.caption = "density of $Y = X^2$"
