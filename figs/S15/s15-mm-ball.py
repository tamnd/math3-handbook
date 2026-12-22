"""S15, Chapter 10, fig:mm-ball (03-mm-throws.md).

The height h = 1.5 + 20t - 5t^2 of a ball against the time, from t = 0 to the landing at 2 + sqrt(4.3). The top
(2, 21.5) is marked, and the dashed line h = 1.5 meets the graph at t = 0 and t = 4.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

h = lambda t: 1.5 + 20 * t - 5 * t * t
LAND = 2 + sqrt(4.3)
assert abs(h(LAND)) < 1e-9 and h(0) == h(4) == 1.5 and h(2) == 21.5


@figure("s15-mm-ball", size=(WIDE, 2.5), aspect="auto", alt="A downward arch that starts at height 1.5 at time 0, rises to 21.5 at time 2, and falls to 0 a little after time 4. A dashed horizontal line at height 1.5 meets the arch at times 0 and 4.")
def ball(c):
    c.axes(-0.2, 4.8, -1.5, 24.5, xlabel="t", ylabel="h", xticks=[1, 2, 3, 4], yticks=[5, 10, 15, 20], grid=True, halo=True)
    c.segment((0, 1.5), (4.6, 1.5), color="muted", dash="dashed")
    c.segment((2, 0), (2, 21.5), color="muted", dash="dotted")
    c.function(h, 0, LAND, color="ink")
    c.point((2, 21.5), "(2, 21.5)", pos="above right", color="accent")
    c.point((0, 1.5), color="accent")
    c.point((4, 1.5), color="accent")
    c.point((LAND, 0), color="ink", hollow=True)
    c.label((LAND, 0), r"t \approx 4.07", pos="above right", size="footnotesize", halo=True)
