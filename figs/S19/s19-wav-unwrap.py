"""S19, Chapter 7, fig:wav-unwrap (01-wav-graphs.md).

Left: the unit circle with the point P(t) for t = 2*pi/3. Right: the graph of y = sin x for 0 <= x <= 2*pi, with the
point (t, sin t) at the same height as P(t).
"""
import math

from mhb.figlib import figure

t = 2 * math.pi / 3
P = (math.cos(t), math.sin(t))
assert abs(P[1] - math.sqrt(3) / 2) < 1e-12
shift = 1.6       # the graph starts at x = shift on the right of the circle


@figure("s19-wav-unwrap", size=(5.2, 1.9), alt="On the left, the unit circle with the point P(t) in the second quadrant and the arc from (1, 0) to it, of length t. On the right, the graph of y = sin x from 0 to 2 pi. A dotted horizontal line joins P(t) to the point of the graph above x = t, at the same height sin t.")
def unwrap(k):
    k.circle((0, 0), 1, color="muted")
    k.segment((-1.2, 0), (1.2, 0), color="ink")
    k.segment((0, -1.2), (0, 1.2), color="ink")
    k.arc((0, 0), 1, 0, math.degrees(t), color="accent", width=1.6)
    k.segment((0, 0), P, color="ink")
    k.segment(P, (P[0], 0), color="muted", dash="dotted")
    k.point(P, "P(t)", pos="above left", color="accent")
    k.label((0.35, 0.95), "t", color="accent", size="footnotesize")
    x0 = shift
    k.segment((x0, 0), (x0 + 2 * math.pi + 0.3, 0), color="ink")
    k.segment((x0, -1.2), (x0, 1.2), color="ink")
    k.function(lambda x: math.sin(x - x0), x0, x0 + 2 * math.pi, color="accent")
    for m, lab in ((1, "\\frac{\\pi}{2}"), (2, "\\pi"), (3, "\\frac{3\\pi}{2}"), (4, "2\\pi")):
        k.tick((x0 + m * math.pi / 2, 0), (0, 1))
        k.label((x0 + m * math.pi / 2, 0), lab, pos="below", size="scriptsize")
    G = (x0 + t, math.sin(t))
    k.segment(P, G, color="muted", dash="dotted")
    k.segment(G, (G[0], 0), color="muted", dash="dotted")
    k.point(G, color="accent")
    k.label((G[0], 0), "t", pos="below", size="footnotesize", color="accent")
    k.label((x0 + 2 * math.pi + 0.3, 0), "x", pos="right")
