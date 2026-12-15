"""S18, Chapter 7, fig:logd-slide-rule (notes.md).

Two scales of common logarithms from 1 to 10. The upper scale is moved right by log 2, so that its 1 stands above
the 2 of the lower scale; its 3 then stands above 6 = 2 * 3, since log 2 + log 3 = log 6.
"""
import math

from mhb.figlib import FULL, figure

S = math.log10(2)
assert abs(S + math.log10(3) - math.log10(6)) < 1e-12
NUMS = list(range(1, 11))


def scale(c, y, shift, side, color):
    c.path([(shift, y), (shift + 1, y)], color="ink", width=0.6)
    for n in NUMS:
        x = shift + math.log10(n)
        c.tick((x, y), length=4, color=color)
        c.label((x, y), str(n), pos=side, size="scriptsize", color=color, gap=3)


@figure("s18-logd-slide-rule", size=(FULL, 1.1), aspect="auto", alt="Two scales of common logarithms, each marked 1 to 10 with the marks crowding to the right. The upper scale is moved right so that its 1 stands above the 2 of the lower scale. A dotted line joins the 3 of the upper scale to the 6 of the lower scale.")
def fig(c):
    scale(c, 0.3, S, "above", "accent")
    scale(c, 0.0, 0.0, "below", "ink")
    c.segment((S, 0.3), (S, 0.0), color="muted", dash="dotted")
    x = S + math.log10(3)
    c.segment((x, 0.3), (x, 0.0), color="accent", dash="dotted")
    c.view(-0.05, 1.4, -0.35, 0.65)
