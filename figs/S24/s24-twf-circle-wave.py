"""S24, Chapter 1, fig:twf-circle-wave (03-twf-waves.md).

Left: the unit circle and the point (cos t, sin t) for t = 2 (in radians, about 115 degrees); its height sin t is the
dashed segment. Right: the graph of y = sin x for 0 <= x <= 2 pi, with the same height at x = t. The dotted line
carries the height across.
"""
import math

from mhb.figlib import FULL, figure

T = 2.0
P = (math.cos(T), math.sin(T))
assert math.isclose(P[0] ** 2 + P[1] ** 2, 1) and P[0] < 0 < P[1]

ALT = ("Left: a unit circle with an angle t of about 115 degrees from the positive x-axis, the point (cos t, sin t) "
       "on the circle and a dashed vertical segment from the point down to the x-axis, its height sin t. Right: one "
       "period of the sine wave from 0 to 2 pi; at x = t a dashed vertical segment of the same height reaches the "
       "curve. A dotted horizontal line joins the two heights.")


@figure("s24-twf-circle-wave", size=(FULL, 1.8), panels=2, ratios=(1, 2.6), aspect="equal", alt=ALT)
def circlewave(a, b):
    a.view(-1.45, 1.45, -1.35, 1.35)
    a.axes(-1.2, 1.2, -1.2, 1.2, xlabel="", ylabel="", xticks=[], yticks=[], zero="", over=0.15)
    a.circle((0, 0), 1, color="ink", width=0.8)
    a.segment((0, 0), P, color="muted", width=0.6)
    a.arc((0, 0), 0.3, 0, math.degrees(T), color="ink", width=0.6)
    a.label((0.22, 0.32), "t", pos="above right", size="footnotesize")
    a.segment(P, (P[0], 0), color="accent", dash="dashed", width=1.0)
    a.point(P, color="accent")
    a.label(P, r"(\cos t, \sin t)", pos="above left", size="footnotesize", color="accent")
    a.segment(P, (1.45, P[1]), color="muted", dash="dotted", width=0.5)
    b.view(-0.35, 2 * math.pi + 0.6, -1.35, 1.35)
    b.axes(0, 2 * math.pi + 0.1, -1.2, 1.2, xticks=[T, math.pi, 2 * math.pi], xticklabels=["t", r"\pi", ""],
           yticks=[-1, 1], zero="")
    b.label((2 * math.pi, 0), r"2\pi", pos="above", size="footnotesize")   # off the curve and the axis name
    b.function(math.sin, 0, 2 * math.pi, n=300, color="accent")
    b.segment((T, 0), (T, P[1]), color="accent", dash="dashed", width=1.0)
    b.point((T, P[1]), color="accent")
    b.segment((-0.35, P[1]), (T, P[1]), color="muted", dash="dotted", width=0.5)
