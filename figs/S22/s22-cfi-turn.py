"""S22, Chapter 9, fig:cfi-turn (02-cfi-proportion.md).

Turning the 95% rule around, for p = 0.4 and n = 100, with SE = sqrt(0.24/100), about 0.049. The normal curve of
p-hat is centred at p, and the band p +- 1.96 SE (from 0.304 to 0.496) holds 95% of its area. Three samples with
p-hat = 0.35, 0.45 and 0.53 get the intervals p-hat +- 1.96 SE. The first two values lie in the band, and their
intervals cover p; the third lies outside the band, and its interval misses p.
"""
import math

from mhb.figlib import FULL, figure
from s22_infer_draw import Phi, curve_area, npdf

P, N = 0.4, 100
SE = math.sqrt(P * (1 - P) / N)
M = 1.96 * SE
assert round(P - M, 3) == 0.304 and round(P + M, 3) == 0.496 and round(2 * Phi(1.96) - 1, 3) == 0.95
SAMPLES = [0.35, 0.45, 0.53]
COVER = [abs(x - P) <= M for x in SAMPLES]
assert COVER == [True, True, False]
assert all((x - M <= P <= x + M) == cv for x, cv in zip(SAMPLES, COVER))
SCALE = 0.4            # the curve is drawn at this fraction of its height, to leave room for the intervals


@figure("s22-cfi-turn", size=(FULL, 2.4), aspect="auto", alt="A normal curve centred at p = 0.4 on a scale from 0.2 to 0.65, with the middle 95% of its area shaded from 0.304 to 0.496. Above it three horizontal intervals of the same length: around 0.35 and around 0.45 they reach across the dashed line at p, and around 0.53 the interval runs from 0.43 to 0.63 and stays to the right of p.")
def turn(c):
    c.axes(0.2, 0.65, 0, 6.2, xticks=[0.2, 0.3, 0.4, 0.5, 0.6], yticks=(), xlabel=r"\hat{p}", ylabel="",
           origin=(0.2, 0), zero="", over=0.015)
    f = lambda x: SCALE * npdf(x, P, SE)
    curve_area(c, f, P - M, P + M, k=0.8)
    c.function(f, 0.2, 0.6, n=200, color="ink", width=0.9)
    c.segment((P, 0), (P, 6.0), color="muted", dash="dashed")
    c.label((P, 6.0), "p", pos="above", size="footnotesize")
    for i, (x, cv) in enumerate(zip(SAMPLES, COVER)):
        y = 4.0 + 0.75 * i
        col = "accent" if cv else "ink"
        c.segment((x - M, y), (x + M, y), color=col, width=1.4)
        c.point((x, y), color=col, r=2.0)
    c.text((0.35, 0.9), r"95\%", size="footnotesize")
