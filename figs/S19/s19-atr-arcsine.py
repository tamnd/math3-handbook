"""S19, Chapter 11, fig:atr-arcsine (01-atr-arcsine.md).

y = sin x on [-pi/2, pi/2] and its mirror image in y = x, the graph of y = arcsin x on [-1, 1].
"""
import math

from mhb.figlib import figure

H = math.pi / 2
xs = [-1 + k / 50 for k in range(101)]
assert all(abs(math.sin(math.asin(x)) - x) < 1e-12 for x in xs)
assert all(-H - 1e-12 <= math.asin(x) <= H + 1e-12 for x in xs)
assert all(math.asin(xs[k]) < math.asin(xs[k + 1]) for k in range(100))


@figure("s19-atr-arcsine", size=(3.2, 3.2), aspect="equal", alt="The graph of y = sin x for x from -pi/2 to pi/2, an increasing curve from (-pi/2, -1) to (pi/2, 1), and its mirror image in the dashed line y = x. The mirror image is the graph of y = arcsin x, an increasing curve from (-1, -pi/2) to (1, pi/2).")
def arcsine(c):
    c.axes(-1.8, 1.8, -1.8, 1.8, xticks=[-H, -1, 1, H], yticks=[-H, -1, 1, H],
           xticklabels=["-\\tfrac{\\pi}{2}", "-1", "1", "\\tfrac{\\pi}{2}"],
           yticklabels=["-\\tfrac{\\pi}{2}", "-1", "1", "\\tfrac{\\pi}{2}"], halo=True)
    c.segment((-1.7, -1.7), (1.7, 1.7), dash="dashed", color="muted")
    c.function(math.sin, -H, H, color="ink")
    c.function(math.asin, -1, 1, n=400, color="accent")
    c.point((H, 1), color="ink")
    c.point((1, H), color="accent")
    c.point((-H, -1), color="ink")
    c.point((-1, -H), color="accent")
    c.label((H, 1), "y = \\sin x", pos="right", size="footnotesize")
    c.label((1, H), "y = \\arcsin x", pos="above", color="accent", size="footnotesize")
