"""S15, Chapter 11, fig:vieta-babylon (02-vieta-two-numbers.md).

The scribe's method for length - width = 7, area 60, drawn with w = 5. (a) The rectangle w by w + 7: a square w by w
and a strip 7 by w, cut into two halves 3.5 by w. (b) One half moved to the top: a square of side w + 3.5 = 8.5
without a corner square of side 3.5.
"""
from mhb.figlib import FULL, figure

W, H = 5.0, 3.5
assert W * (W + 7) == 60 and (W + H) ** 2 - H * H == 60


@figure("s15-vieta-babylon", size=(FULL, 2.3), panels=2, alt="Two panels. In the first, a rectangle made of a square of side w and a strip of width 7 on its right; a dashed line cuts the strip into two halves of width 3.5. In the second, one half stays on the right and the other half lies on top of the square, so that the figure is a square of side w + 3.5 with an empty corner square of side 3.5, drawn dashed.")
def babylon(a, b):
    a.region([(0, 0), (W, 0), (W, W), (0, W)], color="accent")
    a.region([(W, 0), (W + 7, 0), (W + 7, W), (W, W)], color="ink")
    a.polygon([(0, 0), (W + 7, 0), (W + 7, W), (0, W)], color="accent", width=1.2)
    a.segment((W, 0), (W, W), color="accent", width=1.0)
    a.segment((W + H, 0), (W + H, W), color="ink", dash="dashed")
    a.brace((W, 0), (0, 0), "w", size="footnotesize")
    a.brace((W + H, 0), (W, 0), "3.5", size="footnotesize")
    a.brace((W + 7, 0), (W + H, 0), "3.5", size="footnotesize")
    a.brace((0, 0), (0, W), "w", size="footnotesize")
    a.segment((0, W + H), (0.01, W + H), color="light")  # keeps the panels at the same scale
    a.caption = "area $w(w + 7) = 60$"
    b.region([(0, 0), (W, 0), (W, W), (0, W)], color="accent")
    b.region([(W, 0), (W + H, 0), (W + H, W), (W, W)], color="ink")
    b.region([(0, W), (W, W), (W, W + H), (0, W + H)], color="ink")
    b.polygon([(0, 0), (W + H, 0), (W + H, W), (W, W), (W, W + H), (0, W + H)], color="accent", width=1.2)
    b.path([(W, W), (W, 0)], color="accent", width=1.0)
    b.path([(0, W), (W, W)], color="accent", width=1.0)
    b.path([(W, W + H), (W + H, W + H), (W + H, W)], color="muted", dash="dashed")
    b.label((W + H / 2, W + H / 2), "3.5^2", pos="center", size="footnotesize", color="muted")
    b.brace((W + H, 0), (0, 0), "w + 3.5", size="footnotesize")
    b.brace((0, 0), (0, W + H), "w + 3.5", size="footnotesize")
    b.caption = "$(w + 3.5)^2 - 3.5^2 = 60$"
