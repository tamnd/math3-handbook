"""S19, Chapter 11, fig:atr-graphs (02-atr-arccos-arctan.md).

(a) y = arccos x on [-1, 1], from (−1, pi) down to (1, 0), through (0, pi/2).
(b) y = arctan x on [-6, 6], between the asymptotes y = -pi/2 and y = pi/2.
"""
import math

from mhb.figlib import FULL, figure

H = math.pi / 2
assert abs(math.acos(-1) - math.pi) < 1e-12 and abs(math.acos(0) - H) < 1e-12 and math.acos(1) == 0
assert all(abs(math.atan(x)) < H for x in range(-6, 7))
assert abs(math.atan(6) - H) < 0.17


@figure("s19-atr-graphs", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt="Two graphs. (a) The graph of y = arccos x, a decreasing curve from the point (-1, pi) through (0, pi/2) to (1, 0). (b) The graph of y = arctan x for x from -6 to 6, an increasing curve through the origin that comes close to the dashed lines y = pi/2 and y = -pi/2 but never meets them.")
def graphs(a, b):
    a.axes(-1.4, 1.4, -0.3, 3.5, xticks=[-1, 1], yticks=[H, math.pi],
           yticklabels=["\\tfrac{\\pi}{2}", "\\pi"], halo=True)
    a.function(math.acos, -1, 1, n=400, color="accent")
    a.point((-1, math.pi), color="accent")
    a.point((1, 0), color="accent")
    a.label((0.15, 2.2), "y = \\arccos x", pos="right", color="accent", size="footnotesize")
    b.axes(-6.2, 6.2, -2.0, 2.0, xticks=[-4, -2, 2, 4], yticks=(), halo=True)
    b.segment((-6, H), (6, H), dash="dashed", color="muted")
    b.segment((-6, -H), (6, -H), dash="dashed", color="muted")
    b.function(math.atan, -6, 6, color="accent")
    b.label((-6, H), "y = \\tfrac{\\pi}{2}", pos="above right", color="muted", size="footnotesize")
    b.label((6, -H), "y = -\\tfrac{\\pi}{2}", pos="below left", color="muted", size="footnotesize")
    b.label((2, math.atan(2)), "y = \\arctan x", pos="below right", color="accent", size="footnotesize")
